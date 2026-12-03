from fastapi import APIRouter, Depends, HTTPException, Request
from fastapi.responses import RedirectResponse
from sqlalchemy.orm import Session

from app.core.auth import create_admin_session_token, create_session_token, get_current_rol, oauth
from app.core.config import get_settings
from app.core.database import get_db
from app.models.facultad import Facultad
from app.models.programa import Programa, programas_directores_programa
from app.models.registro_acceso import (
    MOTIVO_FUERA_DE_DOMINIO,
    MOTIVO_NO_AUTORIZADO,
    MOTIVO_UNIVERSIDAD_INCORRECTA,
    MOTIVO_UNIVERSIDAD_NO_RESUELTA,
    RegistroAcceso,
)
from app.repositories.director_programa import DirectorProgramaRepository
from app.repositories.profesor import ProfesorRepository
from app.repositories.universidad import UniversidadRepository

router = APIRouter(prefix="/auth", tags=["auth"])


def _hd_para_google(db: Session) -> str:
    """Issue #917: Google solo admite un valor de `hd`. Con un único dominio
    dado de alta, ese; con varios (o ninguno), "*" (cualquier cuenta de
    Workspace, sin cuentas personales de Gmail). Lo que decide es el
    callback: sin dominios dados de alta, nadie entra."""
    dominios = UniversidadRepository(db).todos_los_dominios()
    return dominios[0] if len(dominios) == 1 else "*"


def _hd_dado_de_alta(db: Session, hd: str | None) -> str | None:
    """El `hd` verificado por Google (no el texto tras la `@`), normalizado,
    si es uno de los dominios dados de alta; None si no."""
    if not hd:
        return None
    hd = hd.strip().lower()
    return hd if UniversidadRepository(db).universidad_id_del_dominio(hd) is not None else None


def _universidad_id_de(db: Session, email: str) -> int | None:
    """Issue #917: Universidad de quien entra. Profesor: la suya. Director
    sin fila de Profesor: la de sus Programas (Programa -> Facultad ->
    Universidad), si todos dan la misma. None si no se resuelve una única
    Universidad (Profesor sin universidad_id; director sin Programas, con
    algún Programa sin Facultad o con Programas de varias Universidades)."""
    profesor = ProfesorRepository(db).obtener_por_email(email)
    if profesor is not None:
        return profesor.universidad_id
    director = DirectorProgramaRepository(db).obtener_por_email(email)
    if director is None:
        return None
    filas = (
        db.query(Facultad.universidad_id)
        .select_from(Programa)
        .join(
            programas_directores_programa,
            programas_directores_programa.c.programa_id == Programa.id,
        )
        .outerjoin(Facultad, Facultad.id == Programa.facultad_id)
        .filter(programas_directores_programa.c.director_programa_id == director.id)
        .all()
    )
    universidades = {universidad_id for (universidad_id,) in filas}
    if len(universidades) != 1 or None in universidades:
        return None
    return universidades.pop()


def _registrar_acceso(
    db: Session, email: str, exitoso: bool, motivo_rechazo: str | None = None
) -> None:
    """Registro de accesos (#820): una fila por intento en /auth/callback.
    Se confirma antes de lanzar el 403 o de devolver la cookie, para que el
    rechazo quede registrado aunque la petición acabe en error."""
    db.add(RegistroAcceso(email=email, exitoso=exitoso, motivo_rechazo=motivo_rechazo))
    db.commit()


@router.get("/me")
def me(sesion: dict[str, str | bool] = Depends(get_current_rol)) -> dict[str, str | bool]:
    return sesion


@router.get("/login")
async def login(request: Request, db: Session = Depends(get_db)):
    settings = get_settings()
    if not settings.google_client_id or not settings.google_client_secret:
        raise HTTPException(status_code=500, detail="Login con Google sin configurar")
    return await oauth.google.authorize_redirect(
        request, settings.oauth_redirect_uri, hd=_hd_para_google(db)
    )


@router.get("/callback")
async def callback(request: Request, db: Session = Depends(get_db)):
    settings = get_settings()
    token = await oauth.google.authorize_access_token(request)
    userinfo = token.get("userinfo") or await oauth.google.userinfo(token=token)
    email = userinfo["email"]

    # Issue #917, en este orden: dominio dado de alta, cuenta conocida y
    # dominio de la Universidad de quien entra. Sin dominios en la BD, nadie
    # entra (falla cerrado).
    hd = _hd_dado_de_alta(db, userinfo.get("hd"))
    if hd is None:
        _registrar_acceso(db, email, exitoso=False, motivo_rechazo=MOTIVO_FUERA_DE_DOMINIO)
        raise HTTPException(
            status_code=403, detail="Cuenta fuera del dominio institucional"
        )

    conocido = (
        ProfesorRepository(db).obtener_por_email(email) is not None
        or DirectorProgramaRepository(db).obtener_por_email(email) is not None
    )
    if not conocido:
        _registrar_acceso(db, email, exitoso=False, motivo_rechazo=MOTIVO_NO_AUTORIZADO)
        raise HTTPException(
            status_code=403, detail="Cuenta no autorizada -- sin auto-registro"
        )

    universidad_id = _universidad_id_de(db, email)
    if universidad_id is None:
        _registrar_acceso(
            db, email, exitoso=False, motivo_rechazo=MOTIVO_UNIVERSIDAD_NO_RESUELTA
        )
        raise HTTPException(
            status_code=403,
            detail=(
                "No se puede determinar la universidad de esta cuenta -- "
                "consulta con la administración de la aplicación"
            ),
        )
    if UniversidadRepository(db).universidad_id_del_dominio(hd) != universidad_id:
        _registrar_acceso(
            db, email, exitoso=False, motivo_rechazo=MOTIVO_UNIVERSIDAD_INCORRECTA
        )
        raise HTTPException(
            status_code=403,
            detail=(
                "Esta cuenta no es de tu universidad -- entra con el correo de "
                "la universidad en la que estás dado de alta"
            ),
        )

    _registrar_acceso(db, email, exitoso=True)
    response = RedirectResponse(url=settings.frontend_url)
    response.set_cookie(
        settings.session_cookie_name,
        create_session_token(email),
        httponly=True,
        max_age=settings.session_max_age_seconds,
        samesite="lax",
        secure=not settings.oauth_redirect_uri.startswith("http://localhost"),
    )
    return response


@router.post("/logout")
def logout():
    settings = get_settings()
    response = RedirectResponse(url=settings.frontend_url)
    response.delete_cookie(settings.session_cookie_name)
    return response


@router.get("/admin/login")
async def login_admin(request: Request, db: Session = Depends(get_db)):
    settings = get_settings()
    if not settings.google_client_id or not settings.google_client_secret:
        raise HTTPException(status_code=500, detail="Login con Google sin configurar")
    return await oauth.google.authorize_redirect(
        request, settings.oauth_admin_redirect_uri, hd=_hd_para_google(db)
    )


@router.get("/admin/callback")
async def callback_admin(request: Request, db: Session = Depends(get_db)):
    settings = get_settings()
    token = await oauth.google.authorize_access_token(request)
    userinfo = token.get("userinfo") or await oauth.google.userinfo(token=token)
    email = userinfo["email"]

    # Issue #917: Admin es global -- basta con un dominio dado de alta, de
    # cualquier Universidad. Sin dominios en la BD, no entra nadie.
    if _hd_dado_de_alta(db, userinfo.get("hd")) is None:
        raise HTTPException(
            status_code=403, detail="Cuenta fuera del dominio institucional"
        )

    if email not in settings.admin_emails:
        raise HTTPException(
            status_code=403, detail="Cuenta no autorizada -- sin auto-registro"
        )

    response = RedirectResponse(url=f"{settings.frontend_url}/panel-administracion")
    response.set_cookie(
        settings.session_cookie_name,
        create_admin_session_token(email),
        httponly=True,
        max_age=settings.session_max_age_seconds,
        samesite="lax",
        secure=not settings.oauth_redirect_uri.startswith("http://localhost"),
    )
    return response

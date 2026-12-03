import re
import unicodedata
from datetime import UTC, datetime

from fastapi import APIRouter, Depends, HTTPException, Query, Response
from fastapi.responses import HTMLResponse
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.core.auth import (
    get_current_admin_email_opcional,
    get_current_director_programa_id,
    get_current_director_programa_id_opcional,
    get_current_profesor_id,
    get_current_profesor_id_opcional,
    get_current_rol,
)
from app.core.database import get_db
from app.models.guia import (
    CAMPO_CORRECCION_DIRECTOR,
    COMENTARIO_CORRECCION_DIRECTOR,
    COMENTARIO_ENVIO_PROFESOR,
    COMENTARIO_REAPERTURA_ACEPTADA,
    COMENTARIO_RETIRADA_PROFESOR,
    COMENTARIOS_RESERVADOS,
    LIMITE_CONTENIDO_GUIA,
    Guia,
)
from app.models.historial_cambio import (
    AUTOR_TIPO_DIRECTOR_PROGRAMA,
    AUTOR_TIPO_PROFESOR,
    HistorialCambio,
    autor_de,
)
from app.core.limites import mensaje_limite
from app.models.solicitud_reapertura import (
    ESTADO_ACEPTADA,
    ESTADO_DENEGADA,
    ESTADO_PENDIENTE,
    LIMITE_MOTIVO_REAPERTURA,
    SolicitudReapertura,
    cerrar_solicitud_al_salir_de_aprobada,
    registrar_paso_solicitud,
    responder_si_pendiente,
)
from app.models.plantilla_evaluacion import (
    LIMITE_INSTRUMENTO_EXTRAORDINARIO,
    MARCADORES,
    listar_plantillas,
    usa_campos_extraordinaria,
)
from app.render.guia_docente import render_html, render_pdf, render_planificacion_docente_pdf
from app.repositories.actividad_formativa import (
    serializar_actividades_formativas_asignatura_programa,
)
from app.repositories.asignatura_programa import AsignaturaProgramaRepository
from app.repositories.curso_academico import CursoAcademicoRepository
from app.repositories.programa import ProgramaRepository
from app.repositories.competencia import ordenadas
from app.repositories.guia import GuiaRepository
from app.repositories.ponderacion_evaluacion import PonderacionEvaluacionRepository
from app.repositories.referencia_bibliografica import ReferenciaBibliograficaRepository
from app.repositories.sesion import SesionRepository
from app.schemas.profesor import serializar_profesorado
from app.schemas.guia import (
    AbrirGuiaResponse,
    AsignaturaProgramaDeGuiaResponse,
    DenegarSolicitudReaperturaRequest,
    EditarTextoSistemaEvaluacionRequest,
    GuardarBorradorRequest,
    GuiaResponse,
    PlantillaEvaluacionResponse,
    GuiaResumenResponse,
    NotificacionResponse,
    PendienteRevisionResponse,
    RechazarGuiaRequest,
    ResumenCompletitudResponse,
    RevocarAprobacionGuiaRequest,
    SolicitarReaperturaGuiaRequest,
    SolicitudReaperturaResponse,
)

router = APIRouter(prefix="/api/v1", tags=["guias"])

# 10000 -> "10.000" para el mensaje de rechazo (issue #303).
_LIMITE_CONTENIDO_GUIA_TXT = f"{LIMITE_CONTENIDO_GUIA:,}".replace(",", ".")


def _resumen_contenido(texto: str) -> str:
    """El temario es texto largo; HistorialCambio.valor_* es corto (String(50)).
    Se guarda un resumen legible con los espacios colapsados -- el detalle del
    cambio no vive en la auditoría, vive en Guia.contenido."""
    plano = " ".join(texto.split())
    if len(plano) <= 50:
        return plano
    return plano[:47] + "..."


def _es_director_de_la_guia(
    db: Session, guia, director_programa_id: int | None
) -> bool:
    """Rama de DirectorPrograma del acceso: el usuario resuelve a un
    DirectorPrograma que dirige el programa de la Guia."""
    return (
        director_programa_id is not None
        and guia.programa_id is not None
        and ProgramaRepository(db).dirige(guia.programa_id, director_programa_id)
    )


def _tiene_acceso_a_guia(
    db: Session, guia, profesor_id: int | None, director_programa_id: int | None
) -> bool:
    """Un email puede resolver a Profesor y/o DirectorPrograma a la vez
    (roles no exclusivos, ver get_current_rol) -- se concede acceso si
    cualquiera de las dos identidades reales tiene relación con la Guia."""
    if (
        profesor_id is not None
        and guia.asignatura_programa_id is not None
        and AsignaturaProgramaRepository(db).esta_asignado(
            guia.asignatura_programa_id, profesor_id
        )
    ):
        return True

    if _es_director_de_la_guia(db, guia, director_programa_id):
        return True

    return False


def exigir_guia_editable(guia, como_director: bool, dirige_programa: bool = False) -> None:
    """Issue #892: 409 si la guía no admite la escritura (curso inactivo para
    todos; EnRevision y Aprobada para el Profesor). La regla vive en
    Guia.motivo_solo_lectura; esto solo la traduce a HTTP. #904, punto 3:
    `dirige_programa` elige el texto de la guía Aprobada para quien la imparte
    y además dirige el programa."""
    motivo = guia.motivo_solo_lectura(como_director, dirige_programa)
    if motivo is not None:
        raise HTTPException(status_code=409, detail=motivo)


def exigir_transicion(guia, accion: str) -> None:
    """Issue #892, punto 2: 409 si la transición no sale de un estado de
    origen de guia.puml o la guía es de un curso inactivo."""
    motivo = guia.motivo_transicion_no_permitida(accion)
    if motivo is not None:
        raise HTTPException(status_code=409, detail=motivo)


def autorizar_escritura_guia(
    db: Session,
    guia,
    profesor_id: int | None,
    director_programa_id: int | None,
    detalle: str = "Guia no encontrada",
    escritura: bool = True,
) -> bool:
    """Autorización de escritura sobre el contenido de una Guia (issue #612,
    Parte 2 de #601). Devuelve True si quien escribe lo hace como
    DirectorPrograma (corrección excepcional), False si lo hace como Profesor.
    Lanza 404 si ninguna de las dos identidades tiene derecho.

    Si el email resuelve a ambos roles y el Profesor tiene asignada la asignatura,
    gana la rama Profesor (comportamiento previo, sin transición de estado):
    criterio conservador.

    Issue #892: con `escritura` (por defecto) exige además que la guía admita
    la escritura (exigir_guia_editable, 409). Las lecturas de las pantallas
    de gestión pasan escritura=False."""
    if (
        profesor_id is not None
        and guia.asignatura_programa_id is not None
        and AsignaturaProgramaRepository(db).esta_asignado(
            guia.asignatura_programa_id, profesor_id
        )
    ):
        como_director = False
    elif _es_director_de_la_guia(db, guia, director_programa_id):
        como_director = True
    else:
        raise HTTPException(status_code=404, detail=detalle)
    if escritura:
        dirige = (
            not como_director
            and guia.estado == "Aprobada"
            and _es_director_de_la_guia(db, guia, director_programa_id)
        )
        exigir_guia_editable(guia, como_director, dirige)
    return como_director


def autorizar_escritura_profesor(
    db: Session, guia, profesor_id: int, detalle: str = "Guia no encontrada"
) -> None:
    """Rutas de escritura solo del Profesor asignado (importaciones, generar
    genéricas): 404 si no la tiene asignada, 409 si la guía no admite su
    escritura (issue #892)."""
    if guia is None or guia.asignatura_programa_id is None or not (
        AsignaturaProgramaRepository(db).esta_asignado(
            guia.asignatura_programa_id, profesor_id
        )
    ):
        raise HTTPException(status_code=404, detail=detalle)
    exigir_guia_editable(guia, como_director=False)


def hay_pendientes(db: Session, guia_id: int) -> bool:
    """Regla c1 de enviarGuiaARevision: ítems añadidos y no guardados."""
    return (
        PonderacionEvaluacionRepository(db).existe_pendiente_de(guia_id)
        or ReferenciaBibliograficaRepository(db).existe_pendiente_de(guia_id)
        or SesionRepository(db).existe_pendiente_de(guia_id)
    )


def aplicar_regla_de_estado_por_escritura(
    db: Session,
    guia,
    como_director: bool,
    director_programa_id: int | None,
    profesor_id: int | None,
) -> None:
    """Cierre común de toda escritura que modifica el contenido de una Guia
    (Guardar borrador, importaciones, sesiones genéricas, y las escrituras
    inmediatas sobre contenido ya vinculado: editar un instrumento, una
    referencia o una sesión vinculados, duplicar una sesión, texto de
    convocatorias). Director: transición de la corrección excepcional (#612)
    o, si no la hay, fila de corrección (#731). Profesor: confirmar_guardado(),
    que solo mueve la fecha: desde #892 el Profesor no escribe sobre una guía
    EnRevision ni Aprobada (409 antes, en exigir_guia_editable), así que ya no
    hay transición Aprobada -> Borrador por escritura del Profesor. Todas las
    filas llevan la misma fecha que fecha_ultima_modificacion, de la que
    depende ultima_actualizacion_rol. NO hace commit."""
    ahora = datetime.now(UTC)
    if como_director:
        aplicar_transicion_por_correccion_del_director(
            db, guia, director_programa_id, fecha=ahora, marcar_correccion=True
        )
    guia.confirmar_guardado(ahora)


def aplicar_transicion_por_correccion_del_director(
    db: Session,
    guia,
    director_programa_id: int,
    fecha: datetime | None = None,
    marcar_correccion: bool = False,
) -> None:
    """Regla de transición de estado de #612: Aprobada -> Borrador
    (revocar_aprobacion) y EnRevision -> Rechazada (rechazar), con fila de
    HistorialCambio campo="estado" y autor real del Director. Borrador y
    Rechazada se mantienen; con `marcar_correccion` (escrituras que modifican
    la guía, no altas pendientes) dejan una fila CAMPO_CORRECCION_DIRECTOR para
    que "Última actualización" se atribuya al Director (#731). NO hace commit:
    se invoca junto a la escritura del contenido, que commitea todo en una
    transacción."""
    estado_anterior = guia.estado
    if estado_anterior == "Aprobada":
        # #894: devolver a Borrador una guía aprobada es revocar por cuenta
        # del director; cierra la solicitud de reapertura pendiente. Fecha
        # explícita y común a las dos filas.
        fecha = fecha or datetime.now(UTC)
        guia.revocar_aprobacion()
        cerrar_solicitud_al_salir_de_aprobada(
            db, guia, AUTOR_TIPO_DIRECTOR_PROGRAMA, director_programa_id,
            director_programa_id, fecha,
        )
    elif estado_anterior == "EnRevision":
        guia.rechazar()
    elif marcar_correccion:
        db.add(
            HistorialCambio.registrar(
                guia_id=guia.id,
                autor_tipo=AUTOR_TIPO_DIRECTOR_PROGRAMA,
                autor_id=director_programa_id,
                campo=CAMPO_CORRECCION_DIRECTOR,
                valor_anterior=estado_anterior,
                valor_nuevo=estado_anterior,
                comentario=COMENTARIO_CORRECCION_DIRECTOR,
                fecha=fecha,
            )
        )
        return
    else:
        return
    db.add(
        HistorialCambio.registrar(
            guia_id=guia.id,
            autor_tipo=AUTOR_TIPO_DIRECTOR_PROGRAMA,
            autor_id=director_programa_id,
            campo="estado",
            valor_anterior=estado_anterior,
            valor_nuevo=guia.estado,
            comentario=COMENTARIO_CORRECCION_DIRECTOR,
            fecha=fecha,
        )
    )


DETALLE_YA_HAY_PENDIENTE = "Ya hay una solicitud de reapertura pendiente para esta guía"
DETALLE_SIN_PENDIENTE = "No hay ninguna solicitud de reapertura pendiente para esta guía"


def _motivo_no_puede_solicitar(
    db: Session, guia, profesor_id: int | None, director_programa_id: int | None
) -> str | None:
    """Issue #894: None si quien abre la guía puede solicitar ahora su
    reapertura; si no, el motivo. Profesor asignado (los mismos que la editan
    en Borrador); quien además dirige el programa no la pide, revoca él mismo
    desde la vista de Dirección; la guía, Aprobada de un curso activo (las
    precondiciones de revocar_aprobacion) y sin otra solicitud pendiente."""
    if profesor_id is None or guia.asignatura_programa_id is None or not (
        AsignaturaProgramaRepository(db).esta_asignado(
            guia.asignatura_programa_id, profesor_id
        )
    ):
        return "No impartes esta asignatura"
    if _es_director_de_la_guia(db, guia, director_programa_id):
        return (
            "Diriges el programa de esta guía: revoca la aprobación desde la "
            "vista de Dirección"
        )
    motivo = guia.motivo_transicion_no_permitida("revocar_aprobacion")
    if motivo is not None:
        return motivo
    if guia.solicitud_reapertura_pendiente is not None:
        return DETALLE_YA_HAY_PENDIENTE
    return None


def _puede_solicitar_reapertura(
    db: Session, guia, profesor_id: int | None, director_programa_id: int | None
) -> bool:
    return _motivo_no_puede_solicitar(db, guia, profesor_id, director_programa_id) is None


@router.get("/guias/{guia_id}", response_model=AbrirGuiaResponse)
def abrir_guia(
    guia_id: int,
    db: Session = Depends(get_db),
    # Profesor (autor) y DirectorPrograma (revisor, Lote C) comparten esta
    # pantalla -- get_current_rol acepta cualquiera de los dos roles.
    _rol: dict[str, str] = Depends(get_current_rol),
    profesor_id: int | None = Depends(get_current_profesor_id_opcional),
    director_programa_id: int | None = Depends(get_current_director_programa_id_opcional),
) -> AbrirGuiaResponse:
    guia_repo = GuiaRepository(db)
    ponderacion_repo = PonderacionEvaluacionRepository(db)
    referencia_repo = ReferenciaBibliograficaRepository(db)
    sesion_repo = SesionRepository(db)

    guia = guia_repo.obtener(guia_id)
    if guia is None or not _tiene_acceso_a_guia(
        db, guia, profesor_id, director_programa_id
    ):
        raise HTTPException(status_code=404, detail="Guia no encontrada")

    ponderaciones = ponderacion_repo.listar_vinculadas_de(
        guia
    ) + ponderacion_repo.listar_pendientes_de(guia_id)
    referencias = referencia_repo.listar_vinculadas_de(
        guia
    ) + referencia_repo.listar_pendientes_de(guia_id)
    sesiones = sesion_repo.listar_vinculadas_de(
        guia
    ) + sesion_repo.listar_pendientes_de(guia_id)

    asignatura_programa = (
        AsignaturaProgramaDeGuiaResponse(
            nombre=guia.asignatura_programa.nombre,
            programa_nombre=guia.asignatura_programa.programa_nombre,
            programa_codigo=guia.asignatura_programa.programa_codigo,
            contenido=guia.asignatura_programa.contenido,
            resultados_aprendizaje=guia.asignatura_programa.resultados_aprendizaje,
            # #761: solo lectura, como los RA. La zona del PDF está pendiente
            # de especificar en la plantilla.
            competencias=ordenadas(guia.asignatura_programa.competencias),
            programa_define_competencias=guia.asignatura_programa.programa_define_competencias,
            metodologias_docentes=guia.asignatura_programa.metodologias_docentes,
            # Solo lectura -- discussion #227. Ya viene precargado por
            # GuiaRepository.obtener() (lo necesita el render), sin consulta
            # nueva; codigo/nombre se aplanan a mano porque viven en la
            # ActividadFormativa anidada, no en la propia fila de asociación.
            actividades_formativas=serializar_actividades_formativas_asignatura_programa(
                db,
                guia.asignatura_programa.materia_id,
                guia.asignatura_programa.actividades_formativas,
            ),
            sistemas_evaluacion=guia.asignatura_programa.materia.listar_sistemas_evaluacion(),
        )
        if guia.asignatura_programa is not None
        else None
    )

    bloqueo_ponderaciones = guia.bloqueo_ponderaciones()
    bloqueo_convocatoria = guia.bloqueo_convocatoria()

    return AbrirGuiaResponse(
        id=guia.id,
        estado=guia.estado,
        semestre=guia.semestre,
        # El temario propio de la Guia (fase de impartición), NO
        # guia.asignatura_programa.contenido -- ese sigue siendo la referencia
        # estructural del DirectorPrograma (discussion #191).
        contenido=guia.contenido,
        plantilla_evaluacion=guia.plantilla_evaluacion,
        instrumento_extraordinario=guia.instrumento_extraordinario,
        porcentaje_recuperable=guia.porcentaje_recuperable,
        texto_convocatorias=guia.texto_convocatorias,
        sesiones_minimas=guia.sesiones_minimas,
        fecha_creacion=guia.fecha_creacion,
        fecha_ultima_modificacion=guia.fecha_ultima_modificacion,
        fecha_generacion_pdf=guia.fecha_generacion_pdf,
        ponderaciones=ponderaciones,
        referencias=referencias,
        asignatura_programa=asignatura_programa,
        puede_revisar=_es_director_de_la_guia(db, guia, director_programa_id),
        # issue #254: el profesorado en vivo desde la plantilla, no la copia
        # guia.profesorado (esa solo la usa el render del PDF/previsualización).
        # issue #824: con las marcas imparte / es_responsable.
        profesorado=(
            serializar_profesorado(
                guia.asignatura_programa.profesorado,
                guia.asignatura_programa.roles_profesorado(),
            )
            if guia.asignatura_programa is not None
            else []
        ),
        sesiones=sesiones,
        comentario_revision_por_profesorado=guia.comentario_revision_por_profesorado,
        # issue #504: mismos métodos que el gate real de enviar_guia_a_revision
        # (líneas 289-309 más abajo) -- no reimplementa la lógica de negocio.
        resumen_completitud=ResumenCompletitudResponse(
            sin_pendientes=not hay_pendientes(db, guia_id),
            ponderaciones_ok=bloqueo_ponderaciones is None,
            motivo_ponderaciones=bloqueo_ponderaciones,
            planificacion_docente_ok=guia.planificacion_docente_completa(),
            sesiones_vinculadas=guia.sesiones_vinculadas_count(),
            convocatoria_ok=bloqueo_convocatoria is None,
            motivo_convocatoria=bloqueo_convocatoria,
            # issue #892: la lista que enseña la confirmación de aprobar o
            # escalar del DirectorPrograma.
            incumplimientos=guia.incumplimientos_envio(),
        ),
        curso_activo=guia.es_de_curso_activo(),
        # #904, punto 2: misma regla que "Mis guías" (pendiente, siempre;
        # respondida, mientras siga vigente).
        solicitud_reapertura=guia.solicitud_reapertura_visible,
        puede_solicitar_reapertura=_puede_solicitar_reapertura(
            db, guia, profesor_id, director_programa_id
        ),
    )


def _sincronizar_coleccion(
    db: Session,
    guia,
    items,
    cambios: tuple[list[int], list[int]],
    repo,
    autor_tipo: str,
    autor_id: int,
    campo: str | None,
    nombre: str | None,
) -> None:
    """Aplica vincular/desvincular de una colección del borrador (sin commit)
    y, si `campo`, deja la fila de historial con el recuento real (#892)."""
    a_vincular, a_desvincular = cambios
    vinculadas = {i.id for i in items if i.vinculada}
    quitadas = len([id_ for id_ in a_desvincular if id_ in vinculadas])
    if campo is not None and (a_vincular or quitadas):
        antes = len(vinculadas)
        despues = antes + len(a_vincular) - quitadas
        db.add(
            HistorialCambio.registrar(
                guia_id=guia.id,
                autor_tipo=autor_tipo,
                autor_id=autor_id,
                campo=campo,
                valor_anterior=f"{antes} {nombre}",
                valor_nuevo=f"{despues} {nombre}",
                comentario=f"{len(a_vincular)} añadida(s), {quitadas} quitada(s)"[:200],
            )
        )
    for id_ in a_vincular:
        repo.vincular(id_, guia)
    for id_ in a_desvincular:
        repo.desvincular(id_)


@router.put("/guias/{guia_id}/borrador", response_model=GuiaResponse)
def guardar_borrador_guia(
    guia_id: int,
    datos: GuardarBorradorRequest,
    db: Session = Depends(get_db),
    _rol: dict[str, str] = Depends(get_current_rol),
    profesor_id: int | None = Depends(get_current_profesor_id_opcional),
    director_programa_id: int | None = Depends(get_current_director_programa_id_opcional),
) -> GuiaResponse:
    guia_repo = GuiaRepository(db)
    ponderacion_repo = PonderacionEvaluacionRepository(db)
    referencia_repo = ReferenciaBibliograficaRepository(db)
    sesion_repo = SesionRepository(db)

    guia = guia_repo.obtener(guia_id)
    if guia is None:
        raise HTTPException(status_code=404, detail="Guia no encontrada")

    como_director = autorizar_escritura_guia(
        db, guia, profesor_id, director_programa_id
    )
    autor_tipo, autor_id = autor_de(como_director, director_programa_id, profesor_id)

    # Tope de longitud del temario (issue #303): se comprueba antes de tocar
    # nada -- si el contenido pegado se pasa, la petición se rechaza entera,
    # sin vincular/desvincular ponderaciones ni sesiones.
    if datos.contenido is not None and not Guia.contenido_dentro_del_limite(
        datos.contenido
    ):
        raise HTTPException(
            status_code=422,
            detail=(
                f"El contenido supera el límite de {_LIMITE_CONTENIDO_GUIA_TXT} "
                "caracteres"
            ),
        )

    # Issue #892: el borrador se guarda en una sola transacción (vincular y
    # desvincular ya no hacen commit por ítem; el commit es el de
    # guia_repo.actualizar al final). El recuento de "quitadas" cuenta solo
    # las que estaban vinculadas: descartar un pendiente nunca guardado no
    # quita nada de la guía.
    _sincronizar_coleccion(
        db,
        guia,
        guia.ponderaciones,
        guia.sincronizar_ponderaciones(datos.ids_ponderaciones_final),
        ponderacion_repo,
        autor_tipo,
        autor_id,
        "ponderaciones_evaluacion",
        "ponderaciones",
    )
    _sincronizar_coleccion(
        db,
        guia,
        guia.referencias,
        guia.sincronizar_referencias(datos.ids_referencias_final),
        referencia_repo,
        autor_tipo,
        autor_id,
        "referencias_bibliograficas",
        "referencias",
    )
    _sincronizar_coleccion(
        db,
        guia,
        guia.sesiones,
        guia.sincronizar_sesiones(datos.ids_sesiones_final),
        sesion_repo,
        autor_tipo,
        autor_id,
        None,
        None,
    )

    if datos.contenido is not None:
        contenido_anterior = guia.actualizar_contenido(datos.contenido)
        if contenido_anterior is not None:
            # Fila de HistorialCambio con campo="contenido", del Profesor o del
            # Director según `como_director` (autor_tipo, #838). La autoría de
            # "Última actualización" no sale de esta fila: la da la de estado
            # o de corrección que deja aplicar_regla_de_estado_por_escritura().
            db.add(
                HistorialCambio.registrar(
                    guia_id=guia.id,
                    autor_tipo=autor_tipo,
                    autor_id=autor_id,
                    campo="contenido",
                    valor_anterior=_resumen_contenido(contenido_anterior),
                    valor_nuevo=_resumen_contenido(datos.contenido),
                    comentario="temario editado",
                )
            )

    aplicar_regla_de_estado_por_escritura(
        db, guia, como_director, director_programa_id, profesor_id
    )
    return guia_repo.actualizar(guia)


def _guia_del_profesor_o_404(db: Session, guia_id: int, profesor_id: int) -> Guia:
    guia = GuiaRepository(db).obtener(guia_id)
    if guia is None or guia.asignatura_programa_id is None or not (
        AsignaturaProgramaRepository(db).esta_asignado(
            guia.asignatura_programa_id, profesor_id
        )
    ):
        raise HTTPException(status_code=404, detail="Guia no encontrada")
    return guia


def _guia_del_director_o_404(db: Session, guia_id: int, director_programa_id: int) -> Guia:
    guia = GuiaRepository(db).obtener(guia_id)
    if guia is None or guia.programa_id is None or not ProgramaRepository(db).dirige(
        guia.programa_id, director_programa_id
    ):
        raise HTTPException(status_code=404, detail="Guia no encontrada")
    return guia


def _registrar_transicion(
    db: Session,
    guia: Guia,
    estado_anterior: str,
    autor_tipo: str,
    autor_id: int,
    comentario: str | None,
) -> None:
    db.add(
        HistorialCambio.registrar(
            guia_id=guia.id,
            autor_tipo=autor_tipo,
            autor_id=autor_id,
            campo="estado",
            valor_anterior=estado_anterior,
            valor_nuevo=guia.estado,
            comentario=comentario[:200] if comentario is not None else None,
        )
    )


_DETALLE_PENDIENTES = "Hay items sin guardar -- guarda el borrador primero"
# #896, punto 4: el 409 de aprobar/escalar va dirigido al DirectorPrograma.
_DETALLE_PENDIENTES_DIRECTOR = (
    "La guía tiene ítems sin guardar: guárdalos como corrección "
    "o pide al profesor que los resuelva"
)


@router.post("/guias/{guia_id}/enviar-a-revision", response_model=GuiaResponse)
def enviar_guia_a_revision(
    guia_id: int,
    db: Session = Depends(get_db),
    profesor_id: int = Depends(get_current_profesor_id),
) -> GuiaResponse:
    guia = _guia_del_profesor_o_404(db, guia_id, profesor_id)
    exigir_transicion(guia, "enviar_a_revision")

    if hay_pendientes(db, guia_id):
        raise HTTPException(status_code=409, detail=_DETALLE_PENDIENTES)

    # c2-c4 (issue #892: la misma lista que avisa al DirectorPrograma).
    incumplimientos = guia.incumplimientos_envio()
    if incumplimientos:
        raise HTTPException(status_code=422, detail=incumplimientos[0])

    estado_anterior = guia.estado
    guia.enviar_a_revision()
    # Issue #892, punto 7: el envío deja fila de historial (y mueve "Última
    # actualización").
    _registrar_transicion(
        db, guia, estado_anterior, AUTOR_TIPO_PROFESOR, profesor_id,
        COMENTARIO_ENVIO_PROFESOR,
    )
    return GuiaRepository(db).actualizar(guia)


@router.post("/guias/{guia_id}/retirar-de-revision", response_model=GuiaResponse)
def retirar_guia_de_revision(
    guia_id: int,
    db: Session = Depends(get_db),
    profesor_id: int = Depends(get_current_profesor_id),
) -> GuiaResponse:
    """retirarGuiaDeRevision() (issue #892): EnRevision -> Borrador a manos del
    Profesor asignado, para volver a editarla. Deja fila de historial."""
    guia = _guia_del_profesor_o_404(db, guia_id, profesor_id)
    exigir_transicion(guia, "retirar_de_revision")
    estado_anterior = guia.estado
    guia.retirar_de_revision()
    _registrar_transicion(
        db, guia, estado_anterior, AUTOR_TIPO_PROFESOR, profesor_id,
        COMENTARIO_RETIRADA_PROFESOR,
    )
    return GuiaRepository(db).actualizar(guia)


def _comentario_aprobacion(guia: Guia, sin_incidencia: str, prefijo: str) -> str:
    """Issue #892, punto 3: aprobar o escalar con condiciones c2-c4 sin cumplir
    es decisión del DirectorPrograma; la fila lo dice. Con los motivos
    resumidos (#896, punto 1): el historial es el único rastro y los tres
    tienen que caber enteros en los 200 caracteres de la columna."""
    incumplimientos = guia.incumplimientos_resumidos()
    if not incumplimientos:
        return sin_incidencia
    return f"{prefijo} con incumplimientos: {'; '.join(incumplimientos)}"


@router.post("/guias/{guia_id}/aprobar", response_model=GuiaResponse)
def aprobar_guia(
    guia_id: int,
    db: Session = Depends(get_db),
    director_programa_id: int = Depends(get_current_director_programa_id),
) -> GuiaResponse:
    guia = _guia_del_director_o_404(db, guia_id, director_programa_id)
    exigir_transicion(guia, "aprobar")
    # Issue #892, punto 3: los pendientes no se avisan, bloquean.
    if hay_pendientes(db, guia_id):
        raise HTTPException(status_code=409, detail=_DETALLE_PENDIENTES_DIRECTOR)

    comentario = _comentario_aprobacion(guia, "aprobada sin incidencia", "aprobada")
    estado_anterior = guia.estado
    guia.aprobar()
    _registrar_transicion(
        db, guia, estado_anterior, AUTOR_TIPO_DIRECTOR_PROGRAMA,
        director_programa_id, comentario,
    )
    return GuiaRepository(db).actualizar(guia)


def _rechazar_comentario_reservado(comentario: str | None) -> None:
    """#731: los comentarios fijos de las filas de autoría no pueden llegar
    como texto libre de un rechazo o una revocación; si no, la fila del
    Director se leería como edición del Profesor."""
    if comentario is not None and comentario.strip() in COMENTARIOS_RESERVADOS:
        raise HTTPException(
            status_code=422, detail="Ese comentario está reservado; escribe otro"
        )


@router.post("/guias/{guia_id}/rechazar", response_model=GuiaResponse)
def rechazar_guia(
    guia_id: int,
    datos: RechazarGuiaRequest,
    db: Session = Depends(get_db),
    director_programa_id: int = Depends(get_current_director_programa_id),
) -> GuiaResponse:
    guia_repo = GuiaRepository(db)
    guia = _guia_del_director_o_404(db, guia_id, director_programa_id)
    exigir_transicion(guia, "rechazar")

    _rechazar_comentario_reservado(datos.comentario)

    estado_anterior = guia.estado
    guia.rechazar()

    historial = HistorialCambio.registrar(
        guia_id=guia.id,
        autor_tipo=AUTOR_TIPO_DIRECTOR_PROGRAMA,
        autor_id=director_programa_id,
        campo="estado",
        valor_anterior=estado_anterior,
        valor_nuevo=guia.estado,
        comentario=datos.comentario,
    )
    db.add(historial)

    return guia_repo.actualizar(guia)


@router.post("/guias/{guia_id}/escalar-a-aprobada", response_model=GuiaResponse)
def escalar_guia_a_aprobada(
    guia_id: int,
    db: Session = Depends(get_db),
    director_programa_id: int = Depends(get_current_director_programa_id),
) -> GuiaResponse:
    guia = _guia_del_director_o_404(db, guia_id, director_programa_id)
    exigir_transicion(guia, "escalar_a_aprobada")
    if hay_pendientes(db, guia_id):
        raise HTTPException(status_code=409, detail=_DETALLE_PENDIENTES_DIRECTOR)

    comentario = _comentario_aprobacion(
        guia, "escalada a aprobada sin incidencia", "escalada a aprobada"
    )
    estado_anterior = guia.escalar_a_aprobada()
    _registrar_transicion(
        db, guia, estado_anterior, AUTOR_TIPO_DIRECTOR_PROGRAMA,
        director_programa_id, comentario,
    )
    return GuiaRepository(db).actualizar(guia)


@router.post("/guias/{guia_id}/revocar-aprobacion", response_model=GuiaResponse)
def revocar_aprobacion_guia(
    guia_id: int,
    datos: RevocarAprobacionGuiaRequest,
    db: Session = Depends(get_db),
    director_programa_id: int = Depends(get_current_director_programa_id),
) -> GuiaResponse:
    guia_repo = GuiaRepository(db)
    guia = _guia_del_director_o_404(db, guia_id, director_programa_id)
    exigir_transicion(guia, "revocar_aprobacion")

    _rechazar_comentario_reservado(datos.comentario)

    estado_anterior = guia.estado
    guia.revocar_aprobacion()
    # #894: misma fecha en la fila de estado y en el cierre de la solicitud.
    ahora = datetime.now(UTC)

    historial = HistorialCambio.registrar(
        guia_id=guia.id,
        autor_tipo=AUTOR_TIPO_DIRECTOR_PROGRAMA,
        autor_id=director_programa_id,
        campo="estado",
        valor_anterior=estado_anterior,
        valor_nuevo=guia.estado,
        comentario=datos.comentario,
        fecha=ahora,
    )
    db.add(historial)
    cerrar_solicitud_al_salir_de_aprobada(
        db, guia, AUTOR_TIPO_DIRECTOR_PROGRAMA, director_programa_id,
        director_programa_id, ahora,
    )

    return guia_repo.actualizar(guia)


def _texto_obligatorio(texto: str, campo: str) -> str:
    """Motivo y comentario de la solicitud de reapertura (#894): obligatorios
    y de hasta LIMITE_MOTIVO_REAPERTURA caracteres tras recortar espacios
    (caben enteros en el historial)."""
    limpio = texto.strip()
    if not limpio:
        raise HTTPException(status_code=422, detail=f"{campo} es obligatorio")
    if len(limpio) > LIMITE_MOTIVO_REAPERTURA:
        raise HTTPException(
            status_code=422, detail=mensaje_limite(campo, LIMITE_MOTIVO_REAPERTURA)
        )
    return limpio


@router.post(
    "/guias/{guia_id}/solicitud-reapertura", response_model=SolicitudReaperturaResponse
)
def solicitar_reapertura_guia(
    guia_id: int,
    datos: SolicitarReaperturaGuiaRequest,
    db: Session = Depends(get_db),
    profesor_id: int = Depends(get_current_profesor_id),
    director_programa_id: int | None = Depends(get_current_director_programa_id_opcional),
) -> SolicitudReapertura:
    """solicitarReaperturaGuia() (issue #894): el profesor asignado pide al
    director que revoque la aprobación. Una sola pendiente por guía."""
    guia = _guia_del_profesor_o_404(db, guia_id, profesor_id)
    motivo_no = _motivo_no_puede_solicitar(db, guia, profesor_id, director_programa_id)
    if motivo_no is not None:
        raise HTTPException(status_code=409, detail=motivo_no)
    motivo = _texto_obligatorio(datos.motivo, "El motivo")

    ahora = datetime.now(UTC)
    solicitud = SolicitudReapertura(
        guia_id=guia.id,
        profesor_id=profesor_id,
        motivo=motivo,
        estado=ESTADO_PENDIENTE,
        fecha_solicitud=ahora,
    )
    db.add(solicitud)
    registrar_paso_solicitud(
        db, guia.id, "", ESTADO_PENDIENTE, AUTOR_TIPO_PROFESOR, profesor_id, motivo, ahora
    )
    try:
        db.commit()
    except IntegrityError:
        # #904, punto 7: otra petición simultánea creó la pendiente entre la
        # comprobación y el commit; el índice único parcial lo impide.
        db.rollback()
        raise HTTPException(status_code=409, detail=DETALLE_YA_HAY_PENDIENTE)
    db.refresh(solicitud)
    return solicitud


def _solicitud_pendiente_o_409(guia) -> SolicitudReapertura:
    # Mismas precondiciones de estado y curso que revocar_aprobacion.
    exigir_transicion(guia, "revocar_aprobacion")
    pendiente = guia.solicitud_reapertura_pendiente
    if pendiente is None:
        raise HTTPException(status_code=409, detail=DETALLE_SIN_PENDIENTE)
    return pendiente


def _responder_o_409(
    db: Session,
    pendiente: SolicitudReapertura,
    estado: str,
    director_programa_id: int,
    comentario: str | None,
    fecha: datetime,
) -> None:
    """#904, punto 7: la respuesta comprueba Pendiente en la misma transacción
    en la que la cambia; si otra petición la respondió antes, 409 y nada
    cambia."""
    if not responder_si_pendiente(
        db, pendiente, estado, director_programa_id, comentario, fecha
    ):
        db.rollback()
        raise HTTPException(status_code=409, detail=DETALLE_SIN_PENDIENTE)


@router.post(
    "/guias/{guia_id}/solicitud-reapertura/aceptar", response_model=GuiaResponse
)
def aceptar_solicitud_reapertura(
    guia_id: int,
    db: Session = Depends(get_db),
    director_programa_id: int = Depends(get_current_director_programa_id),
) -> GuiaResponse:
    """aceptarSolicitudReapertura() (issue #894): aceptar es revocar la
    aprobación (Aprobada -> Borrador). La fila de estado lleva el comentario
    fijo de la reapertura aceptada; la de la solicitud, el paso a Aceptada."""
    guia = _guia_del_director_o_404(db, guia_id, director_programa_id)
    pendiente = _solicitud_pendiente_o_409(guia)

    ahora = datetime.now(UTC)
    _responder_o_409(db, pendiente, ESTADO_ACEPTADA, director_programa_id, None, ahora)
    estado_anterior = guia.estado
    guia.revocar_aprobacion()
    db.add(
        HistorialCambio.registrar(
            guia_id=guia.id,
            autor_tipo=AUTOR_TIPO_DIRECTOR_PROGRAMA,
            autor_id=director_programa_id,
            campo="estado",
            valor_anterior=estado_anterior,
            valor_nuevo=guia.estado,
            comentario=COMENTARIO_REAPERTURA_ACEPTADA,
            fecha=ahora,
        )
    )
    registrar_paso_solicitud(
        db, guia.id, ESTADO_PENDIENTE, pendiente.estado,
        AUTOR_TIPO_DIRECTOR_PROGRAMA, director_programa_id, None, ahora,
    )
    return GuiaRepository(db).actualizar(guia)


@router.post(
    "/guias/{guia_id}/solicitud-reapertura/denegar",
    response_model=SolicitudReaperturaResponse,
)
def denegar_solicitud_reapertura(
    guia_id: int,
    datos: DenegarSolicitudReaperturaRequest,
    db: Session = Depends(get_db),
    director_programa_id: int = Depends(get_current_director_programa_id),
) -> SolicitudReapertura:
    """denegarSolicitudReapertura() (issue #894): con comentario obligatorio;
    la guía sigue Aprobada."""
    guia = _guia_del_director_o_404(db, guia_id, director_programa_id)
    pendiente = _solicitud_pendiente_o_409(guia)
    comentario = _texto_obligatorio(datos.comentario, "El comentario")

    ahora = datetime.now(UTC)
    _responder_o_409(
        db, pendiente, ESTADO_DENEGADA, director_programa_id, comentario, ahora
    )
    registrar_paso_solicitud(
        db, guia.id, ESTADO_PENDIENTE, pendiente.estado,
        AUTOR_TIPO_DIRECTOR_PROGRAMA, director_programa_id, comentario, ahora,
    )
    db.commit()
    db.refresh(pendiente)
    return pendiente


@router.get("/pendientes-de-revision", response_model=list[PendienteRevisionResponse])
def listar_pendientes_de_revision(
    db: Session = Depends(get_db),
    director_programa_id: int | None = Depends(get_current_director_programa_id_opcional),
) -> list[PendienteRevisionResponse]:
    """Bloque "Pendientes de tu revisión" del Inicio del director (issue
    #894, punto 7): guías EnRevision y guías con solicitud de reapertura
    pendiente de los programas que dirige, en el curso activo de cada uno.
    Una cuenta que no dirige nada recibe [] (abrirInicio no falla por una
    capacidad ausente)."""
    if director_programa_id is None:
        return []
    programa_repo = ProgramaRepository(db)
    curso_repo = CursoAcademicoRepository(db)
    guia_repo = GuiaRepository(db)
    reaperturas: list[PendienteRevisionResponse] = []
    revisiones: list[PendienteRevisionResponse] = []
    for programa in programa_repo.listar_dirigidos_por(director_programa_id):
        curso = curso_repo.activo(programa_repo.universidad_id_de(programa.id))
        if curso is None:
            continue
        for guia in guia_repo.listar_del_programa(programa.id, curso.id):
            base = dict(
                guia_id=guia.id,
                programa_id=programa.id,
                programa_nombre=programa.nombre,
                asignatura_programa_nombre=guia.asignatura_programa_nombre,
            )
            if guia.estado == "EnRevision":
                revisiones.append(
                    PendienteRevisionResponse(
                        **base, tipo="revision", fecha=guia.ultima_actualizacion
                    )
                )
            solicitud = guia.solicitud_reapertura_pendiente
            if solicitud is not None:
                reaperturas.append(
                    PendienteRevisionResponse(
                        **base,
                        tipo="reapertura",
                        fecha=solicitud.fecha_solicitud,
                        motivo=solicitud.motivo,
                    )
                )

    # #904, punto 4: primero las solicitudes de reapertura y después las
    # guías en revisión; dentro de cada grupo, de la más antigua a la más
    # reciente (sin fecha, al final). El orden lo da el backend.
    def _orden(p: PendienteRevisionResponse):
        return (p.fecha is None, p.fecha or datetime.min.replace(tzinfo=UTC), p.guia_id)

    return sorted(reaperturas, key=_orden) + sorted(revisiones, key=_orden)


@router.get("/plantillas-evaluacion", response_model=list[PlantillaEvaluacionResponse])
def listar_plantillas_evaluacion(
    guia_id: int = Query(...),
    db: Session = Depends(get_db),
    _rol: dict[str, str] = Depends(get_current_rol),
    profesor_id: int | None = Depends(get_current_profesor_id_opcional),
    director_programa_id: int | None = Depends(get_current_director_programa_id_opcional),
) -> list[dict]:
    """issue #791: las plantillas del texto de convocatorias, para que la
    pantalla muestre el texto de la que se elige antes de guardarla.

    issue #910: son las de la Universidad de la Guia (`guia_id`
    obligatorio): una Universidad sin fila para un código no la ofrece.

    issue #914, punto 4: mismo acceso que abrir_guia() (Profesor asignado o
    DirectorPrograma del programa), 404 uniforme si no lo tiene."""
    guia = GuiaRepository(db).obtener(guia_id)
    if guia is None or not _tiene_acceso_a_guia(
        db, guia, profesor_id, director_programa_id
    ):
        raise HTTPException(status_code=404, detail="Guia no encontrada")
    return listar_plantillas(guia.plantillas_disponibles())


def _exigir_plantilla_aplicada(guia: Guia) -> None:
    """issue #914, punto 2: 409 con motivo si la Universidad de la Guia no
    tiene la plantilla que se le aplica (la del carácter, si no hay una
    elegida que ofrezca). Antes era un KeyError, un 500 sin mensaje."""
    codigo = guia.plantilla_evaluacion
    if codigo not in guia.plantillas_disponibles():
        raise HTTPException(
            status_code=409,
            detail=(
                "La universidad de esta guía no tiene cargada la plantilla de "
                f"convocatorias que le corresponde ({codigo}): hay que cargarla "
                "antes de guardar el texto"
            ),
        )


def _resumen_plantilla(guia: Guia) -> str:
    porcentaje = (
        f"{guia.porcentaje_recuperable} %" if guia.porcentaje_recuperable is not None else "-"
    )
    _exigir_plantilla_aplicada(guia)
    nombre = guia.plantillas_disponibles()[guia.plantilla_evaluacion].nombre
    return _resumen_contenido(
        f"{nombre}; {porcentaje}; "
        f"{guia.instrumento_extraordinario or '-'}"
    )


@router.put("/guias/{guia_id}/texto-sistema-evaluacion", response_model=GuiaResponse)
def editar_texto_sistema_evaluacion(
    guia_id: int,
    datos: EditarTextoSistemaEvaluacionRequest,
    db: Session = Depends(get_db),
    _rol: dict[str, str] = Depends(get_current_rol),
    profesor_id: int | None = Depends(get_current_profesor_id_opcional),
    director_programa_id: int | None = Depends(get_current_director_programa_id_opcional),
) -> GuiaResponse:
    """issue #791 (antes #610): el texto de convocatorias no se edita; se elige
    la plantilla y se rellenan sus dos campos (instrumento de la convocatoria
    extraordinaria y porcentaje recuperable). Escribe el Profesor que tiene asignada la asignatura o,
    como corrección excepcional (#612, #707), el DirectorPrograma que dirige el
    programa de la Guia, con la regla de estado común de las escrituras sobre
    la guía. Registra HistorialCambio campo="plantilla_evaluacion" con el autor
    real. Admin queda fuera. 404 uniforme si ninguna identidad tiene derecho."""
    guia_repo = GuiaRepository(db)
    guia = guia_repo.obtener(guia_id)
    if guia is None:
        raise HTTPException(status_code=404, detail="Guia no encontrada")

    como_director = autorizar_escritura_guia(
        db, guia, profesor_id, director_programa_id
    )
    autor_tipo, autor_id = autor_de(como_director, director_programa_id, profesor_id)

    # issue #910: solo las plantillas que ofrece la Universidad de la Guia.
    plantillas = guia.plantillas_disponibles()
    if datos.plantilla not in plantillas:
        raise HTTPException(status_code=422, detail="Plantilla desconocida")
    # issue #914, punto 2: antes de tocar nada (el resumen del historial y la
    # respuesta necesitan la plantilla que la guía tiene ahora).
    _exigir_plantilla_aplicada(guia)
    instrumento = (datos.instrumento_extraordinario or "").strip() or None
    porcentaje = datos.porcentaje_recuperable
    if instrumento is not None and len(instrumento) > LIMITE_INSTRUMENTO_EXTRAORDINARIO:
        raise HTTPException(
            status_code=422,
            detail=(
                "El instrumento de la convocatoria extraordinaria no puede superar "
                f"{LIMITE_INSTRUMENTO_EXTRAORDINARIO} caracteres"
            ),
        )
    # Va dentro de una frase de la plantilla: una sola línea y sin los
    # marcadores, que romperían la composición y el render.
    if instrumento is not None and (
        len(instrumento.splitlines()) > 1 or any(m in instrumento for m in MARCADORES)
    ):
        raise HTTPException(
            status_code=422,
            detail=(
                "El instrumento de la convocatoria extraordinaria tiene que ir en una "
                "sola línea y sin marcadores entre corchetes"
            ),
        )
    # Una plantilla sin los campos de la convocatoria extraordinaria no los
    # guarda: no quedan datos que no se ven.
    if not usa_campos_extraordinaria(plantillas[datos.plantilla].texto):
        instrumento = None
        porcentaje = None

    # Guardar sin cambios no es una edición: no toca la guía ni su estado.
    if (
        guia.plantilla_evaluacion == datos.plantilla
        and guia.instrumento_extraordinario == instrumento
        and guia.porcentaje_recuperable == porcentaje
    ):
        return guia

    aplicar_regla_de_estado_por_escritura(
        db, guia, como_director, director_programa_id, profesor_id
    )

    resumen_anterior = _resumen_plantilla(guia)
    guia.plantilla_evaluacion_elegida = datos.plantilla
    guia.instrumento_extraordinario = instrumento
    guia.porcentaje_recuperable = porcentaje
    db.add(
        HistorialCambio.registrar(
            guia_id=guia.id,
            autor_tipo=autor_tipo,
            autor_id=autor_id,
            campo="plantilla_evaluacion",
            valor_anterior=resumen_anterior,
            valor_nuevo=_resumen_plantilla(guia),
            comentario="texto de convocatorias editado",
        )
    )
    return guia_repo.actualizar(guia)


@router.get("/guias/{guia_id}/pdf")
def descargar_guia_pdf(
    guia_id: int,
    db: Session = Depends(get_db),
    # Actor Admin / Profesor / DirectorPrograma, 404 uniforme -- el RUP de este CU
    # lo documenta desde el origen; la auth real se había quedado en
    # Profesor-only y se alineó al cerrar issue #220 (#238). previsualizar_guia()
    # usa este mismo gate desde #262.
    profesor_id: int | None = Depends(get_current_profesor_id_opcional),
    director_programa_id: int | None = Depends(get_current_director_programa_id_opcional),
    admin_email: str | None = Depends(get_current_admin_email_opcional),
) -> Response:
    guia_repo = GuiaRepository(db)
    guia = guia_repo.obtener(guia_id)
    if guia is None or not (
        admin_email is not None
        or _tiene_acceso_a_guia(db, guia, profesor_id, director_programa_id)
    ):
        raise HTTPException(status_code=404, detail="Guia no encontrada")

    # Issue #892, punto 5: solo de guías Aprobada, aunque la guía haya estado
    # aprobada antes. Las demás se consultan con la previsualización.
    if not guia.tiene_pdf_generado():
        raise HTTPException(
            status_code=409, detail="La guía no está aprobada: no tiene PDF oficial"
        )

    # Render real de la plantilla oficial desde la fila Guia (v1, discussion
    # #218): re-render en cada descarga, sin almacenar bytes (D3). El temario
    # es Guia.contenido, NO guia.asignatura_programa.contenido (#191); los RA se
    # leen en vivo de guia.asignatura_programa (P1 = B; dato de la memoria,
    # #893 cierra #219).
    return Response(
        content=render_pdf(guia, db), media_type="application/pdf"
    )


def _parte_nombre_fichero(texto: str) -> str:
    """"Programación I" -> "Programacion-I": ASCII, sin espacios."""
    sin_acentos = unicodedata.normalize("NFKD", texto).encode("ascii", "ignore").decode()
    return re.sub(r"[^A-Za-z0-9]+", "-", sin_acentos).strip("-")


@router.get("/guias/{guia_id}/planificacion-docente/pdf")
def descargar_planificacion_docente_pdf(
    guia_id: int,
    db: Session = Depends(get_db),
    # Mismo acceso que descargar_guia_pdf(): Profesor asignado, Director
    # del programa o Admin; 404 uniforme.
    profesor_id: int | None = Depends(get_current_profesor_id_opcional),
    director_programa_id: int | None = Depends(get_current_director_programa_id_opcional),
    admin_email: str | None = Depends(get_current_admin_email_opcional),
) -> Response:
    """descargarPlanificacionDocentePDF(): PDF propio de la planificación
    docente, en cualquier estado (marca de agua en Borrador y Rechazada). Se
    renderiza en cada descarga, sin almacenar nada."""
    guia = GuiaRepository(db).obtener(guia_id)
    if guia is None or not (
        admin_email is not None
        or _tiene_acceso_a_guia(db, guia, profesor_id, director_programa_id)
    ):
        raise HTTPException(status_code=404, detail="Guia no encontrada")

    partes = ["Planificacion"]
    if guia.asignatura_programa is not None:
        if guia.asignatura_programa.programa_codigo:
            partes.append(guia.asignatura_programa.programa_codigo)
        partes.append(guia.asignatura_programa.nombre)
    partes.append(str(guia.curso_academico))
    nombre = "_".join(p for p in (_parte_nombre_fichero(x) for x in partes) if p)
    return Response(
        content=render_planificacion_docente_pdf(guia, db),
        media_type="application/pdf",
        headers={"Content-Disposition": f'attachment; filename="{nombre}.pdf"'},
    )


@router.get("/guias/{guia_id}/vista")
def previsualizar_guia(
    guia_id: int,
    db: Session = Depends(get_db),
    # Actor Profesor / DirectorPrograma / Admin, 404 uniforme. #218 P3 fijó el
    # modelo "misma auth que descargarGuiaPDF()"; el §3 dejó a Admin diferido
    # del v1 (opción a) solo porque su auth no existía aún en guia.py. #238 la
    # construyó para /pdf (cerró #220); #262 la aplica aquí -- mismo gate que
    # descargar_guia_pdf(). El `get_current_rol` que había aquí daba 403 a la
    # cuenta que no es Profesor ni DirectorPrograma -> bloqueaba justo al Admin.
    profesor_id: int | None = Depends(get_current_profesor_id_opcional),
    director_programa_id: int | None = Depends(get_current_director_programa_id_opcional),
    admin_email: str | None = Depends(get_current_admin_email_opcional),
) -> HTMLResponse:
    guia = GuiaRepository(db).obtener(guia_id)
    if guia is None or not (
        admin_email is not None
        or _tiene_acceso_a_guia(db, guia, profesor_id, director_programa_id)
    ):
        raise HTTPException(status_code=404, detail="Guia no encontrada")

    # Cualquier estado (discussion #218, P4). Si la Guia no está Aprobada, la
    # plantilla pinta una banda de aviso de borrador no oficial.
    return HTMLResponse(
        render_html(guia, db, no_oficial=guia.estado != "Aprobada")
    )


@router.get("/programas/{programa_id}/guias", response_model=list[GuiaResumenResponse])
def listar_guias_del_programa(
    programa_id: int,
    curso: int | None = None,
    db: Session = Depends(get_db),
    # issue #262: actor Admin (monitoreo de la beta) además de DirectorPrograma.
    # Gate "admin o dirige el programa", 404 uniforme -- patrón de descargar_guia_pdf
    # (#238/#220) y previsualizar_guia (#263).
    director_programa_id: int | None = Depends(get_current_director_programa_id_opcional),
    admin_email: str | None = Depends(get_current_admin_email_opcional),
) -> list[GuiaResumenResponse]:
    dirige = director_programa_id is not None and ProgramaRepository(db).dirige(
        programa_id, director_programa_id
    )
    if not (admin_email is not None or dirige):
        raise HTTPException(status_code=404, detail="Programa no encontrado")

    # issue #441: ?curso= opcional -- sin él, el curso ACTIVO (comportamiento
    # por defecto elegido, distinto del de #442/Auditoría). Con él, cualquier
    # CursoAcademico existente -- pasado (repasar lo hecho) o futuro ya
    # creado pero aún no activado (la tabla sale vacía sin caso especial,
    # sencillamente no hay Guia todavía). 404 si el id pedido no existe.
    curso_repo = CursoAcademicoRepository(db)
    if curso is None:
        curso_academico = curso_repo.activo(
            ProgramaRepository(db).universidad_id_de(programa_id)
        )
        if curso_academico is None:
            raise RuntimeError("No hay ningún CursoAcademico activo")
    else:
        curso_academico = curso_repo.obtener(curso)
        if curso_academico is None:
            raise HTTPException(status_code=404, detail="CursoAcademico no encontrado")

    guia_repo = GuiaRepository(db)
    return [
        GuiaResumenResponse(
            id=guia.id,
            estado=guia.estado,
            semestre=guia.semestre,
            asignatura_programa_nombre=guia.asignatura_programa_nombre,
            asignatura_programa_curso=guia.asignatura_programa_curso,
            asignatura_programa_semestre_default=guia.asignatura_programa_semestre_default,
            # issue #254: profesorado de la plantilla en vivo, no la copia
            # guia.profesorado.
            profesorado=(
                serializar_profesorado(
                    guia.asignatura_programa.profesorado,
                    guia.asignatura_programa.roles_profesorado(),
                )
                if guia.asignatura_programa is not None
                else []
            ),
            ultima_actualizacion=guia.ultima_actualizacion,
            ultima_actualizacion_rol=guia.ultima_actualizacion_rol,
            # issue #262: la fila de la pantalla de Admin deshabilita
            # "Descargar PDF" cuando es False.
            tiene_pdf=guia.tiene_pdf_generado(),
        )
        for guia in guia_repo.listar_del_programa(programa_id, curso_academico.id)
    ]


@router.post(
    "/programas/{programa_id}/notificar-guias-actualizadas",
    response_model=NotificacionResponse,
)
def notificar_guias_actualizadas(
    programa_id: int,
    db: Session = Depends(get_db),
    director_programa_id: int = Depends(get_current_director_programa_id),
) -> NotificacionResponse:
    if not ProgramaRepository(db).dirige(programa_id, director_programa_id):
        raise HTTPException(status_code=404, detail="Programa no encontrado")
    # Mecanismo de envío (email, cola, lo que sea) fuera de alcance de esta
    # rebanada -- sin Modelo ni Repository, sin tocar la base de datos.
    return NotificacionResponse(detail="Notificación enviada al Admin")

from typing import TYPE_CHECKING

from pydantic import BaseModel, ConfigDict
from sqlalchemy.orm import object_session

from app.schemas.asignatura_programa import AsignaturaProgramaResponse

if TYPE_CHECKING:
    from app.models.programa import Programa


class DirectorProgramaResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    profesor_id: int
    nombre: str | None = None
    email: str


class ProgramaResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    codigo: str
    nombre: str
    estado: str
    facultad_id: int | None
    # Identidad RUCT (#772): solo lectura, la escribe la importación.
    codigo_ruct: str | None = None
    denominacion_oficial: str | None = None
    # Norma de la memoria (#794): "RD 1393/2007", "RD 822/2021" o None.
    norma: str | None = None
    # Issue #472: Universidad del Programa (vía Facultad), para que las
    # pantallas que consumen GET /cursos-academicos le pasen universidad_id.
    # None solo si el Programa no tiene Facultad (ver universidad_id_de_programa()).
    universidad_id: int | None = None
    # Issue #492: Directores de Programa, resueltos vía DirectorPrograma.email ->
    # Profesor.email (nunca DirectorPrograma.id, detalle interno -- ver
    # docstring de app/models/director_programa.py). Default []: solo
    # obtener_programa_admin() lo rellena de verdad -- el endpoint del propio
    # Director (GET /programas/{programa_id}) no lo necesita, mismo criterio que
    # #487/#488.
    directores: list[DirectorProgramaResponse] = []

    @classmethod
    def desde_programa(
        cls, programa: "Programa", directores: list[DirectorProgramaResponse] | None = None
    ) -> "ProgramaResponse":
        """Construye explícito, nunca vía model_validate(programa) -- Programa.
        directores es una relación ORM real (list[DirectorPrograma], con `id`/
        `email` propios) de forma incompatible con este campo
        (`profesor_id`/`nombre`/`email`); dejar que `from_attributes`
        recorra esa relación automáticamente rompería con un Programa que ya
        tuviera directores asignados."""
        return cls(
            id=programa.id,
            codigo=programa.codigo,
            nombre=programa.nombre,
            estado=programa.estado,
            facultad_id=programa.facultad_id,
            codigo_ruct=programa.codigo_ruct,
            denominacion_oficial=programa.denominacion_oficial,
            norma=programa.norma,
            universidad_id=universidad_id_de_programa(programa),
            directores=directores or [],
        )


def universidad_id_de_programa(programa: "Programa") -> int | None:
    """Issue #472: resuelve con el helper existente
    ProgramaRepository.universidad_id_de() (Programa -> Facultad -> Universidad).
    Un Programa sin facultad_id da None en vez de propagar el RuntimeError del
    helper: el campo es informativo en respuestas que ya existían, y un 500 en
    cualquier listado de Programas por esa causa sería un cambio de
    comportamiento fuera de alcance. Con facultad_id pero Facultad inexistente
    (invariante rota de verdad) el helper sigue fallando en voz alta."""
    if programa.facultad_id is None:
        return None
    from app.repositories.programa import ProgramaRepository

    db = object_session(programa)
    if db is None:
        raise RuntimeError(
            f"Programa {programa.id} sin sesión -- no se puede resolver su Universidad"
        )
    return ProgramaRepository(db).universidad_id_de(programa.id)


class ProgramaDetalleResponse(ProgramaResponse):
    asignaturas_programa: list[AsignaturaProgramaResponse]


class ProgramaCreate(BaseModel):
    codigo: str
    nombre: str


class ProgramaUpdate(BaseModel):
    nombre: str

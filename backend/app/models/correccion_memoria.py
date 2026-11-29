"""Corrección de los datos de la memoria (issue #893, v0.11.65).

La guía solo tiene como propio el contenido, las ponderaciones, las
referencias, las sesiones y la copia del profesorado (#254, #824). El resto
-- asignatura, resultados de aprendizaje, metodologías, actividades
formativas, sistemas de evaluación, titulación y centro -- es el contrato con
ANECA (la memoria verificada) y la guía lo lee en vivo al mostrarse y al
generar el PDF (render/guia_docente.py).

Decisión de #893: ese contrato no cambia porque la memoria no cambia. Una
edición de esos datos solo puede ser la CORRECCIÓN de un error de carga y por
eso llega a todas las guías que lo pintan, también a las aprobadas y a las de
cursos cerrados. Una MODIFICACIÓN de la memoria no es una edición: será una
versión nueva del programa (#715), fuera de aquí.

Este módulo es el único cálculo de impacto (qué guías pintan un dato, cuántas
están aprobadas) y la única escritura del rastro (una fila de HistorialCambio
por guía aprobada afectada y dato cambiado, con campo CAMPO_CORRECCION_CONTRATO),
reutilizados por todos los endpoints de edición. Los endpoints exponen el
mismo cálculo en modo consulta previa (`?simular=1`), sin escribir, para que
el frontend muestre el aviso antes de guardar. Sin cambio de esquema.
"""

from __future__ import annotations

from dataclasses import dataclass
from decimal import Decimal

from fastapi.responses import JSONResponse
from sqlalchemy import Select, and_, exists, select
from sqlalchemy.orm import Session

from app.models.actividad_formativa_asignatura_programa import (
    ActividadFormativaAsignaturaPrograma,
)
from app.models.asignatura_programa import (
    AsignaturaPrograma,
    asignaturas_programa_metodologias_docentes,
    asignaturas_programa_resultados_aprendizaje,
)
from app.models.guia import AUTOR_ADMIN_CENTINELA, Guia
from app.models.historial_cambio import (
    AUTOR_TIPO_ADMIN,
    AUTOR_TIPO_DIRECTOR_PROGRAMA,
    HistorialCambio,
)
from app.models.metodologia_materia import MetodologiaMateria
from app.models.ponderacion_evaluacion import PonderacionEvaluacion
from app.models.programa import Programa

# Campo propio de las filas de corrección del contrato (#893, punto 4):
# distinguible en Auditoría y en el historial de la guía. No mueve "Última
# actualización" (Guia._ultimo_cambio_historial solo cuenta estado y
# corrección del Director): la guía no la ha tocado nadie, ha cambiado la
# memoria que pinta.
CAMPO_CORRECCION_CONTRATO = "correccion_contrato"
ETIQUETA_CORRECCION_CONTRATO = "Corrección del contrato"

LIMITE_COMENTARIO = 200


@dataclass(frozen=True)
class CambioMemoria:
    """Un dato de la memoria que cambia: qué dato (p. ej. "Descripción",
    "Horas") y de qué elemento (el RA, la actividad, el sistema...), y los
    valores anterior y nuevo ya como texto.

    El comentario de la fila de historial lleva el dato delante y el elemento
    detrás (#900, punto 7): al truncar a LIMITE_COMENTARIO solo se recorta el
    elemento, nunca el dato."""

    dato: str
    elemento: str
    anterior: str
    nuevo: str

    @property
    def comentario(self) -> str:
        cabeza = f"{self.dato} · "
        cabe = LIMITE_COMENTARIO - len(cabeza)
        elemento = self.elemento
        if len(elemento) > cabe:
            elemento = elemento[: max(cabe - 1, 0)] + "…"
        return (cabeza + elemento)[:LIMITE_COMENTARIO]


@dataclass(frozen=True)
class GuiaAfectada:
    """Una guía que pinta el dato, para la lista de la ventana de aviso
    (#900, punto 2)."""

    id: int
    asignatura: str
    curso_academico: str
    estado: str
    programa_id: int | None

    def como_dict(self) -> dict:
        return {
            "id": self.id,
            "asignatura": self.asignatura,
            "curso_academico": self.curso_academico,
            "estado": self.estado,
            "programa_id": self.programa_id,
        }


def texto_aviso(guias: int, aprobadas: int) -> str:
    """Texto del aviso con concordancia de número (#900, punto 4). Se genera
    solo aquí y el frontend lo muestra tal cual: mismo texto en la ventana de
    confirmación, en las pantallas de desasociar, en wireframes y manuales.

    "Cambiarlo corrige 1 guía, que está aprobada." / "1 guía, ninguna
    aprobada." / "3 guías, 1 de ellas aprobada." / "3 guías, 2 de ellas
    aprobadas." / "3 guías, ninguna aprobada." """
    if guias == 1:
        cuantas = "1 guía"
        detalle = "que está aprobada" if aprobadas == 1 else "ninguna aprobada"
    else:
        cuantas = f"{guias} guías"
        if aprobadas == 0:
            detalle = "ninguna aprobada"
        elif aprobadas == 1:
            detalle = "1 de ellas aprobada"
        else:
            detalle = f"{aprobadas} de ellas aprobadas"
    return f"Este dato pertenece a la memoria. Cambiarlo corrige {cuantas}, {detalle}."


@dataclass(frozen=True)
class ImpactoMemoria:
    """N (guías que pintan el dato, de todos los cursos), M (cuántas de ellas
    están aprobadas) y la lista de esas guías, aprobadas primero."""

    guias: int
    aprobadas: int
    lista: tuple[GuiaAfectada, ...] = ()

    def como_dict(self) -> dict:
        return {
            "guias": self.guias,
            "aprobadas": self.aprobadas,
            "aviso": texto_aviso(self.guias, self.aprobadas) if self.guias else "",
            "lista": [g.como_dict() for g in self.lista],
        }


SIN_IMPACTO = ImpactoMemoria(guias=0, aprobadas=0)


def como_texto(valor: object) -> str:
    """Valor de un dato de la memoria como texto del historial. Los numéricos
    (ECTS, horas, presencialidad) sin ceros sobrantes, como en el PDF."""
    if valor is None:
        return ""
    if isinstance(valor, bool):
        return "Sí" if valor else "No"
    if isinstance(valor, (int, float, Decimal)):
        return f"{float(valor):g}"
    return str(valor)


def cambio(
    dato: str, elemento: str, anterior: object, nuevo: object
) -> list[CambioMemoria]:
    """[CambioMemoria] si el valor cambia de verdad, [] si no: una edición que
    no cambia nada no deja filas ni avisa (#893)."""
    texto_anterior, texto_nuevo = como_texto(anterior), como_texto(nuevo)
    if texto_anterior == texto_nuevo:
        return []
    return [CambioMemoria(dato, elemento, texto_anterior, texto_nuevo)]


def asociacion(elemento: str, asociar: bool) -> list[CambioMemoria]:
    """Asociar o desasociar un elemento (RA, metodología) a la asignatura: el
    valor anterior y el nuevo dicen si la guía lo pinta."""
    if asociar:
        return [CambioMemoria("Asociación", elemento, "", "asociado")]
    return [CambioMemoria("Asociación", elemento, "asociado", "")]


def etiqueta_resultado(resultado) -> str:
    return f"Resultado de aprendizaje {resultado.codigo}"


def etiqueta_metodologia(metodologia) -> str:
    return f"Metodología docente {metodologia.codigo}"


# --- Guías que pintan cada dato (todas las de todos los cursos) -------------
#
# Cada función devuelve un SELECT de Guia.id para un dato. Reflejan lo que lee
# render/guia_docente.py::_contexto(); si ese render empieza a pintar algo
# nuevo de la memoria, se añade aquí.


def guias_de_asignatura_programa(asignatura_programa_id: int) -> Select:
    """Nombre, carácter, ECTS, curso, idioma, requisitos previos, asociación
    de RA y metodologías y horas de actividades formativas de la asignatura."""
    return select(Guia.id).where(Guia.asignatura_programa_id == asignatura_programa_id)


def guias_de_resultado_aprendizaje(resultado_aprendizaje_id: int) -> Select:
    """Código y descripción de un RA: las guías de las asignaturas que lo
    tienen asociado."""
    rel = asignaturas_programa_resultados_aprendizaje
    return (
        select(Guia.id)
        .join(rel, rel.c.asignatura_programa_id == Guia.asignatura_programa_id)
        .where(rel.c.resultado_aprendizaje_id == resultado_aprendizaje_id)
    )


def _guias_con_metodologia(metodologia_docente_id: int) -> Select:
    rel = asignaturas_programa_metodologias_docentes
    return (
        select(Guia.id)
        .join(rel, rel.c.asignatura_programa_id == Guia.asignatura_programa_id)
        .where(rel.c.metodologia_docente_id == metodologia_docente_id)
    )


def guias_de_metodologia_docente(
    metodologia_docente_id: int, solo_sin_descripcion_propia: bool = False
) -> Select:
    """Código (siempre se pinta) o descripción canónica de una metodología: la
    descripción solo la pintan las guías cuya Materia no tiene descripción
    propia para ella (`solo_sin_descripcion_propia`)."""
    consulta = _guias_con_metodologia(metodologia_docente_id)
    if not solo_sin_descripcion_propia:
        return consulta
    con_propia = exists().where(
        and_(
            MetodologiaMateria.metodologia_docente_id == metodologia_docente_id,
            MetodologiaMateria.materia_id == AsignaturaPrograma.materia_id,
            MetodologiaMateria.descripcion_propia != "",
            MetodologiaMateria.descripcion_propia.is_not(None),
        )
    )
    return consulta.join(
        AsignaturaPrograma, AsignaturaPrograma.id == Guia.asignatura_programa_id
    ).where(~con_propia)


def guias_de_metodologia_materia(materia_id: int, metodologia_docente_id: int) -> Select:
    """Descripción propia de una metodología en una Materia: las guías de las
    asignaturas de esa Materia que tienen asociada la metodología."""
    return _guias_con_metodologia(metodologia_docente_id).join(
        AsignaturaPrograma, AsignaturaPrograma.id == Guia.asignatura_programa_id
    ).where(AsignaturaPrograma.materia_id == materia_id)


def guias_de_actividad_formativa(actividad_formativa_id: int) -> Select:
    """Nombre de una actividad formativa del catálogo: las guías de las
    asignaturas que la tienen en su tabla de horas."""
    afap = ActividadFormativaAsignaturaPrograma
    return (
        select(Guia.id)
        .join(afap, afap.asignatura_programa_id == Guia.asignatura_programa_id)
        .where(afap.actividad_formativa_id == actividad_formativa_id)
    )


def guias_de_catalogo_actividades(programa_id: int) -> Select:
    """Alta de una actividad formativa en el catálogo del programa (#900,
    punto 1): el autopoblado le da una fila a 0 en todas las asignaturas de
    las materias del programa, y la guía la pinta (los ceros se muestran,
    #227/#772). Mismo recorrido que el autopoblado."""
    from app.models.materia import Materia

    return (
        select(Guia.id)
        .join(AsignaturaPrograma, AsignaturaPrograma.id == Guia.asignatura_programa_id)
        .join(Materia, Materia.id == AsignaturaPrograma.materia_id)
        .where(Materia.programa_id == programa_id)
    )


def guias_de_actividad_formativa_materia(
    materia_id: int, actividad_formativa_id: int
) -> Select:
    """Presencialidad de una actividad en una Materia (#772): las guías de las
    asignaturas de esa Materia que la tienen en su tabla de horas."""
    return guias_de_actividad_formativa(actividad_formativa_id).join(
        AsignaturaPrograma, AsignaturaPrograma.id == Guia.asignatura_programa_id
    ).where(AsignaturaPrograma.materia_id == materia_id)


def guias_de_sistema_evaluacion(sistema_evaluacion_id: int) -> Select:
    """Código, tipo y descripción de un sistema de evaluación: las guías que
    lo pintan, las que tienen alguna ponderación vinculada a él."""
    return (
        select(Guia.id)
        .join(PonderacionEvaluacion, PonderacionEvaluacion.guia_id == Guia.id)
        .where(
            PonderacionEvaluacion.sistema_evaluacion_id == sistema_evaluacion_id,
            PonderacionEvaluacion.vinculada.is_(True),
        )
    )


def guias_de_programa(programa_id: int) -> Select:
    """Nombre de la titulación."""
    return select(Guia.id).where(Guia.programa_id == programa_id)


def guias_de_facultad(facultad_id: int) -> Select:
    """Nombre del centro: las guías de los programas de la facultad."""
    return (
        select(Guia.id)
        .join(Programa, Programa.id == Guia.programa_id)
        .where(Programa.facultad_id == facultad_id)
    )


# --- Impacto y rastro --------------------------------------------------------

Parte = tuple[Select, list[CambioMemoria]]


def _guias_afectadas(db: Session, consulta: Select) -> list[GuiaAfectada]:
    """Las guías de `consulta` con lo que necesita la lista del aviso, en una
    sola consulta (sin consultas por guía)."""
    from app.models.curso_academico import CursoAcademico

    ids = consulta.subquery()
    filas = db.execute(
        select(
            Guia.id,
            Guia.estado,
            Guia.programa_id,
            AsignaturaPrograma.nombre,
            CursoAcademico.inicio,
            CursoAcademico.fin,
        )
        .outerjoin(AsignaturaPrograma, AsignaturaPrograma.id == Guia.asignatura_programa_id)
        .outerjoin(CursoAcademico, CursoAcademico.id == Guia.curso_academico_id)
        .where(Guia.id.in_(select(ids.c.id)))
    ).all()
    return [
        GuiaAfectada(
            id=guia_id,
            asignatura=nombre or "",
            curso_academico=f"{inicio.year}-{fin.year}" if inicio and fin else "",
            estado=estado,
            programa_id=programa_id,
        )
        for guia_id, estado, programa_id, nombre, inicio, fin in filas
    ]


def _ordenar_lista(guias: list[GuiaAfectada]) -> tuple[GuiaAfectada, ...]:
    """Aprobadas primero; dentro, por asignatura y del curso más reciente al
    más antiguo (dos pasadas estables)."""
    por_curso = sorted(guias, key=lambda g: (g.curso_academico, -g.id), reverse=True)
    return tuple(
        sorted(por_curso, key=lambda g: (g.estado != "Aprobada", g.asignatura.lower()))
    )


def corregir_memoria(
    db: Session,
    partes: list[Parte],
    autor_tipo: str,
    autor_id: int,
    simular: bool,
) -> ImpactoMemoria:
    """Cálculo único de impacto y rastro de una corrección del contrato.

    `partes`: pares (guías que pintan el dato, cambios de ese dato). Una
    edición puede tocar datos que pintan conjuntos de guías distintos (p. ej.
    el código de una metodología lo pintan todas sus guías; su descripción,
    solo las que no tienen descripción propia en la Materia).

    N = guías distintas que pintan algún dato que cambia; M = las aprobadas
    entre ellas; y la lista de esas guías, aprobadas primero (#900). Si nada
    cambia, N = M = 0, no se consulta ni se escribe nada.

    Sin `simular`, añade a la sesión una fila de HistorialCambio por guía
    aprobada afectada y dato cambiado, con el autor real. No hace commit: la
    fila se confirma con la edición, en la misma transacción."""
    guias: dict[int, GuiaAfectada] = {}
    cambios_por_guia: dict[int, list[CambioMemoria]] = {}
    for consulta, cambios in partes:
        if not cambios:
            continue
        for guia in _guias_afectadas(db, consulta):
            guias[guia.id] = guia
            cambios_por_guia.setdefault(guia.id, []).extend(cambios)
    if not guias:
        return SIN_IMPACTO

    lista = _ordenar_lista(list(guias.values()))
    aprobadas = [g.id for g in lista if g.estado == "Aprobada"]
    impacto = ImpactoMemoria(guias=len(lista), aprobadas=len(aprobadas), lista=lista)
    if simular:
        return impacto

    for guia_id in sorted(aprobadas):
        for c in cambios_por_guia[guia_id]:
            db.add(
                HistorialCambio.registrar(
                    guia_id=guia_id,
                    autor_tipo=autor_tipo,
                    autor_id=autor_id,
                    campo=CAMPO_CORRECCION_CONTRATO,
                    valor_anterior=c.anterior,
                    valor_nuevo=c.nuevo,
                    comentario=c.comentario,
                )
            )
    return impacto


def autor_memoria(
    admin_email: str | None, director_programa_id: int | None
) -> tuple[str, int]:
    """(autor_tipo, autor_id) de una edición de la memoria en un endpoint que
    comparten Admin y Director. Admin primero, mismo orden que las guardas
    compartidas (_puede_en_programa, _autorizar_materia)."""
    if admin_email is not None:
        return AUTOR_TIPO_ADMIN, AUTOR_ADMIN_CENTINELA
    return AUTOR_TIPO_DIRECTOR_PROGRAMA, director_programa_id


AUTOR_ADMIN = (AUTOR_TIPO_ADMIN, AUTOR_ADMIN_CENTINELA)


def autor_director(director_programa_id: int) -> tuple[str, int]:
    return AUTOR_TIPO_DIRECTOR_PROGRAMA, director_programa_id


def respuesta_simulada(impacto: ImpactoMemoria) -> JSONResponse:
    """Respuesta del modo consulta previa (`?simular=1`): N, M y la lista de
    guías afectadas, sin escribir nada. Sustituye a la respuesta normal del
    endpoint."""
    return JSONResponse(impacto.como_dict())

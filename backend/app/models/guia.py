from datetime import UTC, datetime
from decimal import Decimal
from typing import TYPE_CHECKING

from sqlalchemy import Boolean, Column, ForeignKey, String, Table, Text, select
from sqlalchemy.orm import Mapped, Session, mapped_column, object_session, relationship

from app.core.database import Base, DateTimeUTC
from app.core.ponderacion import ponderacion_exacta
from app.models.asignatura_programa import (
    SESIONES_MINIMAS_POR_DEFECTO,
    asignaturas_programa_profesores,
)
from app.models.historial_cambio import (
    AUTOR_TIPO_ADMIN,
    AUTOR_TIPO_DIRECTOR_PROGRAMA,
    AUTOR_TIPO_PROFESOR,
)
from app.models.plantilla_evaluacion import (
    componer_texto_convocatorias,
    plantilla_por_caracter,
    plantillas_de_universidad,
    usa_campos_extraordinaria,
)

if TYPE_CHECKING:
    from app.models.asignatura_programa import AsignaturaPrograma
    from app.models.curso_academico import CursoAcademico
    from app.models.historial_cambio import HistorialCambio
    from app.models.ponderacion_evaluacion import PonderacionEvaluacion
    from app.models.profesor import Profesor
    from app.models.referencia_bibliografica import ReferenciaBibliografica
    from app.models.sesion import Sesion
    from app.models.solicitud_reapertura import SolicitudReapertura


# issue #254: la transición Aprobada -> EnRevision que dispara el Admin al
# cambiar el profesorado de la AsignaturaPrograma se registra en HistorialCambio
# con este autor centinela (ningún Profesor/Admin real tiene id 0) y este
# comentario fijo, que además es el texto del banner en la guía.
AUTOR_ADMIN_CENTINELA = 0
COMENTARIO_REVISION_POR_PROFESORADO = (
    "En revisión por cambio en los profesores que la imparten"
)

# Discussion #731: las escrituras dejan una fila que marca quién tocó la guía:
# - el Profesor que edita una guía Aprobada deja una fila campo="estado"
#   (Aprobada -> Borrador) con COMENTARIO_EDICION_PROFESOR;
# - el Director que corrige una guía en Borrador o Rechazada (sin transición de
#   estado) deja una fila campo=CAMPO_CORRECCION_DIRECTOR.
# Desde #838 (esquema 10, la "opción B" de #731) el autor de cada fila lo dice
# HistorialCambio.autor_tipo; los valores fijos siguen sirviendo para
# distinguir la edición del Profesor de una revocación (comentario_revocacion).
COMENTARIO_EDICION_PROFESOR = "edición del Profesor sobre la guía aprobada"
COMENTARIO_CORRECCION_DIRECTOR = "corrección directa del Director"
CAMPO_CORRECCION_DIRECTOR = "correccion_director"


# "Última actualización" (#838): rol según HistorialCambio.autor_tipo.
ETIQUETAS_ROL_AUTOR = {
    AUTOR_TIPO_PROFESOR: "Profesor",
    AUTOR_TIPO_DIRECTOR_PROGRAMA: "Director",
    AUTOR_TIPO_ADMIN: "Administración",
}

# Issue #892: filas de estado que deja el Profesor al enviar y al retirar.
COMENTARIO_ENVIO_PROFESOR = "enviada a revisión por el Profesor"
COMENTARIO_RETIRADA_PROFESOR = "retirada de revisión por el Profesor"
# Issue #894, punto 6: la fila de estado Aprobada -> Borrador de
# aceptarSolicitudReapertura lleva este comentario fijo; así se distingue la
# reapertura causada por la solicitud de una revocación por cuenta del
# director (que lleva su comentario libre).
COMENTARIO_REAPERTURA_ACEPTADA = "reabierta por solicitud de reapertura del profesorado"

COMENTARIOS_RESERVADOS = (
    COMENTARIO_EDICION_PROFESOR,
    COMENTARIO_CORRECCION_DIRECTOR,
    COMENTARIO_ENVIO_PROFESOR,
    COMENTARIO_RETIRADA_PROFESOR,
    COMENTARIO_REAPERTURA_ACEPTADA,
)

# Issue #892, punto 1: en estos estados la guía está congelada para el
# Profesor (toda escritura suya responde 409). La corrección excepcional del
# DirectorPrograma no cambia.
ESTADOS_CONGELADOS_PROFESOR = ("EnRevision", "Aprobada")

# Issue #892, punto 2: estados de origen de cada transición de guia.puml. Las
# del Admin (cambio de profesorado #254) no pasan por aquí.
ORIGENES_TRANSICION = {
    "enviar_a_revision": ("Borrador", "Rechazada"),
    "retirar_de_revision": ("EnRevision",),
    "aprobar": ("EnRevision",),
    "rechazar": ("EnRevision",),
    "escalar_a_aprobada": ("Borrador", "Rechazada"),
    "revocar_aprobacion": ("Aprobada",),
}

MOTIVO_CURSO_INACTIVO = (
    "La guía es de un curso académico cerrado: solo se puede consultar"
)
MOTIVO_CONGELADA_EN_REVISION = (
    "La guía está en revisión: no se puede editar. Retírala de revisión para "
    "volver a editarla"
)
# Issue #904, punto 3: el aviso de la guía Aprobada para el profesor (y el
# 409 de las pantallas de edición) depende de si ya hay una solicitud de
# reapertura pendiente y de si quien la ve, además de impartirla, dirige el
# programa. Mismos textos en frontend/src/guiaEditable.ts.
MOTIVO_CONGELADA_APROBADA = (
    "Esta guía está aprobada y no se puede editar. Si hay que corregir algo, "
    'usa "Solicitar reapertura".'
)
MOTIVO_CONGELADA_APROBADA_CON_SOLICITUD = (
    "Esta guía está aprobada y no se puede editar. Hay una solicitud de reapertura "
    "pendiente de respuesta."
)
MOTIVO_CONGELADA_APROBADA_DIRIGE = (
    "Esta guía está aprobada. Como diriges el programa, puedes revocar la "
    "aprobación desde la vista de Dirección."
)


def es_edicion_del_profesor(
    campo: str, valor_anterior: str | None, valor_nuevo: str | None, comentario: str | None
) -> bool:
    """Fila de estado Aprobada -> Borrador que deja el Profesor al editar una
    guía aprobada (no es una revocación del Director). El comentario es texto
    libre en rechazar/revocar: esos endpoints rechazan COMENTARIOS_RESERVADOS
    para que un Director no pueda dejar una fila que pase por esta."""
    return (
        campo == "estado"
        and valor_anterior == "Aprobada"
        and valor_nuevo == "Borrador"
        and comentario == COMENTARIO_EDICION_PROFESOR
    )


def _es_edicion_del_profesor(cambio: "HistorialCambio") -> bool:
    return es_edicion_del_profesor(
        cambio.campo, cambio.valor_anterior, cambio.valor_nuevo, cambio.comentario
    )

# Tope de longitud de Guia.contenido (issue #303, hallazgo H-12). Criterio:
# ~2x el máximo real de producción (4.801 caracteres, 108 guías medidas),
# redondeado. Un temario más largo es señal de un pegado accidental que no
# debe llegar al PDF oficial ni a la BD. No hay migración: ninguna guía viva
# lo supera.
LIMITE_CONTENIDO_GUIA = 10_000


guias_profesores = Table(
    "guias_profesores",
    Base.metadata,
    Column("guia_id", ForeignKey("guias.id"), primary_key=True),
    Column("profesor_id", ForeignKey("profesores.id"), primary_key=True),
    # issue #824: copia de las marcas de asignaturas_programa_profesores,
    # re-derivada en cada sincronización (copiar_profesorado_a_guia).
    Column("imparte", Boolean, nullable=False, default=True, server_default="1"),
    Column(
        "es_responsable", Boolean, nullable=False, default=True, server_default="1"
    ),
)


def copiar_profesorado_a_guia(
    db: Session, guia: "Guia", asignatura_programa_id: int
) -> None:
    """issue #824: copia guias_profesores desde asignaturas_programa_profesores
    a nivel de tabla, con las marcas imparte/es_responsable. Asignar la
    relación `profesorado` (secondary=) insertaría las filas con el default,
    no con las marcas de la asignación vigente. flush previo (cambios
    pendientes de la relación, y el id de una Guia recién creada), borrar e
    insertar, y expire de `profesorado` para que la relación lea lo nuevo."""
    db.flush()
    db.execute(guias_profesores.delete().where(guias_profesores.c.guia_id == guia.id))
    filas = db.execute(
        select(
            asignaturas_programa_profesores.c.profesor_id,
            asignaturas_programa_profesores.c.imparte,
            asignaturas_programa_profesores.c.es_responsable,
        ).where(
            asignaturas_programa_profesores.c.asignatura_programa_id
            == asignatura_programa_id
        )
    ).all()
    if filas:
        db.execute(
            guias_profesores.insert(),
            [
                {
                    "guia_id": guia.id,
                    "profesor_id": f.profesor_id,
                    "imparte": f.imparte,
                    "es_responsable": f.es_responsable,
                }
                for f in filas
            ],
        )
    db.expire(guia, ["profesorado"])


def actualizar_responsable_en_copia(
    db: Session,
    guia: "Guia",
    profesor_id: int,
    roles: tuple[bool, bool] | None,
) -> None:
    """issue #827, punto 5: un cambio que no toca quién imparte (alta o baja
    de alguien que solo es responsable, o cambio solo de `es_responsable`) no
    cambia el estado de la Guia: se aplica directamente a su copia
    guias_profesores, para que no quede atrasada respecto a la asignación
    vigente cuando el curso se cierre.

    Se aplica solo el delta de ese Profesor, nunca una re-copia completa: si
    la copia está pendiente de re-derivarse por un cambio anterior en quién
    imparte (Guia EnRevision), esa parte sigue esperando a la aprobación.
    `roles` = (imparte, es_responsable) tras el cambio, o None si se
    desasigna (a alguien que solo era responsable). Si la fila no existe en
    la copia, solo se inserta cuando no imparte: la de alguien que imparte la
    añade la próxima aprobación. Si existe pero su `imparte` no coincide con
    el vigente, hay un cambio en quién imparte pendiente de re-aprobación: la
    fila no se toca (ni se actualiza ni se borra), para no adelantarlo ni
    dejarla sin ningún papel."""
    db.flush()
    condicion = (guias_profesores.c.guia_id == guia.id) & (
        guias_profesores.c.profesor_id == profesor_id
    )
    fila = db.execute(select(guias_profesores.c.imparte).where(condicion)).first()
    if roles is None:
        if fila is not None and not fila.imparte:
            db.execute(guias_profesores.delete().where(condicion))
    else:
        imparte, es_responsable = roles
        if fila is not None:
            if fila.imparte == imparte:
                db.execute(
                    guias_profesores.update()
                    .where(condicion)
                    .values(es_responsable=es_responsable)
                )
        elif not imparte:
            db.execute(
                guias_profesores.insert().values(
                    guia_id=guia.id,
                    profesor_id=profesor_id,
                    imparte=False,
                    es_responsable=es_responsable,
                )
            )
    db.expire(guia, ["profesorado"])


LONGITUD_SISTEMA_RESUMEN = 30


def _nombre_corto_sistema(sistema) -> str:
    """Nombre del SistemaEvaluacion en el resumen del historial (#896): el
    código de la memoria ("SE1") o, sin código, el tipo recortado."""
    if sistema.codigo:
        return sistema.codigo
    tipo = sistema.tipo.strip()
    if len(tipo) <= LONGITUD_SISTEMA_RESUMEN:
        return tipo
    return tipo[: LONGITUD_SISTEMA_RESUMEN - 1].rstrip() + "…"


class Guia(Base):
    __tablename__ = "guias"

    id: Mapped[int] = mapped_column(primary_key=True)
    estado: Mapped[str] = mapped_column(String(20), default="Borrador")
    semestre: Mapped[int | None] = mapped_column(nullable=True)
    contenido: Mapped[str] = mapped_column(Text, default="")
    # issue #791 (Patrón B, como contenido/ponderaciones/sesiones): el texto de
    # convocatorias del apartado 5 sale de una plantilla (plantilla_evaluacion.py)
    # con dos campos que la personalizan; nadie lo edita. NULL = la plantilla
    # que corresponde al carácter de la AsignaturaPrograma (ver la propiedad
    # plantilla_evaluacion). activar_curso_academico() clona los tres de la
    # Guia previa.
    plantilla_evaluacion_elegida: Mapped[str | None] = mapped_column(
        "plantilla_evaluacion", String(30), nullable=True
    )
    instrumento_extraordinario: Mapped[str | None] = mapped_column(
        String(300), nullable=True
    )
    porcentaje_recuperable: Mapped[int | None] = mapped_column(nullable=True)
    programa_id: Mapped[int | None] = mapped_column(nullable=True)
    asignatura_programa_id: Mapped[int | None] = mapped_column(
        ForeignKey("asignaturas_programa.id"), nullable=True
    )
    # issue #433: el dato siempre existió implícitamente (nunca hubo más de
    # un CursoAcademico en juego), así que a diferencia de las columnas
    # nullable-sin-backfill del proyecto (ORCID, fecha_creacion...) esta nace
    # NOT NULL desde el primer día -- la migración retroactiva backfillea
    # TODAS las Guia existentes contra un único CursoAcademico "2026-2027",
    # sin estado transitorio con NULL permitido (decisión de Manuel,
    # discussion #430).
    curso_academico_id: Mapped[int] = mapped_column(
        ForeignKey("cursos_academicos.id"), nullable=False
    )
    # Nullable, sin backfill (discussion #227, gap de Desarrollo sobre un
    # atributo que modeloDominio.puml y el wireframe de abrirGuia() ya
    # declaraban desde L7): las 108 guías creadas antes de esta columna no
    # tienen ese dato real -- se quedan en NULL, no en una fecha inventada.
    # Las altas nuevas la reciben del default, GuiaRepository.crear() no la
    # pasa explícita.
    fecha_creacion: Mapped[datetime | None] = mapped_column(
        DateTimeUTC, default=lambda: datetime.now(UTC), nullable=True
    )
    fecha_ultima_modificacion: Mapped[datetime] = mapped_column(
        DateTimeUTC, default=lambda: datetime.now(UTC)
    )
    fecha_generacion_pdf: Mapped[datetime | None] = mapped_column(
        DateTimeUTC, nullable=True
    )

    ponderaciones: Mapped[list["PonderacionEvaluacion"]] = relationship(
        back_populates="guia"
    )
    referencias: Mapped[list["ReferenciaBibliografica"]] = relationship(
        back_populates="guia"
    )
    sesiones: Mapped[list["Sesion"]] = relationship(back_populates="guia")
    historial: Mapped[list["HistorialCambio"]] = relationship(back_populates="guia")
    # Issue #894: solicitudes de reapertura del profesorado (una sola
    # Pendiente a la vez).
    solicitudes_reapertura: Mapped[list["SolicitudReapertura"]] = relationship(
        back_populates="guia", order_by="SolicitudReapertura.id"
    )
    asignatura_programa: Mapped["AsignaturaPrograma | None"] = relationship(
        back_populates="guias"
    )
    # issue #454: back_populates hacia CursoAcademico.guias (la inversa ya
    # estaba declarada en el modelo nuevo) -- cierra la relación bidireccional
    # que necesita CursoAcademico.tiene_guia_asociada().
    curso_academico: Mapped["CursoAcademico"] = relationship(
        back_populates="guias"
    )
    profesorado: Mapped[list["Profesor"]] = relationship(secondary=guias_profesores)

    @property
    def asignatura_programa_nombre(self) -> str | None:
        return self.asignatura_programa.nombre if self.asignatura_programa else None

    @property
    def asignatura_programa_curso(self) -> int | None:
        return self.asignatura_programa.curso if self.asignatura_programa else None

    @property
    def asignatura_programa_semestre_default(self) -> int | None:
        return self.asignatura_programa.semestre_default if self.asignatura_programa else None

    def universidad_id_resuelta(self) -> int:
        """Universidad de la Guia (#910): la de su CursoAcademico, la misma vía
        con la que #471 aísla por Universidad (CursoAcademico.universidad_id).
        Fail loud si no resuelve: el render no pinta logo ni textos de una
        Universidad por defecto."""
        curso = self.curso_academico
        if curso is None or curso.universidad_id is None:
            raise RuntimeError(
                f"La Guia {self.id} no resuelve Universidad: su CursoAcademico "
                f"({self.curso_academico_id}) no tiene universidad_id"
            )
        return curso.universidad_id

    def plantillas_disponibles(self) -> dict:
        """Plantillas de convocatoria que ofrece la Universidad de la Guia
        (#910), por código y en el orden de la pantalla."""
        return plantillas_de_universidad(object_session(self), self.universidad_id_resuelta())

    @property
    def plantilla_evaluacion(self) -> str:
        """Plantilla del texto de convocatorias que se aplica: la elegida o,
        si no se ha elegido, la del carácter de la AsignaturaPrograma (#791).
        Un código que la Universidad de la Guia no ofrece (dato tocado a mano,
        plantilla retirada) cae también en la del carácter: la guía no deja de
        abrirse."""
        if self.plantilla_evaluacion_elegida in self.plantillas_disponibles():
            return self.plantilla_evaluacion_elegida
        return plantilla_por_caracter(
            self.asignatura_programa.caracter if self.asignatura_programa else None
        )

    def _texto_plantilla(self) -> str:
        """Texto sin componer de la plantilla aplicada, de la Universidad de la
        Guia (#910). Fail loud si la Universidad no ofrece la plantilla que
        corresponde: no se cae a un texto por defecto."""
        codigo = self.plantilla_evaluacion
        plantilla = self.plantillas_disponibles().get(codigo)
        if plantilla is None:
            raise RuntimeError(
                f"La Universidad {self.universidad_id_resuelta()} no tiene la plantilla "
                f"de convocatoria {codigo!r} (Guia {self.id})"
            )
        return plantilla.texto

    @property
    def texto_convocatorias(self) -> str:
        """Texto del apartado 5 con los campos sustituidos y el marcador
        [TABLA] donde va la tabla de ponderaciones."""
        return componer_texto_convocatorias(
            self._texto_plantilla(),
            self.instrumento_extraordinario,
            self.porcentaje_recuperable,
        )

    def bloqueo_convocatoria(self) -> str | None:
        """Regla c4 de enviarGuiaARevision (#791): si la plantilla tiene los
        campos de la convocatoria extraordinaria, los dos están rellenos.
        Motivo concreto o None si no bloquea."""
        if not usa_campos_extraordinaria(self._texto_plantilla()):
            return None
        faltan = []
        if not self.instrumento_extraordinario:
            faltan.append("el instrumento")
        if self.porcentaje_recuperable is None:
            faltan.append("el porcentaje recuperable")
        if not faltan:
            return None
        return f"Convocatoria extraordinaria sin concretar: falta {' y '.join(faltan)}"

    def _ultimo_cambio_historial(self) -> "HistorialCambio | None":
        # Solo las filas que dicen quién tocó la guía cuentan para la autoría:
        # las transiciones de estado (aprobar/rechazar/escalar/revocar, la del
        # Profesor que edita una aprobada y la administrativa de #254) y la
        # corrección del Director sin transición (#731). Las filas de contenido
        # no: toda escritura de contenido deja además una de estas con la
        # misma fecha (salvo las altas pendientes), y las de contenido no
        # mueven fecha_ultima_modificacion.
        cambios = [
            h for h in self.historial if h.campo in ("estado", CAMPO_CORRECCION_DIRECTOR)
        ]
        if not cambios:
            return None
        return max(cambios, key=lambda h: (h.fecha, h.id or 0))

    @property
    def ultima_actualizacion(self) -> datetime:
        """Máximo entre guardar-borrador (campo propio del modelo) y las filas
        de autoría de HistorialCambio -- ninguna de las dos señales por separado
        cubre el ciclo de vida completo (enviarARevision no toca
        ninguna). Documentado como simplificación conocida, no oculta."""
        ultimo_historial = self._ultimo_cambio_historial()
        if ultimo_historial is not None and ultimo_historial.fecha > self.fecha_ultima_modificacion:
            return ultimo_historial.fecha
        return self.fecha_ultima_modificacion

    @property
    def ultima_actualizacion_rol(self) -> str:
        # >= y no >: una escritura deja su fila de autoría con la misma fecha
        # que pone en fecha_ultima_modificacion (#731,
        # aplicar_regla_de_estado_por_escritura); con > esa fila no contaría.
        ultimo_historial = self._ultimo_cambio_historial()
        if ultimo_historial is not None and ultimo_historial.fecha >= self.fecha_ultima_modificacion:
            # #838: el rol sale de autor_tipo, no se deduce del campo ni del
            # comentario.
            return ETIQUETAS_ROL_AUTOR[ultimo_historial.autor_tipo]
        return "Profesor"

    @property
    def comentario_revision_por_profesorado(self) -> str | None:
        """Banner de la guía cuando volvió a EnRevisión porque el Admin cambió
        el profesorado de la AsignaturaPrograma (issue #254). Misma mecánica que
        comentario_rechazo/comentario_revocacion: lee la última transición de
        estado y expone su comentario, aquí acotado a la transición
        Aprobada -> EnRevisión con el autor centinela."""
        if self.estado != "EnRevision":
            return None
        ultimo = self._ultimo_cambio_historial()
        if ultimo is None:
            return None
        if (
            ultimo.valor_anterior == "Aprobada"
            and ultimo.valor_nuevo == "EnRevision"
            and ultimo.autor_tipo == AUTOR_TIPO_ADMIN
        ):
            return ultimo.comentario
        return None

    @property
    def comentario_rechazo(self) -> str | None:
        if self.estado != "Rechazada":
            return None
        rechazos = [
            h for h in self.historial if h.campo == "estado" and h.valor_nuevo == "Rechazada"
        ]
        if not rechazos:
            return None
        return max(rechazos, key=lambda h: h.fecha).comentario

    @property
    def comentario_revocacion(self) -> str | None:
        if self.estado != "Borrador":
            return None
        revocaciones = [
            h for h in self.historial if h.campo == "estado" and h.valor_nuevo == "Borrador"
        ]
        if not revocaciones:
            return None
        ultima = max(revocaciones, key=lambda h: (h.fecha, h.id or 0))
        # #731: si la guía volvió a Borrador porque el Profesor la editó, no
        # hay comentario del Director que mostrar (ni el de una revocación de
        # un ciclo anterior). #892: tampoco si la retiró él de revisión.
        # #894: ni si la reabrió el director aceptando la solicitud del
        # profesorado (lo dice la marca de la solicitud, no un comentario).
        if (
            _es_edicion_del_profesor(ultima)
            or ultima.autor_tipo == AUTOR_TIPO_PROFESOR
            or ultima.comentario == COMENTARIO_REAPERTURA_ACEPTADA
        ):
            return None
        return ultima.comentario

    @property
    def ultima_solicitud_reapertura(self) -> "SolicitudReapertura | None":
        """Issue #894: la solicitud más reciente."""
        if not self.solicitudes_reapertura:
            return None
        return max(self.solicitudes_reapertura, key=lambda s: s.id)

    @property
    def solicitud_reapertura_pendiente(self) -> "SolicitudReapertura | None":
        ultima = self.ultima_solicitud_reapertura
        return ultima if ultima is not None and ultima.pendiente else None

    @property
    def respuesta_reapertura_vigente(self) -> "SolicitudReapertura | None":
        """Issue #894, punto 7 (y #904, punto 2): la última solicitud, si ya
        está respondida y la guía sigue en el estado en que la dejó la
        respuesta, sin otra transición de estado desde entonces (mismo
        criterio que comentario_rechazo y comentario_revocacion, que se ven
        mientras dura el estado). Es la marca de "Mis guías"."""
        from app.models.solicitud_reapertura import ESTADO_GUIA_TRAS_RESPUESTA

        ultima = self.ultima_solicitud_reapertura
        if ultima is None or ultima.pendiente or ultima.fecha_respuesta is None:
            return None
        if self.estado not in ESTADO_GUIA_TRAS_RESPUESTA.get(ultima.estado, ()):
            return None
        posteriores = [
            h
            for h in self.historial
            if h.campo == "estado" and h.fecha > ultima.fecha_respuesta
        ]
        return None if posteriores else ultima

    @property
    def solicitud_reapertura_visible(self) -> "SolicitudReapertura | None":
        """Issue #904, punto 2: la línea de la solicitud en la ficha de la guía,
        con la misma regla que "Mis guías": la pendiente, siempre; la
        respondida, solo mientras esté vigente (respuesta_reapertura_vigente).

        Punto 13 (criterio conservador): una pendiente de una guía de un curso
        cerrado no se muestra -- nadie puede responderla ya y el profesor no
        debe ver "pendiente de respuesta" para siempre. Se deja la fila como
        está (no hay un estado final que describa "curso cerrado")."""
        pendiente = self.solicitud_reapertura_pendiente
        if pendiente is not None:
            return pendiente if self.es_de_curso_activo() else None
        return self.respuesta_reapertura_vigente

    def sincronizar_ponderaciones(
        self, ids_ponderaciones_final: list[int]
    ) -> tuple[list[int], list[int]]:
        todas_las_de_la_guia = {p.id for p in self.ponderaciones}
        vinculadas_actuales = {p.id for p in self.ponderaciones if p.vinculada}
        # Intersección con todas_las_de_la_guia (issue #210): un id inexistente
        # o de otra Guia en el body de PUT /guias/{id}/borrador no debe llegar
        # a vincular() -- se ignora en vez de provocar 500 o mutar una fila ajena.
        deseadas = set(ids_ponderaciones_final) & todas_las_de_la_guia
        a_vincular = list(deseadas - vinculadas_actuales)
        a_desvincular = list(todas_las_de_la_guia - deseadas)
        return a_vincular, a_desvincular

    def sincronizar_referencias(
        self, ids_referencias_final: list[int]
    ) -> tuple[list[int], list[int]]:
        todas_las_de_la_guia = {r.id for r in self.referencias}
        vinculadas_actuales = {r.id for r in self.referencias if r.vinculada}
        # Ver comentario en sincronizar_ponderaciones (issue #210).
        deseadas = set(ids_referencias_final) & todas_las_de_la_guia
        a_vincular = list(deseadas - vinculadas_actuales)
        a_desvincular = list(todas_las_de_la_guia - deseadas)
        return a_vincular, a_desvincular

    def sincronizar_sesiones(
        self, ids_sesiones_final: list[int]
    ) -> tuple[list[int], list[int]]:
        todas_las_de_la_guia = {s.id for s in self.sesiones}
        vinculadas_actuales = {s.id for s in self.sesiones if s.vinculada}
        # Ver comentario en sincronizar_ponderaciones (issue #210).
        deseadas = set(ids_sesiones_final) & todas_las_de_la_guia
        a_vincular = list(deseadas - vinculadas_actuales)
        a_desvincular = list(todas_las_de_la_guia - deseadas)
        return a_vincular, a_desvincular

    @staticmethod
    def contenido_dentro_del_limite(contenido: str) -> bool:
        """Regla de negocio de #303: el temario no puede pasar de
        LIMITE_CONTENIDO_GUIA caracteres. El router traduce el False a un 422
        con mensaje legible."""
        return len(contenido) <= LIMITE_CONTENIDO_GUIA

    def actualizar_contenido(self, contenido: str) -> str | None:
        """Aplica el temario que el Profesor redacta y mantiene cada curso.
        Devuelve el valor anterior si el texto cambió (para registrar la fila de
        HistorialCambio), o None si llega igual -- el historial arranca con la
        primera acción humana real, no con un guardado que no toca nada."""
        if contenido == self.contenido:
            return None
        anterior = self.contenido
        self.contenido = contenido
        return anterior

    def confirmar_guardado(self, ahora: datetime | None = None) -> None:
        # Issue #892: el Profesor ya no escribe sobre una guía Aprobada (409
        # antes de llegar aquí), así que guardar no cambia el estado.
        self.fecha_ultima_modificacion = ahora or datetime.now(UTC)

    def es_de_curso_activo(self) -> bool:
        """Issue #892, punto 4: las guías de un curso académico que no es el
        activo son de solo lectura para todos los actores."""
        return (
            self.curso_academico is not None
            and self.curso_academico.estado == "Activo"
        )

    def motivo_congelada_aprobada(self, dirige_programa: bool = False) -> str:
        """Issue #904, punto 3: texto del aviso (y del 409) de una guía
        Aprobada para quien la imparte."""
        if dirige_programa:
            return MOTIVO_CONGELADA_APROBADA_DIRIGE
        if self.solicitud_reapertura_pendiente is not None:
            return MOTIVO_CONGELADA_APROBADA_CON_SOLICITUD
        return MOTIVO_CONGELADA_APROBADA

    def motivo_solo_lectura(
        self, como_director: bool, dirige_programa: bool = False
    ) -> str | None:
        """Punto único (issue #892) que decide si la guía admite una escritura:
        None si la admite, o el motivo por el que no. Curso inactivo: nadie
        escribe. EnRevision y Aprobada: el Profesor no escribe; la corrección
        excepcional del DirectorPrograma (#612) sí."""
        if not self.es_de_curso_activo():
            return MOTIVO_CURSO_INACTIVO
        if not como_director:
            if self.estado == "EnRevision":
                return MOTIVO_CONGELADA_EN_REVISION
            if self.estado == "Aprobada":
                return self.motivo_congelada_aprobada(dirige_programa)
        return None

    def motivo_transicion_no_permitida(self, accion: str) -> str | None:
        """Issue #892, punto 2: None si la transición `accion` sale de un
        estado permitido por guia.puml y la guía es de un curso activo; si no,
        el motivo."""
        if not self.es_de_curso_activo():
            return MOTIVO_CURSO_INACTIVO
        if self.estado not in ORIGENES_TRANSICION[accion]:
            return f"Transición no permitida desde el estado {self.estado}"
        return None

    def incumplimientos_envio(self) -> list[str]:
        """Issue #892, punto 3: motivos concretos de las condiciones de
        completitud c2-c4 de enviarGuiaARevision que no se cumplen, en el
        orden del caso de uso. Vacía si se cumplen todas. La misma lista
        bloquea el envío del Profesor (422 con el primero) y avisa al
        DirectorPrograma antes de aprobar o escalar."""
        motivos = []
        bloqueo = self.bloqueo_ponderaciones()
        if bloqueo is not None:
            motivos.append(bloqueo)
        if not self.planificacion_docente_completa():
            motivos.append(
                "Planificación docente incompleta: "
                f"{self.sesiones_vinculadas_count()} de {self.sesiones_minimas} sesiones"
            )
        bloqueo = self.bloqueo_convocatoria()
        if bloqueo is not None:
            motivos.append(bloqueo)
        return motivos

    def _diagnostico_ponderaciones(self) -> tuple | None:
        """Dato estructurado de por qué la parte de PonderacionEvaluacion
        (regla c2) bloquea, o None. Lo leen el motivo largo
        (bloqueo_ponderaciones) y el corto del historial
        (incumplimientos_resumidos, #896), para que no diverjan.

        ("suma", total) | ("falta"/"sobra", sistema, minima/maxima, asignado)."""
        vinculadas = [p for p in self.ponderaciones if p.vinculada]
        # Aritmética exacta (#849): las ponderaciones son Numeric(5, 2); sumadas
        # en float, [3.12, 72.68, 4.28, 19.92] daba 100.00000000000001 != 100.
        total = sum((ponderacion_exacta(p.ponderacion) for p in vinculadas), Decimal(0))
        if not vinculadas or total != 100:
            return ("suma", total)
        por_sistema: dict[int, Decimal] = {}
        for p in vinculadas:
            por_sistema[p.sistema_evaluacion_id] = por_sistema.get(
                p.sistema_evaluacion_id, Decimal(0)
            ) + ponderacion_exacta(p.ponderacion)
        for sistema in self.asignatura_programa.materia.sistemas_evaluacion:
            asignado = por_sistema.get(sistema.id, Decimal(0))
            minima = ponderacion_exacta(sistema.ponderacion_minima)
            maxima = ponderacion_exacta(sistema.ponderacion_maxima)
            if asignado < minima:
                return ("falta", sistema, minima, asignado)
            if asignado > maxima:
                return ("sobra", sistema, maxima, asignado)
        return None

    def bloqueo_ponderaciones(self) -> str | None:
        """Motivo concreto por el que la parte de PonderacionEvaluacion (regla
        c2 de enviarGuiaARevision) bloquea el envío, o None si no bloquea.
        Recorre TODOS los SistemaEvaluacion de la materia -- no solo los que ya
        tienen alguna ponderación vinculada -- tratando como 0% el que no
        tiene ninguna. Un sistema con ponderacion_minima == 0 no bloquea en 0%:
        el rango [0, maxima] lo admite sin caso especial. Antes (issue #208) el
        rango solo se validaba para los sistemas presentes en `vinculadas`, así
        que un sistema requerido en 0% se colaba sin marcar error."""
        diagnostico = self._diagnostico_ponderaciones()
        if diagnostico is None:
            return None
        if diagnostico[0] == "suma":
            return "Rango por sistema de evaluación o suma total incorrectos"
        tipo, sistema, limite, asignado = diagnostico
        if tipo == "falta":
            return (
                f"Falta asignar {float(limite - asignado):g}% en {sistema.etiqueta()} "
                f"(mínimo {float(limite):g}%, asignado {float(asignado):g}%)"
            )
        return (
            f"Sobra {float(asignado - limite):g}% en {sistema.etiqueta()} "
            f"(máximo {float(limite):g}%, asignado {float(asignado):g}%)"
        )

    def incumplimientos_resumidos(self) -> list[str]:
        """Issue #896, punto 1: los mismos motivos que incumplimientos_envio(),
        en versión corta para la fila de historial de aprobar o escalar (la
        columna comentario mide 200). Cada motivo tiene una cota fija (el
        sistema se nombra por su código o, sin código, por su tipo recortado a
        LONGITUD_SISTEMA_RESUMEN), de modo que los tres caben siempre con el
        prefijo más largo ("escalada a aprobada con incumplimientos: ")."""
        motivos = []
        diagnostico = self._diagnostico_ponderaciones()
        if diagnostico is not None:
            if diagnostico[0] == "suma":
                motivos.append(f"ponderaciones suman {float(diagnostico[1]):g} %")
            else:
                tipo, sistema, limite, asignado = diagnostico
                diferencia = limite - asignado if tipo == "falta" else asignado - limite
                motivos.append(
                    f"{tipo} {float(diferencia):g} % en {_nombre_corto_sistema(sistema)}"
                )
        if not self.planificacion_docente_completa():
            faltan = self.sesiones_minimas - self.sesiones_vinculadas_count()
            if faltan == 1:
                motivos.append("falta 1 sesión del mínimo")
            else:
                motivos.append(f"faltan {faltan} sesiones del mínimo")
        if self.bloqueo_convocatoria() is not None:
            faltan = []
            if not self.instrumento_extraordinario:
                faltan.append("instrumento")
            if self.porcentaje_recuperable is None:
                faltan.append("porcentaje recuperable")
            motivos.append(f"convocatoria extraordinaria sin {' ni '.join(faltan)}")
        return motivos

    def puede_enviarse_a_revision(self) -> bool:
        return self.bloqueo_ponderaciones() is None

    def sesiones_vinculadas_count(self) -> int:
        return len([s for s in self.sesiones if s.vinculada])

    @property
    def sesiones_minimas(self) -> int:
        """Mínimo de Sesion vinculadas que exige planificacion_docente_completa()
        antes de enviar a revisión (discussion #206); 0 = sin mínimo. Se lee en
        vivo de la AsignaturaPrograma (#808): la regla c3 solo se aplica al
        enviar, así que no hace falta una copia propia que sincronizar (era
        la columna guias.sesiones_minimas, retirada en el esquema 7)."""
        if self.asignatura_programa is None:
            return SESIONES_MINIMAS_POR_DEFECTO
        return self.asignatura_programa.sesiones_minimas

    def planificacion_docente_completa(self) -> bool:
        """Regla c3 de enviarGuiaARevision (discussion #206): la planificación
        docente tiene al menos `sesiones_minimas` Sesion vinculadas. De la misma
        familia agregada que la suma de PonderacionEvaluacion = 100%."""
        return self.sesiones_vinculadas_count() >= self.sesiones_minimas

    def planificacion_docente_vacia(self) -> bool:
        """Precondición de generarPlanificacionDocenteGenerica() (familia del
        issue #184): la planificación docente no tiene ninguna Sesion, ni
        vinculada ni pendiente. Una Guia con la planificación vacía nunca puede
        estar Aprobada -- la regla c3 lo impide."""
        return not self.sesiones

    def enviar_a_revision(self) -> None:
        self.estado = "EnRevision"

    def retirar_de_revision(self) -> None:
        """retirarGuiaDeRevision() (issue #892): el Profesor recupera la guía
        para seguir editándola. La comprobación del origen la hace quien llama
        (motivo_transicion_no_permitida)."""
        self.estado = "Borrador"

    def _sincronizar_profesorado(self) -> None:
        # issue #254: Guia -- Profesor es una copia que se re-deriva de la
        # plantilla AsignaturaPrograma -- Profesor en cada aprobación de la guía
        # activa (misma familia que Guia.contenido: un mantenedor y un ciclo de
        # re-aprobación). Si la Guia no tiene AsignaturaPrograma (columna nullable),
        # no hay plantilla de la que copiar y la copia se queda como está.
        # issue #824: la copia arrastra las marcas imparte/es_responsable.
        if self.asignatura_programa is None:
            return
        db = object_session(self)
        if db is None:
            # Guia fuera de sesión: sin tabla que copiar, solo la relación
            # (las marcas quedan con el default).
            self.profesorado = list(self.asignatura_programa.profesorado)
            return
        copiar_profesorado_a_guia(db, self, self.asignatura_programa.id)

    def roles_profesorado(self) -> dict[int, tuple[bool, bool]]:
        """issue #824: {profesor_id: (imparte, es_responsable)} de la copia
        Guia -- Profesor (la que lee el render del PDF)."""
        db = object_session(self)
        if db is None or self.id is None:
            return {p.id: (True, True) for p in self.profesorado}
        db.flush()
        return {
            f.profesor_id: (bool(f.imparte), bool(f.es_responsable))
            for f in db.execute(
                select(
                    guias_profesores.c.profesor_id,
                    guias_profesores.c.imparte,
                    guias_profesores.c.es_responsable,
                ).where(guias_profesores.c.guia_id == self.id)
            )
        }

    def aprobar(self) -> None:
        # regenerar_pdf() como parte del propio cambio de estado (discussion
        # #224, cierre de Frente B): aprobar pasa a ser el disparador real de
        # "PDF descargable" -- el PDF siempre se re-renderiza en vivo desde
        # esta fila, no hay artefacto que "generar" de verdad.
        self.estado = "Aprobada"
        self.regenerar_pdf()
        self._sincronizar_profesorado()

    def rechazar(self) -> None:
        self.estado = "Rechazada"

    def escalar_a_aprobada(self) -> str:
        estado_anterior = self.estado
        self.estado = "Aprobada"
        self.regenerar_pdf()
        self._sincronizar_profesorado()
        return estado_anterior

    def revocar_aprobacion(self) -> None:
        self.estado = "Borrador"

    def regenerar_pdf(self) -> None:
        if self.estado == "Aprobada":
            self.fecha_generacion_pdf = datetime.now(UTC)

    def tiene_pdf_generado(self) -> bool:
        # Issue #892, punto 5: el PDF oficial solo existe para una guía
        # Aprobada, aunque haya estado aprobada antes (fecha_generacion_pdf se
        # conserva como dato histórico).
        return self.estado == "Aprobada" and self.fecha_generacion_pdf is not None

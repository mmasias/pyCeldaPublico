from datetime import UTC, datetime
from typing import TYPE_CHECKING

from sqlalchemy import ForeignKey, Index, String, text, update
from sqlalchemy.orm import Mapped, Session, mapped_column, relationship
from sqlalchemy.orm.attributes import set_committed_value

from app.core.database import Base, DateTimeUTC
from app.models.historial_cambio import HistorialCambio

if TYPE_CHECKING:
    from app.models.guia import Guia
    from app.models.profesor import Profesor


# Issue #894 (esquema 11): estados de solicitudReapertura.puml. Pendiente es
# el inicial; los otros tres son finales.
ESTADO_PENDIENTE = "Pendiente"
ESTADO_ACEPTADA = "Aceptada"
ESTADO_DENEGADA = "Denegada"
ESTADO_CERRADA_POR_REVOCACION = "CerradaPorRevocacion"
ESTADOS_SOLICITUD = (
    ESTADO_PENDIENTE,
    ESTADO_ACEPTADA,
    ESTADO_DENEGADA,
    ESTADO_CERRADA_POR_REVOCACION,
)

# Fila de historial de cada paso de la solicitud (campo propio, no "estado":
# la solicitud no modifica la guía ni mueve su "Última actualización").
CAMPO_SOLICITUD_REAPERTURA = "solicitud_reapertura"

# Motivo de la solicitud y comentario de la denegación: caben enteros en
# HistorialCambio.comentario (String(200)), que es su rastro.
LIMITE_MOTIVO_REAPERTURA = 200

# Estados en los que la respuesta deja la guía: la marca de "Mis guías" (y la
# línea de la ficha, #904 punto 2) se ve mientras la guía siga en él (como el
# comentario de rechazo o revocación). #904, punto 1: el cierre automático
# acompaña a cualquier salida de Aprobada -- a Borrador (revocar, corrección
# del director) o a EnRevision (cambio de profesorado del Admin, #254).
ESTADO_GUIA_TRAS_RESPUESTA = {
    ESTADO_ACEPTADA: ("Borrador",),
    ESTADO_DENEGADA: ("Aprobada",),
    ESTADO_CERRADA_POR_REVOCACION: ("Borrador", "EnRevision"),
}

# #904, punto 7: una sola Pendiente por guía, garantizada por la base de
# datos (índice único parcial), no solo por el código. Mismo DDL en la
# migración (migrar_solicitudes_reapertura.py).
NOMBRE_INDICE_PENDIENTE_UNICA = "ux_solicitudes_reapertura_pendiente_guia"


class SolicitudReapertura(Base):
    """Petición del profesorado para que el DirectorPrograma revoque la
    aprobación de una guía (issue #894). Una sola Pendiente por guía. Es
    también el registro del aviso dentro de la aplicación: Inicio la lee para
    el bloque del director y la marca del profesor."""

    __tablename__ = "solicitudes_reapertura"
    __table_args__ = (
        Index(
            NOMBRE_INDICE_PENDIENTE_UNICA,
            "guia_id",
            unique=True,
            sqlite_where=text("estado = 'Pendiente'"),
        ),
    )

    id: Mapped[int] = mapped_column(primary_key=True)
    guia_id: Mapped[int] = mapped_column(ForeignKey("guias.id"), index=True)
    profesor_id: Mapped[int] = mapped_column(ForeignKey("profesores.id"))
    motivo: Mapped[str] = mapped_column(String(200))
    estado: Mapped[str] = mapped_column(String(20), default=ESTADO_PENDIENTE)
    fecha_solicitud: Mapped[datetime] = mapped_column(
        DateTimeUTC, default=lambda: datetime.now(UTC)
    )
    director_programa_id: Mapped[int | None] = mapped_column(
        ForeignKey("directores_programa.id"), nullable=True
    )
    comentario_respuesta: Mapped[str | None] = mapped_column(String(200), nullable=True)
    fecha_respuesta: Mapped[datetime | None] = mapped_column(DateTimeUTC, nullable=True)

    guia: Mapped["Guia"] = relationship(back_populates="solicitudes_reapertura")
    profesor: Mapped["Profesor"] = relationship()

    @property
    def pendiente(self) -> bool:
        return self.estado == ESTADO_PENDIENTE

    @property
    def solicitante_nombre(self) -> str:
        if self.profesor is None:
            return "--"
        return self.profesor.nombre or self.profesor.email


def responder_si_pendiente(
    db: Session,
    solicitud: SolicitudReapertura,
    estado: str,
    director_programa_id: int | None,
    comentario: str | None,
    fecha: datetime,
) -> bool:
    """Issue #904, punto 7: pasa la solicitud de Pendiente a `estado` con un
    `UPDATE ... WHERE estado = 'Pendiente'` en la transacción en curso, de modo
    que dos respuestas simultáneas (aceptar, denegar, cierre por revocación) no
    pueden responder las dos: la segunda no afecta a ninguna fila y devuelve
    False. True si esta llamada la ha respondido."""
    resultado = db.execute(
        update(SolicitudReapertura)
        .where(
            SolicitudReapertura.id == solicitud.id,
            SolicitudReapertura.estado == ESTADO_PENDIENTE,
        )
        .values(
            estado=estado,
            director_programa_id=director_programa_id,
            comentario_respuesta=comentario,
            fecha_respuesta=fecha,
        )
        .execution_options(synchronize_session=False)
    )
    if resultado.rowcount != 1:
        return False
    # El objeto en memoria (y la relación guia.solicitudes_reapertura que lo
    # contiene) refleja la respuesta sin volver a leer la fila.
    for campo, valor in (
        ("estado", estado),
        ("director_programa_id", director_programa_id),
        ("comentario_respuesta", comentario),
        ("fecha_respuesta", fecha),
    ):
        set_committed_value(solicitud, campo, valor)
    return True


def registrar_paso_solicitud(
    db: Session,
    guia_id: int,
    estado_anterior: str,
    estado_nuevo: str,
    autor_tipo: str,
    autor_id: int,
    comentario: str | None,
    fecha: datetime,
) -> None:
    """Issue #894, punto 6: fila de historial de cada paso de la solicitud de
    reapertura (campo propio: no es una transición de la guía)."""
    db.add(
        HistorialCambio.registrar(
            guia_id=guia_id,
            autor_tipo=autor_tipo,
            autor_id=autor_id,
            campo=CAMPO_SOLICITUD_REAPERTURA,
            valor_anterior=estado_anterior,
            valor_nuevo=estado_nuevo,
            comentario=comentario,
            fecha=fecha,
        )
    )


def cerrar_solicitud_al_salir_de_aprobada(
    db: Session,
    guia: "Guia",
    autor_tipo: str,
    autor_id: int,
    director_programa_id: int | None,
    fecha: datetime,
) -> None:
    """Issue #904, punto 1: la solicitud pendiente se cierra sola
    (CerradaPorRevocacion) en cualquier salida de Aprobada, por el camino que
    sea: revocar, corrección excepcional del director, cambio de profesorado
    del Admin (#254)... Fila de historial con el autor real de la salida y la
    misma fecha que la fila de estado. Quien saca la guía de Aprobada lo llama
    junto a su transición; NO hace commit."""
    pendiente = guia.solicitud_reapertura_pendiente
    if pendiente is None:
        return
    if not responder_si_pendiente(
        db, pendiente, ESTADO_CERRADA_POR_REVOCACION, director_programa_id, None, fecha
    ):
        # La respondió otra petición en paralelo: nada que cerrar.
        return
    registrar_paso_solicitud(
        db, guia.id, ESTADO_PENDIENTE, pendiente.estado,
        autor_tipo, autor_id, None, fecha,
    )

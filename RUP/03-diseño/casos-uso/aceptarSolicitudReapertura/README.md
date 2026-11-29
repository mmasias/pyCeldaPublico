<div align=right>

<sub>[Modelo del dominio](/RUP/00-modelo-del-dominio/README.md) / [Actores y casos de uso](/RUP/01-requisitos/01-actores-casos-uso/README.md) / [Detalle](/RUP/01-requisitos/03-detalle-casos-uso/README.md) / [Análisis](/RUP/02-analisis/README.md) / **Diseño**</sub><br><sub>Subconjunto público de [pyCelda](https://github.com/mmasias/pyCelda) -- incluye modelo de dominio, requisitos, análisis y diseño completos; desarrollo solo para 5 casos de uso elegidos como ejemplo. Sin dashboard de seguimiento.</sub>

</div>

# pyCelda > aceptarSolicitudReapertura() > Diseño

> |[🏠️](/README.md)|[DdC](/images/RUP/01-requisitos/01-actores-casos-uso/diagramaContextoDirectorPrograma.svg)|[Detalle](/RUP/01-requisitos/03-detalle-casos-uso/aceptarSolicitudReapertura/README.md)|[Análisis](/RUP/02-analisis/casos-uso/aceptarSolicitudReapertura/README.md)|**Diseño**|Desarrollo|Pruebas|
> |-|-|-|-|-|-|-|

## Propósito

Bajada a diseño de [`aceptarSolicitudReapertura()`](/RUP/02-analisis/casos-uso/aceptarSolicitudReapertura/README.md) (issue [#894](https://github.com/mmasias/pyCelda/issues/894)): `POST /api/v1/guias/{guia_id}/solicitud-reapertura/aceptar`, sin body.

## Diagrama de secuencia de diseño

<div align=center>

|![](/images/RUP/03-diseño/casos-uso/aceptarSolicitudReapertura/secuencia.svg)|
|-|
|<div align=right><sup>Código fuente: [secuencia.puml](secuencia.puml)</sup></div>|

</div>

## Participantes

- **Vista**: `AbrirGuia.tsx` -- recuadro "📨 Solicitud de reapertura pendiente" en la vista de Dirección (curso activo, guía `Aprobada`, `solicitud_reapertura` en estado `Pendiente`) con "✅ Aceptar (reabrir la guía)"; el resultado se pinta con `ResultadoDecisionGuia.tsx`; `api.ts`.
- **API**: `routers/guia.py::aceptar_solicitud_reapertura(guia_id)`, con `_solicitud_pendiente_o_409()` (la pendiente o `409`) y `registrar_paso_solicitud()` (la fila de la solicitud).
- **Modelo**: `Guia.motivo_transicion_no_permitida("revocar_aprobacion")`, `Guia.revocar_aprobacion()`, `Guia.solicitud_reapertura_pendiente`; `responder_si_pendiente()` (`UPDATE ... WHERE estado = 'Pendiente'`); `HistorialCambio.registrar(...)` con `COMENTARIO_REAPERTURA_ACEPTADA`.
- **Repositorio**: `GuiaRepository.obtener()` / `.actualizar()`.

## Decisiones de diseño

- **Es revocar**: misma transición `Aprobada -> Borrador` y mismas precondiciones (`ORIGENES_TRANSICION["revocar_aprobacion"]`, curso activo), más la solicitud pendiente.
- **Comentario fijo reservado**: `COMENTARIO_REAPERTURA_ACEPTADA` ("reabierta por solicitud de reapertura del profesorado") entra en `COMENTARIOS_RESERVADOS`, así que un director no puede escribirlo en un rechazo o una revocación; distingue esta reapertura de una revocación por su cuenta. `Guia.comentario_revocacion` lo ignora: lo que ve el profesorado es la respuesta de la solicitud, no un comentario de revocación.
- **Dos filas de historial con la misma fecha**: la de estado y la de la solicitud (`Pendiente -> Aceptada`), ambas del director.
- **Sin capa Service**: Router delgado -> Modelo/Repository.

## Referencias

- [Análisis](/RUP/02-analisis/casos-uso/aceptarSolicitudReapertura/README.md).
- [`revocarAprobacionGuia()` en Diseño](/RUP/03-diseño/casos-uso/revocarAprobacionGuia/README.md) -- misma transición.

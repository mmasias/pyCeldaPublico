<div align=right>

<sub>[Modelo del dominio](/RUP/00-modelo-del-dominio/README.md) / [Actores y casos de uso](/RUP/01-requisitos/01-actores-casos-uso/README.md) / [Detalle](/RUP/01-requisitos/03-detalle-casos-uso/README.md) / [Análisis](/RUP/02-analisis/README.md) / **Diseño**</sub><br><sub>Subconjunto público de [pyCelda](https://github.com/mmasias/pyCelda) -- incluye modelo de dominio, requisitos, análisis y diseño completos; desarrollo solo para 5 casos de uso elegidos como ejemplo. Sin dashboard de seguimiento.</sub>

</div>

# pyCelda > denegarSolicitudReapertura() > Diseño

> |[🏠️](/README.md)|[DdC](/images/RUP/01-requisitos/01-actores-casos-uso/diagramaContextoDirectorPrograma.svg)|[Detalle](/RUP/01-requisitos/03-detalle-casos-uso/denegarSolicitudReapertura/README.md)|[Análisis](/RUP/02-analisis/casos-uso/denegarSolicitudReapertura/README.md)|**Diseño**|Desarrollo|Pruebas|
> |-|-|-|-|-|-|-|

## Propósito

Bajada a diseño de [`denegarSolicitudReapertura()`](/RUP/02-analisis/casos-uso/denegarSolicitudReapertura/README.md) (issue [#894](https://github.com/mmasias/pyCelda/issues/894)): `POST /api/v1/guias/{guia_id}/solicitud-reapertura/denegar` con `{comentario}`.

## Diagrama de secuencia de diseño

<div align=center>

|![](/images/RUP/03-diseño/casos-uso/denegarSolicitudReapertura/secuencia.svg)|
|-|
|<div align=right><sup>Código fuente: [secuencia.puml](secuencia.puml)</sup></div>|

</div>

## Participantes

- **Vista**: `AbrirGuia.tsx` -- botón "❌ Denegar" del recuadro de la solicitud pendiente; `DenegarSolicitudReapertura.tsx` -- el formulario y, tras denegar, el resultado con `ResultadoDecisionGuia.tsx`; `api.ts`.
- **API**: `routers/guia.py::denegar_solicitud_reapertura(guia_id, datos)`, con `_solicitud_pendiente_o_409()` (la pendiente o `409`) y `registrar_paso_solicitud()` (la fila de la solicitud); schema `DenegarSolicitudReaperturaRequest`.
- **Modelo**: `Guia.motivo_transicion_no_permitida("revocar_aprobacion")` (mismas precondiciones de estado y curso que aceptar), `Guia.solicitud_reapertura_pendiente`; `responder_si_pendiente()` (`UPDATE ... WHERE estado = 'Pendiente'`); `HistorialCambio.registrar(...)`.
- **Repositorio**: `GuiaRepository.obtener()` / `.actualizar()`.

## Decisiones de diseño

- **Comentario obligatorio, 200 caracteres como máximo** tras recortar espacios: se guarda en `solicitudes_reapertura.comentario_respuesta` y es el comentario de la fila de historial.
- **La guía no cambia**: ni estado ni "Última actualización".
- **Sin capa Service**: Router delgado -> Modelo/Repository.

## Referencias

- [Análisis](/RUP/02-analisis/casos-uso/denegarSolicitudReapertura/README.md).
- [`revocarAprobacionGuia()` en Diseño](/RUP/03-diseño/casos-uso/revocarAprobacionGuia/README.md) -- formulario de la misma forma.

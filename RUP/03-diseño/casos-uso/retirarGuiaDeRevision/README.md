<div align=right>

<sub>[Modelo del dominio](/RUP/00-modelo-del-dominio/README.md) / [Actores y casos de uso](/RUP/01-requisitos/01-actores-casos-uso/README.md) / [Detalle](/RUP/01-requisitos/03-detalle-casos-uso/README.md) / [Análisis](/RUP/02-analisis/README.md) / **Diseño**</sub><br><sub>Subconjunto público de [pyCelda](https://github.com/mmasias/pyCelda) -- incluye modelo de dominio, requisitos, análisis y diseño completos; desarrollo solo para 5 casos de uso elegidos como ejemplo. Sin dashboard de seguimiento.</sub>

</div>

# pyCelda > retirarGuiaDeRevision() > Diseño

> |[🏠️](/README.md)|[DdC](/images/RUP/01-requisitos/01-actores-casos-uso/diagramaContextoProfesor.svg)|[Detalle](/RUP/01-requisitos/03-detalle-casos-uso/retirarGuiaDeRevision/README.md)|[Análisis](/RUP/02-analisis/casos-uso/retirarGuiaDeRevision/README.md)|**Diseño**|Desarrollo|Pruebas|
> |-|-|-|-|-|-|-|

## Propósito

Bajada a diseño de [`retirarGuiaDeRevision()`](/RUP/02-analisis/casos-uso/retirarGuiaDeRevision/README.md) (issue [#892](https://github.com/mmasias/pyCelda/issues/892)): `POST /api/v1/guias/{guia_id}/retirar-de-revision`, sin body.

## Diagrama de secuencia de diseño

<div align=center>

|![](/images/RUP/03-diseño/casos-uso/retirarGuiaDeRevision/secuencia.svg)|
|-|
|<div align=right><sup>Código fuente: [secuencia.puml](secuencia.puml)</sup></div>|

</div>

## Participantes

- **Vista**: `AbrirGuia.tsx` -- botón "Retirar de revisión" en la vista del profesor con la guía `EnRevision` y `curso_activo`; `api.ts::retirarGuiaDeRevision()`.
- **API**: `routers/guia.py::retirar_guia_de_revision(guia_id)`.
- **Modelo**: `Guia.motivo_transicion_no_permitida("retirar_de_revision")` (tabla `ORIGENES_TRANSICION`), `Guia.retirar_de_revision()`; `HistorialCambio.registrar(...)` con `COMENTARIO_RETIRADA_PROFESOR`.
- **Repositorio**: `GuiaRepository.obtener()` / `.actualizar()`.

## Decisiones de diseño

- **Origen comprobado en el modelo**, como el resto de transiciones de #892: una sola tabla `ORIGENES_TRANSICION` y una sola función de motivo, que el router traduce a `409`. Las transiciones administrativas (#254) no pasan por ella.
- **Comentario reservado**: `COMENTARIO_RETIRADA_PROFESOR` entra en `COMENTARIOS_RESERVADOS`, así que un director no puede escribirlo en un rechazo o una revocación; `Guia.comentario_revocacion` ignora las filas de autor `profesor`.
- **Sin capa Service**: Router delgado -> Modelo/Repository.

## Referencias

- [Análisis](/RUP/02-analisis/casos-uso/retirarGuiaDeRevision/README.md).
- [`revocarAprobacionGuia()` en Diseño](/RUP/03-diseño/casos-uso/revocarAprobacionGuia/README.md) -- misma forma.

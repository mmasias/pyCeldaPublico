<div align=right>

<sub>[Modelo del dominio](/RUP/00-modelo-del-dominio/README.md) / [Actores y casos de uso](/RUP/01-requisitos/01-actores-casos-uso/README.md) / [Detalle](/RUP/01-requisitos/03-detalle-casos-uso/README.md) / [Análisis](/RUP/02-analisis/README.md) / **Diseño**</sub><br><sub>Subconjunto público de [pyCelda](https://github.com/mmasias/pyCelda) -- incluye modelo de dominio, requisitos, análisis y diseño completos; desarrollo solo para 5 casos de uso elegidos como ejemplo. Sin dashboard de seguimiento.</sub>

</div>

# pyCelda > solicitarReaperturaGuia() > Diseño

> |[🏠️](/README.md)|[DdC](/images/RUP/01-requisitos/01-actores-casos-uso/diagramaContextoProfesor.svg)|[Detalle](/RUP/01-requisitos/03-detalle-casos-uso/solicitarReaperturaGuia/README.md)|[Análisis](/RUP/02-analisis/casos-uso/solicitarReaperturaGuia/README.md)|**Diseño**|Desarrollo|Pruebas|
> |-|-|-|-|-|-|-|

## Propósito

Bajada a diseño de [`solicitarReaperturaGuia()`](/RUP/02-analisis/casos-uso/solicitarReaperturaGuia/README.md) (issue [#894](https://github.com/mmasias/pyCelda/issues/894)): `POST /api/v1/guias/{guia_id}/solicitud-reapertura` con `{motivo}`.

## Diagrama de secuencia de diseño

<div align=center>

|![](/images/RUP/03-diseño/casos-uso/solicitarReaperturaGuia/secuencia.svg)|
|-|
|<div align=right><sup>Código fuente: [secuencia.puml](secuencia.puml)</sup></div>|

</div>

## Participantes

- **Vista**: `AbrirGuia.tsx` -- botón "📨 Solicitar reapertura" en la vista del profesor cuando `AbrirGuiaResponse.puede_solicitar_reapertura` es cierto, y línea "Solicitud de reapertura: ..." con el estado de `AbrirGuiaResponse.solicitud_reapertura`; `SolicitarReaperturaGuia.tsx` -- el formulario; `api.ts`.
- **API**: `routers/guia.py::solicitar_reapertura_guia(guia_id, datos)`, con `_motivo_no_puede_solicitar()` (quién y cuándo: `409` con el motivo), `_puede_solicitar_reapertura()` (el booleano de `AbrirGuiaResponse`) y `registrar_paso_solicitud()` (la fila de historial); schema `SolicitarReaperturaGuiaRequest`.
- **Modelo**: `Guia.motivo_transicion_no_permitida("revocar_aprobacion")` (precondiciones de `revocar_aprobacion` en `ORIGENES_TRANSICION`), `Guia.solicitud_reapertura_pendiente`, `Guia.solicitud_reapertura_visible`; índice único parcial de una `Pendiente` por guía (`IntegrityError` -> `409`, issue #904 punto 7); `SolicitudReapertura` (`models/solicitud_reapertura.py`); `HistorialCambio.registrar(...)` con `campo="solicitud_reapertura"`.
- **Repositorio**: `GuiaRepository.obtener()` / `.actualizar()`.

## Decisiones de diseño

- **Entidad propia, no una columna de la `Guia`**: tabla `solicitudes_reapertura` (esquema 11), una fila por solicitud; la última es la que se muestra. Es además el registro del aviso dentro de la aplicación: **Inicio** la lee para el bloque del director y la marca del profesor; el correo y `notificarGuiasActualizadas()` se construirán sobre ella.
- **Una sola `Pendiente` por guía**, no por profesor: la comprueba `_motivo_no_puede_solicitar()` (router, única fuente de verdad) y la garantiza la base de datos con el índice único parcial `ux_solicitudes_reapertura_pendiente_guia` (`WHERE estado = 'Pendiente'`); dos peticiones simultáneas no crean dos: la segunda recibe `409` (`IntegrityError`, issue #904 punto 7).
- **Quién puede pedirla, en el router**: profesor asignado a la asignatura que no dirige el programa de la guía. `AbrirGuiaResponse.puede_solicitar_reapertura` combina las dos cosas para que la ficha no ofrezca un botón que el backend rechazaría.
- **Motivo de 200 caracteres como máximo**, tras recortar espacios: cabe entero en `historial_cambios.comentario` (`String(200)`). El body admite más (cota de 2000 en el schema) para que el `422` lleve el mensaje del router.
- **Campo de historial propio** (`solicitud_reapertura`, no `estado`): la solicitud no modifica la guía.
- **Sin capa Service**: Router delgado -> Modelo/Repository.

## Referencias

- [Análisis](/RUP/02-analisis/casos-uso/solicitarReaperturaGuia/README.md).
- [`retirarGuiaDeRevision()` en Diseño](/RUP/03-diseño/casos-uso/retirarGuiaDeRevision/README.md) -- origen comprobado por la `Guia`, misma forma.

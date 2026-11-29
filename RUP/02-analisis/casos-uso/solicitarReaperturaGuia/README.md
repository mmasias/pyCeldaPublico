<div align=right>

<sub>[Modelo del dominio](/RUP/00-modelo-del-dominio/README.md) / [Actores y casos de uso](/RUP/01-requisitos/01-actores-casos-uso/README.md) / [Detalle](/RUP/01-requisitos/03-detalle-casos-uso/README.md) / [**Análisis**](/RUP/02-analisis/README.md) / [Diseño](/RUP/03-diseño/README.md)</sub><br><sub>Subconjunto público de [pyCelda](https://github.com/mmasias/pyCelda) -- incluye modelo de dominio, requisitos, análisis y diseño completos; desarrollo solo para 5 casos de uso elegidos como ejemplo. Sin dashboard de seguimiento.</sub>

</div>

# pyCelda > solicitarReaperturaGuia()

> |[🏠️](/README.md)|[DdC](/images/RUP/01-requisitos/01-actores-casos-uso/diagramaContextoProfesor.svg)|[Detalle](/RUP/01-requisitos/03-detalle-casos-uso/solicitarReaperturaGuia/README.md)|**Análisis**|[Diseño](/RUP/03-diseño/casos-uso/solicitarReaperturaGuia/README.md)|Desarrollo|Pruebas|
> |-|-|-|-|-|-|-|

## Propósito

Traducción a clases de análisis del caso de uso [`solicitarReaperturaGuia()`](/RUP/01-requisitos/03-detalle-casos-uso/solicitarReaperturaGuia/README.md) (issue [#894](https://github.com/mmasias/pyCelda/issues/894)): el `Profesor` pide, con un motivo, la reapertura de su `Guia` `Aprobada`; si la `Guia` la admite (`Aprobada`, curso activo, sin otra solicitud pendiente), nace una `SolicitudReapertura` `Pendiente` y se registra el paso en `HistorialCambio`. La `Guia` no cambia de estado.

<div align=center>

|![](/images/RUP/02-analisis/casos-uso/solicitarReaperturaGuia/colaboracion.svg)|
|-|
|<div align=right><sup>Código fuente: [colaboracion.puml](colaboracion.puml)</sup></div>|

</div>

## Clases de vista

### `SolicitarReaperturaGuiaView`

**Responsabilidades:**
- presenta el `estado` actual de la `Guia`, el texto que explica qué ocurre si el director acepta y el campo de `motivo` obligatorio (máximo 200 caracteres).
- permite enviar o cancelar; tras enviar vuelve a la ficha, que muestra la solicitud pendiente de respuesta; si el sistema rechaza, presenta el error sin salir del formulario.

**Colaboraciones:**
- **Entrada:** `:GUIA_ABIERTO` -- botón "Solicitar reapertura", que la ficha solo ofrece si la `Guia` admite la solicitud y quien la ve no dirige su `Programa`.
- **Control:** `GuiaController`.
- **Salida:** `:GUIA_ABIERTO` (con la solicitud pendiente, o sin cambios si cancela).

## Clases de controlador

### `GuiaController`

**Responsabilidades:**
- comprueba que el `Profesor` tiene asignada la asignatura de la `Guia` y que no dirige su `Programa` (si la dirige, revoca él mismo).
- comprueba con la `Guia` que admite la solicitud y valida el `motivo`.
- crea la `SolicitudReapertura`, registra el `HistorialCambio` con autor el `Profesor` y persiste.

**Colaboraciones:**
- **Entrada:** `SolicitarReaperturaGuiaView`.
- **Salida:** `Guia`, `SolicitudReapertura`, `HistorialCambio`, `GuiaRepository`.

## Clases de modelo

### `Guia`

**Responsabilidades:**
- dice si admite una solicitud nueva: las precondiciones de revocar la aprobación (`Aprobada`, curso activo) y ninguna solicitud `Pendiente` (`admiteSolicitudReapertura()`).
- conoce sus solicitudes y la última de ellas, que es la que ve el `Profesor`.

### `SolicitudReapertura`

**Responsabilidades:**
- nace `Pendiente` con la `Guia`, el `Profesor` solicitante, el `motivo` y la `fechaSolicitud` (ver su [diagrama de estados](/RUP/00-modelo-del-dominio/estados-entidades/solicitudReapertura.puml)).

### `HistorialCambio`

**Responsabilidades:**
- registra `campo = "solicitud_reapertura"`, `valorAnterior = ""`, `valorNuevo = "Pendiente"`, autor el `Profesor` y el `motivo` como comentario.

### `GuiaRepository`

**Responsabilidades:**
- persiste el agregado (`actualizar(guia)`).

## Referencias

- [Especificación de Requisitos](/RUP/01-requisitos/03-detalle-casos-uso/solicitarReaperturaGuia/especificacion.puml) y [wireframes](/RUP/01-requisitos/03-detalle-casos-uso/solicitarReaperturaGuia/wireframes.puml).
- [Diagrama de estados de SolicitudReapertura](/RUP/00-modelo-del-dominio/estados-entidades/solicitudReapertura.puml) -- `[*] -> Pendiente`.
- [`retirarGuiaDeRevision()`](../retirarGuiaDeRevision/README.md) -- la otra acción del `Profesor` sobre una guía congelada.

<div align=right>

<sub>[Modelo del dominio](/RUP/00-modelo-del-dominio/README.md) / [Actores y casos de uso](/RUP/01-requisitos/01-actores-casos-uso/README.md) / [Detalle](/RUP/01-requisitos/03-detalle-casos-uso/README.md) / [**Análisis**](/RUP/02-analisis/README.md) / [Diseño](/RUP/03-diseño/README.md)</sub><br><sub>Subconjunto público de [pyCelda](https://github.com/mmasias/pyCelda) -- incluye modelo de dominio, requisitos, análisis y diseño completos; desarrollo solo para 5 casos de uso elegidos como ejemplo. Sin dashboard de seguimiento.</sub>

</div>

# pyCelda > aceptarSolicitudReapertura()

> |[🏠️](/README.md)|[DdC](/images/RUP/01-requisitos/01-actores-casos-uso/diagramaContextoDirectorPrograma.svg)|[Detalle](/RUP/01-requisitos/03-detalle-casos-uso/aceptarSolicitudReapertura/README.md)|**Análisis**|[Diseño](/RUP/03-diseño/casos-uso/aceptarSolicitudReapertura/README.md)|Desarrollo|Pruebas|
> |-|-|-|-|-|-|-|

## Propósito

Traducción a clases de análisis del caso de uso [`aceptarSolicitudReapertura()`](/RUP/01-requisitos/03-detalle-casos-uso/aceptarSolicitudReapertura/README.md) (issue [#894](https://github.com/mmasias/pyCelda/issues/894)): el `DirectorPrograma` acepta la `SolicitudReapertura` pendiente de una `Guia` `Aprobada`; la `Guia` pasa a `Borrador` (la misma transición que [`revocarAprobacionGuia()`](../revocarAprobacionGuia/README.md)), la solicitud a `Aceptada` y se registran los dos cambios en `HistorialCambio`. Sin pantalla propia ni comentario del actor.

<div align=center>

|![](/images/RUP/02-analisis/casos-uso/aceptarSolicitudReapertura/colaboracion.svg)|
|-|
|<div align=right><sup>Código fuente: [colaboracion.puml](colaboracion.puml)</sup></div>|

</div>

## Clases de vista

### `GuiaView`

**Responsabilidades:**
- en la vista de Dirección, con la `Guia` `Aprobada` de un curso activo y una solicitud pendiente, presenta el recuadro de la solicitud (solicitante, fecha, motivo) con "Aceptar (reabrir la guía)" y "Denegar".
- tras aceptar, presenta el resultado de la decisión (estado anterior, estado actual, comentario registrado) y permite volver a las guías; si el sistema rechaza, presenta el error sin salir de la ficha.

**Colaboraciones:**
- **Entrada / Salida:** `:GUIA_ABIERTO`; `:GUIAS_DEL_PROGRAMA_ABIERTO` al volver a las guías.
- **Control:** `GuiaController`.

## Clases de controlador

### `GuiaController`

**Responsabilidades:**
- comprueba que el `DirectorPrograma` dirige el `Programa` de la `Guia`, que la transición `Aprobada -> Borrador` está permitida y que hay una solicitud pendiente (rechaza si no).
- aplica la transición en la `Guia`, cierra la solicitud como aceptada, registra las dos filas de `HistorialCambio` con la misma fecha y autor el director, y persiste.

**Colaboraciones:**
- **Entrada:** `GuiaView`.
- **Salida:** `Guia`, `SolicitudReapertura`, `HistorialCambio`, `GuiaRepository`.

## Clases de modelo

### `Guia`

**Responsabilidades:**
- dice si admite la transición de revocar y cuál es su solicitud pendiente.
- aplica `Aprobada -> Borrador` (`revocarAprobacion()`).

### `SolicitudReapertura`

**Responsabilidades:**
- pasa de `Pendiente` a `Aceptada`, guardando el director que responde y la `fechaRespuesta`; solo desde `Pendiente`.

### `HistorialCambio`

**Responsabilidades:**
- registra el cambio de estado de la `Guia` con un comentario fijo de reapertura por solicitud del profesorado (distinto del comentario libre de una revocación) y el paso de la solicitud `Pendiente -> Aceptada`.

### `GuiaRepository`

**Responsabilidades:**
- persiste el agregado (`actualizar(guia)`).

## Referencias

- [Especificación de Requisitos](/RUP/01-requisitos/03-detalle-casos-uso/aceptarSolicitudReapertura/especificacion.puml).
- [Diagrama de estados de Guia](/RUP/00-modelo-del-dominio/estados-entidades/guia.puml) y [de SolicitudReapertura](/RUP/00-modelo-del-dominio/estados-entidades/solicitudReapertura.puml).
- [`revocarAprobacionGuia()`](../revocarAprobacionGuia/README.md) -- misma transición de la `Guia`.

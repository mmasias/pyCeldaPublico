<div align=right>

<sub>[Modelo del dominio](/RUP/00-modelo-del-dominio/README.md) / [Actores y casos de uso](/RUP/01-requisitos/01-actores-casos-uso/README.md) / [Detalle](/RUP/01-requisitos/03-detalle-casos-uso/README.md) / [**Análisis**](/RUP/02-analisis/README.md) / [Diseño](/RUP/03-diseño/README.md)</sub><br><sub>Subconjunto público de [pyCelda](https://github.com/mmasias/pyCelda) -- incluye modelo de dominio, requisitos, análisis y diseño completos; desarrollo solo para 5 casos de uso elegidos como ejemplo. Sin dashboard de seguimiento.</sub>

</div>

# pyCelda > denegarSolicitudReapertura()

> |[🏠️](/README.md)|[DdC](/images/RUP/01-requisitos/01-actores-casos-uso/diagramaContextoDirectorPrograma.svg)|[Detalle](/RUP/01-requisitos/03-detalle-casos-uso/denegarSolicitudReapertura/README.md)|**Análisis**|[Diseño](/RUP/03-diseño/casos-uso/denegarSolicitudReapertura/README.md)|Desarrollo|Pruebas|
> |-|-|-|-|-|-|-|

## Propósito

Traducción a clases de análisis del caso de uso [`denegarSolicitudReapertura()`](/RUP/01-requisitos/03-detalle-casos-uso/denegarSolicitudReapertura/README.md) (issue [#894](https://github.com/mmasias/pyCelda/issues/894)): el `DirectorPrograma` deniega, con un comentario obligatorio, la `SolicitudReapertura` pendiente de una `Guia` `Aprobada`; la solicitud pasa a `Denegada` y se registra en `HistorialCambio`. La `Guia` sigue `Aprobada`. Misma forma que [`revocarAprobacionGuia()`](../revocarAprobacionGuia/README.md) (pantalla propia con comentario), sin transición de la `Guia`.

<div align=center>

|![](/images/RUP/02-analisis/casos-uso/denegarSolicitudReapertura/colaboracion.svg)|
|-|
|<div align=right><sup>Código fuente: [colaboracion.puml](colaboracion.puml)</sup></div>|

</div>

## Clases de vista

### `DenegarSolicitudReaperturaView`

**Responsabilidades:**
- presenta el `estado` actual de la `Guia`, el solicitante, la fecha y el motivo de la solicitud, y el campo de `comentario` obligatorio (máximo 200 caracteres).
- permite denegar o cancelar; tras denegar, presenta el resultado de la decisión y permite volver a las guías; si el sistema rechaza, presenta el error sin salir del formulario.

**Colaboraciones:**
- **Entrada:** `:GUIA_ABIERTO` -- botón "Denegar" del recuadro de la solicitud pendiente.
- **Control:** `GuiaController`.
- **Salida:** `:GUIAS_DEL_PROGRAMA_ABIERTO`; `:GUIA_ABIERTO` sin cambios si cancela.

## Clases de controlador

### `GuiaController`

**Responsabilidades:**
- comprueba que el `DirectorPrograma` dirige el `Programa` de la `Guia`, que la `Guia` está `Aprobada` en un curso activo, que hay una solicitud pendiente y que el `comentario` está informado (rechaza si no).
- cierra la solicitud como denegada, registra el `HistorialCambio` con autor el director y persiste.

**Colaboraciones:**
- **Entrada:** `DenegarSolicitudReaperturaView`.
- **Salida:** `Guia`, `SolicitudReapertura`, `HistorialCambio`, `GuiaRepository`.

## Clases de modelo

### `SolicitudReapertura`

**Responsabilidades:**
- pasa de `Pendiente` a `Denegada`, guardando el director que responde, el `comentarioRespuesta` y la `fechaRespuesta`; solo desde `Pendiente`.

### `HistorialCambio`

**Responsabilidades:**
- registra `campo = "solicitud_reapertura"`, `valorAnterior = "Pendiente"`, `valorNuevo = "Denegada"`, autor el director y su `comentario`.

### `Guia` / `GuiaRepository`

**Responsabilidades:**
- la `Guia` da su solicitud pendiente y las precondiciones de estado y curso; no cambia de estado. `GuiaRepository` persiste el agregado.

## Referencias

- [Especificación de Requisitos](/RUP/01-requisitos/03-detalle-casos-uso/denegarSolicitudReapertura/especificacion.puml) y [wireframes](/RUP/01-requisitos/03-detalle-casos-uso/denegarSolicitudReapertura/wireframes.puml).
- [Diagrama de estados de SolicitudReapertura](/RUP/00-modelo-del-dominio/estados-entidades/solicitudReapertura.puml) -- `Pendiente -> Denegada`.

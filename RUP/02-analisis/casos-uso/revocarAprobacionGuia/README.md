<div align=right>

<sub>[Modelo del dominio](/RUP/00-modelo-del-dominio/README.md) / [Actores y casos de uso](/RUP/01-requisitos/01-actores-casos-uso/README.md) / [Detalle](/RUP/01-requisitos/03-detalle-casos-uso/README.md) / [**Análisis**](/RUP/02-analisis/README.md) / [Diseño](/RUP/03-diseño/README.md)</sub><br><sub>Subconjunto público de [pyCelda](https://github.com/mmasias/pyCelda) -- incluye modelo de dominio, requisitos, análisis y diseño completos; desarrollo solo para 5 casos de uso elegidos como ejemplo. Sin dashboard de seguimiento.</sub>

</div>

# pyCelda > revocarAprobacionGuia()

> |[🏠️](/README.md)|[DdC](/images/RUP/01-requisitos/01-actores-casos-uso/diagramaContextoDirectorPrograma.svg)|[Detalle](/RUP/01-requisitos/03-detalle-casos-uso/revocarAprobacionGuia/README.md)|**Análisis**|[Diseño](/RUP/03-diseño/casos-uso/revocarAprobacionGuia/README.md)|Desarrollo|Pruebas|
> |-|-|-|-|-|-|-|

## Propósito

Traducción a clases de análisis del caso de uso [`revocarAprobacionGuia()`](/RUP/01-requisitos/03-detalle-casos-uso/revocarAprobacionGuia/README.md): un solo paso, sin `<<choice>>` -- el `DirectorPrograma` introduce un comentario opcional y solicita revocar; el sistema transiciona `Guia.estado` de `Aprobada` a `Borrador` y registra el `HistorialCambio` con ese comentario. Misma forma que [`rechazarGuia()`](../rechazarGuia/README.md): comentario opcional pedido al actor, narra una incidencia sobre una `Guia` ya aprobada.

<div align=center>

|![](/images/RUP/02-analisis/casos-uso/revocarAprobacionGuia/colaboracion.svg)|
|-|
|<div align=right><sup>Código fuente: [colaboracion.puml](colaboracion.puml)</sup></div>|

</div>

## Clases de vista

### `RevocarAprobacionGuiaView`

**Responsabilidades:**
- presenta el `estado` actual de la `Guia` (`Aprobada`) y un campo de `comentario` opcional.
- permite solicitar revocar.

**Colaboraciones:**
- **Entrada:** `:GUIA_ABIERTO` -- el `DirectorPrograma` solicita revocar la aprobación de la `Guia` abierta.
- **Control:** `GuiaController`.
- **Salida:** `:GUIAS_DEL_PROGRAMA_ABIERTO`; `:GUIA_ABIERTO` sin cambios si el `DirectorPrograma` cancela (botón "Cancelar", que pregunta antes de salir si hay un comentario escrito).

## Clases de controlador

### `GuiaController`

**Responsabilidades:**
- coordina la decisión de revisión en tres piezas: pide a la `Guia` que aplique su transición de estado, registra el `HistorialCambio` con el `comentario` recibido del actor (puede ir vacío) y persiste el agregado.
- si la `Guia` tiene una `SolicitudReapertura` pendiente (issue [#894](https://github.com/mmasias/pyCelda/issues/894)), la cierra como `CerradaPorRevocacion` y registra ese paso en otra fila de `HistorialCambio` (`campo = "solicitud_reapertura"`), con la misma fecha.
- no modela rama de fallo: la acción solo es alcanzable sobre una `Guia` `Aprobada`.

**Colaboraciones:**
- **Entrada:** `RevocarAprobacionGuiaView`.
- **Salida:** `Guia`, `SolicitudReapertura`, `HistorialCambio`, `GuiaRepository`.

## Clases de modelo

### `Guia`

**Responsabilidades:**
- aplica su propia transición de estado `Aprobada -> Borrador` (`revocarAprobacion()`), según su máquina de estados.
- es el agregado dueño de su historial (`Guia *- HistorialCambio`).

**Colaboraciones:**
- **Entrada:** `GuiaController`.
- **Salida:** compone `HistorialCambio`; persistida por `GuiaRepository`.

### `HistorialCambio`

**Responsabilidades:**
- registra el cambio con `campo = "estado"`, `valorAnterior = "Aprobada"`, `valorNuevo = "Borrador"` y el `comentario` introducido por el `DirectorPrograma` (opcional); fija su `fecha`.

**Colaboraciones:**
- **Entrada:** `GuiaController` (registro); `Guia` (composición).

### `SolicitudReapertura`

**Responsabilidades:**
- pasa de `Pendiente` a `CerradaPorRevocacion` (`cerrarPorRevocacion()`), guardando el director y la fecha (ver su [diagrama de estados](/RUP/00-modelo-del-dominio/estados-entidades/solicitudReapertura.puml)).

### `GuiaRepository`

**Responsabilidades:**
- persiste de verdad el agregado (`actualizar(guia)`).

**Colaboraciones:**
- **Entrada:** `GuiaController`.
- **Salida:** gestiona `Guia`.

## Referencias

- [Especificación de Requisitos](/RUP/01-requisitos/03-detalle-casos-uso/revocarAprobacionGuia/especificacion.puml) y [wireframes](/RUP/01-requisitos/03-detalle-casos-uso/revocarAprobacionGuia/wireframes.puml) -- fuente de verdad del comentario opcional.
- [Diagrama de contexto de DirectorPrograma](/RUP/01-requisitos/01-actores-casos-uso/diagramaContextoDirectorPrograma.puml) -- `GUIA_ABIERTO --> GUIAS_DEL_PROGRAMA_ABIERTO : revocarAprobacionGuia()`.
- [Diagrama de estados de Guia](/RUP/00-modelo-del-dominio/estados-entidades/guia.puml) -- transición `Aprobada -> Borrador` (revocación) que la `Guia` aplica en `revocarAprobacion()`.
- [Modelo del dominio](/RUP/00-modelo-del-dominio/modeloDominio.puml) -- `HistorialCambio{campo, valorAnterior, valorNuevo, comentario}`, `Guia *- HistorialCambio`.
- [`rechazarGuia()`](../rechazarGuia/README.md) -- misma forma: comentario opcional narrando una incidencia.
- [`aprobarGuia()`](../aprobarGuia/README.md) / [`escalarGuiaAAprobada()`](../escalarGuiaAAprobada/README.md) -- resto de la familia de decisiones sobre `Guia`.

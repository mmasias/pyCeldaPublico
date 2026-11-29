<div align=right>

<sub>[Modelo del dominio](/RUP/00-modelo-del-dominio/README.md) / [Actores y casos de uso](/RUP/01-requisitos/01-actores-casos-uso/README.md) / [Detalle](/RUP/01-requisitos/03-detalle-casos-uso/README.md) / [**Análisis**](/RUP/02-analisis/README.md) / [Diseño](/RUP/03-diseño/README.md)</sub><br><sub>Subconjunto público de [pyCelda](https://github.com/mmasias/pyCelda) -- incluye modelo de dominio, requisitos, análisis y diseño completos; desarrollo solo para 5 casos de uso elegidos como ejemplo. Sin dashboard de seguimiento.</sub>

</div>

# pyCelda > retirarGuiaDeRevision()

> |[🏠️](/README.md)|[DdC](/images/RUP/01-requisitos/01-actores-casos-uso/diagramaContextoProfesor.svg)|[Detalle](/RUP/01-requisitos/03-detalle-casos-uso/retirarGuiaDeRevision/README.md)|**Análisis**|[Diseño](/RUP/03-diseño/casos-uso/retirarGuiaDeRevision/README.md)|Desarrollo|Pruebas|
> |-|-|-|-|-|-|-|

## Propósito

Traducción a clases de análisis del caso de uso [`retirarGuiaDeRevision()`](/RUP/01-requisitos/03-detalle-casos-uso/retirarGuiaDeRevision/README.md) (issue [#892](https://github.com/mmasias/pyCelda/issues/892)): el `Profesor` solicita retirar de revisión la `Guia` abierta; si la transición sale de un estado permitido (`EnRevision`, curso activo), la `Guia` pasa a `Borrador` y se registra el `HistorialCambio`. Misma forma que [`revocarAprobacionGuia()`](../revocarAprobacionGuia/README.md), sin comentario del actor y sin pantalla propia.

<div align=center>

|![](/images/RUP/02-analisis/casos-uso/retirarGuiaDeRevision/colaboracion.svg)|
|-|
|<div align=right><sup>Código fuente: [colaboracion.puml](colaboracion.puml)</sup></div>|

</div>

## Clases de vista

### `GuiaView`

**Responsabilidades:**
- ofrece "Retirar de revisión" solo con la `Guia` `EnRevision` de un curso activo, en la vista del `Profesor`.
- tras retirar, vuelve a pedir la `Guia` y la presenta editable, con el mensaje de guía retirada; si el sistema rechaza, presenta el error sin salir de la ficha.

**Colaboraciones:**
- **Entrada / Salida:** `:GUIA_ABIERTO`.
- **Control:** `GuiaController`.

## Clases de controlador

### `GuiaController`

**Responsabilidades:**
- comprueba que el `Profesor` tiene asignada la asignatura de la `Guia` y que la transición está permitida desde su estado (rechaza si no).
- pide a la `Guia` la transición, registra el `HistorialCambio` con autor el `Profesor` y persiste.

**Colaboraciones:**
- **Entrada:** `GuiaView`.
- **Salida:** `Guia`, `HistorialCambio`, `GuiaRepository`.

## Clases de modelo

### `Guia`

**Responsabilidades:**
- dice si una transición sale de uno de sus estados de origen permitidos y si su curso académico es el activo (`admiteTransicion()`).
- aplica `EnRevision -> Borrador` (`retirarDeRevision()`).

### `HistorialCambio`

**Responsabilidades:**
- registra `campo = "estado"`, `valorAnterior = "EnRevision"`, `valorNuevo = "Borrador"`, autor el `Profesor` y un comentario fijo de retirada.

### `GuiaRepository`

**Responsabilidades:**
- persiste el agregado (`actualizar(guia)`).

## Referencias

- [Especificación de Requisitos](/RUP/01-requisitos/03-detalle-casos-uso/retirarGuiaDeRevision/especificacion.puml).
- [Diagrama de estados de Guia](/RUP/00-modelo-del-dominio/estados-entidades/guia.puml) -- `EnRevision -> Borrador` (`Profesor`).
- [`revocarAprobacionGuia()`](../revocarAprobacionGuia/README.md) -- misma forma.

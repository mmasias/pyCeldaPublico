<div align=right>

<sub>[Modelo del dominio](/RUP/00-modelo-del-dominio/README.md) / [Actores y casos de uso](/RUP/01-requisitos/01-actores-casos-uso/README.md) / [**Detalle**](/RUP/01-requisitos/03-detalle-casos-uso/README.md) / [Análisis](/RUP/02-analisis/casos-uso/duplicarSesion/README.md) / [Diseño](/RUP/03-diseño/casos-uso/duplicarSesion/README.md) / [Mockups navegables](/docs/PROPUESTA_WIREFRAME/README.md)</sub><br><sub>Subconjunto público de [pyCelda](https://github.com/mmasias/pyCelda) -- incluye modelo de dominio, requisitos, análisis y diseño completos; desarrollo solo para 5 casos de uso elegidos como ejemplo. Sin dashboard de seguimiento.</sub>

</div>

# pyCelda > duplicarSesion()

> |[🏠️](/README.md)|[DdC](/images/RUP/01-requisitos/01-actores-casos-uso/diagramaContextoProfesor.svg)|**Detalle**|[Análisis](/RUP/02-analisis/casos-uso/duplicarSesion/README.md)|[Diseño](/RUP/03-diseño/casos-uso/duplicarSesion/README.md)|Desarrollo|Pruebas|
> |-|-|-|-|-|-|-|

<div align=center>

|![](/images/RUP/01-requisitos/03-detalle-casos-uso/duplicarSesion/especificacion.svg)|
|-|
|<div align=right><sup>Código fuente: [especificacion.puml](especificacion.puml)</sup></div>|

</div>

<div align=center>

|![](/images/RUP/01-requisitos/03-detalle-casos-uso/duplicarSesion/wireframe.svg)|
|-|
|<div align=right><sup>Código fuente: [wireframes.puml](wireframes.puml)</sup></div>|

</div>

## Información del caso de uso

<div align=center>

|Atributo|Valor|
|-|-|
|**Actor**|`Profesor` (heredado por `DirectorPrograma`)|
|**Objetivo**|Duplicar una `Sesion` ya persistida de la `PlanificacionDocente`, insertando la copia justo después de la original|
|**Tipo**|Primario, esencial|
|**Nivel**|Objetivo de usuario|

</div>

Copia `tipo` y `descripcion` de la `Sesion` origen, la inserta con `numero` = origen + 1 y renumera +1 las posteriores de la misma `Guia`, todo en una transacción; `vinculada` queda en su valor por defecto. Acotado a "justo después de X" (issue [#364](https://github.com/mmasias/pyCelda/issues/364)): no es reordenamiento general. Solo se ofrece sobre filas ya guardadas (no sobre las pendientes en memoria) y sin confirmación. A diferencia de [`crearSesion()`](../crearSesion/README.md)/[`eliminarSesion()`](../eliminarSesion/README.md), **se persiste de inmediato** (`POST /sesiones/{sesion_id}/duplicar`) y registra un `HistorialCambio` (`campo=planificacion_docente`); la respuesta devuelve la planificación completa ya renumerada.

**Hueco de documentación hallado en la auditoría del issue [#605](https://github.com/mmasias/pyCelda/issues/605)**: endpoint y botón `📑 Duplicar` de `PlanificacionDocente` ya existían sin reflejo en el diagrama de contexto ni en el catálogo. Se documenta lo construido, sin cambiar comportamiento.

**Precondiciones de estado y curso activo** (issue [#892](https://github.com/mmasias/pyCelda/issues/892)): el `Profesor` solo puede hacerlo con la guía en `Borrador` o `Rechazada`; en `EnRevision` y `Aprobada` la guía está congelada para él y el sistema lo rechaza (`409`, con el motivo: "retírala de revisión para volver a editarla" o "usa Solicitar reapertura" o, con una solicitud ya pendiente, "hay una solicitud de reapertura pendiente de respuesta" (issue #904)). En una guía de un curso académico cerrado nadie puede hacerlo (`409`), tampoco el `DirectorPrograma` como corrección excepcional; en un curso activo, su corrección no cambia. La pantalla no ofrece el control en esos casos (solo lectura, ver [`abrirGuia()`](../abrirGuia/README.md)).

## Notas de diseño y trazabilidad

- Wireframe alineado con la pantalla construida (#857): en lugar de una sola fila suelta con cabecera "PLANIFICACIÓN DOCENTE" y columna "Nº", dibuja la pantalla completa de [`abrirPlanificacionDocente()`](../abrirPlanificacionDocente/README.md) (cabecera "Guía docente", miga "GII · Programación I › Planificación docente" con **Añadir fila**, leyenda, columna "#") justo después de duplicar la sesión 3: la copia aparece como 4 y las siguientes bajan un puesto. Como la copia no está vinculada hasta Guardar borrador, el medidor da las dos cifras ("En pantalla: 6 sesiones · Guardado: 5 sesiones (mínimo 25)") con el aviso ⚠ en ámbar.
- Regla de presentación: en la aplicación los botones son "📑 Duplicar" y una papelera (🗑️, texto alternativo "Eliminar"); el wireframe los escribe como **Duplicar** y **Eliminar**. Si duplicar falla, bajo los botones aparece "Error al duplicar: ..." con **Reintentar**.

## Referencias

- [Diagrama de contexto de Profesor](/RUP/01-requisitos/01-actores-casos-uso/diagramaContextoProfesor.puml) -- `PLANIFICACION_DOCENTE_ABIERTO --> PLANIFICACION_DOCENTE_ABIERTO : duplicarSesion()`
- [actoresCasosUsoProfesor.puml](/RUP/01-requisitos/01-actores-casos-uso/actoresCasosUsoProfesor.puml) -- catálogo de casos de uso de `Profesor` sobre `PlanificacionDocente`
- [Modelo del dominio](/RUP/00-modelo-del-dominio/modeloDominio.puml) -- `PlanificacionDocente *-- Sesion`
- [Issue #364](https://github.com/mmasias/pyCelda/issues/364) -- duplicar una sesión
- [Issue #605](https://github.com/mmasias/pyCelda/issues/605) -- auditoría de vigencia de diagramas de contexto y catálogos

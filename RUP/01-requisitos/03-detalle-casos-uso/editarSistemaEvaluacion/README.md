<div align=right>

<sub>[Modelo del dominio](/RUP/00-modelo-del-dominio/README.md) / [Actores y casos de uso](/RUP/01-requisitos/01-actores-casos-uso/README.md) / [**Detalle**](/RUP/01-requisitos/03-detalle-casos-uso/README.md) / [Análisis](/RUP/02-analisis/casos-uso/editarSistemaEvaluacion/README.md) / [Diseño](/RUP/03-diseño/casos-uso/editarSistemaEvaluacion/README.md) / [Mockups navegables](/docs/PROPUESTA_WIREFRAME/README.md)</sub><br><sub>Subconjunto público de [pyCelda](https://github.com/mmasias/pyCelda) -- incluye modelo de dominio, requisitos, análisis y diseño completos; desarrollo solo para 5 casos de uso elegidos como ejemplo. Sin dashboard de seguimiento.</sub>

</div>

# pyCelda > editarSistemaEvaluacion()

> |[🏠️](/README.md)|[DdC](/images/RUP/01-requisitos/01-actores-casos-uso/diagramaContextoAdmin.svg)|**Detalle**|[Análisis](/RUP/02-analisis/casos-uso/editarSistemaEvaluacion/README.md)|[Diseño](/RUP/03-diseño/casos-uso/editarSistemaEvaluacion/README.md)|Desarrollo|Pruebas|
> |-|-|-|-|-|-|-|

<div align=center>

|![](/images/RUP/01-requisitos/03-detalle-casos-uso/editarSistemaEvaluacion/especificacion.svg)|
|-|
|<div align=right><sup>Código fuente: [especificacion.puml](especificacion.puml)</sup></div>|

</div>

<div align=center>

|![](/images/RUP/01-requisitos/03-detalle-casos-uso/editarSistemaEvaluacion/wireframe.svg)|
|-|
|<div align=right><sup>Código fuente: [wireframes.puml](wireframes.puml)</sup></div>|

</div>

## Información del caso de uso

<div align=center>

|Atributo|Valor|
|-|-|
|**Actor**|`Admin`, `DirectorPrograma` (issue [#755](https://github.com/mmasias/pyCelda/issues/755))|
|**Objetivo**|Editar `codigo`, `tipo`, `descripcion`, `ponderacionMinima` y `ponderacionMaxima` de un `SistemaEvaluacion` existente|
|**Tipo**|Primario, esencial|
|**Nivel**|Objetivo de usuario|

</div>

Mismos campos editables que `crearSistemaEvaluacion()`, sin campo fijo desde el alta (a diferencia de `editarMetodologiaDocente()`, donde `codigo` no se toca). **Actualización (issue [#772](https://github.com/mmasias/pyCelda/issues/772))**: el formulario gana `codigo`, el de la memoria (p. ej. `E1`), opcional y editable -- no es identificador interno, puede faltar hasta que la importación del RUCT lo cargue, y por eso no se fija desde el alta. `descripcion` pasa a ser la denominación literal de la memoria (ver [`crearSistemaEvaluacion()`](../crearSistemaEvaluacion/README.md)).

**Actor `DirectorPrograma` (issue [#755](https://github.com/mmasias/pyCelda/issues/755))**: el `DirectorPrograma` gana esta transición sobre las materias de sus programas, espejo de `Admin`. Mismo formulario y mismas reglas; es un self-loop de `MATERIA_ABIERTO` en [diagramaContextoDirectorPrograma.puml](/RUP/01-requisitos/01-actores-casos-uso/diagramaContextoDirectorPrograma.puml), que vuelve a la ficha de la materia.

**Guarda de rango (issue [#755](https://github.com/mmasias/pyCelda/issues/755))**: crear un sistema o cambiar su rango se rechaza (409) si alguna `Guia` del curso activo En revisión o Aprobada de la `Materia` dejaría de cumplir la regla de `Guia.bloqueo_ponderaciones()` para ese sistema -- suma de sus `PonderacionEvaluacion` vinculadas en [mínima, máxima]; un sistema nuevo cuenta como 0 %. Las guías en Borrador o Rechazada no cuentan: se revalidan en `enviarGuiaARevision()`. Sin esta guarda, estrechar un rango invalidaba en silencio guías ya validadas.

**Corrección de un dato de la memoria**: lo que este caso de uso cambia y la guía muestra -- el nombre del sistema de evaluación tal como sale en la guía (con código, "SE1 Examen", sin el tipo; sin código, "Examen (Evaluación final)", o solo el tipo si la descripción no lo distingue), en las guías con alguna ponderación vinculada a él: un cambio de código, tipo o descripción que no altera ese nombre no avisa (el rango tiene su propia guarda y tampoco avisa) -- es contrato con ANECA (dato de la memoria verificada) y la guía lo lee en vivo. Cambiarlo es corregir un error de carga y llega a todas las guías que lo muestran, de todos los cursos, aprobadas incluidas. Antes de guardar, si el cambio alcanza alguna guía, el sistema abre una ventana con el aviso "Este dato pertenece a la memoria. Cambiarlo corrige 3 guías, 1 de ellas aprobada." -- con concordancia: "1 guía, que está aprobada", "2 de ellas aprobadas", "ninguna aprobada" -- y, debajo, "Ver las N guías", plegado, con la lista de guías afectadas (aprobadas primero) (wireframe común en [editarAsignaturaPrograma()](/RUP/01-requisitos/03-detalle-casos-uso/editarAsignaturaPrograma/README.md)); con **Guardar** se guarda, con **Cancelar** (o Escape) se vuelve al formulario sin guardar nada. Si N es 0, o si el guardado no cambia ningún dato que la guía muestre, se guarda sin aviso. Cada guía aprobada afectada recibe una fila en su historial como corrección del contrato, con el autor real, el dato y los valores anterior y nuevo (ver [consultarHistorialCambios()](/RUP/01-requisitos/03-detalle-casos-uso/consultarHistorialCambios/README.md)); la guía no cambia de estado.

## Notas de diseño y trazabilidad

- [#900](https://github.com/mmasias/pyCelda/issues/900), punto 6: se compara la etiqueta que pinta la guía (`SistemaEvaluacion.etiqueta()`), no los campos sueltos. La fila de historial lleva "Nombre · Sistema de evaluación <etiqueta anterior>" con la etiqueta anterior y la nueva.

- Issue [#893](https://github.com/mmasias/pyCelda/issues/893) (cierra [#219](https://github.com/mmasias/pyCelda/issues/219)): paso de confirmación con N y M y fila de historial `campo=correccion_contrato` en las guías aprobadas afectadas. El aviso es una ventana de confirmación propia, montada una sola vez en la aplicación ([#900](https://github.com/mmasias/pyCelda/issues/900)); cada guía de la lista enlaza a su ficha en pestaña nueva (Admin, que no tiene ficha de la guía, a su vista previa) para no perder el formulario; con Escape se cancela. Lo calcula la misma petición con `?simular=1`, que no escribe. Modelo: [Modelo del dominio](/RUP/00-modelo-del-dominio/README.md), entrada "Datos de la memoria".
- Wireframe alineado con la pantalla construida (#858), vista del DirectorPrograma (entrada desde la ficha de la materia; al guardar o cancelar vuelve a ella): título "Editar sistema de evaluación", línea "Programa: GII -- Grado en Ingeniería Informática", descripción como área de texto de cuatro líneas y botones Guardar/Cancelar al pie. Cancelar con cambios sin guardar pide confirmación.
- Wireframe alineado con la pantalla construida (#873): la variante de `Admin` (`editarSistemaEvaluacion-wireframe-admin`) es el mismo formulario sin etiqueta de vista (título "Editar sistema de evaluación" sin botones en la cabecera, línea "Programa: GII -- ...", campos y Guardar/Cancelar al pie); se entra desde la ficha del sistema de evaluación y, al guardar o cancelar, vuelve a ella.

## Referencias

- [Diagrama de contexto de Admin](/RUP/01-requisitos/01-actores-casos-uso/diagramaContextoAdmin.puml) -- `SISTEMA_EVALUACION_ABIERTO --> SISTEMA_EVALUACION_ABIERTO : editarSistemaEvaluacion()`
- [actoresCasosUsoAdminOperativa.puml](/RUP/01-requisitos/01-actores-casos-uso/actoresCasosUsoAdminOperativa.puml) -- catálogo de casos de uso de `Admin` sobre `SistemaEvaluacion`
- [Modelo del dominio](/RUP/00-modelo-del-dominio/modeloDominio.puml) -- `SistemaEvaluacion{codigo, tipo, descripcion, ponderacionMinima, ponderacionMaxima}`

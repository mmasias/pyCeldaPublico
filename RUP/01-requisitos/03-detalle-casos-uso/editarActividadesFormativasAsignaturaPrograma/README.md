<div align=right>

<sub>[Modelo del dominio](/RUP/00-modelo-del-dominio/README.md) / [Actores y casos de uso](/RUP/01-requisitos/01-actores-casos-uso/README.md) / [**Detalle**](/RUP/01-requisitos/03-detalle-casos-uso/README.md) / [Análisis](/RUP/02-analisis/casos-uso/editarActividadesFormativasAsignaturaPrograma/README.md) / [Diseño](/RUP/03-diseño/casos-uso/editarActividadesFormativasAsignaturaPrograma/README.md) / [Mockups navegables](/docs/PROPUESTA_WIREFRAME/README.md)</sub><br><sub>Subconjunto público de [pyCelda](https://github.com/mmasias/pyCelda) -- incluye modelo de dominio, requisitos, análisis y diseño completos; desarrollo solo para 5 casos de uso elegidos como ejemplo. Sin dashboard de seguimiento.</sub>

</div>

# pyCelda > editarActividadesFormativasAsignaturaPrograma()

> |[🏠️](/README.md)|[DdC](/images/RUP/01-requisitos/01-actores-casos-uso/diagramaContextoDirectorPrograma.svg)|**Detalle**|[Análisis](/RUP/02-analisis/casos-uso/editarActividadesFormativasAsignaturaPrograma/README.md)|[Diseño](/RUP/03-diseño/casos-uso/editarActividadesFormativasAsignaturaPrograma/README.md)|Desarrollo|Pruebas|
> |-|-|-|-|-|-|-|

<div align=center>

|![](/images/RUP/01-requisitos/03-detalle-casos-uso/editarActividadesFormativasAsignaturaPrograma/especificacion.svg)|
|-|
|<div align=right><sup>Código fuente: [especificacion.puml](especificacion.puml)</sup></div>|

</div>

<div align=center>

|![](/images/RUP/01-requisitos/03-detalle-casos-uso/editarActividadesFormativasAsignaturaPrograma/wireframe.svg)|
|-|
|<div align=right><sup>Código fuente: [wireframes.puml](wireframes.puml)</sup></div>|

</div>

## Información del caso de uso

<div align=center>

|Atributo|Valor|
|-|-|
|**Actor**|`DirectorPrograma`, `Admin` (issue [#599](https://github.com/mmasias/pyCelda/issues/599))|
|**Objetivo**|Editar las `horas` del reparto de las actividades formativas de una `AsignaturaPrograma` (`ActividadFormativaAsignaturaPrograma`)|
|**Tipo**|Primario, esencial|
|**Nivel**|Objetivo de usuario|

</div>

Mismo caso de uso que [`editarActividadesFormativasMateria()`](/RUP/01-requisitos/03-detalle-casos-uso/editarActividadesFormativasMateria/README.md) un escalón más abajo en la cascada `Materia` -> `AsignaturaPrograma`, **solo con `horas`** (decimales). El `DirectorPrograma` teclea las horas de cada actividad formativa en una rejilla y guarda de una sola vez. La rejilla tiene una fila por cada `ActividadFormativa` del catálogo del `Programa` de la asignatura, siempre presente: se crea a 0 al dar de alta la `AsignaturaPrograma` o la actividad (invariante de autopoblado); sin `asociar`/`desasociar`. `codigo`/`nombre` de cada actividad de solo lectura (catálogo del `Programa`).

**Presencialidad de solo lectura, la de la `Materia`** (issue [#772](https://github.com/mmasias/pyCelda/issues/772)): la rejilla presenta, junto a las horas, el porcentaje de presencialidad que la `Materia` fija para cada actividad ([`editarActividadesFormativasMateria()`](../editarActividadesFormativasMateria/README.md)). No se edita aquí: la memoria lo fija por materia, y con la presencialidad en la asignatura cada `AsignaturaPrograma` podía declarar una distinta. Hasta #772 esta rejilla editaba `horas` y `porcentajePresencialidad` y el `<<choice>>` validaba también el rango 0-100.

`<<choice>>` tras la entrada de datos: rojo si alguna `horas` es negativa -- rechaza el guardado completo y vuelve a `ASIGNATURA_PROGRAMA_ABIERTO` sin escribir nada. Verde persiste todas las filas.

Es este nivel (`AsignaturaPrograma`) el que consume el render de la `Guia` para las horas: `descargarGuiaPDF()`/`previsualizarGuia()` pintan las filas de `(AsignaturaPrograma, ActividadFormativa)` con sus `horas` y, al lado, la presencialidad de la `Materia`, en la sección 4 del formulario oficial. El `Profesor` **no** edita esta tabla: la ve de solo lectura en [`abrirGuia()`](../abrirGuia/README.md) y en el render de su guía, igual que las metodologías docentes y los resultados de aprendizaje.

**Total frente a ECTS (issue [#786](https://github.com/mmasias/pyCelda/issues/786))**: si la `AsignaturaPrograma` tiene `ects`, la rejilla presenta bajo la tabla el total de horas frente a 25 h por ECTS, con el mismo formato que la ficha de la asignatura ([`abrirAsignaturaPrograma()`](../abrirAsignaturaPrograma/README.md)), y lo actualiza mientras se teclean las horas, antes de guardar. Informativo: no entra en el `<<choice>>` ni bloquea el guardado, mismo criterio que el total de [`editarActividadesFormativasMateria()`](../editarActividadesFormativasMateria/README.md). La regla `AfM = Σ AfAdM` sigue sin validarse aquí: vive en [`consultarEstadoActividadesFormativasMateria()`](../consultarEstadoActividadesFormativasMateria/README.md).

La misma pantalla del `DirectorPrograma` ofrece copiar las horas de una asignatura prima de la misma materia ([`importarActividadesFormativasDeAsignaturaProgramaPrima()`](../importarActividadesFormativasDeAsignaturaProgramaPrima/README.md)).

Retoca [`abrirAsignaturaPrograma()`](/RUP/01-requisitos/03-detalle-casos-uso/abrirAsignaturaPrograma/README.md): la pantalla de detalle de `AsignaturaPrograma` gana la sección "Actividades formativas" con la rejilla y el botón de entrada, sin tocar su especificación.

**Actor `Admin` (issue [#599](https://github.com/mmasias/pyCelda/issues/599))**: `Admin` gana esta transición como vía de corrección excepcional, con paridad completa respecto a `DirectorPrograma` -- no sustituye su flujo normal, lo complementa. Misma ficha y mismas reglas, con la pantalla propia de la variante `wireframe-admin` (sin la importación desde una asignatura prima, que es solo del `DirectorPrograma`); es un self-loop de `ASIGNATURA_PROGRAMA_ABIERTO` también en [diagramaContextoAdmin.puml](/RUP/01-requisitos/01-actores-casos-uso/diagramaContextoAdmin.puml). Sin alcance por programa: `Admin` actúa sobre cualquier `AsignaturaPrograma`.

**Corrección de un dato de la memoria**: lo que este caso de uso cambia y la guía muestra -- horas de cada actividad formativa de la asignatura -- es contrato con ANECA (dato de la memoria verificada) y la guía lo lee en vivo. Cambiarlo es corregir un error de carga y llega a todas las guías que lo muestran, de todos los cursos, aprobadas incluidas. Antes de guardar, si el cambio alcanza alguna guía, el sistema abre una ventana con el aviso "Este dato pertenece a la memoria. Cambiarlo corrige 3 guías, 1 de ellas aprobada." -- con concordancia: "1 guía, que está aprobada", "2 de ellas aprobadas", "ninguna aprobada" -- y, debajo, "Ver las N guías", plegado, con la lista de guías afectadas (aprobadas primero) (wireframe común en [editarAsignaturaPrograma()](/RUP/01-requisitos/03-detalle-casos-uso/editarAsignaturaPrograma/README.md)); con **Guardar** se guarda, con **Cancelar** (o Escape) se vuelve al formulario sin guardar nada. Si N es 0, o si el guardado no cambia ningún dato que la guía muestre, se guarda sin aviso. Cada guía aprobada afectada recibe una fila en su historial como corrección del contrato, con el autor real, el dato y los valores anterior y nuevo (ver [consultarHistorialCambios()](/RUP/01-requisitos/03-detalle-casos-uso/consultarHistorialCambios/README.md)); la guía no cambia de estado.

## Notas de diseño y trazabilidad

- Issue [#893](https://github.com/mmasias/pyCelda/issues/893) (cierra [#219](https://github.com/mmasias/pyCelda/issues/219)): paso de confirmación con N y M y fila de historial `campo=correccion_contrato` en las guías aprobadas afectadas. El aviso es una ventana de confirmación propia, montada una sola vez en la aplicación ([#900](https://github.com/mmasias/pyCelda/issues/900)); cada guía de la lista enlaza a su ficha en pestaña nueva (Admin, que no tiene ficha de la guía, a su vista previa) para no perder el formulario; con Escape se cancela. Lo calcula la misma petición con `?simular=1`, que no escribe. Modelo: [Modelo del dominio](/RUP/00-modelo-del-dominio/README.md), entrada "Datos de la memoria".
- Wireframe alineado con la pantalla construida (#858): barra "Vista de Dirección · GII", título "Editar actividades formativas -- asignatura" (sin botón en la cabecera), línea "Programa: GII -- ...", y la sección "Importar de otra asignatura de la misma materia" (de [`importarActividadesFormativasDeAsignaturaProgramaPrima()`](../importarActividadesFormativasDeAsignaturaProgramaPrima/README.md)) encima de la tabla de reparto, en la misma pantalla. Se retira la nota en cursiva sobre la presencialidad (no aparece en pantalla). Regla de presentación: con cambios sin guardar aparece también un Guardar arriba con el aviso "Tienes cambios sin guardar."; sin asignaturas importables, la sección dice "No hay asignaturas de la misma materia con actividades formativas configuradas."

- Wireframe alineado con la pantalla construida (#873): nueva variante `wireframe-admin`: misma rejilla y misma línea de horas por ECTS que la del `DirectorPrograma`, sin la línea del programa y sin la sección "Importar de otra asignatura de la misma materia", que la pantalla de `Admin` no tiene.

## Referencias

- [Diagrama de contexto de DirectorPrograma](/RUP/01-requisitos/01-actores-casos-uso/diagramaContextoDirectorPrograma.puml) -- `ASIGNATURA_PROGRAMA_ABIERTO --> ASIGNATURA_PROGRAMA_ABIERTO : editarActividadesFormativasAsignaturaPrograma()` (verde y rojo al mismo estado)
- [actoresCasosUsoDirectorPrograma.puml](/RUP/01-requisitos/01-actores-casos-uso/actoresCasosUsoDirectorPrograma.puml) -- catálogo de casos de uso de `DirectorPrograma` sobre `AsignaturaPrograma`
- [Modelo del dominio](/RUP/00-modelo-del-dominio/modeloDominio.puml) -- `ActividadFormativaAsignaturaPrograma{horas}`, `(AsignaturaPrograma, ActividadFormativa) .. ActividadFormativaAsignaturaPrograma`; la presencialidad en `ActividadFormativaMateria{horas, porcentajePresencialidad}`
- [`editarActividadesFormativasMateria()`](../editarActividadesFormativasMateria/README.md) -- el mismo reparto en el nivel `Materia`, contra el que se contrasta la regla `AfM = Σ AfAdM`, y donde se edita la presencialidad
- [`descargarGuiaPDF()`](../descargarGuiaPDF/README.md) / [`previsualizarGuia()`](../previsualizarGuia/README.md) -- consumidores del reparto en el render de la guía
- [Discussion #227](https://github.com/mmasias/pyCelda/discussions/227) -- requerimiento de las actividades formativas; issue [#772](https://github.com/mmasias/pyCelda/issues/772) -- presencialidad en la `Materia`

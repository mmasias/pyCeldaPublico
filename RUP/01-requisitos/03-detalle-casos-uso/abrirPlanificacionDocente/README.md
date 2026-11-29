<div align=right>

<sub>[Modelo del dominio](/RUP/00-modelo-del-dominio/README.md) / [Actores y casos de uso](/RUP/01-requisitos/01-actores-casos-uso/README.md) / [**Detalle**](/RUP/01-requisitos/03-detalle-casos-uso/README.md) / [Análisis](/RUP/02-analisis/casos-uso/abrirPlanificacionDocente/README.md) / [Diseño](/RUP/03-diseño/casos-uso/abrirPlanificacionDocente/README.md) / [Mockups navegables](/docs/PROPUESTA_WIREFRAME/README.md)</sub><br><sub>Subconjunto público de [pyCelda](https://github.com/mmasias/pyCelda) -- incluye modelo de dominio, requisitos, análisis y diseño completos; desarrollo solo para 5 casos de uso elegidos como ejemplo. Sin dashboard de seguimiento.</sub>

</div>

# pyCelda > abrirPlanificacionDocente()

> |[🏠️](/README.md)|[DdC](/images/RUP/01-requisitos/01-actores-casos-uso/diagramaContextoProfesor.svg)|**Detalle**|[Análisis](/RUP/02-analisis/casos-uso/abrirPlanificacionDocente/README.md)|[Diseño](/RUP/03-diseño/casos-uso/abrirPlanificacionDocente/README.md)|Desarrollo|Pruebas|
> |-|-|-|-|-|-|-|

<div align=center>

|![](/images/RUP/01-requisitos/03-detalle-casos-uso/abrirPlanificacionDocente/especificacion.svg)|
|-|
|<div align=right><sup>Código fuente: [especificacion.puml](especificacion.puml)</sup></div>|

</div>

<div align=center>

|Con sesiones|Vacía (arranque)|
|:-:|:-:|
|![](/images/RUP/01-requisitos/03-detalle-casos-uso/abrirPlanificacionDocente/wireframe.svg)|![](/images/RUP/01-requisitos/03-detalle-casos-uso/abrirPlanificacionDocente/wireframe-vacia.svg)|
|||<div align=right><sup>Código fuente: [wireframes.puml](wireframes.puml)</sup></div>|

</div>

## Información del caso de uso

<div align=center>

|Atributo|Valor|
|-|-|
|**Actor**|`Profesor`|
|**Objetivo**|Ver el listado de `Sesion` de la `PlanificacionDocente` de la Guía|
|**Tipo**|Secundario|
|**Nivel**|Subfunción|

</div>

Catálogo inline en un único estado de contexto (`PLANIFICACION_DOCENTE_ABIERTO`), a diferencia del patrón lista/detalle de [`abrirPonderacionesEvaluacion()`](../abrirPonderacionesEvaluacion/README.md)/[`abrirReferenciasBibliograficas()`](../abrirReferenciasBibliograficas/README.md): `Sesion{numero, tipo, descripcion}` es lo bastante simple para que crear/editar/eliminar se resuelvan sin necesitar un estado de detalle separado -- decisión cerrada en discussion [#140](https://github.com/mmasias/pyCelda/discussions/140). En la pantalla construida se resuelven en la propia tabla: cada fila es editable (desplegable de tipo y campo de descripción), **Añadir fila** abre una fila nueva al final, y cada fila guardada lleva **Duplicar** y **Eliminar**.

Una única entrada, desde `GUIA_ABIERTO` -- a diferencia de `abrirPonderacionesEvaluacion()`, no hay retorno desde un estado de detalle propio (no existe), así que la única forma de volver a este listado tras crear/editar/eliminar una `Sesion` es el self-loop de esos mismos casos de uso sobre `PLANIFICACION_DOCENTE_ABIERTO`. La salida hacia `GUIA_ABIERTO` reutiliza [`abrirGuia()`](../abrirGuia/README.md), ya cerrado -- sin caso de uso nuevo de "volver" (decisión 8 de discussion #140).

**Medidor de planificación docente mínima** (discussion [#206](https://github.com/mmasias/pyCelda/discussions/206), regla `c3` de [`enviarGuiaARevision()`](../enviarGuiaARevision/README.md)): bajo el listado, **"N sesiones"**; con la guía en `Borrador` o `Rechazada` y `N < M` (`M = Guia.sesiones_minimas`), **"N sesiones (mínimo M)"** en rojo (texto vigente desde [`descargarPlanificacionDocentePDF()`](../descargarPlanificacionDocentePDF/README.md); antes, "Planificación docente: N sesiones (mínimo M)" con "(faltan M-N)" y el mínimo siempre visible). Hace visible mientras el `Profesor` edita la condición de envío que hoy solo se descubre al recibir el rechazo. Se cuentan las `Sesion` visibles (las que se enviarán en `ids_sesiones_final` y quedarán vinculadas), mismo criterio que el medidor de ponderaciones de [`abrirPonderacionesEvaluacion()`](../abrirPonderacionesEvaluacion/README.md). El mismo medidor aparece en la sección "Planificación docente" de [`abrirGuia()`](../abrirGuia/README.md). El texto anterior ("N / M sesiones -- mínimo para enviar a revisión") se retira: la coletilla "para enviar a revisión" confunde al `DirectorPrograma` que aprueba (deuda anotada en [#258](https://github.com/mmasias/pyCelda/issues/258), no se resuelve aquí). Es presentación: no cambia el flujo ni la especificación, solo el `wireframe`.

**Leyenda de colores de fila por `Sesion.tipo`** (issue [#266](https://github.com/mmasias/pyCelda/issues/266), reproduce la leyenda del SigHor original): fondo pastel de la fila según el tipo -- celeste `CLASE_TEORICA`, verde `CLASE_PRACTICA`/`CLASE_LABORATORIO`, amarillo `CLASE_TEORICO_PRACTICA`, sin fondo `EVALUACION_CONTINUA`/`EVALUACION_PARCIAL`. Caja "Leyenda" compacta encima de la tabla. Presentación pura: el color deriva de `tipo` (que ya viaja en la respuesta), sin dato nuevo ni cambio de API. Mapa `tipo -> clase` en `frontend/src/sesionTipo.ts` (un solo sitio), colores en `index.css`. Aplica igual en la sección "Planificación docente" de [`abrirGuia()`](../abrirGuia/README.md).

**Retocado al construir el issue [#184](https://github.com/mmasias/pyCelda/issues/184)**: el wireframe gana el botón `[Importar de asignatura hermana]` (hoy en la fila de la leyenda, a la derecha) -- dispara [`importarPlanificacionDocenteDeGuiaHermana()`](../importarPlanificacionDocenteDeGuiaHermana/README.md), self-loop sobre `PLANIFICACION_DOCENTE_ABIERTO` (reemplaza al completo la planificación docente con la de una `Guia` importable de una `AsignaturaPrograma` hermana -- `Aprobada`, o `EnRevision` que el `Profesor` también imparte desde el issue [#740](https://github.com/mmasias/pyCelda/issues/740) --, renumerando `1..N`). Botón condicional: ausente si ninguna hermana tiene guía importable. `Guia.sesiones_minimas` del destino no se toca al importar -- el medidor de arriba sigue contando contra el umbral propio.

**Retocado al construir `generarPlanificacionDocenteGenerica()` (familia del issue [#184](https://github.com/mmasias/pyCelda/issues/184))**: la variante de estado vacío del wireframe gana el botón `[Crear N sesiones genéricas]` (N = `Guia.sesiones_minimas`; hoy en la fila de la leyenda, a la derecha, con confirmación por doble pulsación) -- dispara [`generarPlanificacionDocenteGenerica()`](../generarPlanificacionDocenteGenerica/README.md), self-loop sobre `PLANIFICACION_DOCENTE_ABIERTO` (crea de golpe N `Sesion` planas `CLASE_TEORICA` vinculadas, numeradas `1..N`, para arrancar). **Solo en el estado vacío**: en cuanto hay una `Sesion`, el botón desaparece (el caso de uso responde `409` si se fuerza). Sin tocar la especificación de `abrirPlanificacionDocente()`.

**Solo lectura** (issue [#892](https://github.com/mmasias/pyCelda/issues/892)): con la guía en revisión o aprobada para el `Profesor`, y para todos en una guía de un curso académico cerrado, la pantalla sale sin "Añadir fila", sin "Crear sesiones genéricas" ni importaciones, sin las columnas de acciones (duplicar, eliminar), con el tipo y la descripción de cada sesión como texto; se puede seguir descargando la planificación. El aviso de estado bajo la miga explica el motivo (ver [`abrirGuia()`](../abrirGuia/README.md)). Las pantallas de alta, edición e importación a las que se llegue por enlace muestran el mismo aviso y desactivan su botón principal; el sistema rechaza igualmente la escritura.

## Notas de diseño y trazabilidad

- Regla de presentación: el fondo de cada fila deriva del tipo de `Sesion` (leyenda del SigHor original): celeste para clase teórica, verde para clase práctica y de laboratorio, amarillo para clase teórico/práctica, sin fondo para el resto (por ejemplo, evaluación continua). PlantUML/Salt no pinta fondos de celda, por eso en el wireframe el color se anota como texto junto al tipo y se documenta aquí.
- Wireframe alineado con la pantalla construida (#857): cabecera "Guía docente" con los accesos globales y miga "GII · Programación I › Planificación docente" con **Añadir fila** a la derecha (sustituye al título "PLANIFICACIÓN DOCENTE -- Programación I (GII)" y a los botones "Volver a la guía" / "Mis asignaturas"); acciones de arranque (**Crear N sesiones genéricas**, **Importar de asignatura hermana**, **Importar desde texto**) en la fila de la leyenda, a la derecha; filas con desplegable de tipo y descripción editables en línea y botones **Duplicar** y **Eliminar** (sin "Editar"); cabecera de la columna "Descripción (Mayúsculas+Enter: nueva línea)"; la variante vacía dibuja la tabla con solo la cabecera (la aplicación no muestra ningún texto de tabla vacía). Los colores de fila ya no se escriben en el dibujo: son la regla de presentación de arriba.
- Medidor con cambios sin guardar: si las sesiones en pantalla no coinciden con las guardadas (filas añadidas o duplicadas, o eliminadas, sin pulsar Guardar borrador en la ficha), el medidor da las dos cifras, "En pantalla: N sesiones · Guardado: M sesiones", con el aviso ⚠ en ámbar «Hay cambios que no cuentan hasta pulsar "Guardar borrador" en la ficha de la guía.» (variante dibujada en [`crearSesion()`](../crearSesion/README.md) y [`duplicarSesion()`](../duplicarSesion/README.md)). Con la guía Aprobada (o En revisión, en la vista del director) aparece bajo la miga el aviso de que guardar un cambio cambiará el estado de la guía.
- Regla de presentación de los botones: los botones de la aplicación llevan icono (➕ Añadir fila, 📥 Importar..., 📑 Duplicar, ⬇️ Descargar planificación); el wireframe los omite. **Eliminar** es en pantalla solo una papelera (🗑️, con "Eliminar" como texto alternativo); el wireframe la escribe con ese nombre.
- **Generar** e **Importar desde texto** solo se ofrecen al profesor de la asignatura (no al director en su vista); **Generar**, además, solo con la tabla vacía y un mínimo de sesiones mayor que 0; **Importar de asignatura hermana**, solo si hay alguna guía hermana importable.
- **Número de sesiones y descarga de la planificación** ([`descargarPlanificacionDocentePDF()`](../descargarPlanificacionDocentePDF/README.md)): el indicador dice solo "29 sesiones" (la sección ya dice de qué se habla); el mínimo aparece únicamente con la guía en `Borrador` o `Rechazada` y sin alcanzarlo, "12 sesiones (mínimo 25)". A su lado, **⬇️ Descargar planificación**, en cualquier estado. La leyenda de colores, un punto más pequeña.

## Referencias

- [Diagrama de contexto de Profesor](/RUP/01-requisitos/01-actores-casos-uso/diagramaContextoProfesor.puml) -- `GUIA_ABIERTO --> PLANIFICACION_DOCENTE_ABIERTO : abrirPlanificacionDocente()`
- [actoresCasosUsoProfesor.puml](/RUP/01-requisitos/01-actores-casos-uso/actoresCasosUsoProfesor.puml) -- catálogo de casos de uso de `Profesor` sobre `PlanificacionDocente`
- [Modelo del dominio](/RUP/00-modelo-del-dominio/modeloDominio.puml) -- `Guia *-- PlanificacionDocente`, `PlanificacionDocente *-- Sesion`
- [Discussion #140](https://github.com/mmasias/pyCelda/discussions/140) -- cierre de las 8 decisiones de diseño de la Planificación docente
- [`importarPlanificacionDocenteDeGuiaHermana()`](../importarPlanificacionDocenteDeGuiaHermana/README.md) -- caso de uso disparado desde esta pantalla (issue [#184](https://github.com/mmasias/pyCelda/issues/184))

<div align=right>

<sub>[Modelo del dominio](/RUP/00-modelo-del-dominio/README.md) / [Actores y casos de uso](/RUP/01-requisitos/01-actores-casos-uso/README.md) / [**Detalle**](/RUP/01-requisitos/03-detalle-casos-uso/README.md) / [Análisis](/RUP/02-analisis/casos-uso/asociarMetodologiaDocenteAAsignaturaPrograma/README.md) / [Diseño](/RUP/03-diseño/casos-uso/asociarMetodologiaDocenteAAsignaturaPrograma/README.md) / [Mockups navegables](/docs/PROPUESTA_WIREFRAME/README.md)</sub><br><sub>Subconjunto público de [pyCelda](https://github.com/mmasias/pyCelda) -- incluye modelo de dominio, requisitos, análisis y diseño completos; desarrollo solo para 5 casos de uso elegidos como ejemplo. Sin dashboard de seguimiento.</sub>

</div>

# pyCelda > asociarMetodologiaDocenteAAsignaturaPrograma()

> |[🏠️](/README.md)|[DdC](/images/RUP/01-requisitos/01-actores-casos-uso/diagramaContextoDirectorPrograma.svg)|**Detalle**|[Análisis](/RUP/02-analisis/casos-uso/asociarMetodologiaDocenteAAsignaturaPrograma/README.md)|[Diseño](/RUP/03-diseño/casos-uso/asociarMetodologiaDocenteAAsignaturaPrograma/README.md)|Desarrollo|Pruebas|
> |-|-|-|-|-|-|-|

<div align=center>

|![](/images/RUP/01-requisitos/03-detalle-casos-uso/asociarMetodologiaDocenteAAsignaturaPrograma/especificacion.svg)|
|-|
|<div align=right><sup>Código fuente: [especificacion.puml](especificacion.puml)</sup></div>|

</div>

<div align=center>

|![](/images/RUP/01-requisitos/03-detalle-casos-uso/asociarMetodologiaDocenteAAsignaturaPrograma/wireframe.svg)|
|-|
|<div align=right><sup>Código fuente: [wireframes.puml](wireframes.puml)</sup></div>|

</div>

## Información del caso de uso

<div align=center>

|Atributo|Valor|
|-|-|
|**Actor**|`DirectorPrograma`, `Admin` (issue [#599](https://github.com/mmasias/pyCelda/issues/599))|
|**Objetivo**|Asociar una `MetodologiaDocente` (ya asociada a la `Materia`) a una `AsignaturaPrograma` concreta|
|**Tipo**|Primario, esencial|
|**Nivel**|Objetivo de usuario|

</div>

Primer caso de uso construido de la cascada `MetodologiaDocente` en dos pasos (`AsignaturaPrograma o-r- MetodologiaDocente`, hallazgo de la sesión de L4, ver [modelo del dominio](/RUP/00-modelo-del-dominio/README.md)) -- mismo patrón exacto que la cascada, ya cerrada, de `ResultadoAprendizaje`: el director reparte primero un subconjunto del catálogo del `Programa` (#772; antes institucional) a cada `Materia` (`asociarMetodologiaDocenteAMateria()`), y después, de ese subconjunto ya asociado a la `Materia`, reparte a cada `AsignaturaPrograma` concreta dentro de ella. El selector solo ofrece las `MetodologiaDocente` que cumplen las dos condiciones -- ya asociadas a la `Materia` y no asociadas aún a esta `AsignaturaPrograma` -- por la regla de consistencia del modelo de dominio: las MD de una `AsignaturaPrograma` deben ser subconjunto de las ya asociadas a su `Materia`.

**Sin `editarAsociacionX()` propio**: a diferencia de `MetodologiaMateria` (que sí tiene atributo propio, `descripcionPropia`), la asociación `AsignaturaPrograma`-`MetodologiaDocente` es agregación simple sin atributo -- no hay nada que editar aparte de la propia pertenencia. Cierre de catálogo (completa el trío pendiente desde L4) y de forma en la discussion [#33](https://github.com/mmasias/pyCelda/discussions/33). Sin `<<choice>>`: asignación libre, mismo patrón que `asociarResultadoAprendizajeAAsignaturaPrograma()`.

**Actor `Admin` (issue [#599](https://github.com/mmasias/pyCelda/issues/599))**: `Admin` gana esta transición como vía de corrección excepcional, con paridad completa respecto a `DirectorPrograma` -- no sustituye su flujo normal, lo complementa. Misma ficha y mismas reglas; su pantalla se dibuja en la variante `wireframe-admin`; es un self-loop de `ASIGNATURA_PROGRAMA_ABIERTO` también en [diagramaContextoAdmin.puml](/RUP/01-requisitos/01-actores-casos-uso/diagramaContextoAdmin.puml). Sin alcance por programa: `Admin` actúa sobre cualquier `AsignaturaPrograma`.

**Corrección de un dato de la memoria**: lo que este caso de uso cambia y la guía muestra -- la asociación de la metodología docente a la asignatura -- es contrato con ANECA (dato de la memoria verificada) y la guía lo lee en vivo. Cambiarlo es corregir un error de carga y llega a todas las guías que lo muestran, de todos los cursos, aprobadas incluidas. Antes de guardar, si el cambio alcanza alguna guía, el sistema abre una ventana con el aviso "Este dato pertenece a la memoria. Cambiarlo corrige 3 guías, 1 de ellas aprobada." -- con concordancia: "1 guía, que está aprobada", "2 de ellas aprobadas", "ninguna aprobada" -- y, debajo, "Ver las N guías", plegado, con la lista de guías afectadas (aprobadas primero) (wireframe común en [editarAsignaturaPrograma()](/RUP/01-requisitos/03-detalle-casos-uso/editarAsignaturaPrograma/README.md)); con **Guardar** se guarda, con **Cancelar** (o Escape) se vuelve al formulario sin guardar nada. Si N es 0, o si el guardado no cambia ningún dato que la guía muestre, se guarda sin aviso. Cada guía aprobada afectada recibe una fila en su historial como corrección del contrato, con el autor real, el dato y los valores anterior y nuevo (ver [consultarHistorialCambios()](/RUP/01-requisitos/03-detalle-casos-uso/consultarHistorialCambios/README.md)); la guía no cambia de estado.

## Notas de diseño y trazabilidad

- Issue [#893](https://github.com/mmasias/pyCelda/issues/893) (cierra [#219](https://github.com/mmasias/pyCelda/issues/219)): paso de confirmación con N y M y fila de historial `campo=correccion_contrato` en las guías aprobadas afectadas. El aviso es una ventana de confirmación propia, montada una sola vez en la aplicación ([#900](https://github.com/mmasias/pyCelda/issues/900)); cada guía de la lista enlaza a su ficha en pestaña nueva (Admin, que no tiene ficha de la guía, a su vista previa) para no perder el formulario; con Escape se cancela. Lo calcula la misma petición con `?simular=1`, que no escribe. Modelo: [Modelo del dominio](/RUP/00-modelo-del-dominio/README.md), entrada "Datos de la memoria".
- Wireframe alineado con la pantalla construida (#858): barra "Vista de Dirección · GII", título "Asociar metodología docente" con Cancelar en la cabecera, línea "Programa: GII -- ...", línea de la asignatura con materia y curso en romanos, y Asociar tras una línea separadora. Variante nueva `wireframe-sin-disponibles`: sin metodologías disponibles, la pantalla lo dice y el botón de la cabecera pasa a Volver.
- Wireframe alineado con la pantalla construida (#873): la variante `wireframe-admin` dibuja el formulario de Admin (desde la ficha de la asignatura de Admin): título "Asociar metodología docente" con Cancelar a la derecha, sin etiqueta de vista y **sin** la línea "Programa: ..." (la pantalla de Admin es propia y no la muestra), línea de la asignatura con materia y curso, selector, ayudas y Asociar. Sin metodologías disponibles, la pantalla de Admin es la variante `wireframe-sin-disponibles` sin etiqueta de vista ni línea "Programa: ..."; no se duplica.

## Referencias

- [Diagrama de contexto de DirectorPrograma](/RUP/01-requisitos/01-actores-casos-uso/diagramaContextoDirectorPrograma.puml) -- `ASIGNATURA_PROGRAMA_ABIERTO --> ASIGNATURA_PROGRAMA_ABIERTO : asociarMetodologiaDocenteAAsignaturaPrograma()`
- [actoresCasosUsoDirectorPrograma.puml](/RUP/01-requisitos/01-actores-casos-uso/actoresCasosUsoDirectorPrograma.puml) -- catálogo de casos de uso de `DirectorPrograma` sobre `AsignaturaPrograma`
- [Modelo del dominio](/RUP/00-modelo-del-dominio/modeloDominio.puml) -- `AsignaturaPrograma o-r- MetodologiaDocente`; README, cascada en dos pasos y regla de consistencia (subconjunto de la `Materia`)
- [Discussion #33](https://github.com/mmasias/pyCelda/discussions/33) -- cierre del catálogo (completa el trío pendiente desde L4, resuelto como par) y de la forma de este caso de uso
- [`asociarMetodologiaDocenteAMateria()`](/RUP/01-requisitos/03-detalle-casos-uso/asociarMetodologiaDocenteAMateria/README.md) -- primer escalón de la misma cascada
- [`desasociarMetodologiaDocenteAsignaturaPrograma()`](/RUP/01-requisitos/03-detalle-casos-uso/desasociarMetodologiaDocenteAsignaturaPrograma/README.md) -- caso de uso complementario (baja de la asociación)

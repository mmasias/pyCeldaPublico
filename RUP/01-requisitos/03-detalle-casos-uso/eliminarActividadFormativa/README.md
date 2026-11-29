<div align=right>

<sub>[Modelo del dominio](/RUP/00-modelo-del-dominio/README.md) / [Actores y casos de uso](/RUP/01-requisitos/01-actores-casos-uso/README.md) / [**Detalle**](/RUP/01-requisitos/03-detalle-casos-uso/README.md) / [Análisis](/RUP/02-analisis/casos-uso/eliminarActividadFormativa/README.md) / [Diseño](/RUP/03-diseño/casos-uso/eliminarActividadFormativa/README.md) / [Mockups navegables](/docs/PROPUESTA_WIREFRAME/README.md)</sub><br><sub>Subconjunto público de [pyCelda](https://github.com/mmasias/pyCelda) -- incluye modelo de dominio, requisitos, análisis y diseño completos; desarrollo solo para 5 casos de uso elegidos como ejemplo. Sin dashboard de seguimiento.</sub>

</div>

# pyCelda > eliminarActividadFormativa()

> |[🏠️](/README.md)|[DdC](/images/RUP/01-requisitos/01-actores-casos-uso/diagramaContextoDirectorPrograma.svg)|**Detalle**|[Análisis](/RUP/02-analisis/casos-uso/eliminarActividadFormativa/README.md)|[Diseño](/RUP/03-diseño/casos-uso/eliminarActividadFormativa/README.md)|Desarrollo|Pruebas|
> |-|-|-|-|-|-|-|

<div align=center>

|![](/images/RUP/01-requisitos/03-detalle-casos-uso/eliminarActividadFormativa/especificacion.svg)|
|-|
|<div align=right><sup>Código fuente: [especificacion.puml](especificacion.puml)</sup></div>|

</div>

<div align=center>

|Bloqueada (en uso)|Confirmación (sin uso)|
|:-:|:-:|
|![](/images/RUP/01-requisitos/03-detalle-casos-uso/eliminarActividadFormativa/wireframe-bloqueada.svg)|![](/images/RUP/01-requisitos/03-detalle-casos-uso/eliminarActividadFormativa/wireframe-confirmacion.svg)|
||<div align=right><sup>Código fuente: [wireframes.puml](wireframes.puml)</sup></div>|

</div>

## Información del caso de uso

<div align=center>

|Atributo|Valor|
|-|-|
|**Actor**|`Admin`, `DirectorPrograma`|
|**Objetivo**|Eliminar una `ActividadFormativa` del catálogo de un `Programa`, siempre que ninguna `Materia` ni `AsignaturaPrograma` del programa tenga horas repartidas en ella|
|**Tipo**|Primario, esencial|
|**Nivel**|Objetivo de usuario|

</div>

Borrado físico bloqueado relacionalmente (issue [#772](https://github.com/mmasias/pyCelda/issues/772)). Una `ActividadFormativa` está **en uso** cuando alguna `Materia` del programa, o alguna de sus `AsignaturaPrograma`, tiene **horas > 0** en ella. Las filas a 0 son autopoblado (toda `Materia`/`AsignaturaPrograma` tiene una por cada actividad del catálogo de su `Programa`) y no cuentan como uso: si contaran, ninguna actividad sería nunca eliminable. Al eliminar, esas filas a 0 se retiran con ella.

A diferencia de [`eliminarCompetencia()`](../eliminarCompetencia/README.md), el bloqueo no sale de una consulta de asignaciones de la ficha (no tiene distribución, ver [`abrirActividadFormativa()`](../abrirActividadFormativa/README.md)), sino de la consulta previa de la corrección de la memoria (#900): al abrir la pantalla, si la actividad tiene horas en alguna materia o asignatura, se presenta ya bloqueada, con el mensaje del sistema que nombra las `Materia` afectadas (también cuando las horas están en una de sus `AsignaturaPrograma`). Desbloqueo: poner a 0 las horas en esas materias y en sus asignaturas.

**Corrección de un dato de la memoria** ([#900](https://github.com/mmasias/pyCelda/issues/900), punto 1): la actividad a 0 sale en la tabla de actividades formativas de las guías (los ceros se muestran), así que la baja quita una fila de todas las guías que la pintaban, de todos los cursos, aprobadas incluidas. Si no está bloqueada y alguna guía la muestra, la propia pantalla de confirmación lleva el aviso (como en desasociar, #900 punto 3; sin ventana aparte) "Este dato pertenece a la memoria. Cambiarlo corrige 3 guías, 1 de ellas aprobada." -- con concordancia: "1 guía, que está aprobada", "2 de ellas aprobadas", "ninguna aprobada" -- y, debajo, "Ver las N guías", plegado, con la lista de guías afectadas (wireframe común en [editarAsignaturaPrograma()](/RUP/01-requisitos/03-detalle-casos-uso/editarAsignaturaPrograma/README.md)); **Confirmar eliminación** elimina y **Cancelar** vuelve sin cambiar nada. Si N es 0, no hay aviso. Cada guía aprobada afectada recibe una fila en su historial como corrección del contrato (ver [consultarHistorialCambios()](/RUP/01-requisitos/03-detalle-casos-uso/consultarHistorialCambios/README.md)); la guía no cambia de estado.

**Histórico**: hasta #772 el catálogo era de la `Universidad` y el caso de uso era solo de `Admin`; la regla de bloqueo (horas > 0) es la misma desde #655.

Códigos y nombres de los wireframes ilustrativos.

## Notas de diseño y trazabilidad

- [#900](https://github.com/mmasias/pyCelda/issues/900), punto 1: la baja usa la misma consulta previa (`DELETE ...?simular=1`, después de la guarda de "en uso", así que una actividad bloqueada da el 409 al abrir la pantalla). Como en desasociar, el aviso va dentro de la pantalla de confirmación, sin ventana aparte (ajuste de la revisión de #900). Fila de historial "Baja del catálogo · <nombre>", de "0 horas" a vacío.

- Wireframe alineado con la pantalla construida (#858): en las dos variantes, etiqueta de vista, título "Eliminar actividad formativa" con su salida a la derecha ("Cancelar" antes de confirmar, "Volver" tras el bloqueo) y línea "Programa: GII -- Grado en Ingeniería Informática"; "Confirmar eliminación" queda solo al pie. El mensaje de bloqueo es el literal del sistema (incluye el nombre de clase `ActividadFormativa`). Flujo sin cambios. La etiqueta "Vista de Dirección · GII" se dibuja con sigla aunque la pantalla no la registre hoy (no pasa `siglaPrograma` a `CabeceraPagina`).
- Wireframe alineado con la pantalla construida (#873): la variante `wireframe-admin` dibuja la confirmación normal en Admin: título "Eliminar actividad formativa" con Cancelar a la derecha, sin etiqueta de vista (el resto, igual que la de `DirectorPrograma`). La pantalla bloqueada de Admin solo difiere de la del director en la etiqueta de vista; no se duplica.

## Referencias

- [Diagrama de contexto de DirectorPrograma](/RUP/01-requisitos/01-actores-casos-uso/diagramaContextoDirectorPrograma.puml) -- `ACTIVIDADES_FORMATIVAS_ABIERTO --> ACTIVIDADES_FORMATIVAS_ABIERTO : eliminarActividadFormativa()`
- [Diagrama de contexto de Admin](/RUP/01-requisitos/01-actores-casos-uso/diagramaContextoAdmin.puml) -- `ACTIVIDADES_FORMATIVAS_ABIERTO --> ACTIVIDADES_FORMATIVAS_ABIERTO : eliminarActividadFormativa()` (misma pantalla conceptual, rutas `/admin/...`)
- [Modelo del dominio](/RUP/00-modelo-del-dominio/modeloDominio.puml) -- `ActividadFormativaMateria{horas, porcentajePresencialidad}`, `ActividadFormativaAsignaturaPrograma{horas}` (origen de la regla de bloqueo); [README del modelo del dominio](/RUP/00-modelo-del-dominio/README.md), entrada `ActividadFormativa`
- Issue [#772](https://github.com/mmasias/pyCelda/issues/772)

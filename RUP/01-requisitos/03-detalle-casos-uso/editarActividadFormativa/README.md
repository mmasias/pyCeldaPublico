<div align=right>

<sub>[Modelo del dominio](/RUP/00-modelo-del-dominio/README.md) / [Actores y casos de uso](/RUP/01-requisitos/01-actores-casos-uso/README.md) / [**Detalle**](/RUP/01-requisitos/03-detalle-casos-uso/README.md) / [Análisis](/RUP/02-analisis/casos-uso/editarActividadFormativa/README.md) / [Diseño](/RUP/03-diseño/casos-uso/editarActividadFormativa/README.md) / [Mockups navegables](/docs/PROPUESTA_WIREFRAME/README.md)</sub><br><sub>Subconjunto público de [pyCelda](https://github.com/mmasias/pyCelda) -- incluye modelo de dominio, requisitos, análisis y diseño completos; desarrollo solo para 5 casos de uso elegidos como ejemplo. Sin dashboard de seguimiento.</sub>

</div>

# pyCelda > editarActividadFormativa()

> |[🏠️](/README.md)|[DdC](/images/RUP/01-requisitos/01-actores-casos-uso/diagramaContextoDirectorPrograma.svg)|**Detalle**|[Análisis](/RUP/02-analisis/casos-uso/editarActividadFormativa/README.md)|[Diseño](/RUP/03-diseño/casos-uso/editarActividadFormativa/README.md)|Desarrollo|Pruebas|
> |-|-|-|-|-|-|-|

<div align=center>

|![](/images/RUP/01-requisitos/03-detalle-casos-uso/editarActividadFormativa/especificacion.svg)|
|-|
|<div align=right><sup>Código fuente: [especificacion.puml](especificacion.puml)</sup></div>|

</div>

<div align=center>

|![](/images/RUP/01-requisitos/03-detalle-casos-uso/editarActividadFormativa/wireframe.svg)|
|-|
|<div align=right><sup>Código fuente: [wireframes.puml](wireframes.puml)</sup></div>|

</div>

## Información del caso de uso

<div align=center>

|Atributo|Valor|
|-|-|
|**Actor**|`Admin`, `DirectorPrograma`|
|**Objetivo**|Modificar el código o el nombre de una `ActividadFormativa` del catálogo de un `Programa`|
|**Tipo**|Primario, esencial|
|**Nivel**|Objetivo de usuario|

</div>

Mismo formulario que [`crearActividadFormativa()`](../crearActividadFormativa/README.md), con los datos actuales y el mismo `<<choice>>` de código repetido dentro del `Programa` (excluida la propia actividad), como [`editarCompetencia()`](../editarCompetencia/README.md) (issue [#772](https://github.com/mmasias/pyCelda/issues/772)). El `codigo` es editable: el catálogo reproduce el de la memoria del programa y corregir un código mal transcrito es un caso real. La actividad no cambia de `Programa`. Editar no toca las horas ni la presencialidad repartidas: las filas de cada `Materia` y `AsignaturaPrograma` apuntan a la actividad, no a su código.

**Histórico**: hasta #772 el `codigo` no era editable una vez creada la actividad y no había `<<choice>>`; el catálogo era de la `Universidad`, solo para `Admin`.

**Corrección de un dato de la memoria**: lo que este caso de uso cambia y la guía muestra -- nombre de la actividad formativa, en las guías de las asignaturas que la tienen en su tabla de horas (el código no sale en la guía y no avisa) -- es contrato con ANECA (dato de la memoria verificada) y la guía lo lee en vivo. Cambiarlo es corregir un error de carga y llega a todas las guías que lo muestran, de todos los cursos, aprobadas incluidas. Antes de guardar, si el cambio alcanza alguna guía, el sistema abre una ventana con el aviso "Este dato pertenece a la memoria. Cambiarlo corrige 3 guías, 1 de ellas aprobada." -- con concordancia: "1 guía, que está aprobada", "2 de ellas aprobadas", "ninguna aprobada" -- y, debajo, "Ver las N guías", plegado, con la lista de guías afectadas (aprobadas primero) (wireframe común en [editarAsignaturaPrograma()](/RUP/01-requisitos/03-detalle-casos-uso/editarAsignaturaPrograma/README.md)); con **Guardar** se guarda, con **Cancelar** (o Escape) se vuelve al formulario sin guardar nada. Si N es 0, o si el guardado no cambia ningún dato que la guía muestre, se guarda sin aviso. Cada guía aprobada afectada recibe una fila en su historial como corrección del contrato, con el autor real, el dato y los valores anterior y nuevo (ver [consultarHistorialCambios()](/RUP/01-requisitos/03-detalle-casos-uso/consultarHistorialCambios/README.md)); la guía no cambia de estado.

## Notas de diseño y trazabilidad

- Issue [#893](https://github.com/mmasias/pyCelda/issues/893) (cierra [#219](https://github.com/mmasias/pyCelda/issues/219)): paso de confirmación con N y M y fila de historial `campo=correccion_contrato` en las guías aprobadas afectadas. El aviso es una ventana de confirmación propia, montada una sola vez en la aplicación ([#900](https://github.com/mmasias/pyCelda/issues/900)); cada guía de la lista enlaza a su ficha en pestaña nueva (Admin, que no tiene ficha de la guía, a su vista previa) para no perder el formulario; con Escape se cancela. Lo calcula la misma petición con `?simular=1`, que no escribe. Modelo: [Modelo del dominio](/RUP/00-modelo-del-dominio/README.md), entrada "Datos de la memoria".
- Wireframe alineado con la pantalla construida (#858): etiqueta de vista, título "Editar actividad formativa", línea "Programa: GII -- Grado en Ingeniería Informática" y código en la misma línea que su etiqueta. La etiqueta "Vista de Dirección · GII" se dibuja con sigla aunque la pantalla no la registre hoy (no pasa `siglaPrograma` a `CabeceraPagina`).
- Wireframe alineado con la pantalla construida (#873): la variante `wireframe-admin` dibuja el formulario de Admin: título "Editar actividad formativa" sin accesos globales, sin etiqueta de vista (el resto, igual que la de `DirectorPrograma`).

## Referencias

- [Diagrama de contexto de DirectorPrograma](/RUP/01-requisitos/01-actores-casos-uso/diagramaContextoDirectorPrograma.puml) -- `ACTIVIDAD_FORMATIVA_ABIERTO --> ACTIVIDAD_FORMATIVA_ABIERTO : editarActividadFormativa()`
- [Diagrama de contexto de Admin](/RUP/01-requisitos/01-actores-casos-uso/diagramaContextoAdmin.puml) -- `ACTIVIDAD_FORMATIVA_ABIERTO --> ACTIVIDAD_FORMATIVA_ABIERTO : editarActividadFormativa()` (misma pantalla conceptual, rutas `/admin/...`)
- [Modelo del dominio](/RUP/00-modelo-del-dominio/modeloDominio.puml) -- `Programa *-- ActividadFormativa`, unicidad de `codigo` en el `Programa`
- [`editarCompetencia()`](../editarCompetencia/README.md) -- patrón de origen

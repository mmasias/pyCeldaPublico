# Manual de usuario -- Director de Programa

pyCelda gestiona el catálogo académico del programa (materias, asignaturas, resultados de aprendizaje, competencias) y el ciclo de revisión de las guías docentes de sus asignaturas.

## Qué permite hacer

- Consultar los programas a cargo y el estado de sus guías docentes.
- En las materias del programa:
  - Asociar y desasociar metodologías docentes, resultados de aprendizaje y competencias.
  - Editar las horas y la presencialidad de sus actividades formativas.
  - Crear, editar o eliminar sus sistemas de evaluación.
- En las asignaturas de programa:
  - Editar sus datos propios y requisitos previos.
  - Asociar y desasociar metodologías docentes, resultados de aprendizaje y competencias.
  - Editar el reparto de horas de sus actividades formativas.
- Gestionar los catálogos del programa (resultados de aprendizaje, competencias, metodologías docentes y actividades formativas): crear, editar y eliminar.
- Ver el módulo de cada materia: la lista de materias se agrupa por módulo cuando alguna lo tiene (los módulos los gestiona Admin).
- En las guías docentes del programa:
  - Aprobar, rechazar, escalar directamente a aprobada, y revocar una aprobación.
  - Aceptar o denegar las solicitudes de reapertura de guías aprobadas que envía el profesorado.
  - Como corrección excepcional, editar una guía: temario, instrumentos de evaluación, plantilla del texto de convocatorias, bibliografía y planificación docente.

Todas las pantallas del modo académico (Director y Profesor) se reconocen por una **barra naranja** fija en el borde superior de la ventana. Dentro de un programa, una franja de pestañas en dos filas (arriba [**📋 Vista general**](entrarYVerLosProgramas.md#la-vista-general) y [**📄 Guías**](revisarYAprobarGuias.md#qué-muestra); debajo [**📚 Materias**](gestionarMaterias.md#qué-muestra), [**🎯 Resultados de aprendizaje**](resultadosDeAprendizaje.md#qué-muestra), [**🧭 Competencias**](competencias.md#qué-muestra), [**🧩 Metodologías**](metodologiasDelPrograma.md#qué-muestra), [**🏋️ Actividades formativas**](metodologiasDelPrograma.md#qué-muestra-1) y [**📘 Asignaturas**](gestionarAsignaturasDePrograma.md#qué-muestra)) marca siempre en qué sección se está; el capítulo [Entrar y ver los programas](entrarYVerLosProgramas.md) explica cómo moverse.

Los formularios (crear, editar, eliminar, asociar y desasociar en materias, asignaturas y catálogos del programa, rechazar o revocar la aprobación de una guía, y denegar una solicitud de reapertura) no llevan la franja de pestañas: bajo su título, la línea **Programa: GII -- Grado en ...** indica en qué programa se está. Los formularios dentro de una guía muestran además la asignatura.

Si la cuenta también tiene alguna asignatura asignada como profesor (la imparta o sea su responsable), la gestión de esa guía propia (redactar el temario, la evaluación, la bibliografía y la planificación docente) se explica en el [manual de Profesor](../profesor/README.md), no en este.

Para el mapa completo de qué depende de qué y quién gestiona cada bloque del sistema, ver [Cómo se organiza pyCelda en conjunto](../estructuraDelSistema.md).

Las imágenes de cada capítulo no son capturas reales: son los esquemas de diseño de cada pantalla; los datos son de ejemplo y el aspecto real cambia. Debajo de cada una, un enlace abre esa pantalla en el prototipo navegable.

## Datos de la memoria: el aviso al guardar

Los datos de la asignatura que salen en la guía (nombre, carácter, ECTS, curso, idioma, requisitos previos), sus resultados de aprendizaje y metodologías, las horas de sus actividades formativas, el catálogo de actividades formativas del programa (dar una de alta o de baja también cambia la tabla de horas de las guías), la presencialidad de la materia y los sistemas de evaluación forman parte de la **memoria** verificada del programa: son el contrato con ANECA y las guías los muestran tal como están en cada momento.

La memoria no cambia de un curso a otro, así que editar uno de esos datos solo sirve para **corregir un error de carga**. La corrección llega a todas las guías que muestran ese dato: también a las aprobadas y a las de cursos ya cerrados. Por eso, antes de guardar, si el cambio alcanza alguna guía se abre una ventana con este aviso:

> Este dato pertenece a la memoria. Cambiarlo corrige 3 guías, 1 de ellas aprobada.

El número cuenta las guías que muestran el dato, de todos los cursos, y dice cuántas de ellas están aprobadas ("corrige 1 guía, que está aprobada", "corrige 4 guías, 2 de ellas aprobadas", "corrige 2 guías, ninguna aprobada"). Debajo, **Ver las N guías** (o **Ver la guía**, si es una) despliega la lista de esas guías (las aprobadas primero), con su asignatura, su curso académico y su estado; cada una se abre en una pestaña nueva, así que el formulario sigue como estaba. Con **Guardar** se guarda; con **Cancelar** (o la tecla Escape) se vuelve al formulario sin guardar nada. Si ninguna guía muestra el dato (o lo guardado no cambia nada de lo que se ve en la guía), se guarda sin aviso.

Dos casos lo muestran de otra forma: al **importar las horas de otra asignatura**, la misma ventana avisa primero de que se reemplazan todas las horas y después de las guías que corrige; y al **desasociar un resultado de aprendizaje o una metodología**, el aviso aparece en la propia pantalla de confirmación de la desasociación, sin ventana aparte.

Las guías no cambian de estado: una guía aprobada sigue aprobada, ya con el dato corregido, y su historial registra la corrección a nombre de quien la hizo, con el valor anterior y el nuevo.

Si lo que hay que cambiar no es un error de carga sino la memoria misma (una modificación aprobada del plan de estudios), no se edita: será una versión nueva del programa, que esta versión de pyCelda todavía no gestiona.

## Índice

1. [Entrar y ver los programas](entrarYVerLosProgramas.md)
2. [Gestionar materias](gestionarMaterias.md)
3. [Gestionar asignaturas de programa](gestionarAsignaturasDePrograma.md)
4. [Resultados de aprendizaje](resultadosDeAprendizaje.md)
5. [Competencias](competencias.md)
6. [Metodologías docentes y actividades formativas](metodologiasDelPrograma.md)
7. [Revisar y aprobar guías](revisarYAprobarGuias.md)

## Estados de una guía en CELDA

<div align=center>

|![](/images/RUP/00-modelo-del-dominio/estados-entidades/guia.svg)
|-
|

</div>

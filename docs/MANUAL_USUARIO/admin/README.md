# Manual de usuario -- Admin

pyCelda gestiona el catálogo académico de la institución (universidades, facultades, programas, módulos, asignaturas, materias, sistemas de evaluación, competencias), el profesorado y el seguimiento del estado de las guías docentes.

## Qué permite hacer

- En la estructura académica:
  - Crear universidades y facultades.
  - En cada programa: crear, editar el nombre, dar de baja (desde [**Editar**](estructuraAcademica.md#dar-de-baja-un-programa)), nombrar directores y gestionar sus catálogos de metodologías docentes, actividades formativas, resultados de aprendizaje y competencias, y sus módulos.
- Gestionar el catálogo institucional de asignaturas: crear, editar, dar de baja.
- En las materias de un programa:
  - Crearlas y asignarles su módulo.
  - Asociar o quitar resultados de aprendizaje, competencias y metodologías docentes.
  - Editar las horas y la presencialidad de sus actividades formativas.
  - Crear, editar o eliminar sus sistemas de evaluación.
- En las asignaturas de un programa:
  - Crear, editar y dar de baja.
  - Editar sus resultados de aprendizaje, competencias, metodologías y las horas de sus actividades formativas.
  - Asignar o desasignar profesorado, y marcar quién es responsable y quién imparte.
- Gestionar el profesorado: crear, editar, dar de baja, y nombrar o quitar director de programa.
- Consultar el estado de las guías docentes de un programa, previsualizarlas y descargar su PDF.
- Gestionar las copias de seguridad de la base de datos: hacer una copia a demanda, comprobar su salud y restaurar una.
- Gestionar los cursos académicos: crear, corregir sus fechas, activar un curso y fijar el semestre activo.
- Consultar la auditoría: el historial de cambios de las guías, con filtro por curso académico y por autor, y los últimos intentos de inicio de sesión de profesores y directores.

La generación masiva de guías en PDF no está disponible en esta versión.

Todas las pantallas de Admin se reconocen por una **barra azul** fija en el borde superior de la ventana.

Para el mapa completo de qué depende de qué y quién gestiona cada bloque del sistema, ver [Cómo se organiza pyCelda en conjunto](../estructuraDelSistema.md).

Las imágenes de cada capítulo no son capturas reales: son los esquemas de diseño de cada pantalla; los datos son de ejemplo y el aspecto real cambia. Debajo de cada una, un enlace abre esa pantalla en el prototipo navegable.

## Datos de la memoria: el aviso al guardar

Los datos de la asignatura que salen en la guía (nombre, carácter, ECTS, curso, idioma, requisitos previos), sus resultados de aprendizaje y metodologías, las horas de sus actividades formativas, el catálogo de actividades formativas del programa (dar una de alta o de baja también cambia la tabla de horas de las guías), la materia de la asignatura, la presencialidad de la materia, los sistemas de evaluación y los nombres de la titulación y del centro forman parte de la **memoria** verificada del programa: son el contrato con ANECA y las guías los muestran tal como están en cada momento.

La memoria no cambia de un curso a otro, así que editar uno de esos datos solo sirve para **corregir un error de carga**. La corrección llega a todas las guías que muestran ese dato: también a las aprobadas y a las de cursos ya cerrados. Por eso, antes de guardar, si el cambio alcanza alguna guía se abre una ventana con este aviso:

> Este dato pertenece a la memoria. Cambiarlo corrige 3 guías, 1 de ellas aprobada.

El número cuenta las guías que muestran el dato, de todos los cursos, y dice cuántas de ellas están aprobadas ("corrige 1 guía, que está aprobada", "corrige 4 guías, 2 de ellas aprobadas", "corrige 2 guías, ninguna aprobada"). Debajo, **Ver las N guías** (o **Ver la guía**, si es una) despliega la lista de esas guías (las aprobadas primero), con su asignatura, su curso académico y su estado; cada una abre su vista previa en una pestaña nueva, así que el formulario sigue como estaba. Con **Guardar** se guarda; con **Cancelar** (o la tecla Escape) se vuelve al formulario sin guardar nada. Si ninguna guía muestra el dato (o lo guardado no cambia nada de lo que se ve en la guía), se guarda sin aviso.

Al **desasociar un resultado de aprendizaje o una metodología** de una asignatura, el aviso aparece en la propia pantalla de confirmación de la desasociación, sin ventana aparte.

Las guías no cambian de estado: una guía aprobada sigue aprobada, ya con el dato corregido, y su historial registra la corrección a nombre de quien la hizo, con el valor anterior y el nuevo.

Si lo que hay que cambiar no es un error de carga sino la memoria misma (una modificación aprobada del plan de estudios), no se edita: será una versión nueva del programa, que esta versión de pyCelda todavía no gestiona.

## Índice

1. [Entrar y el panel de administración](entrarYElPanel.md)
2. [Estructura académica](estructuraAcademica.md)
3. [Catálogo de asignaturas](catalogoDeAsignaturasYMetodologias.md)
4. [Materias y sistemas de evaluación](materiasYSistemasDeEvaluacion.md)
5. [Asignaturas de programa y profesorado](asignaturasDeProgramaYProfesorado.md)
6. [Profesores](profesores.md)
7. [Seguimiento de guías](seguimientoDeGuias.md)
8. [Copias de seguridad](copiasDeSeguridad.md)
9. [Cursos académicos](cursosAcademicos.md)
10. [Auditoría](auditoria.md)

## Estados de una guía en CELDA

<div align=center>

|![](/images/RUP/00-modelo-del-dominio/estados-entidades/guia.svg)
|-
|

</div>

<div align=right>

<sub>[Manual de Admin](README.md)</sub>

</div>

# Profesores

## Qué es

El alta, edición y baja del profesorado, y el nombramiento o cese de directores de programa.

## Cómo llegar

<div align=center>

|![](/images/RUP/01-requisitos/03-detalle-casos-uso/abrirProfesores/wireframe.svg)
|:-:
<sub>[Ver la pantalla en el prototipo navegable](/docs/PROPUESTA_WIREFRAME/admin/abrirProfesores.md)</sub>

</div>

Pulsar **Profesores** en el panel de administración. Aparece una tabla con cada profesor (su nombre o, si aún no lo tiene registrado, su email), el número de asignaturas de programa que tiene asignadas, y los botones [**Abrir**](profesores.md#detalle-de-un-profesor) y [**🗑️**](profesores.md#dar-de-baja-un-profesor) (Eliminar).

## Crear un profesor

<div align=center>

|![](/images/RUP/01-requisitos/03-detalle-casos-uso/crearProfesor/wireframe.svg)
|:-:
<sub>[Ver la pantalla en el prototipo navegable](/docs/PROPUESTA_WIREFRAME/admin/crearProfesor.md)</sub>

</div>

1. Pulsar **➕ Crear profesor**.
2. Rellenar **Nombre** y **Email**.
3. Pulsar **Crear**.

El email tiene que ser de uno de los dominios de correo de la universidad del profesor (ver [Estructura académica](estructuraAcademica.md)); si no, la pantalla muestra "Error: El email ... no es de un dominio de ... (dominios admitidos: ...)" y no se crea. Quien imparte en dos universidades tiene una ficha en cada una, con el correo de cada universidad. El email tiene que ser una sola dirección, sin espacios: si lleva dos direcciones o algún espacio, la pantalla muestra "Error: El email '...' no tiene exactamente una @ ..." o "Error: El email '...' lleva espacios ..." y no se crea.

## Editar un profesor

<div align=center>

|![](/images/RUP/01-requisitos/03-detalle-casos-uso/editarProfesor/wireframe.svg)
|:-:
<sub>[Ver la pantalla en el prototipo navegable](/docs/PROPUESTA_WIREFRAME/admin/editarProfesor.md)</sub>

</div>

Pulsar **Editar** en su detalle. **Nombre** y **Email** son ambos editables. Al guardar se comprueba que el email sea de un dominio de la universidad del profesor, como al crearlo: un profesor con el email mal escrito (o con dos direcciones en el campo) no se puede guardar sin corregírselo.

## Detalle de un profesor

<div align=center>

|![](/images/RUP/01-requisitos/03-detalle-casos-uso/abrirProfesor/wireframe.svg)
|:-:
<sub>[Ver la pantalla en el prototipo navegable](/docs/PROPUESTA_WIREFRAME/admin/abrirProfesor.md)</sub>

</div>

Muestra las **Asignaturas asignadas** (asignatura y programa de cada una) y los **Programas que dirige**, con el botón [**➖**](#quitar-un-director) (Quitar) en cada uno para cesarlo como director.

### Nombrar director de programa

<div align=center>

|![](/images/RUP/01-requisitos/03-detalle-casos-uso/definirDirectorPrograma/wireframe.svg)
|:-:
<sub>[Ver la pantalla en el prototipo navegable](/docs/PROPUESTA_WIREFRAME/admin/definirDirectorPrograma.md)</sub>

</div>

1. Pulsar **👑 Nombrar director de programa**.
2. Elegir el programa en la lista -- solo aparecen los programas de la universidad del profesor que todavía no dirige.
3. Pulsar **Nombrar**.

Si ya dirige todos los programas de su universidad, la pantalla lo indica y solo ofrece volver atrás.

Un profesor no puede ser director de un programa de otra universidad: si se intenta, la pantalla muestra "Error: El Profesor pertenece a otra Universidad -- no se puede nombrar director de este Programa" y no se nombra. Tampoco se puede nombrar director de un programa que no tiene facultad ("Error: El Programa no tiene Facultad -- no se puede saber a qué Universidad pertenece").

### Quitar un director

<div align=center>

|![](/images/RUP/01-requisitos/03-detalle-casos-uso/quitarDirectorPrograma/wireframe-confirmacion.svg)
|:-:
<sub>[Ver la pantalla en el prototipo navegable](/docs/PROPUESTA_WIREFRAME/admin/quitarDirectorPrograma.md)</sub>

</div>

1. Pulsar **➖** (Quitar) en la fila del programa, en **Programas que dirige** del detalle del profesor, o en la del director, en la sección **Directores** de la ficha del programa ([Estructura académica](estructuraAcademica.md)).
2. La pantalla muestra el profesor y el programa, y avisa de que dejará de ver ese programa en "Mis programas" y de revisar sus guías.
3. Pulsar **➖ Confirmar**, o **Cancelar** para no hacer nada.

En los dos casos se vuelve a la pantalla desde la que se pulsó **➖**.

Un programa no puede quedarse sin director: si el profesor es su único director, la pantalla lo indica, no ofrece confirmar y solo permite volver. Hace falta nombrar antes a otro director del programa.

## Dar de baja un profesor

<div align=center>

|![](/images/RUP/01-requisitos/03-detalle-casos-uso/eliminarProfesor/wireframe-confirmacion.svg)
|:-:
<sub>[Ver la pantalla en el prototipo navegable](/docs/PROPUESTA_WIREFRAME/admin/eliminarProfesor.md)</sub>

</div>

Pulsar **🗑️** (Eliminar) y confirmar en **Confirmar eliminación**. Si el profesor tiene asignaturas de programa asignadas o dirige algún programa, la baja queda bloqueada y la pantalla lo indica -- hace falta desasignarlo de esas asignaturas y cesarlo como director antes de eliminarlo.

---

<div align=center>

| [Asignaturas de programa y profesorado](asignaturasDeProgramaYProfesorado.md) | [Índice](README.md) | [Seguimiento de guías](seguimientoDeGuias.md) |
|---|:-:|---|

</div>

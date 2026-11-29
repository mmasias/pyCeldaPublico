<div align=right>

<sub>[Manual de Profesor](README.md)</sub>

</div>

# Enviar, previsualizar y descargar

## Enviar la guía a revisión

<div align=center>

|![](/images/RUP/01-requisitos/03-detalle-casos-uso/enviarGuiaARevision/wireframe-exito.svg)
|:-:
<sub>[Ver la pantalla en el prototipo navegable](/docs/PROPUESTA_WIREFRAME/profesor/enviarGuiaARevision.md)</sub>

</div>

Cuando el temario, la evaluación, la bibliografía y la planificación docente están listos, corresponde pulsar **📤 Enviar a revisión**, en la propia guía. La guía pasa a estado **En revisión**, la pantalla vuelve a **Inicio**, donde la guía ya aparece **En revisión** en la lista, y queda a la espera de que el director de programa la apruebe o la rechace. No hay pantalla de confirmación intermedia. El envío queda en el historial de la guía.

Mientras está **En revisión**, la guía no se puede editar. Si hace falta cambiar algo, [**↩️ Retirar de revisión**](redactarLaGuia.md#retirar-la-guía-de-revisión) la devuelve a **Borrador**; después hay que enviarla otra vez. Solo se puede enviar una guía en **Borrador** o **Rechazada** de un curso académico abierto.

El envío no incluye el texto del temario que no se haya guardado: si lo hay, antes de enviar pyCelda pregunta "Tienes cambios sin guardar en el contenido. ¿Salir sin guardarlos?". Para no perderlo, cancelar, pulsar [**💾 Guardar borrador**](redactarLaGuia.md#editar-y-guardar-el-temario) y enviar después.

<div align=center>

![](/images/RUP/01-requisitos/03-detalle-casos-uso/enviarGuiaARevision/wireframe-error-planificacion.svg)

</div>

Antes del envío se comprueban cuatro cosas, en este orden. Si alguna falla, la guía no se envía y no se cambia de pantalla: en la propia guía, sobre los botones, aparece en rojo "Error:" seguido del motivo (solo el de la primera comprobación que falla):

- **Todo guardado**. Si hay instrumentos de evaluación, referencias o sesiones creados y todavía sin confirmar, aparece el aviso "Hay items sin guardar -- guarda el borrador primero". Corresponde pulsar **💾 Guardar borrador** antes de reintentar.
- **Evaluación completa**. La suma de las ponderaciones de evaluación tiene que llegar exactamente al 100%, y cada sistema de evaluación tiene que quedarse dentro de su rango permitido. Si no es así, aparece un mensaje como "Falta asignar 10% en SE2 Pruebas prácticas finales (mínimo 10%, asignado 0%)" o "Sobra 5% en SE3 Actividades de evaluación continua y formativa (máximo 60%, asignado 65%)", que nombra el sistema con el código y la denominación de la memoria del título e indica exactamente dónde está el desajuste; o, si todavía no se ha creado ningún instrumento, el mensaje más genérico "Rango por sistema de evaluación o suma total incorrectos". Ver el capítulo [Ponderaciones de evaluación](ponderacionesDeEvaluacion.md) para corregirlo.
- **Planificación docente completa**. Es necesario alcanzar el mínimo de sesiones exigido para la asignatura. Si no se llega, aparece "Planificación docente incompleta: 12 de 25 sesiones" (con los números reales). Ver el capítulo [Planificación docente y cronograma](planificacionDocenteYCronograma.md) para añadir las que falten.
- **Convocatoria extraordinaria concretada**. Con la plantilla de asignatura normal o de prácticas de laboratorio, el texto de convocatorias necesita el instrumento y el porcentaje recuperable de la convocatoria extraordinaria. Si falta alguno, aparece "Convocatoria extraordinaria sin concretar: falta el instrumento y el porcentaje recuperable" (o solo el que falte). Se completan en **Texto de convocatorias**, al final de la pantalla de evaluación (ver [Ponderaciones de evaluación](ponderacionesDeEvaluacion.md)).

## Previsualizar el documento oficial

<div align=center>

|![](/images/RUP/01-requisitos/03-detalle-casos-uso/previsualizarGuia/wireframe-borrador.svg)
|:-:
<sub>[Ver la pantalla en el prototipo navegable](/docs/PROPUESTA_WIREFRAME/profesor/previsualizarGuia.md)</sub>

</div>

Mientras la guía no está **Aprobada**, **👁️ Previsualizar** muestra el documento tal y como se generaría oficialmente, en una pestaña nueva del navegador, cruzado en diagonal por la marca "BORRADOR - NO OFICIAL" y con un aviso arriba que indica el estado de la guía: es un borrador, no la versión oficial. Con la guía aprobada este botón no aparece: su lugar lo ocupa [**⬇️ Descargar PDF**](enviarPrevisualizarYDescargar.md#descargar-el-pdf).

## Descargar el PDF

<div align=center>

|![](/images/RUP/01-requisitos/03-detalle-casos-uso/descargarGuiaPDF/wireframe.svg)
|:-:
<sub>[Ver la pantalla en el prototipo navegable](/docs/PROPUESTA_WIREFRAME/profesor/descargarGuiaPDF.md)</sub>

</div>

El botón **⬇️ Descargar PDF** solo aparece mientras la guía está **Aprobada**. Al pulsarlo, el navegador descarga el documento oficial con el nombre `guia-<número>.pdf`.

El PDF se genera en el momento a partir de la guía. pyCelda no guarda una copia de cada versión aprobada: solo hay PDF oficial mientras la guía está **Aprobada**. Si el director revoca la aprobación, el botón desaparece hasta la siguiente aprobación (y la descarga se rechaza aunque la guía haya estado aprobada antes); mientras tanto, la guía se consulta con **👁️ Previsualizar**. Conviene descargar el PDF mientras la guía está aprobada si se necesita conservar esa versión. Las guías aprobadas de cursos cerrados se siguen pudiendo descargar.

Una guía aprobada no se puede editar: la ficha sale en solo lectura, con el aviso "🔒 Esta guía está aprobada y no se puede editar. Si hay que corregir algo, usa "Solicitar reapertura"." y los botones **📨 Solicitar reapertura** y **⬇️ Descargar PDF**. Si se detecta un error, se pide la reapertura con [**📨 Solicitar reapertura**](redactarLaGuia.md#solicitar-la-reapertura-de-una-guía-aprobada): si el director la acepta, la guía vuelve a **Borrador**, se corrige y se envía de nuevo a revisión. Mientras la solicitud espera respuesta, el aviso dice "🔒 Esta guía está aprobada y no se puede editar. Hay una solicitud de reapertura pendiente de respuesta." y el botón de solicitar no aparece. Si quien imparte la asignatura dirige además el programa, no hay solicitud: el aviso dice "🔒 Esta guía está aprobada. Como diriges el programa, puedes revocar la aprobación desde la vista de Dirección."

La planificación docente no forma parte del documento oficial: se descarga aparte, con [**⬇️ Descargar planificación**](planificacionDocenteYCronograma.md#descargar-la-planificación), en la sección **Planificación docente** de la guía (ver [Planificación docente y cronograma](planificacionDocenteYCronograma.md#descargar-la-planificación)).

## Volver

[**🏠 Inicio**](entrarYVerTusAsignaturas.md#qué-muestra-inicio), arriba a la derecha, vuelve a la lista de guías.

---

<div align=center>

| [Planificación docente y cronograma](planificacionDocenteYCronograma.md) | [Índice](README.md) |  |
|---|:-:|---|

</div>

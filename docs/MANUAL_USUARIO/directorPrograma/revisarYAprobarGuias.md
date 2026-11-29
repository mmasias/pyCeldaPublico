<div align=right>

<sub>[Manual de Director de Programa](README.md)</sub>

</div>

# Revisar y aprobar guías

## Qué es

El ciclo de decisión sobre las guías docentes que redacta el profesorado del programa: aprobar, rechazar, escalar directamente a aprobada, revocar una aprobación ya concedida y responder a las solicitudes de reapertura del profesorado. La redacción del contenido, la evaluación, la bibliografía y la planificación docente es tarea del profesorado -- se explica en el [manual de Profesor](../profesor/README.md), no aquí.

## Cómo llegar

Desde la franja del programa, pulsar [**📄 Guías**](revisarYAprobarGuias.md#qué-muestra). Las guías que esperan una decisión aparecen también en el bloque [**Pendientes de tu revisión**](entrarYVerLosProgramas.md#qué-muestra-inicio) de **Inicio**, con su botón **📂 Abrir**.

## Qué muestra

<div align=center>

|![](/images/RUP/01-requisitos/03-detalle-casos-uso/consultarEstadoGuias/wireframe.svg)
|:-:
<sub>[Ver la pantalla en el prototipo navegable](/docs/PROPUESTA_WIREFRAME/directorPrograma/consultarEstadoGuias.md)</sub>

</div>

A la derecha del título **📄 Guías**, el selector **Curso académico**: al entrar muestra el curso vigente (marcado "(vigente)" en la lista), y permite consultar las guías de otros cursos.

Debajo, una tabla con **Asignatura**, **Profesorado** (el nombre de cada profesor asignado, o su email si no tiene nombre registrado; o "Sin profesorado asignado"), **Estado** de la guía y **Última actualización**: quién hizo el último cambio (Profesor, Director o Administración) y cuánto hace, en términos aproximados ("hace dos días", "hace un momento"). Bajo el nombre de cada asignatura aparecen, en pequeño, su curso y semestre (por ejemplo, "(II-s1)"). Última columna, sin título: el botón [**📂 Abrir**](revisarYAprobarGuias.md#abrir-una-guía-para-revisarla).

La misma tabla, para el curso vigente, aparece también en la pestaña [**📋 Vista general**](entrarYVerLosProgramas.md#la-vista-general).

## Abrir una guía para revisarla

<div align=center>

|![](/images/RUP/01-requisitos/03-detalle-casos-uso/abrirGuia/wireframe-revision.svg)
|:-:
<sub>[Ver la pantalla en el prototipo navegable](/docs/PROPUESTA_WIREFRAME/directorPrograma/abrirGuia.md)</sub>

</div>

Al abrir una guía, la cabecera sigue siendo la del programa, la pestaña [**📄 Guías**](revisarYAprobarGuias.md#qué-muestra) queda marcada y el título dice **📄 Guías › nombre de la asignatura**; pulsar **Guías** en ese título vuelve a la lista. Si la guía ha vuelto a **En revisión** porque Admin cambió quién la imparte, debajo aparece en rojo "En revisión por cambio en los profesores que la imparten": basta con volver a aprobarla. Debajo, la ficha de la guía: semestre y profesorado a la izquierda, con el papel de cada profesor entre paréntesis (**Responsable**, **Imparte** o los dos); estado y fechas a la derecha. En el PDF solo aparecen quienes imparten.

A continuación, la **barra de trabajo**, con el mismo fondo que la franja de pestañas. Según el estado de la guía, ofrece:

- **En revisión**: [**✅ Aprobar**](revisarYAprobarGuias.md#aprobar) o [**❌ Rechazar**](revisarYAprobarGuias.md#rechazar).
- **Borrador** o **Rechazada**: [**⏫ Escalar a aprobada**](revisarYAprobarGuias.md#escalar-a-aprobada).
- **Aprobada**: [**↩️ Revocar aprobación**](revisarYAprobarGuias.md#revocar-una-aprobación). Si el profesorado ha pedido reabrirla, la barra no ofrece **↩️ Revocar aprobación**: la acción está en el recuadro de la [solicitud de reapertura](#responder-a-una-solicitud-de-reapertura), como **✅ Aceptar (reabrir la guía)**.
- En cualquier estado, para ver el documento: [**👁️ Previsualizar**](../profesor/enviarPrevisualizarYDescargar.md#previsualizar-el-documento-oficial), o [**⬇️ Descargar PDF**](../profesor/enviarPrevisualizarYDescargar.md#descargar-el-pdf) si la guía está aprobada. La planificación docente se descarga aparte, con [**⬇️ Descargar planificación**](../profesor/planificacionDocenteYCronograma.md#descargar-la-planificación) en su sección.

Justo debajo de la barra, el **Resumen de completitud**, con el rótulo a la izquierda y un criterio por línea a su derecha: si hay ítems sin guardar, si las ponderaciones de evaluación están completas y cuántas sesiones tiene la planificación docente frente al mínimo vigente de la asignatura (también en una guía ya aprobada, si el mínimo ha cambiado después) y si la convocatoria extraordinaria está concretada. Lo que falla aparece en rojo. Los ítems sin guardar sí impiden aprobar y escalar (ver [Aprobar](#aprobar)); el resto de criterios no lo impide, pero se avisa antes (ver [Aprobar con incumplimientos](#aprobar-con-incumplimientos)).

Después, si hay algo que guardar, el recuadro de la corrección excepcional (ver más abajo), y el contenido de la guía: temario, evaluación, bibliografía, planificación docente e información adicional. Editarlos es tarea del profesorado, salvo esa corrección excepcional.

Tras **✅ Aprobar** o **⏫ Escalar a aprobada**, la guía sigue abierta y, sobre la ficha, aparece en verde "✓ GUÍA APROBADA" (o "✓ GUÍA ESCALADA A APROBADA") con el estado anterior, el estado actual y el comentario registrado, y el botón [**Volver a las guías**](revisarYAprobarGuias.md#qué-muestra); la barra de trabajo, el resumen de completitud y el recuadro de corrección dejan de mostrarse. **❌ Rechazar** y **↩️ Revocar aprobación** llevan a un formulario aparte y, al confirmarlo, vuelven directamente a la lista de guías. Esos formularios no tienen la franja ni los accesos: se sale con el botón de confirmar o con **Cancelar** (arriba a la derecha y junto al de confirmar), que vuelve a la guía sin cambiar nada; si ya se ha escrito un comentario, pregunta antes "Tienes cambios sin guardar. ¿Salir sin guardarlos?".

## Aprobar

<div align=center>

|![](/images/RUP/01-requisitos/03-detalle-casos-uso/aprobarGuia/wireframe.svg)
|:-:
<sub>[Ver la pantalla en el prototipo navegable](/docs/PROPUESTA_WIREFRAME/directorPrograma/aprobarGuia.md)</sub>

</div>

Pulsar **✅ Aprobar** en una guía **En revisión**. La guía pasa a **Aprobada** sin necesidad de comentario -- el documento oficial queda disponible para descargar en PDF. Desde ese momento el profesorado ya no puede editarla: si necesita corregir algo, se lo pedirá al director con una [solicitud de reapertura](#responder-a-una-solicitud-de-reapertura).

Si la guía tiene ítems sin guardar (instrumentos, referencias o sesiones creados y no confirmados), no se puede aprobar ni escalar: aparece en rojo "La guía tiene ítems sin guardar: guárdalos como corrección o pide al profesor que los resuelva". Hay que guardarlos como [corrección excepcional](#corregir-el-contenido-excepcional) o pedir al profesorado que los resuelva.

### Aprobar con incumplimientos

<div align=center>

|![](/images/RUP/01-requisitos/03-detalle-casos-uso/aprobarGuia/wireframe-confirmacion.svg)
|:-:

</div>

Si la guía no cumple alguna de las condiciones que se exigen al profesorado para enviarla a revisión (evaluación completa, mínimo de sesiones, convocatoria extraordinaria concretada), **✅ Aprobar** y **⏫ Escalar a aprobada** no actúan en el acto: llevan a una pantalla de confirmación que lista lo que falta. **✅ Confirmar aprobación** (o **⏫ Confirmar escalado**) aprueba la guía igualmente y muestra el mismo resultado que la decisión directa: estado anterior, estado actual, comentario registrado ("Aprobada con incumplimientos") y **Volver a las guías**. El historial de la guía registra que se aprobó con esos incumplimientos, resumidos ("aprobada con incumplimientos: falta 5 % en SE1; faltan 7 sesiones del mínimo"). **Cancelar** vuelve a la guía sin cambiar nada. Si la guía cumple todas las condiciones, no hay confirmación: la decisión es directa, como hasta ahora.

Si la guía tiene ítems sin guardar, no se puede aprobar ni escalar: al pulsar el botón aparece el error "La guía tiene ítems sin guardar: guárdalos como corrección o pide al profesor que los resuelva", y la pantalla de confirmación, si se llega a ella, explica el motivo sin botón de confirmar (lo mismo si el curso está cerrado o la guía ya cambió de estado).

## Rechazar

<div align=center>

|![](/images/RUP/01-requisitos/03-detalle-casos-uso/rechazarGuia/wireframe.svg)
|:-:
<sub>[Ver la pantalla en el prototipo navegable](/docs/PROPUESTA_WIREFRAME/directorPrograma/rechazarGuia.md)</sub>

</div>

Pulsar **❌ Rechazar** en una guía **En revisión**. Aparece un formulario con un campo de **Comentario** (opcional) explicando el motivo; al pulsar **Rechazar**, la guía pasa a **Rechazada** y el comentario queda visible para el profesorado, en cursiva bajo el estado, en la tabla de guías de su **Inicio**.

## Escalar a aprobada

<div align=center>

|![](/images/RUP/01-requisitos/03-detalle-casos-uso/escalarGuiaAAprobada/wireframe.svg)
|:-:
<sub>[Ver la pantalla en el prototipo navegable](/docs/PROPUESTA_WIREFRAME/directorPrograma/escalarGuiaAAprobada.md)</sub>

</div>

Pulsar **⏫ Escalar a aprobada** en una guía **Borrador** o **Rechazada** que ya se considera lista sin pasar primero por **En revisión**. La guía pasa directamente a **Aprobada**. Los ítems sin guardar lo impiden y los incumplimientos se avisan antes, igual que al [aprobar](#aprobar-con-incumplimientos).

## Revocar una aprobación

<div align=center>

|![](/images/RUP/01-requisitos/03-detalle-casos-uso/revocarAprobacionGuia/wireframe.svg)
|:-:
<sub>[Ver la pantalla en el prototipo navegable](/docs/PROPUESTA_WIREFRAME/directorPrograma/revocarAprobacionGuia.md)</sub>

</div>

Pulsar **↩️ Revocar aprobación** en una guía **Aprobada** que necesita corregirse. Aparece un formulario con un campo de **Comentario** (opcional); al confirmar, la guía vuelve a **Borrador** y el comentario queda visible para el profesorado, igual que un rechazo. Es la forma de reabrir una guía aprobada por decisión propia; cuando es el profesorado quien detecta un error, lo normal es que lo pida con una [solicitud de reapertura](#responder-a-una-solicitud-de-reapertura), que se acepta o se deniega. Si hay una solicitud pendiente, revocar la cierra. Tras revocar, la guía deja de tener PDF oficial hasta que se vuelva a aprobar.

## Responder a una solicitud de reapertura

<div align=center>

|![](/images/RUP/01-requisitos/03-detalle-casos-uso/abrirGuia/wireframe-revision-solicitud-reapertura.svg)
|:-:

</div>

Con una guía **Aprobada**, el profesorado no puede editarla; si detecta un error, pide al director que la reabra con una solicitud de reapertura, explicando el motivo (ver el [manual de Profesor](../profesor/redactarLaGuia.md#solicitar-la-reapertura-de-una-guía-aprobada)). La solicitud aparece en el bloque **Pendientes de tu revisión** de **Inicio** como "Solicitud de reapertura" y, al abrir la guía, en un recuadro bajo la barra de trabajo: "📨 **Solicitud de reapertura pendiente** de *quien la pide*, el *fecha*", con el motivo entre comillas. Solo hay una pendiente por guía. Mientras está pendiente, la barra de trabajo no muestra **↩️ Revocar aprobación**. El recuadro tiene dos botones:

- **✅ Aceptar (reabrir la guía)**: actúa en el acto, sin formulario ni comentario. La guía vuelve a **Borrador**, como al [revocar la aprobación](#revocar-una-aprobación), y sobre la ficha aparece en verde "✓ SOLICITUD ACEPTADA: GUÍA REABIERTA", con el estado anterior (**Aprobada**), el estado actual (**Borrador**), el comentario registrado "reabierta por solicitud de reapertura del profesorado" y el botón [**Volver a las guías**](revisarYAprobarGuias.md#qué-muestra). El profesorado ya puede corregirla y enviarla de nuevo a revisión.
- **❌ Denegar**: lleva al formulario **Denegar solicitud de reapertura -- asignatura**, con el estado actual de la guía, **Solicitada por** (quién y cuándo), el motivo, el aviso "Si deniegas la solicitud, la guía sigue aprobada y el profesorado verá tu comentario." y el campo **Comentario (obligatorio)**, de 200 caracteres como máximo (con contador), que explica al profesorado por qué no se reabre. **❌ Denegar solicitud** muestra "✓ SOLICITUD DE REAPERTURA DENEGADA", con el estado anterior y el actual (**Aprobada** los dos), el comentario registrado y **Volver a las guías**; **Cancelar** vuelve a la guía sin cambiar nada. La guía sigue **Aprobada**, con su PDF. Si la solicitud ya no se puede responder (otra persona la respondió, la guía ya no está aprobada o el curso se cerró), el formulario no aparece: "⛔ No se puede denegar la solicitud de reapertura", con el estado actual, el motivo concreto y **Volver a la guía** en la cabecera.

El profesorado ve la respuesta en su guía y en su **Inicio**. La solicitud pendiente se cierra sola en cuanto la guía deja de estar **Aprobada**, por el camino que sea: si el director [revoca la aprobación](#revocar-una-aprobación) por su cuenta, o la [corrige](#corregir-el-contenido-excepcional) y vuelve a **Borrador**, el profesorado ve "La guía se reabrió el *fecha* por revocación del director"; si la guía vuelve a **En revisión** porque Admin cambió quién la imparte, ve "Cerrada el *fecha*: la guía pasó a revisión por un cambio en el profesorado". Una solicitud cerrada no vuelve aunque la guía se apruebe otra vez: si hace falta, el profesorado pide otra. Todo queda en el historial de la guía, con el autor real de cada paso.

## Guías de cursos cerrados

Las guías de un curso académico ya cerrado son de solo lectura para todos: al abrirlas aparece el aviso "🔒 Esta guía es de un curso académico cerrado: solo se puede consultar." y no hay botones de decisión (aprobar, rechazar, escalar, revocar, responder a una solicitud de reapertura) ni de corrección. Se pueden consultar, previsualizar y, si están aprobadas, descargar en PDF.

## Guías de asignaturas que imparte el director

<div align=center>

|![](/images/RUP/01-requisitos/03-detalle-casos-uso/abrirGuia/wireframe-revision-imparte.svg)
|:-:

</div>

Si el director también imparte la asignatura (la imparte o es su responsable), en esa guía cuenta como profesor desde cualquier vista: nunca la corrige como director. En la vista de Dirección, con la guía **En revisión** o **Aprobada**, la guía sale en solo lectura: sin cuadro de texto editable, sin **💾 Guardar borrador** y sin los botones **🔧 Gestionar** de evaluación, bibliografía y planificación docente. Sí tiene los botones de decisión. El aviso sobre ellos dice qué hacer para poder editarla:

- **En revisión**: "🔒 Impartes esta asignatura: para editarla, recházala". Tras [**❌ Rechazar**](#rechazar), la guía queda **Rechazada** y la edita como profesor, desde su **Inicio**.
- **Aprobada**: "🔒 Impartes esta asignatura: para editarla, revoca la aprobación". Tras [**↩️ Revocar aprobación**](#revocar-una-aprobación), la guía vuelve a **Borrador** y la edita como profesor.

En **Borrador** o **Rechazada** la edita como cualquier profesor, sin cambio de estado. Desde su **Inicio**, como profesor, ve la guía igual que el resto del profesorado (ver [Redactar la guía](../profesor/redactarLaGuia.md)).

## Corregir el contenido (excepcional)

<div align=center>

|![](/images/RUP/01-requisitos/03-detalle-casos-uso/guardarBorradorGuia/wireframe-director.svg)
|:-:
<sub>[Ver la pantalla en el prototipo navegable](/docs/PROPUESTA_WIREFRAME/directorPrograma/guardarBorradorGuia.md)</sub>

</div>

El director puede editar el **Contenido** de la guía y guardarlo con **💾 Guardar borrador**. En cuanto hay algo que guardar (el temario cambiado, elementos pendientes de evaluación, bibliografía o planificación, o elementos eliminados en esas pantallas), aparece un recuadro con el aviso "⚠️ **Hay una corrección excepcional del director**: guardar esta edición la devuelve a borrador (si la guía está aprobada) o la rechaza (si está en revisión). El envío a revisión sigue siendo del profesorado." y el botón a su derecha; si se deshace el cambio, el recuadro desaparece; según el cambio, la guía puede incluir también evaluación, bibliografía y planificación docente (la pantalla lo describe como "contenido, evaluación, bibliografía o planificación docente"). Es una corrección excepcional, no la vía normal de trabajo, y tiene consecuencias sobre el estado que conviene tener presentes:

- Guardar una edición sobre una guía **Aprobada** la devuelve a **Borrador**.
- Guardar una edición sobre una guía **En revisión** la pasa a **Rechazada**.
- Sobre una guía en **Borrador** o **Rechazada**, el estado no cambia.
- La corrección queda en el historial a nombre del director, con el comentario "corrección directa del Director": en el cambio de estado o, si el estado no cambia, en una fila de corrección. En el listado de guías, **Última actualización** muestra Director.

Si se ha cambiado el temario sin guardar, salir de la guía por la franja del programa, por [**📄 Guías**](revisarYAprobarGuias.md#qué-muestra) en el título, por los accesos de arriba o con [**❌ Rechazar**](revisarYAprobarGuias.md#rechazar) o [**↩️ Revocar aprobación**](revisarYAprobarGuias.md#revocar-una-aprobación) pide confirmación: "Tienes cambios sin guardar en el contenido. ¿Salir sin guardarlos?".

### Evaluación, bibliografía y planificación

<div align=center>

|![](/images/RUP/01-requisitos/03-detalle-casos-uso/abrirPonderacionesEvaluacion/wireframe-director.svg)
|:-:
<sub>[Ver la pantalla en el prototipo navegable](/docs/PROPUESTA_WIREFRAME/directorPrograma/abrirPonderacionesEvaluacion.md)</sub>

</div>

<div align=center>

|![](/images/RUP/01-requisitos/03-detalle-casos-uso/abrirReferenciasBibliograficas/wireframe.svg)
|:-:
<sub>[Ver la pantalla en el prototipo navegable](/docs/PROPUESTA_WIREFRAME/directorPrograma/abrirReferenciasBibliograficas.md)</sub>

</div>

<div align=center>

|![](/images/RUP/01-requisitos/03-detalle-casos-uso/abrirPlanificacionDocente/wireframe.svg)
|:-:
<sub>[Ver la pantalla en el prototipo navegable](/docs/PROPUESTA_WIREFRAME/directorPrograma/abrirPlanificacionDocente.md)</sub>

</div>

Desde [**🔧 Gestionar evaluación**](../profesor/ponderacionesDeEvaluacion.md#qué-muestra), [**🔧 Gestionar bibliografía**](../profesor/referenciasBibliograficas.md#qué-muestra) y [**🔧 Gestionar planificación docente**](../profesor/planificacionDocenteYCronograma.md#qué-muestra), el director usa las mismas pantallas que el profesorado (ver el [manual de Profesor](../profesor/README.md)), con la franja del programa y el título en forma de miga: **📄 Guías › asignatura › Evaluación** (o Bibliografía, o Planificación docente). La primera imagen es la de evaluación tal como la ve el director, con la sección "Texto de convocatorias" al final. Las de bibliografía y planificación docente muestran la vista del profesor (etiqueta "Vista de Docente", cabecera "Guía docente"): el director las ve con la cabecera del programa, la franja de pestañas y la miga **📄 Guías › asignatura › ...**, y sin los botones de arranque del profesor (**📥 Importar de asignatura hermana**, [**📥 Importar desde texto**](../profesor/planificacionDocenteYCronograma.md#importar-desde-texto) y [**Crear N sesiones genéricas**](../profesor/planificacionDocenteYCronograma.md#arrancar-la-planificación-de-golpe)), salvo que también tenga asignada la asignatura. Pulsar [**📄 Guías**](revisarYAprobarGuias.md#qué-muestra) vuelve a la lista y pulsar la asignatura vuelve a la guía; un nombre largo aparece recortado y se ve completo al pasar el ratón. Desde ellas puede crear, editar y eliminar instrumentos de evaluación, referencias y sesiones, y duplicar sesiones.

A diferencia del temario, aquí el estado cambia en el momento, sin esperar a [**💾 Guardar borrador**](revisarYAprobarGuias.md#corregir-el-contenido-excepcional): crear un elemento o editar uno que ya forma parte de la guía devuelve a **Borrador** una guía **Aprobada** y pasa a **Rechazada** una **En revisión**. Lo creado queda como **Vinculada: No** hasta pulsar **💾 Guardar borrador** en el recuadro de la guía, y lo eliminado no se hace definitivo hasta entonces. Un aviso en ámbar bajo el título, y en los formularios de editar, recuerda la consecuencia: "⚠️ Esta guía está en revisión: si guardas un cambio como corrección del director, quedará rechazada." (o, si está aprobada, que volverá a borrador). Si el director también imparte esa asignatura, no hay corrección excepcional: cuenta como profesor de esa guía (ver [Guías de asignaturas que imparte el director](#guías-de-asignaturas-que-imparte-el-director)).

El **texto de convocatorias** (apartado 5 de la guía) también es editable como corrección excepcional: desde **🔧 Gestionar evaluación** (la pantalla mantiene la franja del programa y su título es **📄 Guías › asignatura › Evaluación**; pulsar la asignatura vuelve a la guía), en la sección "Texto de convocatorias", eligiendo la plantilla y completando el instrumento y el porcentaje de la convocatoria extraordinaria, con [**💾 Guardar texto de convocatorias**](../profesor/ponderacionesDeEvaluacion.md#texto-de-convocatorias). El texto en sí no se edita. Aplica las mismas consecuencias sobre el estado y el mismo registro en el historial que el resto de ediciones.

El director **no puede enviar a revisión** (eso sigue siendo del profesorado) ni usar las importaciones ni la creación de sesiones genéricas, que son del profesor: en sus pantallas no aparecen esos botones. Si el director también tiene asignada la asignatura (la imparta o sea su responsable), en la planificación y la bibliografía sí los tiene, como profesor; para importar el temario de una guía hermana tiene que entrar en la guía como profesor, desde su **Inicio**. El contenido está limitado a 10.000 caracteres, con un contador encima del cuadro de texto, a la derecha.

---

<div align=center>

| [Metodologías docentes y actividades formativas](metodologiasDelPrograma.md) | [Índice](README.md) |  |
|---|:-:|---|

</div>

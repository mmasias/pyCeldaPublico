<div align=right>

<sub>[Manual de Profesor](README.md)</sub>

</div>

# Redactar la guía

## Qué es

La guía docente es el documento oficial de la asignatura: temario, evaluación, bibliografía y planificación de clases.

## Cómo llegar

Desde **Inicio**, pulsar [**📂 Abrir**](redactarLaGuia.md#qué-muestra) en la fila de la asignatura correspondiente.

## Qué muestra

<div align=center>

|![](/images/RUP/01-requisitos/03-detalle-casos-uso/abrirGuia/wireframe-profesor.svg)
|:-:
<sub>[Ver la pantalla en el prototipo navegable](/docs/PROPUESTA_WIREFRAME/profesor/abrirGuia.md)</sub>

</div>

Arriba, el título **Guía docente**, con los accesos [**🏠 Inicio**](entrarYVerTusAsignaturas.md#qué-muestra-inicio), [**🎓 Mis programas**](../directorPrograma/entrarYVerLosProgramas.md#mis-programas) (solo si además se dirige algún programa), [**🪪 Mi perfil**](miPerfil.md) y **🚪 Cerrar sesión** a la derecha, y debajo, en grande, la sigla del programa y el nombre de la asignatura: "GII · Programación I" (al pasar el ratón se ve el nombre completo del programa). Quien además dirige algún programa ve arriba la etiqueta **Vista de Docente**. A continuación, la ficha de la guía en dos columnas: a la izquierda, **Programa**, **Semestre** y **Profesores**; a la derecha, **Estado**, **Creación**, **Última modificación** y **Generación del PDF** ("--" si la guía no se ha aprobado nunca).

En **Profesores**, junto a cada nombre aparece entre paréntesis su papel en la asignatura: **Responsable**, **Imparte** o los dos (**Responsable · Imparte**). Los dos papeles pueden editar la guía por igual. En el documento oficial (PDF y previsualización) solo aparecen quienes imparten.

Si la guía está **En revisión** o **Aprobada**, o es de un curso académico ya cerrado, no se puede editar: bajo la ficha aparece un aviso en ámbar que explica por qué, y la guía se muestra en solo lectura (ver [Guía en solo lectura](#guía-en-solo-lectura)).

Si hay instrumentos, referencias o sesiones creados o marcados para eliminar en las pantallas de gestión que aún no se han confirmado, aparece en ámbar "⚠️ Hay ítems sin guardar: no cuentan hasta pulsar \"Guardar borrador\"." (ver [Editar y guardar el temario](#editar-y-guardar-el-temario)).

Debajo de la ficha, los botones de trabajo (con la guía en **Borrador** o **Rechazada**): [**💾 Guardar borrador**](redactarLaGuia.md#editar-y-guardar-el-temario), [**📤 Enviar a revisión**](enviarPrevisualizarYDescargar.md#enviar-la-guía-a-revisión), [**👁️ Previsualizar**](enviarPrevisualizarYDescargar.md#previsualizar-el-documento-oficial) o, si la guía está aprobada, [**⬇️ Descargar PDF**](enviarPrevisualizarYDescargar.md#descargar-el-pdf) en su lugar (ver [Enviar, previsualizar y descargar](enviarPrevisualizarYDescargar.md)).

Después, en este orden:

1. **Contenido**: arriba, en un recuadro gris, el **contenido aprobado en memoria** ("La guía debe ser coherente con este."); debajo, el rótulo **Contenido aportado por el profesor**, con la nota "Se guarda con Guardar borrador." y el contador de caracteres a la derecha, y a todo el ancho el cuadro de texto con el temario de la asignatura.
2. **Evaluación**, **Bibliografía** y **Planificación docente**: un resumen de solo lectura de cada una, con su botón **🔧 Gestionar...** a la derecha del título. En Evaluación, bajo la tabla de instrumentos, el subtotal de cada sistema de evaluación con su horquilla permitida y el **Total asignado** (en rojo lo que no cuadra). En Planificación docente, sobre la tabla, la leyenda de colores, el número de sesiones y el botón [**⬇️ Descargar planificación**](planificacionDocenteYCronograma.md#descargar-la-planificación). Cada una tiene su propio capítulo: [Ponderaciones de evaluación](ponderacionesDeEvaluacion.md), [Referencias bibliográficas](referenciasBibliograficas.md) y [Planificación docente y cronograma](planificacionDocenteYCronograma.md).
3. **Información adicional**: **Resultados de aprendizaje**, **Competencias** (solo en los títulos cuya memoria las define, los anteriores al RD 822/2021; si la asignatura aún no tiene, lo indica: las reparte el director de programa entre las asignaturas de la materia), **Metodologías docentes** y **Actividades formativas** de la asignatura. Es información fija, de solo lectura.

## Editar y guardar el temario

<div align=center>

|![](/images/RUP/01-requisitos/03-detalle-casos-uso/guardarBorradorGuia/wireframe.svg)
|:-:
<sub>[Ver la pantalla en el prototipo navegable](/docs/PROPUESTA_WIREFRAME/profesor/guardarBorradorGuia.md)</sub>

</div>

1. Escribir o corregir el texto en el cuadro **Contenido**. El límite es de 10.000 caracteres; el contador, encima del cuadro a la derecha, junto a la nota "Se guarda con Guardar borrador.", indica cuánto se lleva escrito y se pone en rojo al llegar al límite.
2. Pulsar **💾 Guardar borrador**.

La guía se recarga y, sobre los botones, aparece en verde **Borrador guardado**. No se cambia de pantalla.

Al pulsar **💾 Guardar borrador** se confirma de una sola vez todo lo cambiado desde el último guardado: el texto del temario, y cualquier instrumento de evaluación, referencia bibliográfica o sesión de planificación creado o marcado para eliminar en las pantallas de gestión (ver los capítulos correspondientes). Editar uno que ya forma parte de la guía no espera a este botón: se guarda en el acto. El texto del temario escrito desde el último guardado solo está en pantalla: si se intenta salir de la guía sin guardarlo con 🔧 Gestionar..., 📤 Enviar a revisión o los accesos de arriba, pyCelda pregunta antes "Tienes cambios sin guardar en el contenido. ¿Salir sin guardarlos?"; al cerrar o recargar la pestaña avisa el propio navegador, con su texto. La flecha atrás del navegador no avisa. Los cambios de las pantallas de gestión, en cambio, siguen ahí, sin confirmar, la próxima vez que se entra.

Si el texto del temario supera los 10.000 caracteres, al guardar aparece el error "El contenido supera el límite de 10.000 caracteres" y no se guarda nada, ni siquiera el resto de lo pendiente. Corresponde recortar el texto y guardar de nuevo.

La sesión dura 12 horas. Si al guardar (o al enviar, importar o descargar) la sesión ha caducado, la guía no se cierra ni se pierde lo escrito: aparece "⚠️ Tu sesión ha caducado. No pierdes lo escrito: entra de nuevo en otra pestaña y, al volver aquí, repite la acción." El enlace abre la entrada en una pestaña nueva; tras entrar, se vuelve a la pestaña de la guía y se pulsa otra vez el botón. Al importar contenido de una guía hermana, el aviso (o el error) sale junto al botón [**📥 Importar contenido**](redactarLaGuia.md#importar-el-contenido-de-una-guía-hermana), bajo el cuadro de texto. Lo mismo vale para el texto de convocatorias en 🔧 Gestionar evaluación, para los formularios de crear o editar instrumentos y referencias, para [**Importar desde texto**](planificacionDocenteYCronograma.md#importar-desde-texto) y para [**🪪 Mi perfil**](miPerfil.md); los formularios del director de programa, en [Entrar y ver los programas](../directorPrograma/entrarYVerLosProgramas.md#cómo-entrar). En la planificación docente, que guarda cada fila al salir del campo, el aviso sale sobre la tabla y la fila afectada muestra "Error: sesión caducada" con su botón **Reintentar**, que se pulsa tras entrar de nuevo; si lo que falló fue duplicar o crear las sesiones genéricas, basta con volver a pulsar ese botón.

## Importar el contenido de una guía hermana

<div align=center>

|![](/images/RUP/01-requisitos/03-detalle-casos-uso/importarContenidoDeGuiaHermana/wireframe.svg)
|:-:
<sub>[Ver la pantalla en el prototipo navegable](/docs/PROPUESTA_WIREFRAME/profesor/importarContenidoDeGuiaHermana.md)</sub>

</div>

Si la misma asignatura se imparte también en otro programa y hay alguna guía de la que importar (ver [De qué guías hermanas se puede importar](#de-qué-guías-hermanas-se-puede-importar)), debajo del cuadro **Contenido** aparece **Importar de guía hermana**, con una lista de las guías de las que se puede copiar el temario. Cada opción indica el estado de la guía de origen: "aprobada el 7/10/2026" o "en revisión desde 5/10/2026".

1. Elegir la guía de origen en la lista. Aparece el aviso "Esto reemplazará el contenido actual, incluidos cambios sin guardar."
2. Pulsar **📥 Importar contenido**.

La importación sustituye el temario de inmediato y queda guardada: no hace falta pulsar [**💾 Guardar borrador**](redactarLaGuia.md#editar-y-guardar-el-temario) después.

### De qué guías hermanas se puede importar

Lo que sigue vale para las tres importaciones de guía hermana: contenido, [bibliografía](referenciasBibliograficas.md#importar-de-una-asignatura-hermana) y [planificación docente](planificacionDocenteYCronograma.md#importar-de-una-asignatura-hermana).

Una guía hermana es la guía de la misma asignatura del catálogo (mismo código) en otro programa, en el curso académico actual. Se puede importar de ella si:

- está **Aprobada**, la imparta quien la imparta; o
- está **En revisión** y quien importa también la tiene asignada (la imparta o sea responsable). Quien envía una guía a revisión responde de su contenido, así que puede llevarlo a sus otras guías hermanas sin esperar a que el director la apruebe. La guía en revisión de otro profesor no aparece en la lista hasta que su director la aprueba.

Las guías en **Borrador** o **Rechazada** nunca aparecen.

Importar es una copia. Lo copiado no cambia si después cambia la guía de origen, y nada avisa si el origen se rechaza o se revoca. La guía que recibe la copia sigue su propio camino: la revisa el director de su programa, como cualquier otra.

## Los cuatro estados de la guía

- **Borrador**: la guía está en preparación. El contenido, la evaluación, la bibliografía y la planificación docente son editables libremente.
- **En revisión**: la guía se ha enviado y está pendiente de que el director de programa la revise. Mientras tanto **no se puede editar**. Si hace falta cambiar algo antes de que el director decida, se retira de revisión con **↩️ Retirar de revisión** (ver [Retirar la guía de revisión](#retirar-la-guía-de-revisión)) y, al terminar, se vuelve a enviar.
- **Aprobada**: el director ha dado el visto bueno. En este estado el documento oficial ya se puede descargar en PDF y la guía **no se puede editar**. Si se detecta un error, se pide al director de programa con [**📨 Solicitar reapertura**](#solicitar-la-reapertura-de-una-guía-aprobada): si la acepta, la guía vuelve a **Borrador**, se corrige y se envía de nuevo a revisión.
- **Rechazada**: el director ha devuelto la guía con comentarios. El motivo del rechazo aparece en cursiva bajo el estado, en la tabla de **Inicio** (dentro de la guía no se muestra). Tras corregir lo necesario, la guía puede enviarse de nuevo a revisión.

Si una guía pasa a **En revisión** sin ninguna acción del profesorado, y aparece un aviso en la parte de arriba explicando el motivo, es porque Admin ha cambiado quién imparte esa asignatura estando la guía ya aprobada (cambiar solo quién es responsable no cambia el estado de la guía) -- es automático, no un error.

Si el director revoca una aprobación ya concedida, la guía vuelve a **Borrador** y su comentario aparece en cursiva en la tabla de **Inicio**, igual que con un rechazo. Si lo hace porque se lo ha pedido el profesorado y acepta la [solicitud de reapertura](#solicitar-la-reapertura-de-una-guía-aprobada), no hay comentario: lo que se ve es la respuesta a la solicitud.

El director de programa también puede, como corrección excepcional, cambiar directamente el contenido, la evaluación, la bibliografía o la planificación de la guía. Si lo hace con la guía **En revisión**, pasa a **Rechazada**; si está **Aprobada**, vuelve a **Borrador**. En ambos casos el comentario que aparece en **Inicio** es "corrección directa del Director".

## Guía en solo lectura

Con la guía **En revisión** o **Aprobada**, la ficha se muestra sin controles de edición: el temario aparece como texto (sin cuadro editable), y desaparecen **💾 Guardar borrador**, **📤 Enviar a revisión**, la importación de guía hermana y los botones **🔧 Gestionar** de evaluación, bibliografía y planificación docente. Sobre los botones, un aviso con 🔒 explica el motivo:

- En revisión: "Esta guía está en revisión: no se puede editar mientras el director la revisa. Si necesitas cambiar algo, pulsa "Retirar de revisión"."
- Aprobada: "Esta guía está aprobada y no se puede editar. Si hay que corregir algo, usa "Solicitar reapertura"." Junto a **⬇️ Descargar PDF** aparece [**📨 Solicitar reapertura**](#solicitar-la-reapertura-de-una-guía-aprobada) para pedírselo desde aquí. Con una solicitud ya enviada y sin respuesta, el aviso dice en su lugar "Esta guía está aprobada y no se puede editar. Hay una solicitud de reapertura pendiente de respuesta." Si quien imparte la asignatura dirige además el programa, el aviso es "Esta guía está aprobada. Como diriges el programa, puedes revocar la aprobación desde la vista de Dirección."

Lo mismo ocurre, en cualquier estado, con las guías de un **curso académico cerrado** (los de años anteriores): "Esta guía es de un curso académico cerrado: solo se puede consultar." Se pueden consultar, previsualizar y, si están aprobadas, descargar en PDF, pero nadie puede cambiarlas.

## Retirar la guía de revisión

Con la guía **En revisión**, el botón **↩️ Retirar de revisión** la devuelve a **Borrador** sin esperar la decisión del director. La ficha se recarga en el acto, ya editable, con el mensaje "Guía retirada de revisión: vuelve a estar en borrador y puedes editarla". La retirada queda en el historial de la guía. Al terminar los cambios, hay que [enviarla de nuevo a revisión](enviarPrevisualizarYDescargar.md#enviar-la-guía-a-revisión).

## Solicitar la reapertura de una guía aprobada

<div align=center>

|![](/images/RUP/01-requisitos/03-detalle-casos-uso/solicitarReaperturaGuia/wireframe.svg)
|:-:

</div>

Con la guía **Aprobada**, si se detecta un error, se pide al director del programa que la reabra con **📨 Solicitar reapertura**, junto a **⬇️ Descargar PDF**. Se abre la pantalla **Solicitar reapertura -- asignatura**, con el estado actual de la guía y el aviso "El director del programa recibirá la solicitud. Si la acepta, la guía vuelve a Borrador y podrás editarla.". Hay que escribir el **Motivo (obligatorio)**, de 200 caracteres como máximo (el contador de debajo se pone en rojo si se pasa), y pulsar **📨 Enviar solicitud**; **Cancelar** vuelve a la guía sin enviar nada (si ya se ha escrito algo, pregunta antes "Tienes cambios sin guardar. ¿Salir sin guardarlos?"). Si entretanto la guía ha dejado de admitir la solicitud, la pantalla lo dice con "⛔ No se puede solicitar la reapertura", el estado actual y el motivo concreto (por ejemplo, "Ya hay una solicitud de reapertura pendiente para esta guía." si otro profesor de la asignatura acaba de pedirla, o "Solo se puede solicitar la reapertura de una guía aprobada."), con **Volver a la guía** en la cabecera.

Al enviarla, se vuelve a la guía, que sigue **Aprobada** (y con su PDF) mientras el director no responda. El aviso pasa a decir que la solicitud está pendiente de respuesta, debajo aparece "📨 Solicitud de reapertura: Solicitud enviada el 12/9/2026, pendiente de respuesta", y el botón **📨 Solicitar reapertura** desaparece: solo puede haber una solicitud pendiente por guía, aunque la impartan varios profesores (si otro profesor de la asignatura ya la ha pedido, tampoco aparece). El botón tampoco aparece en las guías de cursos cerrados ni a quien dirige el programa de la guía: el director la reabre él mismo, revocando la aprobación (ver el [manual de Director de Programa](../directorPrograma/revisarYAprobarGuias.md#revocar-una-aprobación)).

La línea **Solicitud de reapertura** de la guía muestra la solicitud pendiente mientras espera respuesta y, cuando ya está respondida, la respuesta, solo mientras la guía siga en el estado en que la dejó; desaparece con el siguiente cambio de estado (por ejemplo, al enviarla de nuevo a revisión):

- "Aceptada el *fecha*: la guía vuelve a Borrador": el director la ha aceptado; la guía está en **Borrador** y se puede editar.
- "Denegada el *fecha*: *comentario del director*": la guía sigue **Aprobada**; el comentario explica por qué. Si hace falta, se puede volver a solicitar.
- "La guía se reabrió el *fecha* por revocación del director": el director revocó la aprobación por su cuenta (o corrigió la guía) antes de responder; la guía está en **Borrador**.
- "Cerrada el *fecha*: la guía pasó a revisión por un cambio en el profesorado": Admin cambió quién imparte la asignatura y la guía volvió a **En revisión**; la solicitud se cierra sola, porque la guía ya no está aprobada.

En una guía de un curso académico ya cerrado no se muestra una solicitud que se quedó sin respuesta: ya nadie puede responderla.

La misma respuesta aparece en **Inicio**, en la tabla **Mis guías**, bajo el estado de la guía, precedida de 📨, mientras la guía siga en el estado en que la dejó la respuesta (ver [Entrar y ver las asignaturas](entrarYVerTusAsignaturas.md#qué-muestra-inicio)).

## Qué no es editable aquí

El profesorado asignado lo gestiona Admin; el semestre es el de la memoria del título y no se cambia en la guía; los resultados de aprendizaje, las competencias, las metodologías docentes y las actividades formativas los gestiona el director de programa -- no el profesorado. Se muestran para dar el contexto completo de la asignatura, pero no son editables desde esta pantalla.

## Volver

[**🏠 Inicio**](entrarYVerTusAsignaturas.md#qué-muestra-inicio), arriba a la derecha, vuelve a la lista de guías.

---

<div align=center>

| [Mi perfil](miPerfil.md) | [Índice](README.md) | [Ponderaciones de evaluación](ponderacionesDeEvaluacion.md) |
|---|:-:|---|

</div>

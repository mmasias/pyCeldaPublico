<div align=right>

<sub>[Manual de Profesor](README.md)</sub>

</div>

# Ponderaciones de evaluación

## Qué es

Cada instrumento de evaluación de la asignatura (un examen, un trabajo, unas prácticas...) se registra con un porcentaje sobre la nota final.

## Cuándo se necesita

Antes de poder enviar la guía a revisión, la suma de todos los porcentajes tiene que llegar exactamente al 100%, y repartirse dentro de los márgenes que la materia tenga fijados para cada sistema de evaluación. Los sistemas son los de la memoria del título, con su código y su denominación (por ejemplo, "SE1 Pruebas teóricas finales" o "SE3 Actividades de evaluación continua y formativa"); cada uno es de evaluación continua o final.

## Cómo llegar

Desde la guía, pulsar [**🔧 Gestionar evaluación**](ponderacionesDeEvaluacion.md#qué-muestra), a la derecha del título **Evaluación**.

## Qué muestra

<div align=center>

|![](/images/RUP/01-requisitos/03-detalle-casos-uso/abrirPonderacionesEvaluacion/wireframe.svg)
|:-:
<sub>[Ver la pantalla en el prototipo navegable](/docs/PROPUESTA_WIREFRAME/profesor/abrirPonderacionesEvaluacion.md)</sub>

</div>

Una tabla con todos los instrumentos ya creados: **Instrumento**, **Sistema**, **Ponderación** y **Vinculada** (Sí o No -- ver más abajo), con el lápiz [**✏️**](ponderacionesDeEvaluacion.md#editar-un-instrumento) (Editar) y la papelera [**🗑️**](ponderacionesDeEvaluacion.md#eliminar-un-instrumento) (Eliminar) en cada fila. En la última fila, bajo **Ponderación**, el total asignado, en rojo si no suma 100%. La imagen muestra dos instrumentos aún sin confirmar (**Vinculada: No**), por eso el total sale con dos cifras (ver "Qué significa "Vinculada"" más abajo).

Si la guía está **En revisión** o **Aprobada**, o es de un curso cerrado, la pantalla sale en solo lectura: bajo la miga aparece un aviso que explica por qué, no hay botones para crear, editar ni eliminar instrumentos, y del texto de convocatorias solo se ve el texto resultante (ver [Guía en solo lectura](redactarLaGuia.md#guía-en-solo-lectura)).

Más abajo, alineada a la derecha y en pequeño porque es de referencia, la tabla **Sistemas de evaluación de la materia**: el catálogo completo de tipos de evaluación de la asignatura, con su porcentaje mínimo y máximo permitido, y cuánto hay asignado a cada uno. Si un sistema está fuera de su rango permitido, o en 0% siendo obligatorio, aparece marcado en rojo. Al pie, bajo **Asignado**, el total asignado, también en rojo si no suma 100%.

## Crear un instrumento

<div align=center>

|![](/images/RUP/01-requisitos/03-detalle-casos-uso/crearPonderacionEvaluacion/wireframe-formulario.svg)
|:-:
<sub>[Ver la pantalla en el prototipo navegable](/docs/PROPUESTA_WIREFRAME/profesor/crearPonderacionEvaluacion.md)</sub>

</div>

1. Pulsar **➕ Crear instrumento**, a la derecha de la miga.
2. Elegir el **Sistema de evaluación** de la lista desplegable.
3. Escribir una **Descripción** (por ejemplo, "Examen final" o "Trabajo en grupo").
4. Escribir la **Ponderación**, el porcentaje que vale sobre el total. Tiene que ser mayor que cero.
5. Pulsar **Guardar**; **Cancelar**, junto a él, vuelve a la lista sin crear nada.

Si la ponderación es cero o un número negativo, aparece el error "La ponderación de un instrumento debe ser mayor que cero" y no se crea nada. Si supera el máximo del sistema elegido (la lista lo indica como "máx. N%"), aparece "La ponderación supera el máximo del sistema de evaluación". El error sale en rojo encima del formulario, precedido de "Error:", y lo escrito se conserva para corregirlo. El formulario no tiene accesos a Inicio ni miga: se sale con **Guardar** o **Cancelar**.

## Editar un instrumento

<div align=center>

|![](/images/RUP/01-requisitos/03-detalle-casos-uso/editarPonderacionEvaluacion/wireframe-formulario.svg)
|:-:
<sub>[Ver la pantalla en el prototipo navegable](/docs/PROPUESTA_WIREFRAME/profesor/editarPonderacionEvaluacion.md)</sub>

</div>

1. En la tabla, pulsar el lápiz **✏️** (Editar) en la fila del instrumento.
2. Cambiar lo necesario y pulsar **Guardar**; **Cancelar**, junto a él, vuelve a la lista sin guardar.

Editar un instrumento que ya forma parte de la guía se guarda en el acto, sin pasar por [**💾 Guardar borrador**](redactarLaGuia.md#editar-y-guardar-el-temario). El cambio queda en el historial, igual que la creación de un instrumento nuevo.

## Eliminar un instrumento

<div align=center>

|![](/images/RUP/01-requisitos/03-detalle-casos-uso/eliminarPonderacionEvaluacion/wireframe.svg)
|:-:
<sub>[Ver la pantalla en el prototipo navegable](/docs/PROPUESTA_WIREFRAME/profesor/eliminarPonderacionEvaluacion.md)</sub>

</div>

1. En la tabla, pulsar la papelera **🗑️** (Eliminar) en la fila del instrumento.
2. El botón cambia a **🗑️ pulsa de nuevo para confirmar**. Pulsarlo otra vez confirma el borrado; **Cancelar** lo descarta.

Al confirmar, el instrumento desaparece de la vista al instante, pero el borrado no se hace definitivo hasta volver a la guía y pulsar [**💾 Guardar borrador**](redactarLaGuia.md#editar-y-guardar-el-temario). Si el navegador se cierra antes de guardar, el instrumento sigue existiendo la próxima vez que se entra.

## Qué significa "Vinculada"

Un instrumento **recién creado** aparece como **Vinculada: No** hasta confirmarlo con [**💾 Guardar borrador**](redactarLaGuia.md#editar-y-guardar-el-temario) en la guía -- entonces pasa a **Sí**. Es normal ver instrumentos en "No" mientras la evaluación está a medio preparar. Mientras haya instrumentos sin confirmar (o eliminados sin confirmar), el total muestra dos cifras, por ejemplo **En pantalla: 100% · Guardado: 0%**, con un aviso en ámbar: **En pantalla** es lo que ves en la lista; **Guardado** es lo que cuenta para enviar la guía a revisión, y no se pone al día hasta pulsar **💾 Guardar borrador** en la guía. La guía también avisa con **Hay ítems sin guardar** junto a ese botón. Editar un instrumento que ya estaba en **Sí** no lo devuelve a "No": el cambio se guarda en el acto (ver "Editar un instrumento").

## Texto de convocatorias

<div align=center>

|![](/images/RUP/01-requisitos/03-detalle-casos-uso/editarTextoSistemaEvaluacion/wireframe.svg)
|:-:
<sub>[Ver la pantalla en el prototipo navegable](/docs/PROPUESTA_WIREFRAME/profesor/editarTextoSistemaEvaluacion.md)</sub>

</div>

Al final de la pantalla, la sección **Texto de convocatorias** muestra el texto del apartado 5 de la guía (convocatoria ordinaria y extraordinaria). El texto **no se escribe**: sale de una plantilla, y lo único que se completa son dos datos de la convocatoria extraordinaria.

- **Plantilla**: un desplegable con cinco opciones: **Asignatura normal**, **Prácticas externas**, **Prácticas de laboratorio**, **Trabajo Fin de Grado/Máster** y **Recuperación por partes** (la extraordinaria recupera solo los módulos no superados). Mientras no se elige otra, aparece la que corresponde al carácter de la asignatura: las prácticas externas parten de **Prácticas externas**, los trabajos fin de grado de **Trabajo Fin de Grado/Máster**, y el resto de **Asignatura normal**. La de Trabajo Fin de Grado/Máster dice todavía "TEXTO PENDIENTE": su texto lo tiene que facilitar Calidad.
- **Instrumento de la convocatoria extraordinaria** y **Porcentaje recuperable en la extraordinaria** (solo con **Asignatura normal** y **Prácticas de laboratorio**): completan la frase "Esta consistirá en *[instrumento]*, con un valor del *[porcentaje]* % de la nota final de la asignatura". El instrumento va en una sola línea y con su artículo, por ejemplo "la prueba de evaluación final (Examen final teórico-práctico)"; el porcentaje es un número entero de 1 a 100.
- Debajo, en un recuadro gris, una propuesta calculada con los instrumentos de evaluación final de la lista de arriba, guardados o no: "**PROPUESTA:** *Según los instrumentos de evaluación final de la lista: la prueba de evaluación final (Examen final teórico-práctico), 50 %.*" Cambia en cuanto se crea o se elimina un instrumento, y repite sus nombres tal como están escritos: conviene revisarla antes de usarla. El botón **Usar esta propuesta**, a la derecha, la copia a los dos campos, que se pueden retocar. Si el porcentaje escrito no coincide con la suma de los instrumentos de evaluación final, aparece un aviso, que no impide guardar.
- El recuadro inferior muestra el texto resultante tal como saldrá en el documento; `[TABLA]` marca dónde va la tabla de instrumentos. Mientras falte un dato, el texto dice "pendiente de concretar" en su lugar, y **la guía no se puede enviar a revisión** (ver [Enviar, previsualizar y descargar](enviarPrevisualizarYDescargar.md)).
- Los cambios se guardan con **💾 Guardar texto de convocatorias**; mientras hay cambios sin guardar aparece "(cambios sin guardar)", y al guardar, "Texto de convocatorias guardado.".
- Este guardado es independiente de [**💾 Guardar borrador**](redactarLaGuia.md#editar-y-guardar-el-temario): se confirma en el momento. Salir de la pantalla sin guardar no avisa y descarta el cambio.

Tras el texto de convocatorias, el documento oficial incluye siempre un párrafo fijo, **Régimen de uso de inteligencia artificial en las actividades de evaluación**, que remite al Protocolo de Medidas para Garantizar la Calidad y la Integridad Académicas de UNEATLANTICO. Ese párrafo no es editable y aparece en toda guía.

## Volver

Bajo la cabecera, el título de la pantalla es una miga: **sigla del programa · nombre de la asignatura › Evaluación** (por ejemplo, **GII · Programación I › Evaluación**). [**GII · Programación I**](redactarLaGuia.md#qué-muestra) es un solo enlace que vuelve a la guía docente; [**🏠 Inicio**](entrarYVerTusAsignaturas.md#qué-muestra-inicio), arriba a la derecha, vuelve a la lista de guías. Un nombre de asignatura largo aparece recortado con puntos suspensivos; al pasar el ratón se ven el nombre completo del programa y el de la asignatura.

---

<div align=center>

| [Redactar la guía](redactarLaGuia.md) | [Índice](README.md) | [Referencias bibliográficas](referenciasBibliograficas.md) |
|---|:-:|---|

</div>

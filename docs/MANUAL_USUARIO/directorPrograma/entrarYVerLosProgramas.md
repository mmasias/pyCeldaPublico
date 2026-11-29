<div align=right>

<sub>[Manual de Director de Programa](README.md)</sub>

</div>

# Entrar y ver los programas

## Cómo entrar

El acceso es el mismo mecanismo que para el profesorado: iniciar sesión con la cuenta de correo de la universidad dada de alta por Admin, mediante el botón **🔑 Iniciar sesión** de la pantalla de entrada (**Módulo docente: Profesores y Directores de Grado**), que autentica con Google. En la esquina superior derecha del recuadro gris del logo hay un pequeño **cuadrado azul**: es el enlace a la pantalla de entrada del **módulo de administración** (el azul es el color de la barra de ese modo); para volver hay otro cuadrado, naranja, en la misma esquina de esa pantalla. Al pie de esa pantalla, en pequeño, se ve la versión de la aplicación y la de esquema (p. ej. `Versión v0.11.8 · esquema 2`). Tras iniciar sesión, la pantalla de destino es **Inicio**. Todas las pantallas del modo académico llevan una **barra naranja** fija en el borde superior de la ventana, la señal de que se está en el modo del profesorado y los directores (el modo Admin tiene una barra azul). En las pantallas que solo ve el director (las de un programa, sus materias, asignaturas, catálogos y la guía abierta desde [**📄 Guías**](revisarYAprobarGuias.md#qué-muestra)), la barra naranja lleva arriba a la izquierda, a la altura del título, la etiqueta **Vista de Dirección** (con la sigla del programa, p. ej. "Vista de Dirección · GII", cuando la pantalla la conoce); está siempre visible, también al bajar por la pantalla. Si la cuenta es también profesor de una asignatura, la misma guía abierta desde **Mis guías** lleva en su lugar la etiqueta **Vista de Docente**: es la vista del profesor (también en **Mi perfil**). **Inicio** no lleva etiqueta: reúne los dos papeles. Esas pantallas tienen además un **fondo hueso claro** (un blanco ligeramente cálido), para distinguirlas de un vistazo; las del profesor, en cambio, tienen el fondo blanco. Si la cuenta es también profesor de una asignatura, la misma guía abierta desde **Mis guías** lleva en su lugar la etiqueta **Vista de Docente**: es la vista del profesor (también en **Mi perfil**). **Inicio** no lleva etiqueta: reúne los dos papeles.

La sesión dura 12 horas. Si al guardar en un formulario de crear o editar (resultados de aprendizaje, asignatura del programa, actividades formativas de la asignatura o de la materia, metodología de la materia, asociar una metodología o un resultado de aprendizaje a la materia, sistema de evaluación) la sesión ha caducado, el formulario no se cierra ni se pierde lo escrito: aparece "⚠️ Tu sesión ha caducado. No pierdes lo escrito: entra de nuevo en otra pestaña y, al volver aquí, repite la acción." El enlace abre la entrada en una pestaña nueva; tras entrar, se vuelve a la pestaña del formulario y se pulsa otra vez el botón. Lo mismo al importar las actividades formativas de otra asignatura, al rechazar una guía o revocar su aprobación y al denegar una solicitud de reapertura: el motivo o el comentario escrito se conserva.

## Qué muestra Inicio

<div align=center>

|![](/images/RUP/01-requisitos/03-detalle-casos-uso/abrirInicio/wireframe.svg)
|:-:
<sub>[Ver la pantalla en el prototipo navegable](/docs/PROPUESTA_WIREFRAME/directorPrograma/abrirInicio.md)</sub>

</div>

Arriba, el título **Inicio** y, a la derecha, [**🎓 Mis programas**](entrarYVerLosProgramas.md#mis-programas), [**🪪 Mi perfil**](../profesor/miPerfil.md) (si la cuenta está dada de alta también como profesor) y, separado, **🚪 Cerrar sesión**. Inicio no muestra la tabla de programas: está en **🎓 Mis programas** (ver más abajo).

**Inicio** reúne lo que espera la decisión del director en el curso activo de los programas que dirige en el bloque **Pendientes de tu revisión**. El encabezado dice cuánto hay de cada tipo (p. ej. "Pendientes de tu revisión: 5 guías en revisión y 2 solicitudes de reapertura"). Debajo, una tabla con una fila por cada [solicitud de reapertura](revisarYAprobarGuias.md#responder-a-una-solicitud-de-reapertura) pendiente del profesorado y por cada guía **En revisión**, con el **Programa** (enlace a su lista de [**📄 Guías**](revisarYAprobarGuias.md#qué-muestra)), la **Asignatura**, qué está **Pendiente** ("📨 Solicitud de reapertura", con el motivo debajo, en cursiva, o "🚦 En revisión"), la **Fecha** (de la solicitud, o de la última actualización de la guía en revisión) y el botón **📂 Abrir**, que abre la guía en la vista de Dirección para decidir. Primero van las solicitudes de reapertura y después las guías en revisión; dentro de cada grupo, de la más antigua a la más reciente. Una solicitud solo aparece mientras su guía sigue **Aprobada**: si la guía deja de estarlo por cualquier camino (una revocación, una corrección del director o un cambio del profesorado hecho por Admin), la solicitud se cierra sola. Si no hay nada pendiente, en su lugar se lee "Nada pendiente de tu revisión"; si los pendientes no se pueden cargar, se dice con un mensaje de error.

Si la cuenta está dada de alta también como profesor, Inicio muestra además la sección **Mis guías**, con las asignaturas que tiene asignadas (las imparta o sea su responsable); es el caso que muestra la imagen. En ese caso hay que confirmar antes el perfil académico del curso con **🪪 Mi perfil** (ver el [manual de Profesor](../profesor/README.md)): mientras no esté confirmado, Inicio solo muestra el aviso, sin el bloque de pendientes ni **Mis guías**.

## Mis programas

<div align=center>

|![](/images/RUP/01-requisitos/03-detalle-casos-uso/abrirProgramas/wireframe-porDirector.svg)
|:-:
<sub>[Ver la pantalla en el prototipo navegable](/docs/PROPUESTA_WIREFRAME/directorPrograma/abrirProgramas.md)</sub>

</div>

**🎓 Mis programas**, arriba a la derecha, lleva a la tabla de programas a cargo: **Nombre**, **Código** y **Estado**, con el botón [**📂 Abrir**](entrarYVerLosProgramas.md#la-vista-general) de cada uno. Si la cuenta no dirige ningún programa, aparece el mensaje "No diriges ningún programa".

## Dentro de un programa

Todas las pantallas de un programa tienen la misma estructura:

1. Arriba, el **nombre del programa** y, a la derecha, los accesos generales: [**🏠 Inicio**](entrarYVerLosProgramas.md#qué-muestra-inicio), [**🎓 Mis programas**](entrarYVerLosProgramas.md#mis-programas), [**🪪 Mi perfil**](../profesor/miPerfil.md) (si la cuenta está dada de alta también como profesor) y, separado, **🚪 Cerrar sesión**.
2. Debajo, la **franja de pestañas** del programa, con fondo propio, en dos filas: arriba, las del trabajo diario, [**📋 Vista general**](entrarYVerLosProgramas.md#la-vista-general) y [**📄 Guías**](revisarYAprobarGuias.md#qué-muestra); debajo, algo más pequeñas, las de la estructura del programa, [**📚 Materias**](gestionarMaterias.md#qué-muestra), [**🎯 Resultados de aprendizaje**](resultadosDeAprendizaje.md#qué-muestra), [**🧭 Competencias**](competencias.md#qué-muestra), [**🧩 Metodologías**](metodologiasDelPrograma.md#qué-muestra), [**🏋️ Actividades formativas**](metodologiasDelPrograma.md#qué-muestra-1) y [**📘 Asignaturas**](gestionarAsignaturasDePrograma.md#qué-muestra). La pestaña de la sección en la que se está aparece marcada en oscuro, en cualquiera de las dos filas. En el resto de este manual se cita simplemente como "la franja del programa".
3. Bajo la franja, el **título de la sección** y, a su derecha, su acción o sus datos (por ejemplo, **➕ Crear** o **➕ Asociar**).
4. El contenido.

Al abrir un elemento (una materia, una asignatura, un resultado de aprendizaje, una competencia o una guía), la pestaña de su sección sigue marcada y el título indica dónde se está: por ejemplo, **📚 Materias › Programación**. La primera parte, **📚 Materias**, es un enlace que vuelve a la lista. Desde estas pantallas no hay botones "Volver": se vuelve con la pestaña o con ese enlace. Los formularios y las pantallas de confirmación (asociar, quitar, eliminar) sí tienen su **Cancelar**; si la acción está bloqueada ("⛔ No se puede eliminar"), la salida es **Volver a...**. En los formularios, si se ha escrito o cambiado algo, **Cancelar** pregunta "Tienes cambios sin guardar. ¿Salir sin guardarlos?" antes de descartarlo, y en los largos (las actividades formativas de una asignatura o de una materia) aparece también un **Guardar** arriba en cuanto hay cambios, con el aviso "Tienes cambios sin guardar.".

## La vista general

<div align=center>

|![](/images/RUP/01-requisitos/03-detalle-casos-uso/abrirPrograma/wireframe-porDirectorPrograma.svg)
|:-:
<sub>[Ver la pantalla en el prototipo navegable](/docs/PROPUESTA_WIREFRAME/directorPrograma/abrirPrograma.md)</sub>

</div>

**📋 Vista general** es la pestaña con la que se abre un programa. Muestra las **Guías** del curso vigente (ver el capítulo [Revisar y aprobar guías](revisarYAprobarGuias.md)) y, a la derecha del título, el **Código** y el **Estado** del programa y, si se ha importado del RUCT, su **Código RUCT**, su **Denominación oficial** y su **Norma** (RD 1393/2007 o RD 822/2021, la norma con la que se verificó la memoria del título).

---

<div align=center>

|  | [Índice](README.md) | [Gestionar materias](gestionarMaterias.md) |
|---|:-:|---|

</div>

<div align=right>

<sub>[Manual de Profesor](README.md)</sub>

</div>

# Entrar y ver las asignaturas

## Cómo entrar

1. Abrir pyCelda en el navegador. Aparece la pantalla **Módulo docente: Profesores y Directores de Grado** con el botón **🔑 Iniciar sesión** (la autenticación es con Google) y, en la misma línea, los enlaces a los manuales. En la esquina superior derecha del recuadro gris del logo hay un pequeño **cuadrado azul**: es el enlace a la pantalla de entrada del **módulo de administración** (el azul es el color de la barra de ese modo); para volver hay otro cuadrado, naranja, en la misma esquina de esa pantalla. Al pie, en pequeño, se ve la versión de la aplicación y la de esquema (p. ej. `Versión v0.11.8 · esquema 2`).
2. Pulsar el botón e iniciar sesión con la cuenta de correo de la universidad dada de alta por Admin. Con otra cuenta, el acceso no se completa. Quien trabaja en dos universidades tiene una ficha en cada una y entra con el correo de la universidad en la que va a trabajar: con el correo de una no se entra en la otra.
3. Tras iniciar sesión, la pantalla de destino es **Inicio**. Todas las pantallas del modo académico llevan una **barra naranja** fija en el borde superior de la ventana: es la señal de que se está en el modo del profesorado y los directores (el modo Admin tiene una barra azul). Si la cuenta, además de profesor, dirige algún programa, la barra lleva arriba a la izquierda la etiqueta **Vista de Docente** en la guía, sus pantallas y Mi perfil, y **Vista de Dirección** en las del programa: así se sabe con qué papel se mira cada pantalla.

Si la cuenta no está dada de alta como profesor, corresponde contactar con Admin: pyCelda no permite crear una cuenta propia desde la pantalla de entrada.

## Primero, confirmar el perfil del curso

Al empezar cada curso académico, el perfil académico hay que confirmarlo una vez. Mientras no esté confirmado, **Inicio** no muestra las guías, sino el aviso "Debes confirmar tu perfil académico de este curso antes de continuar", que remite al botón [**🪪 Mi perfil**](miPerfil.md) de arriba a la derecha. El capítulo [Mi perfil](miPerfil.md) explica cómo hacerlo; al guardar el perfil, Inicio ya muestra las guías.

## Qué muestra Inicio

<div align=center>

|![](/images/RUP/01-requisitos/03-detalle-casos-uso/abrirInicio/wireframe.svg)
|:-:
<sub>[Ver la pantalla en el prototipo navegable](/docs/PROPUESTA_WIREFRAME/profesor/abrirInicio.md)</sub>

</div>

La imagen corresponde a una cuenta que, además de profesor, dirige un programa: por eso lleva arriba el acceso [**🎓 Mis programas**](../directorPrograma/entrarYVerLosProgramas.md#mis-programas) y el bloque **Pendientes de tu revisión**. Sin esa función, la cabecera solo tiene [**🪪 Mi perfil**](miPerfil.md) y **🚪 Cerrar sesión**, y el bloque no aparece.

En **Inicio** aparece la sección **Mis guías**. Si Admin ha activado un semestre en el curso, la sección muestra solo las asignaturas de ese semestre, y el desplegable a la derecha del título ("Semestre 1 (activo)") permite cambiar a **Todas**; sin semestre activado se ven todas, sin desplegable. Si en el semestre activo no hay ninguna asignatura, aparece "No tienes asignaturas en el semestre N.". Debajo del título, una línea resume cuántas guías de las mostradas hay en cada estado (por ejemplo, "6 guías: 1 rechazada, 2 en borrador, 3 aprobadas"), empezando por lo que más pide atención. Debajo, una tabla con una fila por cada asignatura asignada en el curso, se imparta o solo se sea responsable de ella (con el filtro, solo las del semestre activo).

Columnas de la tabla:

- **Asignatura**.
- **Código**: el código de la asignatura.
- **Programa** (si la misma asignatura se imparte en varios programas, aparece una fila por programa).
- **Curso**: el curso en números romanos y el semestre por defecto combinados (p. ej. **II-s1**). La tabla se ordena por semestre, luego curso y nombre.
- **Carácter**: Básica, Obligatoria, Optativa, etc.
- **Estado**: el estado actual de la guía docente de esa asignatura -- Borrador, En revisión, Aprobada o Rechazada --, escrito sobre un fondo de color para distinguirlos de un vistazo. Si la guía se ha rechazado o se ha revocado su aprobación, el comentario del director aparece debajo, en cursiva. Si el director ha respondido a una [solicitud de reapertura](redactarLaGuia.md#solicitar-la-reapertura-de-una-guía-aprobada) de la guía, debajo aparece la respuesta precedida de 📨 (por ejemplo, "📨 Denegada el 14/9/2026: ..."), mientras la guía siga en el estado en que la dejó. El significado de cada estado se explica en el capítulo [Redactar la guía](redactarLaGuia.md).
- **Guía**: el botón [**📂 Abrir**](redactarLaGuia.md#qué-muestra), que lleva a la guía correspondiente. Si el botón no aparece en una fila, es que esa asignatura todavía no tiene una guía creada -- corresponde avisar a Admin.

Si la cuenta no tiene asignaturas asignadas este curso, en lugar de la tabla aparece el mensaje "No tienes asignaturas asignadas.".

Si la cuenta también dirige algún programa y hay guías esperando su revisión, Inicio lo indica en el bloque **Pendientes de tu revisión**, encima de **Mis guías** (ver el [manual de Director de Programa](../directorPrograma/README.md)).

## Moverse por pyCelda

Arriba a la derecha de cada pantalla están siempre los mismos accesos, en este orden:

- [**🏠 Inicio**](entrarYVerTusAsignaturas.md#qué-muestra-inicio): vuelve a esta pantalla desde cualquier sitio.
- [**🎓 Mis programas**](../directorPrograma/entrarYVerLosProgramas.md#mis-programas): solo si la cuenta dirige algún programa.
- [**🪪 Mi perfil**](miPerfil.md): el perfil académico del curso.
- Las pantallas de evaluación, bibliografía y planificación no tienen botón de volver: su título es una miga, por ejemplo **GII · Programación I › Evaluación**, y pulsar [**GII · Programación I**](redactarLaGuia.md#qué-muestra) vuelve a la guía. La sigla del programa va delante porque un mismo nombre de asignatura puede estar en varios programas. La guía lleva el mismo título, y los formularios de crear, editar e importar indican la asignatura y el programa.
- Al final, algo separado para no pulsarlo por error, **🚪 Cerrar sesión**.

No aparece el acceso de la pantalla en la que ya se está. En los formularios de crear o editar no hay accesos: se sale con **Guardar** o con **Cancelar**. Si se ha escrito o cambiado algo, **Cancelar** pregunta "Tienes cambios sin guardar. ¿Salir sin guardarlos?" antes de descartarlo.

---

<div align=center>

|  | [Índice](README.md) | [Mi perfil](miPerfil.md) |
|---|:-:|---|

</div>

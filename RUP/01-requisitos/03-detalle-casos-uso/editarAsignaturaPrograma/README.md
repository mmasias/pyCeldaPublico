<div align=right>

<sub>[Modelo del dominio](/RUP/00-modelo-del-dominio/README.md) / [Actores y casos de uso](/RUP/01-requisitos/01-actores-casos-uso/README.md) / [**Detalle**](/RUP/01-requisitos/03-detalle-casos-uso/README.md) / [Análisis](/RUP/02-analisis/casos-uso/editarAsignaturaPrograma/README.md) / [Diseño](/RUP/03-diseño/casos-uso/editarAsignaturaPrograma/README.md) / [Mockups navegables](/docs/PROPUESTA_WIREFRAME/README.md)</sub><br><sub>Subconjunto público de [pyCelda](https://github.com/mmasias/pyCelda) -- incluye modelo de dominio, requisitos, análisis y diseño completos; desarrollo solo para 5 casos de uso elegidos como ejemplo. Sin dashboard de seguimiento.</sub>

</div>

# pyCelda > editarAsignaturaPrograma()

> |[🏠️](/README.md)|[DdC](/images/RUP/01-requisitos/01-actores-casos-uso/diagramaContextoDirectorPrograma.svg)|**Detalle**|[Análisis](/RUP/02-analisis/casos-uso/editarAsignaturaPrograma/README.md)|[Diseño](/RUP/03-diseño/casos-uso/editarAsignaturaPrograma/README.md)|Desarrollo|Pruebas|
> |-|-|-|-|-|-|-|

<div align=center>

|![](/images/RUP/01-requisitos/03-detalle-casos-uso/editarAsignaturaPrograma/especificacion.svg)|
|-|
|<div align=right><sup>Código fuente: [especificacion.puml](especificacion.puml)</sup></div>|

</div>

<div align=center>

|![](/images/RUP/01-requisitos/03-detalle-casos-uso/editarAsignaturaPrograma/wireframe-completo.svg)|
|-|
|<div align=right><sup>Código fuente: [wireframes.puml](wireframes.puml)</sup></div>|

</div>

<div align=center>

|![](/images/RUP/01-requisitos/03-detalle-casos-uso/editarAsignaturaPrograma/wireframe-semestre-bloqueado.svg)|
|-|
|<div align=right><sup>Código fuente: [wireframes.puml](wireframes.puml)</sup></div>|

</div>

<div align=center>

|![](/images/RUP/01-requisitos/03-detalle-casos-uso/editarAsignaturaPrograma/wireframe-aviso-memoria.svg)|
|-|
|<div align=right><sup>Código fuente: [wireframes.puml](wireframes.puml)</sup></div>|

</div>

## Información del caso de uso

<div align=center>

|Atributo|Valor|
|-|-|
|**Actor**|`DirectorPrograma`, `Admin`|
|**Objetivo**|Modificar los datos de una `AsignaturaPrograma` de su `Programa`|
|**Tipo**|Primario, esencial|
|**Nivel**|Objetivo de usuario|

</div>

**Único caso de edición del catálogo, compartido por `DirectorPrograma` y `Admin`** (ficha única, caso de uso reutilizado por `Admin`, mismo patrón que [`abrirAsignaturaPrograma()`](../abrirAsignaturaPrograma/README.md); ver [actoresCasosUsoDirectorPrograma.puml](/RUP/01-requisitos/01-actores-casos-uso/actoresCasosUsoDirectorPrograma.puml) y [actoresCasosUsoAdminOperativa.puml](/RUP/01-requisitos/01-actores-casos-uso/actoresCasosUsoAdminOperativa.puml)). Edita los 9 atributos propios de una vez, sin distinguir en el formulario entre los de identidad (`curso`, `carácter`, `idioma`, `semestre por defecto`), la configuración (`sesiones mínimas`) y los de override (`nombre`, `ects`, `contenido`, `requisitos previos`) -- esa distinción sí importa en [`crearAsignaturaPrograma()`](../crearAsignaturaPrograma/README.md) (dónde hay valor heredado que mostrar de partida), no aquí, donde todos los campos ya tienen un valor propio que mostrar. Único matiz: `semestre por defecto` deja de estar siempre disponible -- ver `<<choice>>` a continuación.

**`requisitos previos` (discussion [#259](https://github.com/mmasias/pyCelda/discussions/259), ítem 2 del backlog de [#217](https://github.com/mmasias/pyCelda/discussions/217))**: atributo de texto plano nuevo de `AsignaturaPrograma`, editable aquí junto a `contenido` (misma familia de campo de override redactado). Sustituye el literal `_REQUISITOS_PREVIOS_AQUI_` que la guía docente rendía crudo; el render lo lee **en vivo**, así que editarlo cambia el texto de las guías ya `Aprobada` que lo referencian. Es deliberado: decidido en [#893](https://github.com/mmasias/pyCelda/issues/893) (cierra [#219](https://github.com/mmasias/pyCelda/issues/219)), es un dato de la memoria, no se congela en la guía y su edición es una corrección, con aviso previo y fila de historial en las aprobadas. `Admin` edita este mismo campo (ver nota de paridad a continuación).

**`sesiones mínimas` (issue [#808](https://github.com/mmasias/pyCelda/issues/808))**: el mínimo de `Sesion` vinculadas que exige la regla `c3` de [`enviarGuiaARevision()`](../enviarGuiaARevision/README.md) para enviar una guía a revisión (discussion [#206](https://github.com/mmasias/pyCelda/discussions/206)). Hasta #808 solo lo editaba `Admin`; ahora también `DirectorPrograma`, desde este mismo formulario. Obligatorio, entero entre 0 y 100 (0 para asignaturas sin sesiones, como TFG o prácticas, issue [#804](https://github.com/mmasias/pyCelda/issues/804)); fuera de esa cota el backend responde `422` y no guarda nada. La `Guia` lo lee en vivo, así que el cambio vale de inmediato para todas las guías de la asignatura: no hay copia en la `Guia` que sincronizar. El formulario lo acompaña de la aclaración "Mínimo de sesiones para poder enviar una guía a revisión (0-100; 0 si la asignatura no tiene sesiones)" y la ficha de [`abrirAsignaturaPrograma()`](../abrirAsignaturaPrograma/README.md) del `DirectorPrograma` lo muestra como "Sesiones mínimas para enviar a revisión".

**Paridad `Admin` con `DirectorPrograma` (issue [#602](https://github.com/mmasias/pyCelda/issues/602))**: `Admin` gana esta transición como vía de corrección excepcional, con paridad completa con `DirectorPrograma` -- los 9 atributos de arriba, incluido `contenido` (el override que gobierna a Director y Profesor), sin alcance por programa (`Admin` no tiene programa propio). Además de esos 9, `Admin` conserva el atributo que solo él edita (`materia`), que no pertenece a este caso de uso compartido (`sesiones mínimas` también era solo suyo hasta el issue [#808](https://github.com/mmasias/pyCelda/issues/808)) y el `<<choice>>` de `semestreDefault` aplica igual para ambos actores. Mismo patrón de corrección que [#599](https://github.com/mmasias/pyCelda/issues/599). Cierra también un hueco anterior: el `editarAsignaturaProgramaAdmin()` que ya existía (`materia`, `curso`, `carácter`, `sesiones mínimas`) nunca tuvo su self-loop en el diagrama de contexto de `Admin`.

**Resuelto (2026-08-19): `<<choice>>` de bloqueo sobre `semestreDefault`**. El [modelo del dominio](/RUP/00-modelo-del-dominio/README.md) señala `semestreDefault` como invariante una vez que alguna `Guia` se ha creado apoyándose en él -- no antes. Con el hilo `Guia` (L7-L9) ya cerrado hasta Desarrollo, la condición es comprobable, así que el `<<choice>>` señalado como pendiente desde antes de L7-L9 se formaliza ahora. **No es el mismo patrón que `editarCursoAcademico()`**: allí el `<<choice>>` bloquea el caso de uso entero (solo edita 2 campos, ambos parte de la misma invariante); aquí edita 9 campos y solo uno es condicionalmente invariante, así que el `<<choice>>` bifurca la presentación del formulario, no el caso de uso -- una rama presenta los 9 campos editables, la otra presenta los 8 no condicionados más `semestreDefault` bloqueado con su motivo visible. Ambas ramas son camino feliz (verde): no hay fallo de precondición del sistema, solo una variante de qué campos admite el formulario.

**Cambio de materia con competencias (issue [#761](https://github.com/mmasias/pyCelda/issues/761), variante `Admin`)**: solo `Admin` puede cambiar la `Materia` de una `AsignaturaPrograma` (y solo sin guías). Las competencias de la asignatura son subconjunto de las de su materia, así que el cambio se rechaza si alguna de ellas no está en la nueva `Materia`: el sistema presenta el mensaje con los códigos que faltan y no guarda nada. Mismo patrón de rechazo con mensaje que el bloqueo del semestre, sin rama nueva en la especificación.

**Tope de longitud del `contenido`** (issue [#669](https://github.com/mmasias/pyCelda/issues/669)): el `contenido` no puede pasar de 10.000 caracteres (`LIMITE_CONTENIDO_GUIA`, el mismo tope que `Guia.contenido`), ni editado por `DirectorPrograma` ni por `Admin`. Si se supera, el backend responde `422` con `El contenido supera el límite de 10.000 caracteres` y no se modifica nada. Barrera de entrada, no precondición del dominio: no abre rama en el `<<choice>>` de `semestreDefault` ni añade otro. El campo del cliente lleva `maxlength` 10.000, sin contador visible.

**Corrección de un dato de la memoria**: lo que este caso de uso cambia y la guía muestra -- nombre, carácter, ECTS, curso, idioma y requisitos previos de la asignatura y, en la variante de `Admin`, su materia (la guía pinta la presencialidad de las actividades y las descripciones propias de metodologías de la materia; como solo se puede cambiar con todas las guías en `Borrador`, el aviso dirá que ninguna está aprobada) (el contenido, las sesiones mínimas y el semestre por defecto no salen en la guía y no avisan) -- es contrato con ANECA (dato de la memoria verificada) y la guía lo lee en vivo. Cambiarlo es corregir un error de carga y llega a todas las guías que lo muestran, de todos los cursos, aprobadas incluidas. Antes de guardar, si el cambio alcanza alguna guía, el sistema abre una ventana con el aviso "Este dato pertenece a la memoria. Cambiarlo corrige 3 guías, 1 de ellas aprobada." -- con concordancia: "1 guía, que está aprobada", "2 de ellas aprobadas", "ninguna aprobada" -- y, debajo, "Ver las N guías", plegado, con la lista de guías afectadas (aprobadas primero) (wireframe `wireframe-aviso-memoria`, común a todos los casos de uso que editan datos de la memoria); con **Guardar** se guarda, con **Cancelar** (o Escape) se vuelve al formulario sin guardar nada. Si N es 0, o si el guardado no cambia ningún dato que la guía muestre, se guarda sin aviso. Cada guía aprobada afectada recibe una fila en su historial como corrección del contrato, con el autor real, el dato y los valores anterior y nuevo (ver [consultarHistorialCambios()](/RUP/01-requisitos/03-detalle-casos-uso/consultarHistorialCambios/README.md)); la guía no cambia de estado.

## Notas de diseño y trazabilidad

- Issue [#893](https://github.com/mmasias/pyCelda/issues/893) (cierra [#219](https://github.com/mmasias/pyCelda/issues/219)): paso de confirmación con N y M y fila de historial `campo=correccion_contrato` en las guías aprobadas afectadas. El aviso es una ventana de confirmación propia, montada una sola vez en la aplicación ([#900](https://github.com/mmasias/pyCelda/issues/900)), con el wireframe `wireframe-aviso-memoria`, común a los casos de uso que editan datos de la memoria (dibuja la lista desplegada; por defecto sale plegada). Cada guía de la lista enlaza a su ficha en pestaña nueva (Admin, que no tiene ficha de la guía, a su vista previa) para no perder el formulario; foco inicial en Cancelar, Escape cancela. El texto con concordancia lo genera el backend en la consulta previa. Lo calcula la misma petición con `?simular=1`, que no escribe. Modelo: [Modelo del dominio](/RUP/00-modelo-del-dominio/README.md), entrada "Datos de la memoria".
- Wireframe alineado con la pantalla construida (#858): barra "Vista de Dirección · GII", título "Editar asignatura del programa" con Cancelar en la cabecera, línea "Programa: GII -- ..."; campos cortos en cuadrícula de dos pares por fila (Nombre/ECTS, Curso/Semestre por defecto, Carácter/Idioma, Sesiones mínimas con su ayuda), todos campos de texto (Carácter e Idioma no son desplegables); Contenido y Requisitos previos como áreas de texto, con la ayuda "Vacío o 'No aplica' se guardan como 'No aplica' en la guía docente"; Guardar y Cancelar al pie. Regla de presentación: con cambios sin guardar aparece también un Guardar arriba con el aviso "Tienes cambios sin guardar.", y en la variante bloqueada el semestre es un campo deshabilitado (Salt no pinta el deshabilitado; lo indica la ayuda).

- Wireframe alineado con la pantalla construida (#873): nueva variante `wireframe-admin`: título "Editar asignatura del programa" sin botones en la cabecera, línea "Asignatura: Programación I" (sin línea del programa) y los campos en una sola columna, en este orden: Materia (desplegable, solo `Admin`), Curso, Carácter (desplegable), Sesiones mínimas con su ayuda "Mínimo de sesiones para poder enviar una guía a revisión (0-100).", Idioma, Semestre por defecto, Nombre, ECTS; Contenido y Requisitos previos como áreas de texto; Guardar y Cancelar al pie. Reglas de presentación: con guías ya creadas, Materia queda deshabilitada con "Ya existen guías creadas -- no editable." y Semestre por defecto con "Ya existen guías creadas con este semestre por defecto -- no editable." (sin variante propia de `Admin`); con cambios sin guardar aparece también un Guardar arriba con "Tienes cambios sin guardar."

## Referencias

- [Diagrama de contexto de Admin](/RUP/01-requisitos/01-actores-casos-uso/diagramaContextoAdmin.puml) -- `ASIGNATURA_PROGRAMA_ABIERTO --> ASIGNATURA_PROGRAMA_ABIERTO : editarAsignaturaPrograma()`
- [Diagrama de contexto de DirectorPrograma](/RUP/01-requisitos/01-actores-casos-uso/diagramaContextoDirectorPrograma.puml) -- `ASIGNATURA_PROGRAMA_ABIERTO --> ASIGNATURA_PROGRAMA_ABIERTO : editarAsignaturaPrograma()`
- [actoresCasosUsoDirectorPrograma.puml](/RUP/01-requisitos/01-actores-casos-uso/actoresCasosUsoDirectorPrograma.puml) -- catálogo de casos de uso de `DirectorPrograma` sobre `AsignaturaPrograma`
- [Modelo del dominio](/RUP/00-modelo-del-dominio/modeloDominio.puml) -- `AsignaturaPrograma{nombre, curso, caracter, idioma, ects, semestreDefault, contenido, requisitosPrevios, sesionesMinimas, estado}`; README, herencia de `nombre`/`ects`/`contenido`, invarianza condicional de `semestreDefault`, `requisitosPrevios` como texto plano en vivo (discussion [#259](https://github.com/mmasias/pyCelda/discussions/259))

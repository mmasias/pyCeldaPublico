# Caso de estudio: el requisito es un elemento vivo

Volver: [Al inicio](/README.md) / Fuentes: [issues y discussions transcritos](requisitoVivo-fuentes.md)

Dos cambios de requisitos de pyCelda que llegaron **después** de que el requisito estuviera escrito, implementado y en producción. Los artefactos están enlazados para seguirlos de punta a punta: requisitos, análisis, diseño, wireframes y manuales. La idea que se quiere mostrar es que un requisito no se cierra nunca del todo. Cambia, y si está bien escrito y conectado con el resto, el cambio se localiza, se acota, se decide y se resuelve.

**Cómo leer los enlaces:**

- **Artefactos.** Cada enlace apunta a una versión fija del repositorio: el commit de "antes" del cambio o el de "después". Así el caso no caduca aunque el proyecto siga avanzando, y se puede abrir el mismo fichero en los dos momentos y compararlos.
- **Issues y discussions.** Viven en el repositorio privado de pyCelda. Aquí se enlazan a su [transcripción](requisitoVivo-fuentes.md), con los datos personales retirados.
- **Commits.** Los que se citan sin enlace son del repositorio privado.

## El patrón común

Los dos casos siguen los mismos cinco pasos:

1. **El requisito estaba escrito**, en un artefacto con fecha: un diagrama de estados del modelo del dominio en el primer caso, un caso de uso con sus salidas enumeradas en el segundo.
2. **Se implementó conforme a lo escrito.** No es un bug de programación: el código hacía lo que el requisito decía.
3. **Algo de fuera lo pone en cuestión**: un usuario real en la beta en el primer caso, un cambio de negocio en el segundo.
4. **Se decide y se escribe la decisión antes de tocar código**: un issue con las decisiones numeradas y, como primer commit, los artefactos de requisitos ya cambiados.
5. **La trazabilidad acota el impacto**: qué casos de uso cambian, qué wireframes, qué tests fijaban el comportamiento anterior y qué apartados del manual hay que reescribir. Nada de esto se descubre leyendo el código entero: se sigue desde el artefacto que cambió.

---

## Caso 1. Qué significa que una guía esté "En revisión"

### El requisito original

La `Guia` docente tiene un ciclo de vida modelado como diagrama de estados en el modelo del dominio: `Borrador`, `EnRevision`, `Aprobada` y `Rechazada`. En agosto de 2026 se decidió que el profesor podía seguir corrigiendo mientras la guía estaba en revisión y volver a enviarla sin esperar al director. El diagrama decía:

- `EnRevision -> EnRevision`: el profesor "corrige y reenvía sin esperar decisión".
- `Aprobada -> Borrador` y `Aprobada -> EnRevision`: el profesor "detecta un error" y vuelve a trabajar sobre una guía ya aprobada.

Diagrama de estados **antes del cambio**: [guia.puml](https://github.com/mmasias/pyCeldaPublico/blob/c6153e46/RUP/00-modelo-del-dominio/estados-entidades/guia.puml) / [SVG](https://github.com/mmasias/pyCeldaPublico/blob/c6153e46/images/RUP/00-modelo-del-dominio/estados-entidades/guia.svg).

Así se construyó, y así funcionó en producción durante meses.

### Lo que lo puso en cuestión

En la beta con profesores (septiembre de 2026), un profesor probó a escribir en su guía llamando a la API directamente mientras la guía estaba `EnRevision`. Funcionó: creó una sesión nueva en una guía que el director estaba revisando, y el director no recibió ninguna señal. Al día siguiente, un segundo profesor lo reprodujo desde la interfaz normal, sin tocar la API. Issue [#296](requisitoVivo-fuentes.md#issue-296).

Lo instructivo es que **el código cumplía el requisito**. El requisito permitía corregir en revisión, y el código lo permitía. El fallo estaba en el requisito: "En revisión" no significaba nada para el director, porque lo que estaba revisando podía cambiar mientras lo leía.

### La decisión, escrita antes del código

El issue [#892](requisitoVivo-fuentes.md#issue-892) hace tres cosas:

- deja constancia del estado real, con ficheros y líneas;
- recoge siete decisiones numeradas;
- enumera qué artefactos cambian.

Las decisiones centrales:

- **Guía congelada para el profesor en `EnRevision` y `Aprobada`.**
- **Caso de uso nuevo `retirarGuiaDeRevision()`**, que sustituye al "corrige y reenvía".
- **Tabla de transiciones permitidas**: cada acción solo desde los estados del diagrama.

El primer commit no fue código, sino el RUP: 68 ficheros de requisitos, análisis, diseño y manuales. El cambio en el diagrama de estados es este:

```diff
-EnRevision --> Borrador : Profesor / se retira de la revisión para seguir trabajando
-EnRevision --> EnRevision : Profesor / corrige y reenvía sin esperar decisión
+EnRevision --> Borrador : Profesor / retira de revisión para seguir trabajando
-Aprobada --> EnRevision : Profesor / detecta un error y completa su corrección
-Aprobada --> Borrador : Profesor / detecta un error y empieza a trabajar en él
+note "En revisión y Aprobada: sin edición del Profesor
+      Curso académico cerrado: sin edición ni transiciones"
```

Diagrama de estados **después del cambio**: [guia.puml](https://github.com/mmasias/pyCeldaPublico/blob/bbd0c662/RUP/00-modelo-del-dominio/estados-entidades/guia.puml) / [SVG](https://github.com/mmasias/pyCeldaPublico/blob/bbd0c662/images/RUP/00-modelo-del-dominio/estados-entidades/guia.svg).

Comparación completa de los dos momentos en este repositorio: [c6153e46...bbd0c662](https://github.com/mmasias/pyCeldaPublico/compare/c6153e46...bbd0c662).

### Cómo se acotó el impacto

Al cambiar un estado, hay que localizar todo lo que dependía de él. Como cada caso de uso documenta su precondición de estado, la lista sale de los artefactos y no del código.

**Un caso de uso nuevo, en las disciplinas.** No tiene columna "Antes" porque no existía:

| Disciplina | Artefacto |
|-|-|
| Requisitos | [README](https://github.com/mmasias/pyCeldaPublico/blob/bbd0c662/RUP/01-requisitos/03-detalle-casos-uso/retirarGuiaDeRevision/README.md), [especificación](https://github.com/mmasias/pyCeldaPublico/blob/bbd0c662/images/RUP/01-requisitos/03-detalle-casos-uso/retirarGuiaDeRevision/especificacion.svg), [wireframe](https://github.com/mmasias/pyCeldaPublico/blob/bbd0c662/images/RUP/01-requisitos/03-detalle-casos-uso/retirarGuiaDeRevision/wireframe.svg) |
| Análisis | [README](https://github.com/mmasias/pyCeldaPublico/blob/bbd0c662/RUP/02-analisis/casos-uso/retirarGuiaDeRevision/README.md), [colaboración](https://github.com/mmasias/pyCeldaPublico/blob/bbd0c662/images/RUP/02-analisis/casos-uso/retirarGuiaDeRevision/colaboracion.svg) |
| Diseño | [README](https://github.com/mmasias/pyCeldaPublico/blob/bbd0c662/RUP/03-dise%C3%B1o/casos-uso/retirarGuiaDeRevision/README.md), [secuencia](https://github.com/mmasias/pyCeldaPublico/blob/bbd0c662/images/RUP/03-dise%C3%B1o/casos-uso/retirarGuiaDeRevision/secuencia.svg) |
| Desarrollo y Pruebas | existen en el repositorio privado; este subconjunto público no los incluye |

**Los artefactos que ya existían y cambiaron.** El cambio tocó 31 fichas de detalle de casos de uso; estos son una muestra. "Antes" apunta a [`c6153e46`](https://github.com/mmasias/pyCeldaPublico/commit/c6153e46) y "Después" a [`bbd0c662`](https://github.com/mmasias/pyCeldaPublico/commit/bbd0c662):

| Artefacto | Qué cambió | Antes | Después |
|-|-|-|-|
| `guardarBorradorGuia` | precondición: guía en `Borrador` o `Rechazada` y curso activo | [README](https://github.com/mmasias/pyCeldaPublico/blob/c6153e46/RUP/01-requisitos/03-detalle-casos-uso/guardarBorradorGuia/README.md) | [README](https://github.com/mmasias/pyCeldaPublico/blob/bbd0c662/RUP/01-requisitos/03-detalle-casos-uso/guardarBorradorGuia/README.md) |
| `crearSesion` | ídem | [README](https://github.com/mmasias/pyCeldaPublico/blob/c6153e46/RUP/01-requisitos/03-detalle-casos-uso/crearSesion/README.md) | [README](https://github.com/mmasias/pyCeldaPublico/blob/bbd0c662/RUP/01-requisitos/03-detalle-casos-uso/crearSesion/README.md) |
| `crearPonderacionEvaluacion` | ídem, y rastro del alta en el historial | [README](https://github.com/mmasias/pyCeldaPublico/blob/c6153e46/RUP/01-requisitos/03-detalle-casos-uso/crearPonderacionEvaluacion/README.md) | [README](https://github.com/mmasias/pyCeldaPublico/blob/bbd0c662/RUP/01-requisitos/03-detalle-casos-uso/crearPonderacionEvaluacion/README.md) |
| `importarContenidoDeGuiaHermana` | ídem sobre la guía destino | [README](https://github.com/mmasias/pyCeldaPublico/blob/c6153e46/RUP/01-requisitos/03-detalle-casos-uso/importarContenidoDeGuiaHermana/README.md) | [README](https://github.com/mmasias/pyCeldaPublico/blob/bbd0c662/RUP/01-requisitos/03-detalle-casos-uso/importarContenidoDeGuiaHermana/README.md) |
| `descargarGuiaPDF` | PDF solo de guías `Aprobada` | [README](https://github.com/mmasias/pyCeldaPublico/blob/c6153e46/RUP/01-requisitos/03-detalle-casos-uso/descargarGuiaPDF/README.md), [especificación](https://github.com/mmasias/pyCeldaPublico/blob/c6153e46/images/RUP/01-requisitos/03-detalle-casos-uso/descargarGuiaPDF/especificacion.svg) | [README](https://github.com/mmasias/pyCeldaPublico/blob/bbd0c662/RUP/01-requisitos/03-detalle-casos-uso/descargarGuiaPDF/README.md), [especificación](https://github.com/mmasias/pyCeldaPublico/blob/bbd0c662/images/RUP/01-requisitos/03-detalle-casos-uso/descargarGuiaPDF/especificacion.svg) |
| `abrirGuia` | la guía, en solo lectura para el profesor | [README](https://github.com/mmasias/pyCeldaPublico/blob/c6153e46/RUP/01-requisitos/03-detalle-casos-uso/abrirGuia/README.md), [wireframe del profesor (único, editable en cualquier estado)](https://github.com/mmasias/pyCeldaPublico/blob/c6153e46/images/RUP/01-requisitos/03-detalle-casos-uso/abrirGuia/wireframe-profesor.svg) | [README](https://github.com/mmasias/pyCeldaPublico/blob/bbd0c662/RUP/01-requisitos/03-detalle-casos-uso/abrirGuia/README.md), [en revisión](https://github.com/mmasias/pyCeldaPublico/blob/bbd0c662/images/RUP/01-requisitos/03-detalle-casos-uso/abrirGuia/wireframe-profesor-en-revision.svg), [aprobada](https://github.com/mmasias/pyCeldaPublico/blob/bbd0c662/images/RUP/01-requisitos/03-detalle-casos-uso/abrirGuia/wireframe-profesor-aprobada.svg), [curso cerrado](https://github.com/mmasias/pyCeldaPublico/blob/bbd0c662/images/RUP/01-requisitos/03-detalle-casos-uso/abrirGuia/wireframe-profesor-curso-cerrado.svg) |
| `aprobarGuia` | confirmación con la lista de incumplimientos; los pendientes bloquean | [README](https://github.com/mmasias/pyCeldaPublico/blob/c6153e46/RUP/01-requisitos/03-detalle-casos-uso/aprobarGuia/README.md), [especificación](https://github.com/mmasias/pyCeldaPublico/blob/c6153e46/images/RUP/01-requisitos/03-detalle-casos-uso/aprobarGuia/especificacion.svg) | [README](https://github.com/mmasias/pyCeldaPublico/blob/bbd0c662/RUP/01-requisitos/03-detalle-casos-uso/aprobarGuia/README.md), [especificación](https://github.com/mmasias/pyCeldaPublico/blob/bbd0c662/images/RUP/01-requisitos/03-detalle-casos-uso/aprobarGuia/especificacion.svg), [wireframe de confirmación](https://github.com/mmasias/pyCeldaPublico/blob/bbd0c662/images/RUP/01-requisitos/03-detalle-casos-uso/aprobarGuia/wireframe-confirmacion.svg) |
| Diagrama de contexto del Profesor | estado de `retirarGuiaDeRevision()` | [SVG](https://github.com/mmasias/pyCeldaPublico/blob/c6153e46/images/RUP/01-requisitos/01-actores-casos-uso/diagramaContextoProfesor.svg) | [SVG](https://github.com/mmasias/pyCeldaPublico/blob/bbd0c662/images/RUP/01-requisitos/01-actores-casos-uso/diagramaContextoProfesor.svg) |
| Manual del profesor | guía congelada, retirar de revisión | [manual](https://github.com/mmasias/pyCeldaPublico/blob/c6153e46/docs/MANUAL_USUARIO/profesor/redactarLaGuia.md) | [manual](https://github.com/mmasias/pyCeldaPublico/blob/bbd0c662/docs/MANUAL_USUARIO/profesor/redactarLaGuia.md) |
| Manual del director | aprobar con incumplimientos, cursos cerrados | [manual](https://github.com/mmasias/pyCeldaPublico/blob/c6153e46/docs/MANUAL_USUARIO/directorPrograma/revisarYAprobarGuias.md) | [manual](https://github.com/mmasias/pyCeldaPublico/blob/bbd0c662/docs/MANUAL_USUARIO/directorPrograma/revisarYAprobarGuias.md) |

**Tests que fijaban el requisito viejo.** El issue [#892](requisitoVivo-fuentes.md#issue-892) los nombra con fichero y línea (`test_edicion_guia_aprobada.py:103`, `test_importar_de_guia_hermana.py:407`...): había que reescribirlos, no "arreglarlos". Un test que fija un comportamiento también es trazabilidad, porque señala exactamente qué deja de ser verdad.

La implementación tocó 192 ficheros, 11 de ellos de tests (versión 0.11.64). Hubo que escribir mucho, pero nada de ello costó encontrarlo.

### Y el requisito siguió moviéndose

La decisión de [#892](requisitoVivo-fuentes.md#issue-892) dejó fuera, a propósito, que el profesor pudiera pedir la corrección de una guía aprobada: "un futuro botón *Solicitar reapertura* queda fuera de este issue". Al día siguiente se abrió como cambio propio en [#894](requisitoVivo-fuentes.md#issue-894) (versión 0.11.66). Acotar un cambio también es decir qué se queda fuera, y dejarlo escrito para recogerlo después.

---

## Caso 2. De "el dominio institucional" a "los dominios de cada universidad"

### El requisito original

El login con Google se diseñó en la discussion [#62](requisitoVivo-fuentes.md#discussion-62) y se construyó en agosto de 2026. El caso de uso `iniciarSesion()` tiene un `<<choice>>` con sus salidas enumeradas:

- entra;
- cuenta fuera del dominio institucional;
- cuenta no autorizada.

Especificación: [README](https://github.com/mmasias/pyCeldaPublico/blob/e94521bb/RUP/01-requisitos/03-detalle-casos-uso/iniciarSesion/README.md) / [SVG](https://github.com/mmasias/pyCeldaPublico/blob/e94521bb/images/RUP/01-requisitos/03-detalle-casos-uso/iniciarSesion/especificacion.svg).

"El dominio institucional", en singular. El dominio estaba en una variable de configuración, `GOOGLE_HD`. Había un supuesto que nadie escribió como requisito porque era obvio: **hay una sola universidad**.

### Lo que lo puso en cuestión

En diciembre de 2026 entra una segunda universidad del grupo: discussion [#908](requisitoVivo-fuentes.md#discussion-908). Se decide:

- cada profesor es de una sola universidad;
- los dominios de correo son un dato de la Universidad y se dan de alta con ella;
- un profesor no puede entrar nunca en una universidad que no es la suya.

### La decisión, escrita antes del código

El issue [#917](requisitoVivo-fuentes.md#issue-917) cierra el diseño:

- una entidad nueva en el modelo del dominio (dominio por universidad, único en toda la base de datos);
- dos salidas nuevas del login (`universidad_incorrecta` y `universidad_no_resuelta`);
- dos errores nuevos al crear o editar una universidad;
- un error nuevo al crear o editar un profesor.

El issue lista los artefactos de requisitos que cambian **antes** de que exista una línea de código.

### Cómo se acotó el impacto

La implementación salió en la versión 0.11.69, con el esquema de base de datos 13. "Antes" apunta a [`e94521bb`](https://github.com/mmasias/pyCeldaPublico/commit/e94521bb) y "Después" a [`9fd7e01f`](https://github.com/mmasias/pyCeldaPublico/commit/9fd7e01f):

| Artefacto | Qué cambió | Antes | Después |
|-|-|-|-|
| Modelo del dominio | entidad de dominio por Universidad | [README](https://github.com/mmasias/pyCeldaPublico/blob/e94521bb/RUP/00-modelo-del-dominio/README.md), [diagrama (.puml)](https://github.com/mmasias/pyCeldaPublico/blob/e94521bb/RUP/00-modelo-del-dominio/modeloDominio.puml) | [README](https://github.com/mmasias/pyCeldaPublico/blob/9fd7e01f/RUP/00-modelo-del-dominio/README.md), [diagrama (.puml)](https://github.com/mmasias/pyCeldaPublico/blob/9fd7e01f/RUP/00-modelo-del-dominio/modeloDominio.puml) |
| `crearUniversidad` | campo de dominios, al menos uno; dominio ya usado por otra universidad -> 409 | [README](https://github.com/mmasias/pyCeldaPublico/blob/e94521bb/RUP/01-requisitos/03-detalle-casos-uso/crearUniversidad/README.md), [especificación](https://github.com/mmasias/pyCeldaPublico/blob/e94521bb/images/RUP/01-requisitos/03-detalle-casos-uso/crearUniversidad/especificacion.svg), [wireframe](https://github.com/mmasias/pyCeldaPublico/blob/e94521bb/images/RUP/01-requisitos/03-detalle-casos-uso/crearUniversidad/wireframe.svg) | [README](https://github.com/mmasias/pyCeldaPublico/blob/9fd7e01f/RUP/01-requisitos/03-detalle-casos-uso/crearUniversidad/README.md), [especificación](https://github.com/mmasias/pyCeldaPublico/blob/9fd7e01f/images/RUP/01-requisitos/03-detalle-casos-uso/crearUniversidad/especificacion.svg), [wireframe](https://github.com/mmasias/pyCeldaPublico/blob/9fd7e01f/images/RUP/01-requisitos/03-detalle-casos-uso/crearUniversidad/wireframe.svg) |
| `editarUniversidad` | quitar un dominio que usan profesores -> 409 | [README](https://github.com/mmasias/pyCeldaPublico/blob/e94521bb/RUP/01-requisitos/03-detalle-casos-uso/editarUniversidad/README.md), [especificación](https://github.com/mmasias/pyCeldaPublico/blob/e94521bb/images/RUP/01-requisitos/03-detalle-casos-uso/editarUniversidad/especificacion.svg), [wireframe](https://github.com/mmasias/pyCeldaPublico/blob/e94521bb/images/RUP/01-requisitos/03-detalle-casos-uso/editarUniversidad/wireframe.svg) | [README](https://github.com/mmasias/pyCeldaPublico/blob/9fd7e01f/RUP/01-requisitos/03-detalle-casos-uso/editarUniversidad/README.md), [especificación](https://github.com/mmasias/pyCeldaPublico/blob/9fd7e01f/images/RUP/01-requisitos/03-detalle-casos-uso/editarUniversidad/especificacion.svg), [wireframe](https://github.com/mmasias/pyCeldaPublico/blob/9fd7e01f/images/RUP/01-requisitos/03-detalle-casos-uso/editarUniversidad/wireframe.svg) |
| `crearProfesor` | email de un dominio que no es de su universidad -> 422 | [README](https://github.com/mmasias/pyCeldaPublico/blob/e94521bb/RUP/01-requisitos/03-detalle-casos-uso/crearProfesor/README.md) | [README](https://github.com/mmasias/pyCeldaPublico/blob/9fd7e01f/RUP/01-requisitos/03-detalle-casos-uso/crearProfesor/README.md) |
| `editarProfesor` | ídem | [README](https://github.com/mmasias/pyCeldaPublico/blob/e94521bb/RUP/01-requisitos/03-detalle-casos-uso/editarProfesor/README.md) | [README](https://github.com/mmasias/pyCeldaPublico/blob/9fd7e01f/RUP/01-requisitos/03-detalle-casos-uso/editarProfesor/README.md) |
| `consultarRegistroAccesos` | motivos de rechazo nuevos en la auditoría | [README](https://github.com/mmasias/pyCeldaPublico/blob/e94521bb/RUP/01-requisitos/03-detalle-casos-uso/consultarRegistroAccesos/README.md), [wireframe](https://github.com/mmasias/pyCeldaPublico/blob/e94521bb/images/RUP/01-requisitos/03-detalle-casos-uso/consultarRegistroAccesos/wireframe.svg) | [README](https://github.com/mmasias/pyCeldaPublico/blob/9fd7e01f/RUP/01-requisitos/03-detalle-casos-uso/consultarRegistroAccesos/README.md), [wireframe](https://github.com/mmasias/pyCeldaPublico/blob/9fd7e01f/images/RUP/01-requisitos/03-detalle-casos-uso/consultarRegistroAccesos/wireframe.svg) |
| Diseño de `iniciarSesion` | cinco salidas en lugar de tres | [secuencia](https://github.com/mmasias/pyCeldaPublico/blob/e94521bb/images/RUP/03-dise%C3%B1o/casos-uso/iniciarSesion/secuencia.svg) | [secuencia](https://github.com/mmasias/pyCeldaPublico/blob/9fd7e01f/images/RUP/03-dise%C3%B1o/casos-uso/iniciarSesion/secuencia.svg) |
| Manuales de Admin | alta de universidad con dominios; motivos nuevos | [estructura académica](https://github.com/mmasias/pyCeldaPublico/blob/e94521bb/docs/MANUAL_USUARIO/admin/estructuraAcademica.md), [profesores](https://github.com/mmasias/pyCeldaPublico/blob/e94521bb/docs/MANUAL_USUARIO/admin/profesores.md), [auditoría](https://github.com/mmasias/pyCeldaPublico/blob/e94521bb/docs/MANUAL_USUARIO/admin/auditoria.md) | [estructura académica](https://github.com/mmasias/pyCeldaPublico/blob/9fd7e01f/docs/MANUAL_USUARIO/admin/estructuraAcademica.md), [profesores](https://github.com/mmasias/pyCeldaPublico/blob/9fd7e01f/docs/MANUAL_USUARIO/admin/profesores.md), [auditoría](https://github.com/mmasias/pyCeldaPublico/blob/9fd7e01f/docs/MANUAL_USUARIO/admin/auditoria.md) |

El modelo del dominio se enlaza en su `.puml` y no en el SVG: el SVG de "antes" de ese commit estaba desfasado por un cambio anterior, ajeno a este caso. Los demás SVG de la tabla están comprobados contra su `.puml` en los dos momentos.

Lo que hizo manejable el cambio fue que el login ya era un caso de uso con las salidas enumeradas y con nombre, y que el registro de accesos ya guardaba el motivo de cada rechazo. Un caso nuevo era una salida más del `<<choice>>`, no una reescritura.

### El hueco que encontró la propia trazabilidad

Al preparar este caso, la trazabilidad dejó ver una desincronización:

- el **diseño** de `iniciarSesion` ([secuencia.puml](https://github.com/mmasias/pyCeldaPublico/blob/9fd7e01f/RUP/03-dise%C3%B1o/casos-uso/iniciarSesion/secuencia.puml)) tiene las cinco salidas;
- la **especificación de requisitos** del mismo caso de uso ([README](https://github.com/mmasias/pyCeldaPublico/blob/9fd7e01f/RUP/01-requisitos/03-detalle-casos-uso/iniciarSesion/README.md), [especificación](https://github.com/mmasias/pyCeldaPublico/blob/9fd7e01f/images/RUP/01-requisitos/03-detalle-casos-uso/iniciarSesion/especificacion.svg)) sigue con tres y habla de "el dominio institucional" en singular.

El issue [#917](requisitoVivo-fuentes.md#issue-917) no la incluyó en la lista de artefactos que había que tocar, y nadie la actualizó.

Se detecta con una búsqueda: `universidad_incorrecta` aparece en el diseño del caso de uso, pero no en sus requisitos. Si los artefactos de un mismo caso de uso cuentan historias distintas, falta algo. Sin trazabilidad, este hueco solo aparecería cuando alguien leyera la especificación y la creyera.

---

## Otro caso, más breve

**El texto de las convocatorias de evaluación** muestra un requisito que cambia de dueño:

- el issue [#791](requisitoVivo-fuentes.md#issue-791) lo resolvió con plantillas fijas en el código;
- con la segunda universidad, el issue [#910](requisitoVivo-fuentes.md#issue-910) lo convirtió en un dato de cada Universidad.

El criterio de aceptación fue que el PDF de las guías de la primera universidad saliera idéntico, byte a byte, antes y después.

## Comparación

| | Caso 1: "En revisión" | Caso 2: dominios por universidad |
|-|-|-|
| Origen del cambio | usuario real en la beta | cambio de negocio (segunda universidad) |
| Tipo | requisito escrito pero equivocado | supuesto implícito que deja de ser cierto |
| Artefacto de partida | diagrama de estados de `Guia` | `<<choice>>` de `iniciarSesion()` y modelo del dominio |
| Decisión escrita | [#892](requisitoVivo-fuentes.md#issue-892), 7 decisiones | [#908](requisitoVivo-fuentes.md#discussion-908) y [#917](requisitoVivo-fuentes.md#issue-917) |
| Requisitos antes del código | sí, commit propio | sí, lista de artefactos en el issue |
| Qué se dejó fuera, por escrito | solicitar reapertura -> [#894](requisitoVivo-fuentes.md#issue-894) | unificar a una persona en varias universidades, importar guías entre universidades |
| Lo que la trazabilidad no evitó | - | la especificación de `iniciarSesion` quedó atrás |

En los dos casos el cambio fue grande en volumen y pequeño en incertidumbre. Se sabía qué tocar porque cada requisito tenía un sitio con nombre y cada sitio estaba enlazado con los demás. Cuando un artefacto se quedó sin enlazar, se quedó sin actualizar.

## Para trabajar en clase

- Abrir el diagrama de estados de `Guia` antes y después y enumerar qué casos de uso tienen que cambiar solo con mirarlo. Contrastar la lista con la tabla del caso 1.
- Leer [#296](requisitoVivo-fuentes.md#issue-296) y responder: ¿es un defecto del código o del requisito? ¿Qué artefacto habría que haber cambiado primero?
- En el caso 2, buscar `universidad_incorrecta` en `RUP/` y explicar el hueco de `iniciarSesion`. Redactar el cambio que falta en su especificación.
- Escoger un caso de uso cualquiera de pyCelda e identificar qué otros artefactos habría que tocar si cambiara su precondición.

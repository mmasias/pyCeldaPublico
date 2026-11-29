<div align=right>

<sub>[Modelo del dominio](/RUP/00-modelo-del-dominio/README.md) / [Actores y casos de uso](/RUP/01-requisitos/01-actores-casos-uso/README.md) / [**Detalle**](/RUP/01-requisitos/03-detalle-casos-uso/README.md) / [Análisis](/RUP/02-analisis/casos-uso/crearSesion/README.md) / [Diseño](/RUP/03-diseño/casos-uso/crearSesion/README.md) / [Mockups navegables](/docs/PROPUESTA_WIREFRAME/README.md)</sub><br><sub>Subconjunto público de [pyCelda](https://github.com/mmasias/pyCelda) -- incluye modelo de dominio, requisitos, análisis y diseño completos; desarrollo solo para 5 casos de uso elegidos como ejemplo. Sin dashboard de seguimiento.</sub>

</div>

# pyCelda > crearSesion()

> |[🏠️](/README.md)|[DdC](/images/RUP/01-requisitos/01-actores-casos-uso/diagramaContextoProfesor.svg)|**Detalle**|[Análisis](/RUP/02-analisis/casos-uso/crearSesion/README.md)|[Diseño](/RUP/03-diseño/casos-uso/crearSesion/README.md)|Desarrollo|Pruebas|
> |-|-|-|-|-|-|-|

<div align=center>

|![](/images/RUP/01-requisitos/03-detalle-casos-uso/crearSesion/especificacion.svg)|
|-|
|<div align=right><sup>Código fuente: [especificacion.puml](especificacion.puml)</sup></div>|

</div>

<div align=center>

|![](/images/RUP/01-requisitos/03-detalle-casos-uso/crearSesion/wireframe.svg)|
|-|
|<div align=right><sup>Código fuente: [wireframes.puml](wireframes.puml)</sup></div>|

</div>

## Información del caso de uso

<div align=center>

|Atributo|Valor|
|-|-|
|**Actor**|`Profesor`; `DirectorPrograma` como corrección excepcional de la `Guia`|
|**Objetivo**|Crear una `Sesion` de la `PlanificacionDocente` de una `Guia`, con el siguiente número correlativo automático|
|**Tipo**|Primario, esencial|
|**Nivel**|Objetivo de usuario|

</div>

**`DirectorPrograma` como corrección excepcional.** Además del `Profesor`, el `DirectorPrograma` del `Programa` de la `Guia` puede ejecutar este caso de uso sobre ella, como corrección directa. Regla de transición: `Aprobada -> Borrador` (`revocarAprobacion()`) y `EnRevision -> Rechazada` (`rechazar()`); `Borrador` y `Rechazada` se mantienen. Cada transición real registra un `HistorialCambio` con `campo="estado"`, autor el Director y comentario "corrección directa del Director". Un `DirectorPrograma` que no dirige el `Programa` de la `Guia` recibe `404`. El Director no gana `enviarGuiaARevision()`: el envío a revisión sigue siendo del `Profesor`. Si el mismo email resuelve a `Profesor` que imparte la asignatura y a `DirectorPrograma`, gana la rama `Profesor` (sin transición de estado). La fila de `HistorialCambio` de `planificacion_docente` de esta alta lleva como autor al Director.

**Sin `<<choice>>`, a diferencia de [`crearPonderacionEvaluacion()`](../crearPonderacionEvaluacion/README.md)**: no existe ninguna regla de negocio que pueda rechazar el alta -- `Sesion` no se enlaza estructuralmente con `SistemaEvaluacion`/`PonderacionEvaluacion` en esta iteración (decisión 4 de discussion [#140](https://github.com/mmasias/pyCelda/discussions/140), riesgo aceptado a propósito), así que una `Sesion` de tipo `EVALUACION_CONTINUA` no se valida contra las ponderaciones reales de la Guía. Camino verde único.

`numero` no se solicita: lo asigna el sistema como el siguiente correlativo tras la última `Sesion` existente (o `1` si la planificación docente está vacía) -- sin caso de uso de reordenar, el profesor construye la planificación docente agregando en cadena (decisión 6 de discussion #140). Los otros dos puntos donde el sistema fija `numero` sin pedirlo son [`importarPlanificacionDocenteDeGuiaHermana()`](../importarPlanificacionDocenteDeGuiaHermana/README.md) y [`generarPlanificacionDocenteGenerica()`](../generarPlanificacionDocenteGenerica/README.md) (familia del issue [#184](https://github.com/mmasias/pyCelda/issues/184)): al reemplazar o arrancar la planificación docente en bloque, las `Sesion` nacen renumeradas `1..N` en persistencia -- son filas nuevas, la numeración secuencial desde 1 es su valor de alta, a diferencia de la renumeración solo posicional de [`eliminarSesion()`](../eliminarSesion/README.md). Ambas nacen además `vinculada=True` directo (arranque en bloque, no edición incremental), a diferencia del `vinculada=False` de este caso de uso.

`tipo` es un desplegable con las 6 opciones del enum cerrado (`CLASE_TEORICA`, `CLASE_PRACTICA`, `CLASE_TEORICO_PRACTICA`, `CLASE_LABORATORIO`, `EVALUACION_CONTINUA`, `EVALUACION_PARCIAL`), no texto libre.

**Datos en memoria**: como el resto de la sesión de edición de una `Guia`, la `Sesion` creada no se persiste hasta [`guardarBorradorGuia()`](../guardarBorradorGuia/README.md) o [`enviarGuiaARevision()`](../enviarGuiaARevision/README.md) -- ver [catálogo de actores y casos de uso](/RUP/01-requisitos/01-actores-casos-uso/README.md).

**Desarrollo** (Bloque 2 de la discussion [#206](https://github.com/mmasias/pyCelda/discussions/206)): mismo patrón CRUD real + inmediato con `vinculada: bool` que `PonderacionEvaluacion` y `ReferenciaBibliografica`. `crearSesion()` escribe la fila al instante con `vinculada=False`; es [`guardarBorradorGuia()`](../guardarBorradorGuia/README.md) quien la vincula si sigue en la lista de trabajo enviada, o la borra si el profesor la quitó ([`eliminarSesion()`](../eliminarSesion/README.md)). Hasta #206 el backend no cumplía esto -- `guardarBorradorGuia` no sincronizaba sesiones y `enviarGuiaARevision` no las contaba entre los ítems sin guardar (`409`); el RUP y el frontend ya lo asumían.

**Tope de longitud de la `descripcion`** (issue [#669](https://github.com/mmasias/pyCelda/issues/669)): la descripción de la `Sesion` admite como máximo 500 caracteres (`LIMITE_DESCRIPCION_SESION`). Si se supera, el backend responde `422` con `La descripción de la sesión supera el límite de 500 caracteres`, antes de tocar nada. Es una barrera de entrada, no una precondición del dominio: no abre rama en el diagrama de estados ni un `<<choice>>` en la especificación (misma naturaleza que el tope de `Guia.contenido` en [`guardarBorradorGuia()`](../guardarBorradorGuia/README.md)). El campo de texto del cliente lleva `maxlength` 500, sin contador visible.

**Precondiciones de estado y curso activo** (issue [#892](https://github.com/mmasias/pyCelda/issues/892)): el `Profesor` solo puede hacerlo con la guía en `Borrador` o `Rechazada`; en `EnRevision` y `Aprobada` la guía está congelada para él y el sistema lo rechaza (`409`, con el motivo: "retírala de revisión para volver a editarla" o "usa Solicitar reapertura" o, con una solicitud ya pendiente, "hay una solicitud de reapertura pendiente de respuesta" (issue #904)). En una guía de un curso académico cerrado nadie puede hacerlo (`409`), tampoco el `DirectorPrograma` como corrección excepcional; en un curso activo, su corrección no cambia. La pantalla no ofrece el control en esos casos (solo lectura, ver [`abrirGuia()`](../abrirGuia/README.md)).

## Notas de diseño y trazabilidad

- Wireframe alineado con la pantalla construida (#857): la variante `crearSesion-wireframe-formulario` (pantalla "CREAR SESIÓN" con "Sesión número: 6 (automático)", "(*) Campo obligatorio" y botón Crear) se retira porque esa pantalla ya no existe; la sustituye `crearSesion-wireframe`, que dibuja el alta en la propia tabla de [`abrirPlanificacionDocente()`](../abrirPlanificacionDocente/README.md): **Añadir fila** (en la miga, a la derecha) añade al final una fila con el tipo "Clase Teórica" preseleccionado, el campo de descripción (texto de ayuda "Descripción") y un botón **Quitar**; el número es la posición en la tabla. El flujo de la especificación cambia en consecuencia: no hay botón "Crear"; la fila se da de alta sola al confirmar la descripción (Enter o salir del campo) o al cambiar el tipo con la descripción ya escrita, y **Quitar** la descarta sin crear nada (rama azul nueva). Mientras se guarda aparece "Guardando..."; si falla, "Error: ..." con **Reintentar**, sin perder lo escrito.
- La variante dibuja también el medidor con cambios sin guardar ("En pantalla: 5 sesiones · Guardado: 4 sesiones (mínimo 25)" y el aviso ⚠ en ámbar): la fila 5 se añadió en esta sesión de trabajo y aún no cuenta hasta Guardar borrador.
- Regla de presentación: los botones llevan icono en la aplicación (➕ Añadir fila, ➖ en Quitar, 🗑️ en Eliminar, 📑 Duplicar); el wireframe los escribe con su nombre. Los colores de fila son los de [`abrirPlanificacionDocente()`](../abrirPlanificacionDocente/README.md).

## Referencias

- [Diagrama de contexto de Profesor](/RUP/01-requisitos/01-actores-casos-uso/diagramaContextoProfesor.puml) -- `PLANIFICACION_DOCENTE_ABIERTO --> PLANIFICACION_DOCENTE_ABIERTO : crearSesion()`
- [actoresCasosUsoProfesor.puml](/RUP/01-requisitos/01-actores-casos-uso/actoresCasosUsoProfesor.puml) -- catálogo de casos de uso de `Profesor` sobre `PlanificacionDocente`
- [Modelo del dominio](/RUP/00-modelo-del-dominio/modeloDominio.puml) -- `PlanificacionDocente *-- Sesion`, `Sesion{numero, tipo, descripcion}`
- [Discussion #140](https://github.com/mmasias/pyCelda/discussions/140) -- cierre de las 8 decisiones de diseño de la Planificación docente

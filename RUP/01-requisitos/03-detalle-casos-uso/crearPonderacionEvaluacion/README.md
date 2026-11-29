<div align=right>

<sub>[Modelo del dominio](/RUP/00-modelo-del-dominio/README.md) / [Actores y casos de uso](/RUP/01-requisitos/01-actores-casos-uso/README.md) / [**Detalle**](/RUP/01-requisitos/03-detalle-casos-uso/README.md) / [Análisis](/RUP/02-analisis/casos-uso/crearPonderacionEvaluacion/README.md) / [Diseño](/RUP/03-diseño/casos-uso/crearPonderacionEvaluacion/README.md) / [Mockups navegables](/docs/PROPUESTA_WIREFRAME/README.md)</sub><br><sub>Subconjunto público de [pyCelda](https://github.com/mmasias/pyCelda) -- incluye modelo de dominio, requisitos, análisis y diseño completos; desarrollo solo para 5 casos de uso elegidos como ejemplo. Sin dashboard de seguimiento.</sub>

</div>

# pyCelda > crearPonderacionEvaluacion()

> |[🏠️](/README.md)|[DdC](/images/RUP/01-requisitos/01-actores-casos-uso/diagramaContextoProfesor.svg)|**Detalle**|[Análisis](/RUP/02-analisis/casos-uso/crearPonderacionEvaluacion/README.md)|[Diseño](/RUP/03-diseño/casos-uso/crearPonderacionEvaluacion/README.md)|[Desarrollo](/RUP/04-desarrollo/casos-uso/crearPonderacionEvaluacion/README.md)|Pruebas|
> |-|-|-|-|-|-|-|

<div align=center>

|![](/images/RUP/01-requisitos/03-detalle-casos-uso/crearPonderacionEvaluacion/especificacion.svg)|
|-|
|<div align=right><sup>Código fuente: [especificacion.puml](especificacion.puml)</sup></div>|

</div>

<div align=center>

|Formulario|Error (rango superado)|
|:-:|:-:|
|![](/images/RUP/01-requisitos/03-detalle-casos-uso/crearPonderacionEvaluacion/wireframe-formulario.svg)|![](/images/RUP/01-requisitos/03-detalle-casos-uso/crearPonderacionEvaluacion/wireframe-error.svg)|
||<div align=right><sup>Código fuente: [wireframes.puml](wireframes.puml)</sup></div>|

</div>

## Información del caso de uso

<div align=center>

|Atributo|Valor|
|-|-|
|**Actor**|`Profesor`; `DirectorPrograma` como corrección excepcional de la `Guia`|
|**Objetivo**|Crear un `PonderacionEvaluacion` de una `Guia`, exigiendo que la suma de las `PonderacionEvaluacion` de su mismo `SistemaEvaluacion` caiga en el rango `[ponderacionMinima, ponderacionMaxima]`|
|**Tipo**|Primario, esencial|
|**Nivel**|Objetivo de usuario|

</div>

**`DirectorPrograma` como corrección excepcional.** Además del `Profesor`, el `DirectorPrograma` del `Programa` de la `Guia` puede ejecutar este caso de uso sobre ella, como corrección directa. Regla de transición: `Aprobada -> Borrador` (`revocarAprobacion()`) y `EnRevision -> Rechazada` (`rechazar()`); `Borrador` y `Rechazada` se mantienen. Cada transición real registra un `HistorialCambio` con `campo="estado"`, autor el Director y comentario "corrección directa del Director". Un `DirectorPrograma` que no dirige el `Programa` de la `Guia` recibe `404`. El Director no gana `enviarGuiaARevision()`: el envío a revisión sigue siendo del `Profesor`. Si el mismo email resuelve a `Profesor` que imparte la asignatura y a `DirectorPrograma`, gana la rama `Profesor` (sin transición de estado). La transición se aplica solo tras superar las validaciones (ponderación mayor que cero y `<<choice>>` del máximo): un `422` no cambia el estado de la `Guia`.

**Primer `crearX()` del catálogo con `<<choice>>`**, cerrado originalmente en la discussion [#38](https://github.com/mmasias/pyCelda/discussions/38) -- **corregido tras la fase de Análisis** (rebanada vertical del hilo `Guia`, 2026-08-18): el `<<choice>>` valida el **máximo puntual**, el valor introducido, por sí solo, contra `ponderacionMaxima` del `SistemaEvaluacion` elegido -- no la suma de todas las `PonderacionEvaluacion` de la Guía que apuntan al mismo sistema, como se había cerrado antes. La validación agregada (rango `[ponderacionMinima, ponderacionMaxima]` sobre la suma completa) se desplazó a [`enviarGuiaARevision()`](../enviarGuiaARevision/README.md), que ya validaba ahí la suma total = 100% -- mantenerla también aquí exigía sumar contra hermanas en cada petición, y la fase de Análisis reveló que ese coste no aportaba nada que la validación agregada de `enviarGuiaARevision()` no cubriera ya. El formulario muestra, junto al selector, el máximo permitido del `SistemaEvaluacion` elegido -- sin referencia a lo ya asignado en la Guía, que ya no se calcula en este caso de uso.

**Mecánica del rechazo**: la rama roja de la `<<choice>>` no bloquea futuros intentos -- rechaza este envío concreto ("no permite guardar") y vuelve al listado, mismo mecanismo de salida con nota distinta (sin rama nueva en el diagrama de contexto) que ya usa [`eliminarResultadoAprendizaje()`](../eliminarResultadoAprendizaje/README.md), aplicado aquí después de la entrada de datos en vez de antes, por primera vez en el catálogo.

**Suelo por instrumento** (issue [#298](https://github.com/mmasias/pyCelda/issues/298)): la misma rama roja de la `<<choice>>` cubre ahora dos condiciones -- la `ponderacion` introducida tiene que ser **mayor que cero** (estricto) *y* no pasar de `ponderacionMaxima` del `SistemaEvaluacion` elegido. Una ponderación de `0` o negativa equivale a "el instrumento no existe" y se rechaza con un `422` (`La ponderación de un instrumento debe ser mayor que cero`). El suelo por instrumento es un `> 0` fijo, no dependiente del `SistemaEvaluacion`: `ponderacionMinima` solo acota la **suma** de instrumentos (la valida [`enviarGuiaARevision()`](../enviarGuiaARevision/README.md)), nunca el instrumento individual. `ponderacionMaxima` sí actúa en los dos niveles -- acota el instrumento individual aquí (`validar_maximo`) *y además* la suma en `enviarGuiaARevision()` -- y el techo por instrumento se queda en `<= ponderacionMaxima` (permite el caso real "examen final único = 100 %" con horquilla `[100, 100]`). El `<input>` del formulario lleva `min` y una pista "Mayor que cero"; el mensaje del `422` del techo pasa a decir "del sistema de evaluación" (hallazgo H-10). No es rama nueva del statechart: es otra condición de la `<<choice>>` que ya existía.

`PonderacionEvaluacion{descripcion, ponderacion}` es demasiado minimalista para diferir campos entre `crear` y `editar` -- mismo criterio que cerró [`crearResultadoAprendizaje()`](../crearResultadoAprendizaje/README.md) en la revisión de L3 (issue [#24](https://github.com/mmasias/pyCelda/issues/24)): pide `SistemaEvaluacion`, `descripcion` y `ponderacion` de una vez, mismo formulario que `editarPonderacionEvaluacion()`.

**Datos en memoria**: como el resto de la sesión de edición de una `Guia`, la `PonderacionEvaluacion` creada no se persiste hasta [`guardarBorradorGuia()`](../guardarBorradorGuia/README.md) o [`enviarGuiaARevision()`](../enviarGuiaARevision/README.md) -- ver [catálogo de actores y casos de uso](/RUP/01-requisitos/01-actores-casos-uso/README.md).

**Precondiciones de estado y curso activo** (issue [#892](https://github.com/mmasias/pyCelda/issues/892)): el `Profesor` solo puede hacerlo con la guía en `Borrador` o `Rechazada`; en `EnRevision` y `Aprobada` la guía está congelada para él y el sistema lo rechaza (`409`, con el motivo: "retírala de revisión para volver a editarla" o "usa Solicitar reapertura" o, con una solicitud ya pendiente, "hay una solicitud de reapertura pendiente de respuesta" (issue #904)). En una guía de un curso académico cerrado nadie puede hacerlo (`409`), tampoco el `DirectorPrograma` como corrección excepcional; en un curso activo, su corrección no cambia. La pantalla no ofrece el control en esos casos (solo lectura, ver [`abrirGuia()`](../abrirGuia/README.md)).

**Rastro del alta** (issue #892, punto 7): crear un instrumento deja una fila en el historial de la guía ("instrumento añadido: <descripción> (<peso>%)", de N a N+1 ponderaciones), como ya hacía el alta de sesiones.

## Notas de diseño y trazabilidad

- Wireframe alineado con la pantalla construida (#857): Cabecera con el título "Crear instrumento de evaluación" (sin botones de salida: en los formularios las salidas son Guardar y Cancelar) y, debajo, las líneas "Asignatura:" y "Programa:" de la guía; sin la marca "(*)" de campos obligatorios ni la línea "(*) Campo obligatorio", que la pantalla no tiene. El máximo del sistema de evaluación va dentro de cada opción del desplegable ("Tipo -- Descripción (máx. N%)", o "Código Denominación -- Tipo (máx. N%)" con código), no en una línea de ayuda aparte; junto a la ponderación, la pista "Mayor que cero.". Botones "Guardar" y "Cancelar" (Cancelar con cambios sin guardar pide confirmación). El error es una sola línea roja "Error: " seguida del mensaje del servidor ("La ponderación supera el máximo del sistema de evaluación", o "La ponderación de un instrumento debe ser mayor que cero"), encima del formulario. Etiqueta "Vista de Docente" arriba, que solo ve quien además dirige algún programa; el DirectorPrograma que corrige la guía desde su programa ve el mismo formulario con la etiqueta "Vista de Dirección", sin franja de pestañas ni miga. Flujo construido: guardar con éxito vuelve al listado de evaluación de la guía (`PONDERACIONES_EVALUACION_ABIERTO`), no a un detalle del instrumento, y el rechazo deja el formulario en pantalla con lo escrito y el mensaje; Cancelar vuelve al listado. La especificación conserva el modelo de estados del catálogo (salida  verde a `PONDERACION_EVALUACION_ABIERTO`, roja al listado); la diferencia queda anotada para revisar el diagrama de contexto.

## Referencias

- [Diagrama de contexto de Profesor](/RUP/01-requisitos/01-actores-casos-uso/diagramaContextoProfesor.puml) -- `PONDERACIONES_EVALUACION_ABIERTO --> PONDERACION_EVALUACION_ABIERTO : crearPonderacionEvaluacion()`
- [actoresCasosUsoProfesor.puml](/RUP/01-requisitos/01-actores-casos-uso/actoresCasosUsoProfesor.puml) -- catálogo de casos de uso de `Profesor` sobre `PonderacionEvaluacion`
- [Modelo del dominio](/RUP/00-modelo-del-dominio/modeloDominio.puml) -- `Guia *-d- PonderacionEvaluacion`, `PonderacionEvaluacion -> SistemaEvaluacion`, regla de rango documentada en el README
- [Discussion #38](https://github.com/mmasias/pyCelda/discussions/38) -- cierre de dónde y cómo se valida el rango

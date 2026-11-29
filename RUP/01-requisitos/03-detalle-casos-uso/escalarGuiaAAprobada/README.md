<div align=right>

<sub>[Modelo del dominio](/RUP/00-modelo-del-dominio/README.md) / [Actores y casos de uso](/RUP/01-requisitos/01-actores-casos-uso/README.md) / [**Detalle**](/RUP/01-requisitos/03-detalle-casos-uso/README.md) / [Análisis](/RUP/02-analisis/casos-uso/escalarGuiaAAprobada/README.md) / [Diseño](/RUP/03-diseño/casos-uso/escalarGuiaAAprobada/README.md) / [Mockups navegables](/docs/PROPUESTA_WIREFRAME/README.md)</sub><br><sub>Subconjunto público de [pyCelda](https://github.com/mmasias/pyCelda) -- incluye modelo de dominio, requisitos, análisis y diseño completos; desarrollo solo para 5 casos de uso elegidos como ejemplo. Sin dashboard de seguimiento.</sub>

</div>

# pyCelda > escalarGuiaAAprobada()

> |[🏠️](/README.md)|[DdC](/images/RUP/01-requisitos/01-actores-casos-uso/diagramaContextoDirectorPrograma.svg)|**Detalle**|[Análisis](/RUP/02-analisis/casos-uso/escalarGuiaAAprobada/README.md)|[Diseño](/RUP/03-diseño/casos-uso/escalarGuiaAAprobada/README.md)|Desarrollo|Pruebas|
> |-|-|-|-|-|-|-|

<div align=center>

|![](/images/RUP/01-requisitos/03-detalle-casos-uso/escalarGuiaAAprobada/especificacion.svg)|
|-|
|<div align=right><sup>Código fuente: [especificacion.puml](especificacion.puml)</sup></div>|

</div>

<div align=center>

|Sin incumplimientos (decisión directa)|Con incumplimientos (confirmación)|
|:-:|:-:|
|![](/images/RUP/01-requisitos/03-detalle-casos-uso/escalarGuiaAAprobada/wireframe.svg)|![](/images/RUP/01-requisitos/03-detalle-casos-uso/escalarGuiaAAprobada/wireframe-confirmacion.svg)|
|**Confirmación bloqueada (ítems sin guardar)**|**Resultado tras confirmar**|
|![](/images/RUP/01-requisitos/03-detalle-casos-uso/escalarGuiaAAprobada/wireframe-bloqueada.svg)|![](/images/RUP/01-requisitos/03-detalle-casos-uso/escalarGuiaAAprobada/wireframe-confirmada.svg)|
||<div align=right><sup>Código fuente: [wireframes.puml](wireframes.puml)</sup></div>|

</div>

## Información del caso de uso

<div align=center>

|Atributo|Valor|
|-|-|
|**Actor**|`DirectorPrograma`|
|**Objetivo**|Aprobar directamente una `Guia` que está `Borrador` o `Rechazada`, sin pasar por `EnRevision`|
|**Tipo**|Primario, esencial|
|**Nivel**|Objetivo de usuario|

</div>

Tercera decisión de la familia -- ver [`aprobarGuia()`](../aprobarGuia/README.md) para el contexto completo. `GUIA_ABIERTO` es un único estado en el diagrama de contexto independientemente de si `Guia.estado` es `Borrador` o `Rechazada`: la especificación no distingue el origen (ambas transiciones comparten el mismo destino `Aprobada` y la misma mecánica), es el propio dato de la `Guia` el que determina si el botón `[Escalar a aprobada]` tiene sentido ofrecerlo -- mismo criterio de disponibilidad condicional que el resto de decisiones de esta familia.

**Sin campo de formulario**, igual que `aprobarGuia()`: es un "sí" sin incidencia que explicar, el sistema registra `"escalada a aprobada sin incidencia"` en `HistorialCambio.comentario` sin pedir nada al `DirectorPrograma`. Se deshace igual que `aprobarGuia()`, con `revocarAprobacionGuia()` (discussion [#44](https://github.com/mmasias/pyCelda/discussions/44)).

**Precondiciones, pendientes y confirmación con incumplimientos** (issue [#892](https://github.com/mmasias/pyCelda/issues/892)), como en [`aprobarGuia()`](../aprobarGuia/README.md): solo desde `Borrador` o `Rechazada` y en una guía del curso académico activo (`409` en otro caso); los ítems sin guardar bloquean (`409`); si la guía no cumple alguna condición de completitud del envío, una pantalla de confirmación lista lo que falta antes de escalar ("Confirmar escalado" / "Cancelar") y la fila de historial registra "escalada a aprobada con incumplimientos: <lista>". Sin incumplimientos, la decisión sigue siendo directa.

**Sincronización de `Guia -- Profesor`** (issue [#254](https://github.com/mmasias/pyCelda/issues/254)), igual que `aprobarGuia()`: pasar a `Aprobada` re-deriva la copia de la plantilla `AsignaturaPrograma -- Profesor`. Un escalado directo desde `Borrador`/`Rechazada` también es un punto de sincronización.

Único caso de uso de L9 con dato real, sin hipótesis: `GII__IYA003` está realmente en `Borrador` (estado visible en el catálogo desde L7), así que el wireframe la usa tal cual -- no hace falta forzar un estado hipotético, a diferencia del resto de decisiones de esta familia.

## Notas de diseño y trazabilidad

- Confirmación con incumplimientos (#892): pantalla `ConfirmarAprobacionGuia.tsx`, ruta `/programas/:programaId/guias/:guiaId/confirmar-aprobacion?accion=aprobar|escalar`, patrón de `QuitarDirectorPrograma.tsx` (#886). La lista sale de `resumen_completitud.incumplimientos` de `abrirGuia()` (`Guia.incumplimientos_envio()`, la misma que bloquea el envío del profesor; sin reglas duplicadas); el backend la recalcula al decidir y la escribe en el comentario de la fila (`"<prefijo> con incumplimientos: " + "; ".join(motivos)`). Sin parámetro de confirmación en la API: el aviso es de interfaz.
- Ajustes de la revisión de #895 (#896): el comentario del historial usa los motivos **resumidos** (`Guia.incumplimientos_resumidos()`: "falta 5 % en SE1", "faltan 7 sesiones del mínimo", "convocatoria extraordinaria sin instrumento"), con una cota fija por motivo para que los tres quepan siempre enteros en los 200 caracteres de la columna (el sistema se nombra por su código o, sin código, por su tipo recortado a 30 caracteres); antes se truncaba el comentario y se perdía el último motivo. La pantalla de confirmación tiene una fase **bloqueada**, sin botón de confirmar, si la guía tiene ítems sin guardar, si su curso está cerrado o si su estado no admite la acción de `?accion`; el `409` del backend sigue siendo la garantía y, si llega al confirmar, se muestra en la propia pantalla. En la ficha de la guía, los pendientes se comprueban antes de ir a la confirmación (mismo orden que la especificación), con el mismo texto que el `409`: "La guía tiene ítems sin guardar: guárdalos como corrección o pide al profesor que los resuelva". Confirmada, la pantalla muestra el mismo resultado que la decisión directa (componente `ResultadoDecisionGuia.tsx`), con el comentario "Aprobada con incumplimientos" o "Escalada a aprobada con incumplimientos"; la lista resumida queda en el historial. En el diagrama de contexto la confirmación no es un estado propio (mismo criterio que `quitarDirectorPrograma()`): queda dentro del caso de uso, con la salida por cancelar o por pendientes `GUIA_ABIERTO --> GUIA_ABIERTO`. Wireframe `-confirmacion` con incumplimientos de ejemplo.

- Wireframe alineado con la pantalla construida (#857): el resultado no es una pantalla aparte "GUÍA DOCENTE -- Programación I (GII)": la ficha de la guía en la vista de Dirección (cabecera del programa, pestañas con Guías marcada, miga "Guías › Programación I") muestra arriba el aviso "✓ GUÍA ESCALADA A APROBADA", el estado anterior y el actual como badges, el comentario registrado "Escalada a aprobada sin incidencia" y el botón "Volver a las guías" (antes "Volver al listado de guías"); debajo sigue la ficha, ya sin barra de decisiones, resumen de completitud ni recuadro de corrección. La especificación añade que el `DirectorPrograma` solicita volver a las guías para llegar a `GUIAS_DEL_PROGRAMA_ABIERTO`. Colores de los badges: los de [`abrirGuia()`](../abrirGuia/README.md).

## Referencias

- [Diagrama de contexto de DirectorPrograma](/RUP/01-requisitos/01-actores-casos-uso/diagramaContextoDirectorPrograma.puml) -- `GUIA_ABIERTO --> GUIAS_DEL_PROGRAMA_ABIERTO : escalarGuiaAAprobada()`
- [actoresCasosUsoDirectorPrograma.puml](/RUP/01-requisitos/01-actores-casos-uso/actoresCasosUsoDirectorPrograma.puml) -- catálogo de casos de uso de `DirectorPrograma` sobre `Guia`
- [Diagrama de estados de Guia](/RUP/00-modelo-del-dominio/estados-entidades/guia.puml) -- `{Borrador,Rechazada} -> Aprobada`, escalado directo
- [Modelo del dominio](/RUP/00-modelo-del-dominio/modeloDominio.puml) -- `HistorialCambio{campo, valorAnterior, valorNuevo, comentario}`
- [`aprobarGuia()`](../aprobarGuia/README.md) -- misma mecánica de "sí sin incidencia", origen `EnRevision` en vez de `{Borrador,Rechazada}`; mismo punto de sincronización de `Guia -- Profesor`
- [Issue #254](https://github.com/mmasias/pyCelda/issues/254) / [discussion #255](https://github.com/mmasias/pyCelda/discussions/255) -- re-derivación de `Guia -- Profesor` al pasar a `Aprobada`
- [Discussion #44](https://github.com/mmasias/pyCelda/discussions/44) -- cierre de L9, puntos 1 y 4

<div align=right>

<sub>[Modelo del dominio](/RUP/00-modelo-del-dominio/README.md) / [Actores y casos de uso](/RUP/01-requisitos/01-actores-casos-uso/README.md) / [**Detalle**](/RUP/01-requisitos/03-detalle-casos-uso/README.md) / [Análisis](/RUP/02-analisis/casos-uso/aprobarGuia/README.md) / [Diseño](/RUP/03-diseño/casos-uso/aprobarGuia/README.md) / [Mockups navegables](/docs/PROPUESTA_WIREFRAME/README.md)</sub><br><sub>Subconjunto público de [pyCelda](https://github.com/mmasias/pyCelda) -- incluye modelo de dominio, requisitos, análisis y diseño completos; desarrollo solo para 5 casos de uso elegidos como ejemplo. Sin dashboard de seguimiento.</sub>

</div>

# pyCelda > aprobarGuia()

> |[🏠️](/README.md)|[DdC](/images/RUP/01-requisitos/01-actores-casos-uso/diagramaContextoDirectorPrograma.svg)|**Detalle**|[Análisis](/RUP/02-analisis/casos-uso/aprobarGuia/README.md)|[Diseño](/RUP/03-diseño/casos-uso/aprobarGuia/README.md)|Desarrollo|Pruebas|
> |-|-|-|-|-|-|-|

<div align=center>

|![](/images/RUP/01-requisitos/03-detalle-casos-uso/aprobarGuia/especificacion.svg)|
|-|
|<div align=right><sup>Código fuente: [especificacion.puml](especificacion.puml)</sup></div>|

</div>

<div align=center>

|Sin incumplimientos (decisión directa)|Con incumplimientos (confirmación)|
|:-:|:-:|
|![](/images/RUP/01-requisitos/03-detalle-casos-uso/aprobarGuia/wireframe.svg)|![](/images/RUP/01-requisitos/03-detalle-casos-uso/aprobarGuia/wireframe-confirmacion.svg)|
|**Confirmación bloqueada (ítems sin guardar)**|**Resultado tras confirmar**|
|![](/images/RUP/01-requisitos/03-detalle-casos-uso/aprobarGuia/wireframe-bloqueada.svg)|![](/images/RUP/01-requisitos/03-detalle-casos-uso/aprobarGuia/wireframe-confirmada.svg)|
||<div align=right><sup>Código fuente: [wireframes.puml](wireframes.puml)</sup></div>|

</div>

## Información del caso de uso

<div align=center>

|Atributo|Valor|
|-|-|
|**Actor**|`DirectorPrograma`|
|**Objetivo**|Aprobar una `Guia` que está `EnRevision`|
|**Tipo**|Primario, esencial|
|**Nivel**|Objetivo de usuario|

</div>

Primera de las cinco decisiones de la familia `aprobarGuia()`/`rechazarGuia()`/`escalarGuiaAAprobada()`/`revocarAprobacionGuia()`/`reabrirGuiaPorIncidencia()` -- las cinco abren `GUIA_ABIERTO` antes de decidir (reutilizando `abrirGuia()`), nunca son self-loop de listado. Ver detalle completo de los cuatro huecos de diseño resueltos en la discussion [#44](https://github.com/mmasias/pyCelda/discussions/44).

**Sin campo de formulario**: a diferencia de `rechazarGuia()`/`revocarAprobacionGuia()`/`reabrirGuiaPorIncidencia()` (que narran una incidencia y sí piden `comentario`), aprobar es un "sí" sin matiz que explicar por defecto -- el sistema registra directamente `"aprobada sin incidencia"` en `HistorialCambio.comentario`, sin pedir nada al `DirectorPrograma`. Decisión cerrada en el punto 1 de la discussion #44.

**Precondiciones** (issue [#892](https://github.com/mmasias/pyCelda/issues/892)): solo desde `EnRevision` y en una guía del curso académico activo; desde cualquier otro estado, o en un curso cerrado, el sistema rechaza la decisión (`409`) y la ficha no ofrece el botón.

**Los ítems sin guardar bloquean** (rama `c1`, #892): si la guía tiene ponderaciones, referencias o sesiones pendientes de guardar, el sistema rechaza la aprobación (`409`, "La guía tiene ítems sin guardar: guárdalos como corrección o pide al profesor que los resuelva") y la ficha muestra el error. El director los guarda como corrección o pide al profesor que los resuelva.

**Aprobar a criterio del director, con aviso** (rama `c2`, #892): las condiciones de completitud del envío (`c2`-`c4` de [`enviarGuiaARevision()`](../enviarGuiaARevision/README.md): ponderaciones, planificación docente mínima, convocatoria extraordinaria) no bloquean la aprobación, pero se avisan. Si la guía cumple todas, la decisión sigue siendo directa, en un único paso desde `GUIA_ABIERTO` (punto 4 de la discussion #44: se deshace con `revocarAprobacionGuia()`). Si no cumple alguna, antes pasa por una **pantalla de confirmación** que lista lo que falta, con "Confirmar aprobación" y "Cancelar"; confirmada, la fila de historial registra "aprobada con incumplimientos: <lista>" en lugar de "aprobada sin incidencia", y la pantalla presenta el mismo resultado que la decisión directa (estado anterior, estado actual, comentario registrado y volver a las guías). Si la guía tiene ítems sin guardar, la confirmación no se ofrece: la pantalla explica el motivo, sin botón de confirmar.

**Sincronización de `Guia -- Profesor` (issue [#254](https://github.com/mmasias/pyCelda/issues/254))**: pasar a `Aprobada` re-deriva `Guia -- Profesor` de la plantilla `AsignaturaPrograma -- Profesor` en ese instante -- misma familia que la regeneración del PDF, un efecto de la transición, no un paso que el `DirectorPrograma` decida. Es el punto de sincronización de la copia: entre aprobaciones la copia puede quedar por detrás de la plantilla si el `Admin` la cambió, y una guía que volvió a `EnRevision` por ese cambio (efecto colateral de `asignar`/`desasignarProfesorAAsignaturaPrograma()`) recupera aquí la lista al día. Si `Guia.asignaturaPrograma` es nula (columna nullable), no se toca `Guia -- Profesor` y la aprobación sigue su curso. Ver [modelo del dominio](/RUP/00-modelo-del-dominio/README.md) y [`asignarProfesorAAsignaturaPrograma()`](../asignarProfesorAAsignaturaPrograma/README.md).

## Notas de diseño y trazabilidad

- Confirmación con incumplimientos (#892): pantalla `ConfirmarAprobacionGuia.tsx`, ruta `/programas/:programaId/guias/:guiaId/confirmar-aprobacion?accion=aprobar|escalar`, patrón de `QuitarDirectorPrograma.tsx` (#886). La lista sale de `resumen_completitud.incumplimientos` de `abrirGuia()` (`Guia.incumplimientos_envio()`, la misma que bloquea el envío del profesor; sin reglas duplicadas); el backend la recalcula al decidir y la escribe en el comentario de la fila (`"<prefijo> con incumplimientos: " + "; ".join(motivos)`). Sin parámetro de confirmación en la API: el aviso es de interfaz.
- Ajustes de la revisión de #895 (#896): el comentario del historial usa los motivos **resumidos** (`Guia.incumplimientos_resumidos()`: "falta 5 % en SE1", "faltan 7 sesiones del mínimo", "convocatoria extraordinaria sin instrumento"), con una cota fija por motivo para que los tres quepan siempre enteros en los 200 caracteres de la columna (el sistema se nombra por su código o, sin código, por su tipo recortado a 30 caracteres); antes se truncaba el comentario y se perdía el último motivo. La pantalla de confirmación tiene una fase **bloqueada**, sin botón de confirmar, si la guía tiene ítems sin guardar, si su curso está cerrado o si su estado no admite la acción de `?accion`; el `409` del backend sigue siendo la garantía y, si llega al confirmar, se muestra en la propia pantalla. En la ficha de la guía, los pendientes se comprueban antes de ir a la confirmación (mismo orden que la especificación), con el mismo texto que el `409`: "La guía tiene ítems sin guardar: guárdalos como corrección o pide al profesor que los resuelva". Confirmada, la pantalla muestra el mismo resultado que la decisión directa (componente `ResultadoDecisionGuia.tsx`), con el comentario "Aprobada con incumplimientos" o "Escalada a aprobada con incumplimientos"; la lista resumida queda en el historial. En el diagrama de contexto la confirmación no es un estado propio (mismo criterio que `quitarDirectorPrograma()`): queda dentro del caso de uso, con la salida por cancelar o por pendientes `GUIA_ABIERTO --> GUIA_ABIERTO`. Wireframe `-confirmacion` con incumplimientos de ejemplo.

- Wireframe alineado con la pantalla construida (#857): el resultado no es una pantalla aparte "GUÍA DOCENTE -- Programación I (GII)": la ficha de la guía en la vista de Dirección (cabecera del programa, pestañas con Guías marcada, miga "Guías › Programación I") muestra arriba el aviso "✓ GUÍA APROBADA", el estado anterior y el actual como badges, el comentario registrado "Aprobada sin incidencia" y el botón "Volver a las guías" (antes "Volver al listado de guías"); debajo sigue la ficha, ya sin barra de decisiones, resumen de completitud ni recuadro de corrección. La especificación añade que el `DirectorPrograma` solicita volver a las guías para llegar a `GUIAS_DEL_PROGRAMA_ABIERTO`. Colores de los badges: los de [`abrirGuia()`](../abrirGuia/README.md).

## Referencias

- [Diagrama de contexto de DirectorPrograma](/RUP/01-requisitos/01-actores-casos-uso/diagramaContextoDirectorPrograma.puml) -- `GUIA_ABIERTO --> GUIAS_DEL_PROGRAMA_ABIERTO : aprobarGuia()`
- [actoresCasosUsoDirectorPrograma.puml](/RUP/01-requisitos/01-actores-casos-uso/actoresCasosUsoDirectorPrograma.puml) -- catálogo de casos de uso de `DirectorPrograma` sobre `Guia`
- [Diagrama de estados de Guia](/RUP/00-modelo-del-dominio/estados-entidades/guia.puml) -- `EnRevision -> Aprobada`
- [Modelo del dominio](/RUP/00-modelo-del-dominio/modeloDominio.puml) -- `HistorialCambio{campo, valorAnterior, valorNuevo, comentario}`, sin relación directa `DirectorPrograma`-`Guia`; nota de `Guia -- Profesor` (re-derivada al aprobar, issue #254)
- [Issue #254](https://github.com/mmasias/pyCelda/issues/254) / [discussion #255](https://github.com/mmasias/pyCelda/discussions/255) -- la aprobación es el punto de sincronización de `Guia -- Profesor`
- [`consultarEstadoGuias()`](../consultarEstadoGuias/README.md) -- listado del que se parte, con la misma `Guia` mostrada hipotéticamente `EnRevision`
- [Discussion #44](https://github.com/mmasias/pyCelda/discussions/44) -- cierre de L9, puntos 1 y 4

<div align=right>

<sub>[Modelo del dominio](/RUP/00-modelo-del-dominio/README.md) / [Actores y casos de uso](/RUP/01-requisitos/01-actores-casos-uso/README.md) / [**Detalle**](/RUP/01-requisitos/03-detalle-casos-uso/README.md) / [Análisis](/RUP/02-analisis/casos-uso/importarPlanificacionDocenteDeGuiaHermana/README.md) / [Diseño](/RUP/03-diseño/casos-uso/importarPlanificacionDocenteDeGuiaHermana/README.md) / [Mockups navegables](/docs/PROPUESTA_WIREFRAME/README.md)</sub><br><sub>Subconjunto público de [pyCelda](https://github.com/mmasias/pyCelda) -- incluye modelo de dominio, requisitos, análisis y diseño completos; desarrollo solo para 5 casos de uso elegidos como ejemplo. Sin dashboard de seguimiento.</sub>

</div>

# pyCelda > importarPlanificacionDocenteDeGuiaHermana()

> |[🏠️](/README.md)|[DdC](/images/RUP/01-requisitos/01-actores-casos-uso/diagramaContextoProfesor.svg)|**Detalle**|[Análisis](/RUP/02-analisis/casos-uso/importarPlanificacionDocenteDeGuiaHermana/README.md)|[Diseño](/RUP/03-diseño/casos-uso/importarPlanificacionDocenteDeGuiaHermana/README.md)|Desarrollo|Pruebas|
> |-|-|-|-|-|-|-|

<div align=center>

|![](/images/RUP/01-requisitos/03-detalle-casos-uso/importarPlanificacionDocenteDeGuiaHermana/especificacion.svg)|
|-|
|<div align=right><sup>Código fuente: [especificacion.puml](especificacion.puml)</sup></div>|

</div>

<div align=center>

|![](/images/RUP/01-requisitos/03-detalle-casos-uso/importarPlanificacionDocenteDeGuiaHermana/wireframe.svg)|
|-|
|<div align=right><sup>Código fuente: [wireframes.puml](wireframes.puml)</sup></div>|

</div>

## Información del caso de uso

<div align=center>

|Atributo|Valor|
|-|-|
|**Actor**|`Profesor`|
|**Objetivo**|Reemplazar la planificación docente de la `Guia` abierta con la de una `Guia` importable (`Aprobada`, o `EnRevision` que el `Profesor` también imparte) de una `AsignaturaPrograma` hermana|
|**Tipo**|Primario|
|**Nivel**|Objetivo de usuario|

</div>

Caso de uso gemelo de [`importarBibliografiaDeGuiaHermana()`](../importarBibliografiaDeGuiaHermana/README.md) -- misma mecánica, misma autorización, sobre `Sesion` en vez de `ReferenciaBibliografica`. Dos casos de uso separados, no uno con parámetro: escalarán distinto (decisión de Manuel en el hilo del issue [#184](https://github.com/mmasias/pyCelda/issues/184)). Toda la ficha de `importarBibliografiaDeGuiaHermana()` aplica aquí -- a continuación solo lo específico de la planificación docente.

Reutilizado por `DirectorPrograma`, misma ficha (`DirectorPrograma --|> Profesor`), no redeclarado. Actor efectivo: `Profesor` de la `AsignaturaPrograma` destino.

**`AsignaturaPrograma` hermana**: misma doble comprobación -- mismo `asignatura_id` (FK del issue [#181](https://github.com/mmasias/pyCelda/issues/181), no nula) y mismo `Asignatura.codigo`.

**Origen**: una `Guia` importable de una `AsignaturaPrograma` hermana en el `CursoAcademico` activo -- `Aprobada`, la imparta o no quien importa, o `EnRevision` solo si el `Profesor` también imparte la `AsignaturaPrograma` de la guía origen; nunca `Borrador` ni `Rechazada` (issue [#740](https://github.com/mmasias/pyCelda/issues/740), 2026-10-09; regla completa y su porqué en la [ficha del caso gemelo](../importarBibliografiaDeGuiaHermana/README.md)). Desplegable con el origen plenamente identificado (programa, código, nombre de la hermana, estado con su fecha -- "aprobada el dd/mm/aaaa" o "en revisión desde dd/mm/aaaa" --, número de sesiones) si hay más de una; botón ausente si ninguna.

**Importar es una copia, no un enlace**: si después el origen se rechaza, se revoca o cambia, el destino no se entera; la guía destino la revisa su propio director como cualquier otra.

**Copia con reemplazo total, real e inmediata** (a diferencia de [`crearSesion()`](../crearSesion/README.md)/[`editarSesion()`](../editarSesion/README.md)/[`eliminarSesion()`](../eliminarSesion/README.md), que quedan en memoria hasta [`guardarBorradorGuia()`](../guardarBorradorGuia/README.md)): borra **todas** las `Sesion` de la `Guia` destino -- vinculadas y tecleadas a mano -- y crea filas nuevas copiando `tipo` y `descripcion` de las de la guía origen, replicando el flag `vinculada` de cada fila origen tal cual. Operación atómica, un solo commit.

**Renumeración `1..N` en persistencia**: las `Sesion` copiadas se renumeran `1..N` en el orden `numero` del origen, y ese número queda persistido en `Sesion.numero` -- a diferencia de [`eliminarSesion()`](../eliminarSesion/README.md), donde la renumeración es solo posicional (de presentación) y `Sesion.numero` conserva el valor de alta. Aquí las filas son nuevas, la numeración secuencial desde 1 es su valor de alta, no un reajuste. **`Guia.sesiones_minimas` del destino NO se toca**: es config de la propia `AsignaturaPrograma` destino (umbral de la regla `c3` de [`enviarGuiaARevision()`](../enviarGuiaARevision/README.md), discussion [#206](https://github.com/mmasias/pyCelda/discussions/206)), puede diferir legítimamente del de la hermana; tras importar, el medidor "N / M sesiones" refleja el conteo real contra el umbral propio.

**Estado de la guía destino**: solo `Borrador` o `Rechazada` de un curso académico activo, sin cambio de estado; en `EnRevision` o `Aprobada` se rechaza (`409`) sin tocar nada (ver las precondiciones de estado más abajo y la [ficha del caso gemelo](../importarBibliografiaDeGuiaHermana/README.md)). Hasta el 2026-11-29 (issue [#892](https://github.com/mmasias/pyCelda/issues/892)) se permitía importar sobre una destino `Aprobada`, que se degradaba a `Borrador`.

**Rastro**: una sola fila de `HistorialCambio` (`campo="planificacion_docente"`), origen identificado en el comentario.

**Relajación acotada de la 404-uniforme**: idéntica a la del caso gemelo -- lectura de la planificación docente de una `Guia` importable (`Aprobada`, o `EnRevision` que el `Profesor` también imparte) de una hermana, solo para listar y elegir origen y revalidarlo al importar. Previsualización fila a fila **diferida**.

**Divergencia lateral registrada** (no la resuelve este caso de uso): el [modelo del dominio](/RUP/00-modelo-del-dominio/modeloDominio.puml) declara `Guia *-- PlanificacionDocente *-- Sesion` (`PlanificacionDocente` como entidad propia), pero el código aplana `Sesion` colgando directamente de `Guia` (`Sesion.guia_id`). Este caso de uso opera sobre `Sesion.guia_id` como el resto del código -- no añade lógica que dependa de una `PlanificacionDocente` intermedia, no empeora el aplanamiento. El nombre del caso de uso sí usa `PlanificacionDocente` (el concepto del modelo), no `Sesiones`.

**Guía canónica**: `GII__IYA003` como destino, `GIOI__IYA003` (`Aprobada`) como origen -- par hermano real del piloto.

**Tope de longitud de la descripción** (issue [#669](https://github.com/mmasias/pyCelda/issues/669)): la copia es literal, así que si alguna `Sesion` de la guía origen tiene una descripción de más de 500 caracteres (el tope de [`crearSesion()`](../crearSesion/README.md), no aplicado a datos anteriores), la importación entera se rechaza con `422` (`Sesión N: la descripción supera el límite de 500 caracteres`, siendo `N` el `numero` de la sesión origen) y el destino queda intacto: no se recorta en silencio. Barrera de entrada, sin rama en la especificación.

**Precondiciones de estado y curso activo** (issue [#892](https://github.com/mmasias/pyCelda/issues/892)): el `Profesor` solo puede hacerlo con la guía en `Borrador` o `Rechazada`; en `EnRevision` y `Aprobada` la guía está congelada para él y el sistema lo rechaza (`409`, con el motivo: "retírala de revisión para volver a editarla" o "usa Solicitar reapertura" o, con una solicitud ya pendiente, "hay una solicitud de reapertura pendiente de respuesta" (issue #904)). En una guía de un curso académico cerrado nadie puede hacerlo (`409`). La pantalla no ofrece el control en esos casos (solo lectura, ver [`abrirGuia()`](../abrirGuia/README.md)).

## Notas de diseño y trazabilidad

- Wireframe alineado con la pantalla construida (#857): etiqueta "Vista de Docente", título "Importar planificación docente" con **Cancelar** a la derecha (la pantalla no lleva miga ni accesos globales), líneas "Asignatura:" y "Programa:" bajo la cabecera, la opción del desplegable con el código de la asignatura antes que el del programa ("IYA003 / GIOI -- Informática (aprobada el 4/9/2026, 30 sesiones)") y el botón **Importar planificación docente** en negrita bajo una línea. Se retira del dibujo la línea en cursiva que explicaba el formato de una opción en revisión, porque no aparece en pantalla: esa opción se lee "(en revisión desde 2/9/2026, 30 sesiones)". El desplegable arranca en "(elige una guía)" y el aviso en rojo solo aparece tras elegir origen; si la guía origen no tiene sesiones, el aviso añade "La guía origen no tiene ninguna sesión: esto dejará la planificación docente vacía.".
- Rama roja (ninguna hermana importable): la pantalla muestra solo "Ninguna asignatura hermana tiene una guía aprobada, o en revisión que también tengas asignada, de la que importar." y el botón de la cabecera pasa a ser "Volver a la planificación docente". En la práctica no se llega a ella desde la interfaz: el botón de entrada solo aparece si hay alguna guía importable.

## Referencias

- [Diagrama de contexto de Profesor](/RUP/01-requisitos/01-actores-casos-uso/diagramaContextoProfesor.puml) -- `PLANIFICACION_DOCENTE_ABIERTO --> PLANIFICACION_DOCENTE_ABIERTO : importarPlanificacionDocenteDeGuiaHermana()`
- [actoresCasosUsoProfesor.puml](/RUP/01-requisitos/01-actores-casos-uso/actoresCasosUsoProfesor.puml) -- catálogo de casos de uso de `Profesor` sobre `PlanificacionDocente`
- [Modelo del dominio](/RUP/00-modelo-del-dominio/modeloDominio.puml) -- `Guia *-- PlanificacionDocente *-- Sesion`, aplanamiento a `Sesion.guia_id` en el código, hermandad
- [`abrirPlanificacionDocente()`](../abrirPlanificacionDocente/README.md) -- pantalla desde la que se dispara este caso de uso (self-loop sobre `PLANIFICACION_DOCENTE_ABIERTO`)
- [`importarBibliografiaDeGuiaHermana()`](../importarBibliografiaDeGuiaHermana/README.md) -- caso de uso gemelo, ficha completa de la mecánica compartida
- [`enviarGuiaARevision()`](../enviarGuiaARevision/README.md) -- regla `c3` (`Guia.sesiones_minimas`) que este caso de uso no altera
- [Issue #184](https://github.com/mmasias/pyCelda/issues/184) -- diseño cerrado con el usuario
- [Issue #740](https://github.com/mmasias/pyCelda/issues/740) -- orígenes importables: `Aprobada`, o `EnRevision` que quien importa también imparte (2026-10-09)

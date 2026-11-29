<div align=right>

<sub>[Modelo del dominio](/RUP/00-modelo-del-dominio/README.md) / [Actores y casos de uso](/RUP/01-requisitos/01-actores-casos-uso/README.md) / [**Detalle**](/RUP/01-requisitos/03-detalle-casos-uso/README.md) / [Análisis](/RUP/02-analisis/casos-uso/importarBibliografiaDeGuiaHermana/README.md) / [Diseño](/RUP/03-diseño/casos-uso/importarBibliografiaDeGuiaHermana/README.md) / [Mockups navegables](/docs/PROPUESTA_WIREFRAME/README.md)</sub><br><sub>Subconjunto público de [pyCelda](https://github.com/mmasias/pyCelda) -- incluye modelo de dominio, requisitos, análisis y diseño completos; desarrollo solo para 5 casos de uso elegidos como ejemplo. Sin dashboard de seguimiento.</sub>

</div>

# pyCelda > importarBibliografiaDeGuiaHermana()

> |[🏠️](/README.md)|[DdC](/images/RUP/01-requisitos/01-actores-casos-uso/diagramaContextoProfesor.svg)|**Detalle**|[Análisis](/RUP/02-analisis/casos-uso/importarBibliografiaDeGuiaHermana/README.md)|[Diseño](/RUP/03-diseño/casos-uso/importarBibliografiaDeGuiaHermana/README.md)|Desarrollo|Pruebas|
> |-|-|-|-|-|-|-|

<div align=center>

|![](/images/RUP/01-requisitos/03-detalle-casos-uso/importarBibliografiaDeGuiaHermana/especificacion.svg)|
|-|
|<div align=right><sup>Código fuente: [especificacion.puml](especificacion.puml)</sup></div>|

</div>

<div align=center>

|![](/images/RUP/01-requisitos/03-detalle-casos-uso/importarBibliografiaDeGuiaHermana/wireframe.svg)|
|-|
|<div align=right><sup>Código fuente: [wireframes.puml](wireframes.puml)</sup></div>|

</div>

## Información del caso de uso

<div align=center>

|Atributo|Valor|
|-|-|
|**Actor**|`Profesor`|
|**Objetivo**|Reemplazar la bibliografía de la `Guia` abierta con la de una `Guia` importable (`Aprobada`, o `EnRevision` que el `Profesor` también imparte) de una `AsignaturaPrograma` hermana|
|**Tipo**|Primario|
|**Nivel**|Objetivo de usuario|

</div>

Caso de uso reutilizado por `DirectorPrograma`, misma ficha -- ver [modelo del dominio](/RUP/00-modelo-del-dominio/README.md) (`DirectorPrograma --|> Profesor`), no redeclarado, mismo trato que [`guardarBorradorGuia()`](../guardarBorradorGuia/README.md). El actor efectivo es siempre el `Profesor` de la `AsignaturaPrograma` **destino** -- la autorización se resuelve con la misma comprobación `imparte` que el resto del hilo de `Guia`.

**`AsignaturaPrograma` hermana** (issue [#184](https://github.com/mmasias/pyCelda/issues/184)): otra `AsignaturaPrograma`, de otro `Programa`, que comparte el mismo `Asignatura` del catálogo institucional -- **doble comprobación**: mismo `asignatura_id` (la FK real que puso el issue [#181](https://github.com/mmasias/pyCelda/issues/181), no nula) **y** mismo `Asignatura.codigo`. Es literalmente la misma asignatura del catálogo impartida en otra titulación. `nombre`, `contenido` y bibliografía pueden diverger legítimamente entre hermanas (medido en el piloto GII + GIOI: `IYA003` = "Programación I" en GII, "Informática" en GIOI) -- por eso importar es una acción deliberada del profesor, no una propagación automática. Si la `AsignaturaPrograma` destino no tiene `asignatura_id` resuelto (dato legado sin reconciliar en el backfill de #181), no tiene hermanas y el caso de uso no se ofrece.

**Origen**: una `Guia` **importable** de una `AsignaturaPrograma` hermana, en el `CursoAcademico` activo (ver la regla completa a continuación). Si hay más de una, el `Profesor` elige en un desplegable, con el origen plenamente identificado (programa, código de asignatura, nombre de la `AsignaturaPrograma` hermana, estado de la guía con su fecha -- "aprobada el d/m/aaaa" o "en revisión desde d/m/aaaa", en el formato de fecha del navegador -- y número de referencias que trae). Si ninguna hermana tiene guía importable, el caso de uso no ofrece origen y el botón está ausente ("Ninguna asignatura hermana tiene una guía aprobada, o en revisión que también tengas asignada, de la que importar.") -- mismo criterio de disponibilidad condicional que `[Descargar PDF]` en [`descargarGuiaPDF()`](../descargarGuiaPDF/README.md), de ahí que la especificación lleve un `<<choice>>` de salvaguarda estructural cuya rama roja no se dispara desde la interfaz.

**Guía importable** (issue [#740](https://github.com/mmasias/pyCelda/issues/740), decisión de Manuel 2026-10-09; regla compartida por los tres casos de uso de importar de guía hermana -- este, [`importarPlanificacionDocenteDeGuiaHermana()`](../importarPlanificacionDocenteDeGuiaHermana/README.md) y [`importarContenidoDeGuiaHermana()`](../importarContenidoDeGuiaHermana/README.md)). Hasta esa fecha solo era importable una `Guia` `Aprobada`. Desde entonces, una `Guia` de una `AsignaturaPrograma` hermana del `CursoAcademico` activo es importable si está:

|Estado de la guía origen|¿Importable?|Por qué|
|-|-|-|
|`Aprobada`|Sí, la imparta o no quien importa|Validada por su director: fuente fiable para cualquiera.|
|`EnRevision`|Solo si el `Profesor` que importa **también imparte** la `AsignaturaPrograma` de la guía origen|Quien envía a revisión responde de su trabajo y puede propagarlo a sus otras guías hermanas sin esperar a que el director apruebe; pero no se copia el trabajo de un compañero antes de que su director lo valide.|
|`Borrador`, `Rechazada`|Nunca|Trabajo sin terminar o rechazado: no es fuente fiable.|

**Importar es una copia (una foto), no un enlace**: si después la guía origen se rechaza, se le revoca la aprobación o cambia, la guía destino no se entera ni se ve afectada. La guía destino la revisa su propio director como cualquier otra. Es deliberado: el destino no hereda el estado del origen, solo su contenido en el momento de importar.

**Copia con reemplazo total, real e inmediata** (a diferencia del CRUD de [`crearReferenciaBibliografica()`](../crearReferenciaBibliografica/README.md)/[`editarReferenciaBibliografica()`](../editarReferenciaBibliografica/README.md)/[`eliminarReferenciaBibliografica()`](../eliminarReferenciaBibliografica/README.md), que quedan en memoria hasta [`guardarBorradorGuia()`](../guardarBorradorGuia/README.md)): la operación borra **todas** las `ReferenciaBibliografica` de la `Guia` destino -- las vinculadas y las que el profesor destino tecleó a mano -- y crea filas nuevas copiando `tipo` y `referencia` de las de la guía origen, replicando el flag `vinculada` de cada fila origen **tal cual**. Es una única operación atómica, un solo commit; no hay fusión con lo que había (generaría duplicados). El aviso del recuento a reemplazar aparece antes de confirmar.

**Matiz sobre `vinculada`**: el flujo normal (`c1` de [`enviarGuiaARevision()`](../enviarGuiaARevision/README.md), que bloquea el envío si queda cualquier fila `vinculada=False`) garantiza que una `Guia` `Aprobada` por la vía `enviar -> aprobar` -- y también una `EnRevision`, que ya pasó ese `c1` al enviarse -- tiene **todas** sus `ReferenciaBibliografica` vinculadas -- para ese origen, todas las copias nacen `vinculada=True` de todos modos. [`escalarGuiaAAprobada()`](../escalarGuiaAAprobada/README.md) es el único camino que **bypasea `c1`**: el `DirectorPrograma` escala a `Aprobada` sin resolver candidatas, así que una guía escalada puede llevar filas `vinculada=False`. Replicar `vinculada` fila a fila importa **específicamente para orígenes escalados**.

**Estado de la guía destino**: solo se importa sobre una `Guia` en `Borrador` o `Rechazada` de un curso académico activo, y la importación no le cambia el estado. Con la destino en `EnRevision` o `Aprobada` la importación se rechaza (`409`) y no se toca nada: está congelada para el `Profesor` (ver las precondiciones de estado más abajo). Importar es exclusivo del `Profesor` que imparte la guía destino; el `DirectorPrograma` no importa, ni siquiera como corrección excepcional. Hasta el 2026-11-29 (issue [#892](https://github.com/mmasias/pyCelda/issues/892)) se permitía importar sobre una destino `Aprobada`, que se degradaba a `Borrador`.

**Rastro de la operación**: una sola fila de `HistorialCambio` por la importación completa (`campo="bibliografia"`), con el origen identificado en el comentario ("bibliografía importada desde GII / IYA003"). No una fila por referencia -- la operación es atómica. Es el único rastro de que el contenido no lo redactó el profesor destino.

**Relajación acotada de la regla 404-uniforme**: hoy un `Profesor` recibe `404` en toda `Guia` de una `AsignaturaPrograma` que no imparte. Para elegir origen necesita leer qué guías importables de hermanas existen y cuántas referencias traen. Se abre exactamente esa lectura -- bibliografía de una `Guia` importable (`Aprobada`, o `EnRevision` de una `AsignaturaPrograma` que el `Profesor` también imparte) de una `AsignaturaPrograma` hermana de una suya, a solo efecto de listar y elegir origen, y de revalidar el origen al importar. La forma de la relajación no cambió con el issue #740; solo los estados que cubre. Ninguna otra lectura cross-programa se abre. La previsualización del contenido fila a fila del origen antes de importar (ver las referencias concretas que se traerán) queda **diferida** a un refinamiento posterior: esta primera versión ofrece recuentos, no el detalle.

**`PonderacionEvaluacion` fuera de esta tanda** (decisión de Manuel en el hilo del issue #184): los rangos por `SistemaEvaluacion` del programa destino pueden diferir de los del origen, el copiado no es tan directo -- se aborda en una tanda posterior.

**Guía canónica**: `GII__IYA003` (Programación I) como destino y `GIOI__IYA003` ("Informática", `Aprobada`) como origen -- par hermano real del piloto, no la guía canónica sola, por ser un caso de uso que necesita mostrar dos guías de programas distintos.

**Tope de longitud de la referencia** (issue [#669](https://github.com/mmasias/pyCelda/issues/669)): la copia es literal, así que si alguna `ReferenciaBibliografica` de la guía origen supera los 500 caracteres (tope de [`crearReferenciaBibliografica()`](../crearReferenciaBibliografica/README.md), no aplicado a datos anteriores), la importación entera se rechaza con `422` (`Referencia P: el texto supera el límite de 500 caracteres`, siendo `P` la posición, desde 1, en la bibliografía origen) y el destino queda intacto: no se recorta en silencio. Barrera de entrada, sin rama en la especificación.

**Precondiciones de estado y curso activo** (issue [#892](https://github.com/mmasias/pyCelda/issues/892)): el `Profesor` solo puede hacerlo con la guía en `Borrador` o `Rechazada`; en `EnRevision` y `Aprobada` la guía está congelada para él y el sistema lo rechaza (`409`, con el motivo: "retírala de revisión para volver a editarla" o "usa Solicitar reapertura" o, con una solicitud ya pendiente, "hay una solicitud de reapertura pendiente de respuesta" (issue #904)). En una guía de un curso académico cerrado nadie puede hacerlo (`409`). La pantalla no ofrece el control en esos casos (solo lectura, ver [`abrirGuia()`](../abrirGuia/README.md)).

## Notas de diseño y trazabilidad

- Wireframe alineado con la pantalla construida (#857): etiqueta `Vista de Docente`; título "Importar bibliografía" con `[Cancelar]` a la derecha (la pantalla no lleva `[Inicio]` ni `[Cerrar sesión]`); debajo, "Asignatura: Programación I" y "Programa: GII -- Grado en Ingeniería Informática"; el desplegable `Importar desde:` en la misma línea, con cada opción en la forma `IYA003 / GIOI -- Informática (aprobada el 4/9/2026, 12 referencias)` (código de la asignatura, sigla del programa, nombre de la asignatura en ese programa, estado con fecha y número de referencias); se retira la línea en cursiva que explicaba el formato de una opción en revisión, que no aparece en pantalla.
- Reglas de presentación que el wireframe no dibuja: el desplegable arranca en "(elige una guía)" y el botón **Importar bibliografía** está deshabilitado hasta elegir origen; el aviso en rojo "Esto reemplazará las N referencias actuales de esta guía, incluidas las que hayas añadido a mano." solo aparece con un origen elegido (el wireframe lo dibuja así), y si el origen no tiene referencias añade "La guía origen no tiene ninguna referencia: esto dejará la bibliografía vacía."; una opción en revisión se rotula "(en revisión desde d/m/aaaa, N referencias)"; la fecha sale en el formato de fecha del navegador (en español, `4/9/2026`). Si se entra sin ninguna guía hermana importable, la pantalla muestra "Ninguna asignatura hermana tiene una guía aprobada, o en revisión que también tengas asignada, de la que importar." y el botón de cabecera es "Volver a la bibliografía".

## Referencias

- [Diagrama de contexto de Profesor](/RUP/01-requisitos/01-actores-casos-uso/diagramaContextoProfesor.puml) -- `REFERENCIAS_BIBLIOGRAFICAS_ABIERTO --> REFERENCIAS_BIBLIOGRAFICAS_ABIERTO : importarBibliografiaDeGuiaHermana()`
- [actoresCasosUsoProfesor.puml](/RUP/01-requisitos/01-actores-casos-uso/actoresCasosUsoProfesor.puml) -- catálogo de casos de uso de `Profesor` sobre `ReferenciaBibliografica`
- [Modelo del dominio](/RUP/00-modelo-del-dominio/modeloDominio.puml) -- `Guia *-- ReferenciaBibliografica` (composición, exclusiva de la `Guia`: importar es copia, no enlace), `(Programa, Asignatura) .. AsignaturaPrograma` con `AsignaturaPrograma.asignatura_id` (issue #181), hermandad
- [`abrirReferenciasBibliograficas()`](../abrirReferenciasBibliograficas/README.md) -- pantalla desde la que se dispara este caso de uso (self-loop sobre `REFERENCIAS_BIBLIOGRAFICAS_ABIERTO`)
- [`guardarBorradorGuia()`](../guardarBorradorGuia/README.md) -- misma regla de guía congelada para el `Profesor` (`EnRevision`/`Aprobada`: `409`)
- [`descargarGuiaPDF()`](../descargarGuiaPDF/README.md) -- mismo patrón de `<<choice>>` estructural con botón condicional
- [`importarPlanificacionDocenteDeGuiaHermana()`](../importarPlanificacionDocenteDeGuiaHermana/README.md) -- caso de uso gemelo para la planificación docente
- [Issue #740](https://github.com/mmasias/pyCelda/issues/740) -- orígenes importables: `Aprobada`, o `EnRevision` que quien importa también imparte (2026-10-09)
- [Issue #184](https://github.com/mmasias/pyCelda/issues/184) -- diseño cerrado con el usuario; [issue #181](https://github.com/mmasias/pyCelda/issues/181) -- la FK que hace posible la hermandad

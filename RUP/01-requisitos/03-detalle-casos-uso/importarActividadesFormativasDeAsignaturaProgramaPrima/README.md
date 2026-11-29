<div align=right>

<sub>[Modelo del dominio](/RUP/00-modelo-del-dominio/README.md) / [Actores y casos de uso](/RUP/01-requisitos/01-actores-casos-uso/README.md) / [**Detalle**](/RUP/01-requisitos/03-detalle-casos-uso/README.md) / [Análisis](/RUP/02-analisis/casos-uso/importarActividadesFormativasDeAsignaturaProgramaPrima/README.md) / [Diseño](/RUP/03-diseño/casos-uso/importarActividadesFormativasDeAsignaturaProgramaPrima/README.md) / [Mockups navegables](/docs/PROPUESTA_WIREFRAME/README.md)</sub><br><sub>Subconjunto público de [pyCelda](https://github.com/mmasias/pyCelda) -- incluye modelo de dominio, requisitos, análisis y diseño completos; desarrollo solo para 5 casos de uso elegidos como ejemplo. Sin dashboard de seguimiento.</sub>

</div>

# pyCelda > importarActividadesFormativasDeAsignaturaProgramaPrima()

> |[🏠️](/README.md)|[DdC](/images/RUP/01-requisitos/01-actores-casos-uso/diagramaContextoDirectorPrograma.svg)|**Detalle**|[Análisis](/RUP/02-analisis/casos-uso/importarActividadesFormativasDeAsignaturaProgramaPrima/README.md)|Diseño|Desarrollo|Pruebas|
> |-|-|-|-|-|-|-|

<div align=center>

|![](/images/RUP/01-requisitos/03-detalle-casos-uso/importarActividadesFormativasDeAsignaturaProgramaPrima/especificacion.svg)|
|-|
|<div align=right><sup>Código fuente: [especificacion.puml](especificacion.puml)</sup></div>|

</div>

<div align=center>

|![](/images/RUP/01-requisitos/03-detalle-casos-uso/importarActividadesFormativasDeAsignaturaProgramaPrima/wireframe.svg)|
|-|
|<div align=right><sup>Código fuente: [wireframes.puml](wireframes.puml)</sup></div>|

</div>

## Información del caso de uso

<div align=center>

|Atributo|Valor|
|-|-|
|**Actor**|`DirectorPrograma`|
|**Objetivo**|Reemplazar el reparto de actividades formativas de una `AsignaturaPrograma` con el de otra `AsignaturaPrograma` prima|
|**Tipo**|Primario|
|**Nivel**|Objetivo de usuario|

</div>

Actor y capa (L6) de [`editarActividadesFormativasAsignaturaPrograma()`](../editarActividadesFormativasAsignaturaPrograma/README.md): self-loop de `ASIGNATURA_PROGRAMA_ABIERTO`. Sin herencia por `Profesor` (a diferencia de la familia `importar*DeGuiaHermana`, donde `DirectorPrograma --|> Profesor`): aquí no hay actor `Profesor` en el flujo.

**`AsignaturaPrograma` prima** (issue [#529](https://github.com/mmasias/pyCelda/issues/529)): otra `AsignaturaPrograma` que comparte `materia_id` con la destino y, por tanto, también `Programa` (`Materia.programa_id` lo fija). No es la relación *hermana* de [`importarBibliografiaDeGuiaHermana()`](../importarBibliografiaDeGuiaHermana/README.md) (mismo `Asignatura` del catálogo, cualquier `Materia`/`Programa`): el criterio aquí es de contenedor, no de catálogo.

**Origen**: una prima **configurada**, es decir, con alguna de sus filas de actividades formativas con `horas > 0`. Una prima con todas las filas a 0 no aporta nada y no se ofrece. Las candidatas se ordenan por proximidad de créditos con la destino (`abs(ects_prima - ects_destino)` ascendente; empate por nombre) y cada una muestra `nombre`, `ects` y `total_horas`; los créditos de la destino se muestran junto a los de cada candidata. Si no hay ninguna, el `<<choice>>` de la especificación lleva a un estado vacío sin botón activo.

**Copia con reemplazo total, real e inmediata**: las filas `ActividadFormativaAsignaturaPrograma` de la destino (una por cada actividad del catálogo del `Programa`, siempre presentes, autopobladas) se actualizan **in place** con las `horas` de las de la prima origen -- no se borra y recrea. Origen y destino comparten `Materia` y, por tanto, catálogo: las filas casan una a una por actividad. **Solo se copian horas** (issue [#772](https://github.com/mmasias/pyCelda/issues/772)): la presencialidad es de la `Materia`, común a origen y destino, y no hay nada que copiar; hasta #772 se copiaba también el `porcentajePresencialidad` de cada fila. Es exactamente lo que hace `editarActividadesFormativasAsignaturaPrograma()`, solo que los valores vienen copiados en vez de tecleados. Un solo commit. Se pide confirmación antes de ejecutar, porque reemplaza lo que el `DirectorPrograma` ya hubiera tecleado.

**Sin efectos colaterales**: igual que el PUT de edición, no toca el estado de ninguna `Guia`. Sin `HistorialCambio` (atado a `Guia.id`; `AsignaturaPrograma` no tiene auditoría de este tipo). `AsignaturaPrograma` es plantilla persistente sin dimensión de `CursoAcademico`: no hay que resolver curso activo.

**Autorización**: la destino se verifica con la misma comprobación de "dirige" que el resto de endpoints de la `AsignaturaPrograma`; el origen debe estar entre las primas configuradas de esa destino, y si no, 404 uniforme (evita IDOR; la pertenencia de prima ya garantiza el mismo `Programa`).

**Corrección de un dato de la memoria**: lo que este caso de uso cambia y la guía muestra -- horas de cada actividad formativa de la asignatura (las que trae la importación) -- es contrato con ANECA (dato de la memoria verificada) y la guía lo lee en vivo. Cambiarlo es corregir un error de carga y llega a todas las guías que lo muestran, de todos los cursos, aprobadas incluidas. Al pulsar importar, una sola ventana reúne el aviso del reemplazo total ("Esto reemplaza todas las horas y porcentajes actuales por los de \"<prima>\".") y, si el cambio alcanza alguna guía, el de la memoria: "Este dato pertenece a la memoria. Cambiarlo corrige 3 guías, 1 de ellas aprobada." -- con concordancia: "1 guía, que está aprobada", "2 de ellas aprobadas", "ninguna aprobada" -- y, debajo, "Ver las N guías", plegado, con la lista de guías afectadas (wireframe común en [editarAsignaturaPrograma()](/RUP/01-requisitos/03-detalle-casos-uso/editarAsignaturaPrograma/README.md), con el aviso del reemplazo delante); con **Guardar** se importa, con **Cancelar** (o Escape) no se importa nada. Si N es 0, la ventana sale igual, solo con el aviso del reemplazo. Cada guía aprobada afectada recibe una fila en su historial como corrección del contrato, con el autor real, el dato y los valores anterior y nuevo (ver [consultarHistorialCambios()](/RUP/01-requisitos/03-detalle-casos-uso/consultarHistorialCambios/README.md)); la guía no cambia de estado.

## Notas de diseño y trazabilidad

- Issue [#893](https://github.com/mmasias/pyCelda/issues/893) (cierra [#219](https://github.com/mmasias/pyCelda/issues/219)): paso de confirmación con N y M y fila de historial `campo=correccion_contrato` en las guías aprobadas afectadas. Una sola ventana con el reemplazo total y el aviso de la memoria, no dos diálogos ([#900](https://github.com/mmasias/pyCelda/issues/900), punto 3): es la ventana de confirmación propia, con el texto del reemplazo delante. Lo calcula la misma petición con `?simular=1`, que no escribe. Modelo: [Modelo del dominio](/RUP/00-modelo-del-dominio/README.md), entrada "Datos de la memoria".

## Referencias

- [Diagrama de contexto de DirectorPrograma](/RUP/01-requisitos/01-actores-casos-uso/diagramaContextoDirectorPrograma.puml) -- `ASIGNATURA_PROGRAMA_ABIERTO --> ASIGNATURA_PROGRAMA_ABIERTO : importarActividadesFormativasDeAsignaturaProgramaPrima()`
- [actoresCasosUsoDirectorPrograma.puml](/RUP/01-requisitos/01-actores-casos-uso/actoresCasosUsoDirectorPrograma.puml)
- [`editarActividadesFormativasAsignaturaPrograma()`](../editarActividadesFormativasAsignaturaPrograma/README.md) -- caso de uso hermano cuya operación reutiliza
- [`importarBibliografiaDeGuiaHermana()`](../importarBibliografiaDeGuiaHermana/README.md) -- plantilla de RUP (pantalla de selección real)
- [Issue #529](https://github.com/mmasias/pyCelda/issues/529), [issue #530](https://github.com/mmasias/pyCelda/issues/530), [issue #772](https://github.com/mmasias/pyCelda/issues/772) -- solo horas

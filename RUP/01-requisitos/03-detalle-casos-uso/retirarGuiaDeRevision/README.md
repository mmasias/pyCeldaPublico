<div align=right>

<sub>[Modelo del dominio](/RUP/00-modelo-del-dominio/README.md) / [Actores y casos de uso](/RUP/01-requisitos/01-actores-casos-uso/README.md) / [**Detalle**](/RUP/01-requisitos/03-detalle-casos-uso/README.md) / [Análisis](/RUP/02-analisis/README.md) / [Diseño](/RUP/03-diseño/README.md)</sub><br><sub>Subconjunto público de [pyCelda](https://github.com/mmasias/pyCelda) -- incluye modelo de dominio, requisitos, análisis y diseño completos; desarrollo solo para 5 casos de uso elegidos como ejemplo. Sin dashboard de seguimiento.</sub>

</div>

# pyCelda > retirarGuiaDeRevision()

> |[🏠️](/README.md)|[DdC](/images/RUP/01-requisitos/01-actores-casos-uso/diagramaContextoProfesor.svg)|**Detalle**|[Análisis](/RUP/02-analisis/casos-uso/retirarGuiaDeRevision/README.md)|[Diseño](/RUP/03-diseño/casos-uso/retirarGuiaDeRevision/README.md)|Desarrollo|Pruebas|
> |-|-|-|-|-|-|-|

<div align=center>

|![](/images/RUP/01-requisitos/03-detalle-casos-uso/retirarGuiaDeRevision/especificacion.svg)|
|-|
|<div align=right><sup>Código fuente: [especificacion.puml](especificacion.puml)</sup></div>|

</div>

<div align=center>

|Guía retirada (en borrador y editable)|
|:-:|
|![](/images/RUP/01-requisitos/03-detalle-casos-uso/retirarGuiaDeRevision/wireframe.svg)|
|<div align=right><sup>Código fuente: [wireframes.puml](wireframes.puml)</sup></div>|

</div>

## Información del caso de uso

<div align=center>

|Atributo|Valor|
|-|-|
|**Actor**|`Profesor`|
|**Objetivo**|Retirar de revisión una `Guia` `EnRevision` propia, devolviéndola a `Borrador` para volver a editarla|
|**Tipo**|Primario, esencial|
|**Nivel**|Objetivo de usuario|

</div>

Mientras la guía está **en revisión** queda congelada para el `Profesor`: no puede editar el temario, la evaluación, la bibliografía ni la planificación docente, ni importar nada (ver [`abrirGuia()`](../abrirGuia/README.md)). Si necesita cambiar algo antes de que el director decida, pulsa **"Retirar de revisión"** en la ficha de la guía: la guía vuelve a **Borrador**, la ficha se recarga en el acto con los controles de edición y el mensaje "Guía retirada de revisión: vuelve a estar en borrador y puedes editarla". Para que el director la revise, la vuelve a enviar con [`enviarGuiaARevision()`](../enviarGuiaARevision/README.md).

**Precondiciones**: la guía está `EnRevision`, es de una `AsignaturaPrograma` que el `Profesor` tiene asignada y pertenece al curso académico activo. En otro estado, o en un curso cerrado, el sistema rechaza la acción y la ficha no ofrece el botón.

**Rastro**: el cambio deja una fila en el historial de la guía (cambio de estado `EnRevision` -> `Borrador`, autor el `Profesor`), que mueve la "Última actualización" de la guía. No es una revocación: la ficha no muestra comentario de revocación del director.

## Notas de diseño y trazabilidad

- Caso de uso nuevo del issue [#892](https://github.com/mmasias/pyCelda/issues/892) (punto 1, decisión de Manuel del 2026-11-28; cierra el hueco de [#296](https://github.com/mmasias/pyCelda/issues/296)). La transición `EnRevision -> Borrador` del `Profesor` ya estaba en [`guia.puml`](/RUP/00-modelo-del-dominio/estados-entidades/guia.puml) sin caso de uso; la antigua "corrige y reenvía" (`EnRevision -> EnRevision`) desaparece: ahora es retirar y reenviar.
- Endpoint `POST /api/v1/guias/{guia_id}/retirar-de-revision`. `404` si el `Profesor` no tiene asignada la asignatura; `409` si la guía no está `EnRevision` o es de un curso cerrado (`Guia.motivo_transicion_no_permitida("retirar_de_revision")`). Fila `HistorialCambio` `campo="estado"`, `autor_tipo="profesor"`, comentario fijo "retirada de revisión por el Profesor" (reservado: el director no puede escribirlo en un rechazo o una revocación).
- Sin pantalla de confirmación: no es destructivo (no se pierde nada; se vuelve a enviar).
- En el diagrama de contexto es un self-loop de `GUIA_ABIERTO` (la ficha sigue abierta). El `DirectorPrograma` hereda el caso de uso solo cuando actúa como profesor de la asignatura (vista de Docente); desde la vista de Dirección no se ofrece.
- Wireframe: la ficha justo después de retirar, ya en Borrador con Guardar borrador y Enviar a revisión. La ficha en revisión, con el botón "Retirar de revisión" y el aviso, está en el wireframe `-en-revision` de [`abrirGuia()`](../abrirGuia/README.md).

## Referencias

- [Diagrama de contexto de Profesor](/RUP/01-requisitos/01-actores-casos-uso/diagramaContextoProfesor.puml) -- `GUIA_ABIERTO --> GUIA_ABIERTO : retirarGuiaDeRevision()`
- [actoresCasosUsoProfesor.puml](/RUP/01-requisitos/01-actores-casos-uso/actoresCasosUsoProfesor.puml)
- [Diagrama de estados de Guia](/RUP/00-modelo-del-dominio/estados-entidades/guia.puml) -- `EnRevision -> Borrador` (`Profesor`)
- [Modelo del dominio](/RUP/00-modelo-del-dominio/README.md) -- "Guía congelada para el `Profesor`", "Transiciones solo desde los estados de origen del diagrama"

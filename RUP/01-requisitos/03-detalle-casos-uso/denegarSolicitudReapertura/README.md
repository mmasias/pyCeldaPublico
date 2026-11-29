<div align=right>

<sub>[Modelo del dominio](/RUP/00-modelo-del-dominio/README.md) / [Actores y casos de uso](/RUP/01-requisitos/01-actores-casos-uso/README.md) / [**Detalle**](/RUP/01-requisitos/03-detalle-casos-uso/README.md) / [Análisis](/RUP/02-analisis/README.md) / [Diseño](/RUP/03-diseño/README.md)</sub><br><sub>Subconjunto público de [pyCelda](https://github.com/mmasias/pyCelda) -- incluye modelo de dominio, requisitos, análisis y diseño completos; desarrollo solo para 5 casos de uso elegidos como ejemplo. Sin dashboard de seguimiento.</sub>

</div>

# pyCelda > denegarSolicitudReapertura()

> |[🏠️](/README.md)|[DdC](/images/RUP/01-requisitos/01-actores-casos-uso/diagramaContextoDirectorPrograma.svg)|**Detalle**|[Análisis](/RUP/02-analisis/casos-uso/denegarSolicitudReapertura/README.md)|[Diseño](/RUP/03-diseño/casos-uso/denegarSolicitudReapertura/README.md)|Desarrollo|Pruebas|
> |-|-|-|-|-|-|-|

<div align=center>

|![](/images/RUP/01-requisitos/03-detalle-casos-uso/denegarSolicitudReapertura/especificacion.svg)|
|-|
|<div align=right><sup>Código fuente: [especificacion.puml](especificacion.puml)</sup></div>|

</div>

<div align=center>

|Formulario de la denegación|Solicitud denegada|
|:-:|:-:|
|![](/images/RUP/01-requisitos/03-detalle-casos-uso/denegarSolicitudReapertura/wireframe.svg)|![](/images/RUP/01-requisitos/03-detalle-casos-uso/denegarSolicitudReapertura/wireframe-denegada.svg)|
|Solicitud que ya no se puede responder||
|![](/images/RUP/01-requisitos/03-detalle-casos-uso/denegarSolicitudReapertura/wireframe-bloqueada.svg)||
||<div align=right><sup>Código fuente: [wireframes.puml](wireframes.puml)</sup></div>|

</div>

## Información del caso de uso

<div align=center>

|Atributo|Valor|
|-|-|
|**Actor**|`DirectorPrograma`|
|**Objetivo**|Denegar, con un comentario, la solicitud de reapertura pendiente de una `Guia` `Aprobada`, que sigue aprobada|
|**Tipo**|Primario, esencial|
|**Nivel**|Objetivo de usuario|

</div>

Desde el recuadro **"📨 Solicitud de reapertura pendiente"** de la ficha de la guía (vista de Dirección, ver [`aceptarSolicitudReapertura()`](../aceptarSolicitudReapertura/README.md)), el botón **"❌ Denegar"** lleva a la pantalla "Denegar solicitud de reapertura -- *asignatura*": estado actual de la guía, "Solicitada por: *solicitante*, el *fecha*", el motivo, el aviso "Si deniegas la solicitud, la guía sigue aprobada y el profesorado verá tu comentario." y el campo **"Comentario (obligatorio)"**, de 200 caracteres como máximo, con un contador debajo. **"❌ Denegar solicitud"** registra la respuesta y presenta el resultado de la decisión: "✓ SOLICITUD DE REAPERTURA DENEGADA", estado anterior y actual **Aprobada**, el comentario registrado y el botón "Volver a las guías". **"Cancelar"** vuelve a la ficha sin cambios.

La guía no cambia: sigue **Aprobada**, con su PDF oficial. El profesorado ve en la ficha de su guía "Solicitud de reapertura: Denegada el *fecha*: *comentario*", y la misma respuesta en su **Inicio** mientras la guía siga aprobada. Puede volver a solicitarla si lo necesita.

**Precondiciones**: la guía está `Aprobada`, pertenece al curso académico activo y tiene una solicitud de reapertura **pendiente**; el comentario es obligatorio. Si no se cumple alguna, el sistema rechaza la respuesta y la solicitud sigue pendiente.

**Rastro**: una fila en el historial de la guía, el paso de la solicitud de `Pendiente` a `Denegada`, autor el director y el comentario como comentario de la fila. No hay cambio de estado de la guía.

## Notas de diseño y trazabilidad

- Caso de uso nuevo del issue [#894](https://github.com/mmasias/pyCelda/issues/894) (construcción en [#902](https://github.com/mmasias/pyCelda/issues/902)).
- Endpoint `POST /api/v1/guias/{guia_id}/solicitud-reapertura/denegar` con `{comentario}`. `404` si el director no dirige el programa de la guía; `409` fuera de `Aprobada`, con el curso cerrado o sin solicitud pendiente; `422` si el comentario está vacío o pasa de 200 caracteres (cabe entero en el comentario del historial). Fila `HistorialCambio` `campo="solicitud_reapertura"`, `"Pendiente"` -> `"Denegada"`, `autor_tipo="director_programa"`, comentario = el del director.
- Comentario obligatorio, a diferencia de aceptar (decisión conservadora del issue): sin él, el profesorado no sabría por qué no se reabre su guía.
- Pantalla propia `DenegarSolicitudReapertura.tsx`, patrón de `RevocarAprobacionGuia.tsx` y `QuitarDirectorPrograma.tsx` (título con "Cancelar" a la derecha, línea "Programa: sigla -- nombre", datos de la solicitud, cuadro de texto, botón de confirmar y "Cancelar"; "Cancelar" pregunta antes de salir si hay un comentario escrito, como en revocar). Termina con el componente `ResultadoDecisionGuia.tsx`, el de aprobar y escalar, en la misma pantalla (como la confirmación de aprobar). "❌ Denegar solicitud" se desactiva con el comentario vacío o demasiado largo. Si ya no hay solicitud que responder, la pantalla dice "⛔ No se puede denegar la solicitud de reapertura" con el estado, el motivo concreto (curso cerrado, guía ya no aprobada o ninguna solicitud pendiente, en el orden del backend) y "Volver a la guía" en la cabecera, sin formulario (wireframe `-bloqueada`; issue [#904](https://github.com/mmasias/pyCelda/issues/904), punto 14). Aceptar, denegar y el cierre automático comprueban `Pendiente` en la misma transacción en la que la cambian (`UPDATE ... WHERE estado = 'Pendiente'`): de dos respuestas simultáneas solo gana una (punto 7). Los emojis de los botones no se dibujan; colores de los badges: los de [`abrirGuia()`](../abrirGuia/README.md).
- En el diagrama de contexto, misma forma que [`revocarAprobacionGuia()`](../revocarAprobacionGuia/README.md): `GUIA_ABIERTO --> GUIAS_DEL_PROGRAMA_ABIERTO`; el formulario no es un estado propio.

## Referencias

- [Diagrama de contexto de DirectorPrograma](/RUP/01-requisitos/01-actores-casos-uso/diagramaContextoDirectorPrograma.puml) -- `GUIA_ABIERTO --> GUIAS_DEL_PROGRAMA_ABIERTO : denegarSolicitudReapertura()`
- [actoresCasosUsoDirectorPrograma.puml](/RUP/01-requisitos/01-actores-casos-uso/actoresCasosUsoDirectorPrograma.puml)
- [Diagrama de estados de SolicitudReapertura](/RUP/00-modelo-del-dominio/estados-entidades/solicitudReapertura.puml) -- `Pendiente -> Denegada`
- [`solicitarReaperturaGuia()`](../solicitarReaperturaGuia/README.md) / [`aceptarSolicitudReapertura()`](../aceptarSolicitudReapertura/README.md)

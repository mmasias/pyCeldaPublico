<div align=right>

<sub>[Modelo del dominio](/RUP/00-modelo-del-dominio/README.md) / [Actores y casos de uso](/RUP/01-requisitos/01-actores-casos-uso/README.md) / [**Detalle**](/RUP/01-requisitos/03-detalle-casos-uso/README.md) / [Análisis](/RUP/02-analisis/README.md) / [Diseño](/RUP/03-diseño/README.md)</sub><br><sub>Subconjunto público de [pyCelda](https://github.com/mmasias/pyCelda) -- incluye modelo de dominio, requisitos, análisis y diseño completos; desarrollo solo para 5 casos de uso elegidos como ejemplo. Sin dashboard de seguimiento.</sub>

</div>

# pyCelda > aceptarSolicitudReapertura()

> |[🏠️](/README.md)|[DdC](/images/RUP/01-requisitos/01-actores-casos-uso/diagramaContextoDirectorPrograma.svg)|**Detalle**|[Análisis](/RUP/02-analisis/casos-uso/aceptarSolicitudReapertura/README.md)|[Diseño](/RUP/03-diseño/casos-uso/aceptarSolicitudReapertura/README.md)|Desarrollo|Pruebas|
> |-|-|-|-|-|-|-|

<div align=center>

|![](/images/RUP/01-requisitos/03-detalle-casos-uso/aceptarSolicitudReapertura/especificacion.svg)|
|-|
|<div align=right><sup>Código fuente: [especificacion.puml](especificacion.puml)</sup></div>|

</div>

<div align=center>

|Solicitud aceptada (guía reabierta)|
|:-:|
|![](/images/RUP/01-requisitos/03-detalle-casos-uso/aceptarSolicitudReapertura/wireframe.svg)|
|<div align=right><sup>Código fuente: [wireframes.puml](wireframes.puml)</sup></div>|

</div>

## Información del caso de uso

<div align=center>

|Atributo|Valor|
|-|-|
|**Actor**|`DirectorPrograma`|
|**Objetivo**|Aceptar la solicitud de reapertura pendiente de una `Guia` `Aprobada`, devolviéndola a `Borrador` para que el profesorado la corrija|
|**Tipo**|Primario, esencial|
|**Nivel**|Objetivo de usuario|

</div>

Cuando el profesorado ha pedido la reapertura de una guía aprobada ([`solicitarReaperturaGuia()`](../solicitarReaperturaGuia/README.md)), la ficha de la guía en la vista de Dirección muestra, bajo la barra de trabajo, el recuadro "📨 **Solicitud de reapertura pendiente** de *solicitante*, el *fecha*" con el motivo, y los botones **"✅ Aceptar (reabrir la guía)"** y **"❌ Denegar"** ([`denegarSolicitudReapertura()`](../denegarSolicitudReapertura/README.md)). El director llega a la guía desde la lista de guías del programa o desde el bloque "Pendientes de tu revisión" de su **Inicio** (ver [`abrirInicio()`](../abrirInicio/README.md)).

**Aceptar es directo**, sin pantalla intermedia ni comentario: es la misma decisión que [`revocarAprobacionGuia()`](../revocarAprobacionGuia/README.md) (`Aprobada` -> `Borrador`), con el motivo ya explicado por el profesorado. Sobre la ficha aparece el resultado de la decisión, como al aprobar: "✓ SOLICITUD ACEPTADA: GUÍA REABIERTA", estado anterior **Aprobada**, estado actual **Borrador**, comentario registrado "Reabierta a petición del profesorado" y el botón "Volver a las guías". El profesorado ve en la ficha de su guía "Solicitud de reapertura: Aceptada el *fecha*: la guía vuelve a Borrador", y la guía ya editable.

**Precondiciones**: las de revocar -- la guía está `Aprobada` y pertenece al curso académico activo -- y además tiene una solicitud de reapertura **pendiente**. Si no se cumple alguna, el sistema rechaza la decisión y la guía sigue sin cambios. El recuadro de la solicitud solo aparece con el curso activo y la guía `Aprobada`.

**Rastro**: dos filas en el historial de la guía, las dos del director y con la misma fecha: el cambio de estado `Aprobada` -> `Borrador`, con un comentario fijo que distingue esta reapertura de una revocación por cuenta del director, y el paso de la solicitud de `Pendiente` a `Aceptada`. Como toda vuelta a `Borrador` desde `Aprobada`, la guía deja de tener PDF oficial (ver [`descargarGuiaPDF()`](../descargarGuiaPDF/README.md)).

## Notas de diseño y trazabilidad

- Caso de uso nuevo del issue [#894](https://github.com/mmasias/pyCelda/issues/894) (construcción en [#902](https://github.com/mmasias/pyCelda/issues/902)).
- Endpoint `POST /api/v1/guias/{guia_id}/solicitud-reapertura/aceptar`, sin body. `404` si el director no dirige el programa de la guía; `409` fuera de `Aprobada` o con el curso cerrado (`Guia.motivo_transicion_no_permitida("revocar_aprobacion")`) o si no hay solicitud pendiente. Fila de estado con el comentario fijo "reabierta por solicitud de reapertura del profesorado" (`COMENTARIO_REAPERTURA_ACEPTADA`, reservado: el director no puede escribirlo en un rechazo o una revocación) y fila `campo="solicitud_reapertura"` `"Pendiente"` -> `"Aceptada"`, ambas con `autor_tipo="director_programa"`.
- Sin comentario del director (decisión conservadora del issue): la fila de estado lleva el comentario fijo. Por eso la ficha del profesor y la tabla de **Inicio** no muestran ese comentario como si fuera el de una revocación (`Guia.comentario_revocacion` lo ignora); lo que se ve es la respuesta de la solicitud.
- Resultado con el componente `ResultadoDecisionGuia.tsx`, el mismo de aprobar y escalar; el "Comentario registrado" que muestra es el que de verdad queda en el historial, el fijo de arriba (issue #904, punto 15; `COMENTARIO_REAPERTURA_ACEPTADA` también en `frontend/src/solicitudReapertura.ts`). El wireframe dibuja la ficha tras aceptar (sin recuadro de la solicitud ni barra de trabajo); la ficha con el recuadro pendiente es el wireframe `-revision-solicitud-reapertura` de [`abrirGuia()`](../abrirGuia/README.md). Los emojis de los botones no se dibujan.
- En el diagrama de contexto, misma forma que [`aprobarGuia()`](../aprobarGuia/README.md): `GUIA_ABIERTO --> GUIAS_DEL_PROGRAMA_ABIERTO`, por el botón "Volver a las guías" del resultado.
- Issue [#904](https://github.com/mmasias/pyCelda/issues/904), punto 1: la solicitud pendiente se cierra sola (`CerradaPorRevocacion`) en cualquier salida de `Aprobada`, también con el cambio de profesorado del `Admin` (issue [#254](https://github.com/mmasias/pyCelda/issues/254)) que manda la guía a `EnRevision`; ya no queda nada que aceptar. Aceptar, denegar y el cierre comprueban `Pendiente` en la misma transacción en la que la cambian (`UPDATE ... WHERE estado = 'Pendiente'`, `responder_si_pendiente()`): de dos respuestas simultáneas solo gana una; la otra recibe `409`.
- Issue #904, punto 5: con la solicitud pendiente, la barra del director no muestra "Revocar aprobación"; la acción es "Aceptar (reabrir la guía)" en el recuadro (clase CSS propia `.solicitud-reapertura`, punto 16).

## Referencias

- [Diagrama de contexto de DirectorPrograma](/RUP/01-requisitos/01-actores-casos-uso/diagramaContextoDirectorPrograma.puml) -- `GUIA_ABIERTO --> GUIAS_DEL_PROGRAMA_ABIERTO : aceptarSolicitudReapertura()`
- [actoresCasosUsoDirectorPrograma.puml](/RUP/01-requisitos/01-actores-casos-uso/actoresCasosUsoDirectorPrograma.puml)
- [Diagrama de estados de Guia](/RUP/00-modelo-del-dominio/estados-entidades/guia.puml) -- `Aprobada -> Borrador` (`DirectorPrograma`, acepta la solicitud de reapertura)
- [Diagrama de estados de SolicitudReapertura](/RUP/00-modelo-del-dominio/estados-entidades/solicitudReapertura.puml) -- `Pendiente -> Aceptada`
- [`revocarAprobacionGuia()`](../revocarAprobacionGuia/README.md) -- misma transición de la guía

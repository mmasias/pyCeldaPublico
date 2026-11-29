<div align=right>

<sub>[Modelo del dominio](/RUP/00-modelo-del-dominio/README.md) / [Actores y casos de uso](/RUP/01-requisitos/01-actores-casos-uso/README.md) / [**Detalle**](/RUP/01-requisitos/03-detalle-casos-uso/README.md) / [Análisis](/RUP/02-analisis/README.md) / [Diseño](/RUP/03-diseño/README.md)</sub><br><sub>Subconjunto público de [pyCelda](https://github.com/mmasias/pyCelda) -- incluye modelo de dominio, requisitos, análisis y diseño completos; desarrollo solo para 5 casos de uso elegidos como ejemplo. Sin dashboard de seguimiento.</sub>

</div>

# pyCelda > solicitarReaperturaGuia()

> |[🏠️](/README.md)|[DdC](/images/RUP/01-requisitos/01-actores-casos-uso/diagramaContextoProfesor.svg)|**Detalle**|[Análisis](/RUP/02-analisis/casos-uso/solicitarReaperturaGuia/README.md)|[Diseño](/RUP/03-diseño/casos-uso/solicitarReaperturaGuia/README.md)|Desarrollo|Pruebas|
> |-|-|-|-|-|-|-|

<div align=center>

|![](/images/RUP/01-requisitos/03-detalle-casos-uso/solicitarReaperturaGuia/especificacion.svg)|
|-|
|<div align=right><sup>Código fuente: [especificacion.puml](especificacion.puml)</sup></div>|

</div>

<div align=center>

|Formulario de la solicitud|Guía tras enviarla|
|:-:|:-:|
|![](/images/RUP/01-requisitos/03-detalle-casos-uso/solicitarReaperturaGuia/wireframe.svg)|![](/images/RUP/01-requisitos/03-detalle-casos-uso/solicitarReaperturaGuia/wireframe-enviada.svg)|
|Solicitud que ya no se puede enviar||
|![](/images/RUP/01-requisitos/03-detalle-casos-uso/solicitarReaperturaGuia/wireframe-bloqueada.svg)||
||<div align=right><sup>Código fuente: [wireframes.puml](wireframes.puml)</sup></div>|

</div>

## Información del caso de uso

<div align=center>

|Atributo|Valor|
|-|-|
|**Actor**|`Profesor`|
|**Objetivo**|Pedir al `DirectorPrograma` que reabra (revoque la aprobación de) una `Guia` `Aprobada` propia, explicando el motivo|
|**Tipo**|Primario, esencial|
|**Nivel**|Objetivo de usuario|

</div>

Con la guía **aprobada**, el `Profesor` no puede editarla (ver [`abrirGuia()`](../abrirGuia/README.md), guía de solo lectura). Si detecta un error, lo pide al director desde la propia ficha de la guía: el botón **"📨 Solicitar reapertura"** lleva a la pantalla "Solicitar reapertura -- *asignatura*", que muestra el estado actual de la guía, explica qué pasará ("El director del programa recibirá la solicitud. Si la acepta, la guía vuelve a Borrador y podrás editarla.") y pide el **"Motivo (obligatorio)"**, de 200 caracteres como máximo. **"📨 Enviar solicitud"** registra la solicitud y vuelve a la ficha, que muestra "📨 Solicitud de reapertura: Solicitud enviada el *fecha*, pendiente de respuesta"; **"Cancelar"** vuelve a la ficha sin cambios. La guía sigue **Aprobada** hasta que el director responda: [`aceptarSolicitudReapertura()`](../aceptarSolicitudReapertura/README.md) la devuelve a **Borrador**; [`denegarSolicitudReapertura()`](../denegarSolicitudReapertura/README.md) la deja como está, con el comentario del director.

**Precondiciones**: la guía está `Aprobada`, es de una `AsignaturaPrograma` que el `Profesor` tiene asignada, pertenece al curso académico activo y no tiene otra solicitud de reapertura **pendiente** (una sola pendiente por guía, la pida quien la pida de sus profesores). Quien **dirige el programa** de la guía no la solicita: revoca él mismo desde la vista de Dirección ([`revocarAprobacionGuia()`](../revocarAprobacionGuia/README.md)). Si no se cumple alguna, la ficha no ofrece el botón y el sistema rechaza la solicitud.

**Respuesta**: el `Profesor` ve en la ficha de su guía el estado de la **última** solicitud, con el prefijo "Solicitud de reapertura: ":

<div align=center>

|Estado de la solicitud|Texto|
|-|-|
|`Pendiente`|"Solicitud enviada el *fecha*, pendiente de respuesta"|
|`Aceptada`|"Aceptada el *fecha*: la guía vuelve a Borrador"|
|`Denegada`|"Denegada el *fecha*: *comentario del director*"|
|`CerradaPorRevocacion`|"La guía se reabrió el *fecha* por revocación del director"|

</div>

Ya respondida, la misma respuesta se ve en **Inicio**, en la tabla "Mis guías", bajo el estado de la guía, mientras la guía no cambie de estado (ver [`abrirInicio()`](../abrirInicio/README.md)).

**Rastro**: la solicitud queda registrada como `SolicitudReapertura` (estado `Pendiente`) y deja una fila en el historial de la guía (paso de la solicitud de "" a `Pendiente`, autor el `Profesor`, con el motivo como comentario). No cambia el estado de la guía.

**Curso que se cierra con una solicitud pendiente** (decisión de Manuel, 2026-11-29): al activar el curso académico siguiente, el anterior pasa a `Inactivo` y sus guías quedan de solo lectura para todos (#892). Una solicitud que siga `Pendiente` en ese momento **no se cierra ni cambia de estado**: queda exactamente así:

- En la base de datos, `SolicitudReapertura.estado = 'Pendiente'`, con su autor, fecha y motivo; no se escribe ninguna fila nueva en el historial.
- La guía sigue `Aprobada` y su PDF se puede descargar (no se revocó: cerrarla como `CerradaPorRevocacion` sería falso).
- El `Profesor` no ve la línea de la solicitud en la ficha de la guía ni la marca en "Mis guías" (se ocultan por ser de un curso inactivo), y no puede pedir otra (la guía es de solo lectura).
- El `DirectorPrograma` no la ve en "Pendientes de tu revisión" (el bloque solo mira el curso activo) y no puede aceptarla ni denegarla (`409`, curso inactivo).
- En **Auditoría** (historial de cambios) sigue apareciendo la fila de la solicitud con estado `Pendiente`: es el rastro de que quedó sin respuesta al cerrar el curso.
- Si ese curso volviera a ser el activo, la solicitud reaparecería y se podría responder con normalidad.

## Notas de diseño y trazabilidad

- Caso de uso nuevo del issue [#894](https://github.com/mmasias/pyCelda/issues/894) (construcción en [#902](https://github.com/mmasias/pyCelda/issues/902)). Hasta entonces, el `Profesor` con una guía aprobada solo podía pedir la corrección fuera de la aplicación (aviso de la ficha: "pide al director del programa que revoque la aprobación", issue [#892](https://github.com/mmasias/pyCelda/issues/892)).
- Endpoint `POST /api/v1/guias/{guia_id}/solicitud-reapertura` con `{motivo}`. `404` si el `Profesor` no tiene asignada la asignatura; `409` si dirige el programa de la guía, si la guía no está `Aprobada` o es de un curso cerrado (mismas reglas que revocar: `ORIGENES_TRANSICION["revocar_aprobacion"]`) o si ya hay una solicitud pendiente; `422` si el motivo está vacío o pasa de 200 caracteres (cabe entero en el comentario del historial, `String(200)`). Fila `HistorialCambio` con `campo="solicitud_reapertura"`, `""` -> `"Pendiente"`, `autor_tipo="profesor"`, comentario = motivo.
- Quien imparte y además dirige el programa de la guía cuenta como profesor en su guía (issue [#896](https://github.com/mmasias/pyCelda/issues/896)), pero no solicita: desde la vista de Dirección puede revocar él mismo, y pedírselo a sí mismo no tiene sentido.
- Pantalla propia, mismo patrón que los formularios de [`revocarAprobacionGuia()`](../revocarAprobacionGuia/README.md) y [`rechazarGuia()`](../rechazarGuia/README.md) (título con "Cancelar" a la derecha, estado actual como badge, cuadro de texto, botón de confirmar y "Cancelar"), sin la línea "Programa: ..." (la asignatura ya va en el título) y con un contador "N / 200" bajo el cuadro, en rojo si se pasa; "📨 Enviar solicitud" se desactiva con el motivo vacío o demasiado largo. "Cancelar" pregunta antes de salir si hay un motivo escrito. Si la guía ya no admite la solicitud, la pantalla dice "⛔ No se puede solicitar la reapertura" con el estado, el motivo concreto (en el orden del backend: dirige el programa, curso cerrado, guía no aprobada, ya hay una pendiente; como `motivoBloqueo` de `ConfirmarAprobacionGuia`) y "Volver a la guía" en la cabecera, sin formulario (wireframe `-bloqueada`; issue [#904](https://github.com/mmasias/pyCelda/issues/904), punto 14; misma disposición que la de [`denegarSolicitudReapertura()`](../denegarSolicitudReapertura/README.md)). Componente `SolicitarReaperturaGuia.tsx`. En el wireframe el ejemplo del motivo es un texto escrito por el profesor; los emojis de los botones ("📨 Enviar solicitud") no se dibujan. Colores del badge: los de [`abrirGuia()`](../abrirGuia/README.md).
- En el diagrama de contexto es un self-loop de `GUIA_ABIERTO`, igual que [`retirarGuiaDeRevision()`](../retirarGuiaDeRevision/README.md): el formulario no es un estado propio (mismo criterio que los formularios de rechazar y revocar), y tanto enviar como cancelar vuelven a la ficha.
- Aviso dentro de la aplicación: la propia `SolicitudReapertura` es el registro del aviso; el director lo ve en su **Inicio** (bloque "Pendientes de tu revisión") y el profesor la respuesta en su ficha y en **Inicio**. El correo y [`notificarGuiasActualizadas()`](../notificarGuiasActualizadas/README.md) quedan fuera; se construirán sobre este mismo registro.
- Wireframe `-enviada`: la ficha del profesor justo después de enviar, en la vista de Docente, con el aviso de la solicitud pendiente (issue #904, punto 3), la línea de la solicitud bajo el aviso y sin el botón de solicitar (ya hay una pendiente). La ficha aprobada con el botón "📨 Solicitar reapertura" está en el wireframe `-profesor-aprobada` de [`abrirGuia()`](../abrirGuia/README.md).

## Referencias

- [Diagrama de contexto de Profesor](/RUP/01-requisitos/01-actores-casos-uso/diagramaContextoProfesor.puml) -- `GUIA_ABIERTO --> GUIA_ABIERTO : solicitarReaperturaGuia()`
- [actoresCasosUsoProfesor.puml](/RUP/01-requisitos/01-actores-casos-uso/actoresCasosUsoProfesor.puml)
- [Diagrama de estados de SolicitudReapertura](/RUP/00-modelo-del-dominio/estados-entidades/solicitudReapertura.puml) -- `[*] -> Pendiente` (`Profesor`)
- [Modelo del dominio](/RUP/00-modelo-del-dominio/README.md) -- entrada "Solicitud de reapertura de una guía aprobada"
- [`aceptarSolicitudReapertura()`](../aceptarSolicitudReapertura/README.md) / [`denegarSolicitudReapertura()`](../denegarSolicitudReapertura/README.md) -- respuesta del `DirectorPrograma`

<div align=right>

<sub>[Modelo del dominio](/RUP/00-modelo-del-dominio/README.md) / [Actores y casos de uso](/RUP/01-requisitos/01-actores-casos-uso/README.md) / [**Detalle**](/RUP/01-requisitos/03-detalle-casos-uso/README.md) / [Análisis](/RUP/02-analisis/casos-uso/guardarBorradorGuia/README.md) / [Diseño](/RUP/03-diseño/casos-uso/guardarBorradorGuia/README.md) / [Mockups navegables](/docs/PROPUESTA_WIREFRAME/README.md)</sub><br><sub>Subconjunto público de [pyCelda](https://github.com/mmasias/pyCelda) -- incluye modelo de dominio, requisitos, análisis y diseño completos; desarrollo solo para 5 casos de uso elegidos como ejemplo. Sin dashboard de seguimiento.</sub>

</div>

# pyCelda > guardarBorradorGuia()

> |[🏠️](/README.md)|[DdC](/images/RUP/01-requisitos/01-actores-casos-uso/diagramaContextoProfesor.svg)|**Detalle**|[Análisis](/RUP/02-analisis/casos-uso/guardarBorradorGuia/README.md)|[Diseño](/RUP/03-diseño/casos-uso/guardarBorradorGuia/README.md)|Desarrollo|Pruebas|
> |-|-|-|-|-|-|-|

<div align=center>

|![](/images/RUP/01-requisitos/03-detalle-casos-uso/guardarBorradorGuia/especificacion.svg)|
|-|
|<div align=right><sup>Código fuente: [especificacion.puml](especificacion.puml)</sup></div>|

</div>

<div align=center>

|Profesor|Dirección: corrección excepcional|Dirección: guardado|
|:-:|:-:|:-:|
|![](/images/RUP/01-requisitos/03-detalle-casos-uso/guardarBorradorGuia/wireframe.svg)|![](/images/RUP/01-requisitos/03-detalle-casos-uso/guardarBorradorGuia/wireframe-director.svg)|![](/images/RUP/01-requisitos/03-detalle-casos-uso/guardarBorradorGuia/wireframe-director-guardado.svg)|
|||<div align=right><sup>Código fuente: [wireframes.puml](wireframes.puml)</sup></div>|

</div>

## Información del caso de uso

<div align=center>

|Atributo|Valor|
|-|-|
|**Actor**|`Profesor`; `DirectorPrograma` como corrección excepcional de la `Guia`|
|**Objetivo**|Persistir como `Borrador` los cambios en memoria de la `Guia` abierta|
|**Tipo**|Primario, esencial|
|**Nivel**|Objetivo de usuario|

</div>

**`DirectorPrograma` como corrección excepcional.** Además del `Profesor`, el `DirectorPrograma` del `Programa` de la `Guia` puede guardar su contenido desde la pantalla de revisión de [`abrirGuia()`](../abrirGuia/README.md). Regla de transición: `Aprobada -> Borrador` (`revocarAprobacion()`) y `EnRevision -> Rechazada` (`rechazar()`); `Borrador` y `Rechazada` se mantienen. Cada transición real registra un `HistorialCambio` con `campo="estado"`, autor el Director y comentario "corrección directa del Director". Un `DirectorPrograma` que no dirige el `Programa` de la `Guia` recibe `404`. El Director no gana `enviarGuiaARevision()`: el envío a revisión sigue siendo del `Profesor`. Si el mismo email resuelve a `Profesor` que imparte la asignatura y a `DirectorPrograma`, gana la rama `Profesor` desde cualquier vista: no hay corrección excepcional sobre su propia guía, y en `EnRevision` o `Aprobada` la tiene congelada (`409`) como cualquier otro `Profesor`. Aplica a las tres colecciones y al `contenido` (temario): el Director guarda con el mismo `PUT` que el `Profesor`, y las filas de `HistorialCambio` de `ponderaciones_evaluacion`, `referencias_bibliograficas` y `contenido` llevan como autor al Director. La transición se aplica antes de escribir, y la fila de estado la registra la regla del Director.

**Self-loop sobre `GUIA_ABIERTO`, no un `<<choice>>`**: a diferencia de `enviarGuiaARevision()` (que sí valida la suma de `PonderacionEvaluacion` antes de aceptar), guardar como borrador no valida el contenido de la guía. Lo que puede rechazarlo es el estado (guía congelada para el `Profesor` en `EnRevision`/`Aprobada`, curso cerrado; ver las precondiciones de estado más abajo), que la pantalla ya impide al no ofrecer el control, y el tope de longitud del `contenido` (ver abajo), que es una barrera de entrada; la especificación lo recoge como precondición en la nota de salida, sin rama roja.

**Persiste también el `contenido` (temario) de la `Guia`** (discussion [#191](https://github.com/mmasias/pyCelda/discussions/191), retroceso a Modelo/Requisitos): `contenido` pasa a ser un campo editable más del formulario de [`abrirGuia()`](../abrirGuia/README.md) (`textarea` en lugar de `(heredado de AsignaturaPrograma)`), sin caso de uso nuevo -- el objetivo de `guardarBorradorGuia()` ya es genérico ("persistir los cambios en memoria de la `Guia` abierta"). Cada edición real del texto genera una fila de `HistorialCambio` (`campo="contenido"`, autor quien guarda: el profesor o, como corrección excepcional, el Director). El `contenido` viaja con la guía al enviarla a revisión (`enviarGuiaARevision()`); en la pantalla de revisión el `DirectorPrograma` lo ve en un `textarea` editable y lo guarda con este mismo caso de uso.

**Tope de longitud del `contenido`** (issue [#303](https://github.com/mmasias/pyCelda/issues/303), hallazgo H-12 del informe de pruebas del rol `Profesor`): el temario se rechaza con un `422` (`El contenido supera el límite de 10.000 caracteres`) si pasa de `LIMITE_CONTENIDO_GUIA` = 10.000 caracteres -- ~2x el máximo real medido en producción (4.801, sobre 108 guías). Es una barrera de entrada contra un pegado accidental (un profesor pegó ~210 KB durante la beta, que se guardó íntegro y habría llegado al PDF oficial), no una precondición del dominio: no abre rama en el diagrama de estados ni un `<<choice>>` en la especificación -- misma naturaleza que un tope de tamaño de cuerpo de petición. Se comprueba en el router antes de sincronizar nada, así que el rechazo es atómico: un intento con el temario demasiado largo no vincula ni desvincula `PonderacionEvaluacion`/`ReferenciaBibliografica`/`Sesion`. El `textarea` de [`abrirGuia()`](../abrirGuia/README.md) lleva `maxlength` y un contador de caracteres visible (`1.322 / 10.000`) que se pone en rojo al alcanzar el tope. Sin migración: ninguna guía viva supera el límite.

**Estado tras guardar**: el `Profesor` guarda sobre una `Guia` en `Borrador` o `Rechazada` y el estado no cambia. La única transición que dispara este caso de uso es la de la corrección excepcional del `DirectorPrograma` (`Aprobada -> Borrador`, `EnRevision -> Rechazada`, ver arriba), que figura en el [diagrama de estados de `Guia`](/RUP/00-modelo-del-dominio/estados-entidades/guia.puml) como "edita el contenido (corrección excepcional)". Lo mismo vale para las importaciones ([`importarBibliografiaDeGuiaHermana()`](../importarBibliografiaDeGuiaHermana/README.md), [`importarPlanificacionDocenteDeGuiaHermana()`](../importarPlanificacionDocenteDeGuiaHermana/README.md), [`importarContenidoDeGuiaHermana()`](../importarContenidoDeGuiaHermana/README.md), [`importarPlanificacionDocenteDesdeTexto()`](../importarPlanificacionDocenteDesdeTexto/README.md)): solo sobre `Borrador` o `Rechazada`, sin cambio de estado. *Nota del 2026-11-29 (issue [#892](https://github.com/mmasias/pyCelda/issues/892))*: hasta entonces, guardar (o importar) sobre una `Guia` `Aprobada` la devolvía a `Borrador` -- el `Profesor` detectaba un error y empezaba a corregirlo; hoy se lo pide al director, que revoca la aprobación.

**Sin pantalla de confirmación: el aviso sale en la propia ficha** (issue [#855](https://github.com/mmasias/pyCelda/issues/855), hallado en la revisión de #853): al guardar, la aplicación recarga la guía y muestra "Borrador guardado" en la misma ficha (`AbrirGuia.tsx`, `mensajeExito`), sobre los botones; no hay pantalla "Borrador guardado" con botón "Seguir editando". El wireframe del `Profesor` dibuja esa ficha tras guardar. En la vista de Dirección hay dos wireframes: antes de guardar, el recuadro de corrección excepcional (aviso y botón **Guardar borrador**), que solo aparece cuando hay algo que guardar -- temario cambiado, ítems pendientes de evaluación, bibliografía o planificación, o eliminaciones sin confirmar --; y después de guardar sobre una `Guia` `EnRevision`, la ficha ya `Rechazada` (los botones pasan a los de ese estado), sin recuadro y con el aviso "Borrador guardado" debajo. Los datos de los wireframes son de ejemplo. Colores de los badges de estado: los mismos que en [`abrirGuia()`](../abrirGuia/README.md) (neutro, ámbar, verde, rojo).

**Precondiciones de estado y curso activo** (issue [#892](https://github.com/mmasias/pyCelda/issues/892)): el `Profesor` solo puede hacerlo con la guía en `Borrador` o `Rechazada`; en `EnRevision` y `Aprobada` la guía está congelada para él y el sistema lo rechaza (`409`, con el motivo: "retírala de revisión para volver a editarla" o "usa Solicitar reapertura" o, con una solicitud ya pendiente, "hay una solicitud de reapertura pendiente de respuesta" (issue #904)). En una guía de un curso académico cerrado nadie puede hacerlo (`409`), tampoco el `DirectorPrograma` como corrección excepcional; en un curso activo, su corrección no cambia. La pantalla no ofrece el control en esos casos (solo lectura, ver [`abrirGuia()`](../abrirGuia/README.md)).

**Una sola transacción y recuento correcto** (issue #892, punto 7): el guardado (vincular y desvincular ponderaciones, referencias y sesiones, temario y filas de historial) se confirma de una vez; si algo falla a mitad, no quedan vínculos parciales. En la fila de historial de ponderaciones y de referencias, "quitada(s)" cuenta solo lo que estaba guardado: descartar un ítem pendiente que nunca se guardó no cuenta como quitado (antes el recuento podía salir negativo). Ya no hay transición `Aprobada -> Borrador` por guardar del `Profesor`; solo la corrección excepcional del `DirectorPrograma` cambia el estado.

## Notas de diseño y trazabilidad

- Wireframe alineado con la pantalla construida (#857): las dos variantes de Dirección pasan de "GUÍA DOCENTE / Programación I (GII)" a la cabecera del programa (nombre del programa, pestañas con Guías marcada) y la miga "Guías › Programación I"; en las tres variantes, accesos globales en la cabecera, profesores en lista "Nombre (Responsable · Imparte)", fechas con hora, badges sin texto de color (colores en [`abrirGuia()`](../abrirGuia/README.md)), y Contenido con el recuadro "Contenido aprobado en memoria" arriba y "Se guarda con Guardar borrador. N / 10.000" junto al rótulo "Contenido aportado por el profesor". El "Resumen de completitud" lleva el rótulo a la izquierda y un criterio por línea a su derecha.

## Referencias

- [Diagrama de contexto de Profesor](/RUP/01-requisitos/01-actores-casos-uso/diagramaContextoProfesor.puml) -- `GUIA_ABIERTO --> GUIA_ABIERTO : guardarBorradorGuia()`
- [Diagrama de contexto de DirectorPrograma](/RUP/01-requisitos/01-actores-casos-uso/diagramaContextoDirectorPrograma.puml) -- misma transición, con la regla de corrección excepcional descrita arriba
- [actoresCasosUsoProfesor.puml](/RUP/01-requisitos/01-actores-casos-uso/actoresCasosUsoProfesor.puml) -- catálogo de casos de uso de `Profesor` sobre `Guia`
- [Diagrama de estados de Guia](/RUP/00-modelo-del-dominio/estados-entidades/guia.puml) -- `Borrador -> EnRevision`/`Rechazada -> EnRevision` no afectan a este caso; `Aprobada -> Borrador` y `EnRevision -> Rechazada` por corrección excepcional del `DirectorPrograma` sí
- [Modelo del dominio](/RUP/00-modelo-del-dominio/README.md) -- entradas "Reapertura desde `Aprobada`" y "Guía congelada para el `Profesor`"
- [`abrirGuia()`](../abrirGuia/README.md) -- pantalla compartida donde vive el botón que dispara este caso de uso

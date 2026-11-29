<div align=right>

<sub>[Modelo del dominio](/RUP/00-modelo-del-dominio/README.md) / [Actores y casos de uso](/RUP/01-requisitos/01-actores-casos-uso/README.md) / [**Detalle**](/RUP/01-requisitos/03-detalle-casos-uso/README.md) / [Análisis](/RUP/02-analisis/casos-uso/revocarAprobacionGuia/README.md) / [Diseño](/RUP/03-diseño/casos-uso/revocarAprobacionGuia/README.md) / [Mockups navegables](/docs/PROPUESTA_WIREFRAME/README.md)</sub><br><sub>Subconjunto público de [pyCelda](https://github.com/mmasias/pyCelda) -- incluye modelo de dominio, requisitos, análisis y diseño completos; desarrollo solo para 5 casos de uso elegidos como ejemplo. Sin dashboard de seguimiento.</sub>

</div>

# pyCelda > revocarAprobacionGuia()

> |[🏠️](/README.md)|[DdC](/images/RUP/01-requisitos/01-actores-casos-uso/diagramaContextoDirectorPrograma.svg)|**Detalle**|[Análisis](/RUP/02-analisis/casos-uso/revocarAprobacionGuia/README.md)|[Diseño](/RUP/03-diseño/casos-uso/revocarAprobacionGuia/README.md)|Desarrollo|Pruebas|
> |-|-|-|-|-|-|-|

<div align=center>

|![](/images/RUP/01-requisitos/03-detalle-casos-uso/revocarAprobacionGuia/especificacion.svg)|
|-|
|<div align=right><sup>Código fuente: [especificacion.puml](especificacion.puml)</sup></div>|

</div>

<div align=center>

|![](/images/RUP/01-requisitos/03-detalle-casos-uso/revocarAprobacionGuia/wireframe.svg)|
|-|
|<div align=right><sup>Código fuente: [wireframes.puml](wireframes.puml)</sup></div>|

</div>

## Información del caso de uso

<div align=center>

|Atributo|Valor|
|-|-|
|**Actor**|`DirectorPrograma`|
|**Objetivo**|Revocar la aprobación de una `Guia` `Aprobada`, devolviéndola a `Borrador`|
|**Tipo**|Primario, esencial|
|**Nivel**|Objetivo de usuario|

</div>

Cuarta decisión de la familia, una de las tres transiciones de reapertura desde `Aprobada` (ver [README del modelo de dominio](/RUP/00-modelo-del-dominio/README.md), entrada "Reapertura desde `Aprobada`"). A diferencia de `Admin` (`reabrirGuiaPorIncidencia()`, destino `EnRevision`), el `DirectorPrograma` revoca su propia aprobación con destino `Borrador`: revocar es decir "esto no está listo", así que vuelve al mismo punto que si el `Profesor` nunca la hubiera enviado, no a la cola de revisión.

**`comentario` opcional, pedido explícitamente**: narra una incidencia (el director explica por qué se echa atrás), mismo mecanismo que `rechazarGuia()` -- ver punto 1 de la discussion [#44](https://github.com/mmasias/pyCelda/discussions/44). **Sin pantalla de confirmación**: es en sí misma la corrección de una decisión previa (`aprobarGuia()`/`escalarGuiaAAprobada()`), no una acción irreversible que necesite una pausa adicional -- punto 4 de la misma discussion.

Wireframe con `GII__IYA003` mostrada hipotéticamente `Aprobada` -- estado real necesario como precondición de esta decisión, que el catálogo todavía no tiene documentado en ninguna `Guia` real; mismo criterio ilustrativo que el resto del lote.

**Precondiciones** (issue [#892](https://github.com/mmasias/pyCelda/issues/892)): solo desde `Aprobada` y en una guía del curso académico activo; desde cualquier otro estado, o en un curso cerrado, el sistema rechaza la decisión (`409`) y la ficha no ofrece el botón. Desde #892 es además el camino para corregir una guía aprobada: el `Profesor` ya no puede editarla y, si detecta un error, se lo pide al director, que revoca. Tras revocar, la guía deja de tener PDF oficial (ver [`descargarGuiaPDF()`](../descargarGuiaPDF/README.md)).

**Solicitud de reapertura pendiente** (issue [#894](https://github.com/mmasias/pyCelda/issues/894)): desde que el `Profesor` puede pedir la reapertura dentro de la aplicación ([`solicitarReaperturaGuia()`](../solicitarReaperturaGuia/README.md)), lo normal es responderla con [`aceptarSolicitudReapertura()`](../aceptarSolicitudReapertura/README.md) o [`denegarSolicitudReapertura()`](../denegarSolicitudReapertura/README.md). Si el director revoca por su cuenta con una solicitud pendiente, la solicitud se cierra sola como `CerradaPorRevocacion` y el profesorado ve "Solicitud de reapertura: La guía se reabrió el *fecha* por revocación del director". La fila de estado del historial es la de siempre, con el comentario libre del director; la solicitud deja además su propia fila (de `Pendiente` a `CerradaPorRevocacion`, autor el director). Lo mismo cuando una corrección excepcional del director devuelve a `Borrador` una guía aprobada.

## Notas de diseño y trazabilidad

- Wireframe alineado con la pantalla construida (#857): título "Revocar aprobación -- Programación I" con "Cancelar" a la derecha, línea "Programa: GII -- Grado en Ingeniería Informática", estado actual como badge sin texto de color, comentario en un cuadro de texto (el ejemplo es el texto de ayuda que muestra vacío) y botones "Revocar aprobación" y "Cancelar". La etiqueta de vista dice solo "Vista de Dirección": esta pantalla no le pasa la sigla del programa. "Cancelar" vuelve a la ficha de la guía sin cambios (pregunta antes si hay un comentario escrito); la especificación añade esa salida. Tras revocar, la aplicación vuelve a la lista de guías del programa sin mensaje de confirmación. Colores de los badges: los de [`abrirGuia()`](../abrirGuia/README.md).
- Cierre de la solicitud pendiente (#894; #904, punto 1): `cerrar_solicitud_al_salir_de_aprobada()` en `models/solicitud_reapertura.py`, llamado en toda salida de `Aprobada`: `revocar_aprobacion_guia()`, `aplicar_transicion_por_correccion_del_director()` cuando devuelve una guía `Aprobada` a `Borrador`, y el cambio de profesorado del `Admin` (#254, `_revisar_guia_por_cambio_de_profesorado()`, con autor `admin` y el centinela de #254); fila `HistorialCambio` `campo="solicitud_reapertura"`, `"Pendiente"` -> `"CerradaPorRevocacion"`, misma fecha que la fila de estado. El formulario de revocar no cambia: el wireframe sigue valiendo.

## Referencias

- [Diagrama de contexto de DirectorPrograma](/RUP/01-requisitos/01-actores-casos-uso/diagramaContextoDirectorPrograma.puml) -- `GUIA_ABIERTO --> GUIAS_DEL_PROGRAMA_ABIERTO : revocarAprobacionGuia()`
- [actoresCasosUsoDirectorPrograma.puml](/RUP/01-requisitos/01-actores-casos-uso/actoresCasosUsoDirectorPrograma.puml) -- catálogo de casos de uso de `DirectorPrograma` sobre `Guia`
- [Diagrama de estados de Guia](/RUP/00-modelo-del-dominio/estados-entidades/guia.puml) -- `Aprobada -> Borrador` (`DirectorPrograma`)
- [Modelo del dominio](/RUP/00-modelo-del-dominio/modeloDominio.puml) -- `HistorialCambio{campo, valorAnterior, valorNuevo, comentario}`, entrada "Reapertura desde Aprobada"
- [Diagrama de estados de SolicitudReapertura](/RUP/00-modelo-del-dominio/estados-entidades/solicitudReapertura.puml) -- `Pendiente -> CerradaPorRevocacion`
- [`reabrirGuiaPorIncidencia()`](../reabrirGuiaPorIncidencia/README.md) -- misma familia de reapertura, actor `Admin`, destino `EnRevision`
- [Discussion #44](https://github.com/mmasias/pyCelda/discussions/44) -- cierre de L9, puntos 1 y 4

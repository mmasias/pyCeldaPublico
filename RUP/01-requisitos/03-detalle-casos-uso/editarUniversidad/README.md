<div align=right>

<sub>[Modelo del dominio](/RUP/00-modelo-del-dominio/README.md) / [Actores y casos de uso](/RUP/01-requisitos/01-actores-casos-uso/README.md) / [**Detalle**](/RUP/01-requisitos/03-detalle-casos-uso/README.md) / [Análisis](/RUP/02-analisis/casos-uso/editarUniversidad/README.md) / [Diseño](/RUP/03-diseño/casos-uso/editarUniversidad/README.md) / [Mockups navegables](/docs/PROPUESTA_WIREFRAME/README.md)</sub><br><sub>Subconjunto público de [pyCelda](https://github.com/mmasias/pyCelda) -- incluye modelo de dominio, requisitos, análisis y diseño completos; desarrollo solo para 5 casos de uso elegidos como ejemplo. Sin dashboard de seguimiento.</sub>

</div>

# pyCelda > editarUniversidad()

> |[🏠️](/README.md)|[DdC](/images/RUP/01-requisitos/01-actores-casos-uso/diagramaContextoAdmin.svg)|**Detalle**|[Análisis](/RUP/02-analisis/casos-uso/editarUniversidad/README.md)|[Diseño](/RUP/03-diseño/casos-uso/editarUniversidad/README.md)|Desarrollo|Pruebas|
> |-|-|-|-|-|-|-|

<div align=center>

|![](/images/RUP/01-requisitos/03-detalle-casos-uso/editarUniversidad/especificacion.svg)|
|-|
|<div align=right><sup>Código fuente: [especificacion.puml](especificacion.puml)</sup></div>|

</div>

<div align=center>

|![](/images/RUP/01-requisitos/03-detalle-casos-uso/editarUniversidad/wireframe.svg)|
|-|
|<div align=right><sup>Código fuente: [wireframes.puml](wireframes.puml)</sup></div>|

</div>

## Información del caso de uso

<div align=center>

|Atributo|Valor|
|-|-|
|**Actor**|`Admin`|
|**Objetivo**|Editar el nombre y los dominios de correo de una `Universidad` del catálogo institucional|
|**Tipo**|Primario, esencial|
|**Nivel**|Objetivo de usuario|

</div>

## Notas de diseño y trazabilidad

- Pantalla construida en el issue [#917](https://github.com/mmasias/pyCelda/issues/917) (`EditarUniversidadAdmin.tsx`, ruta `/universidades/{id}/editar`): hasta entonces el botón "Editar" del detalle de la Universidad estaba deshabilitado y el caso de uso solo existía en el backend (`PUT /universidades/{id}`). Lleva "Cancelar" (con confirmación si hay cambios sin guardar), dibujado en el wireframe y no narrado en la especificación, misma convención que `crearUniversidad()`.
- Dominios de correo (#917, esquema 13): se envían siempre completos (reemplazan a los anteriores) y tiene que quedar al menos uno también al editar (criterio conservador: el issue lo pide al crear; sin dominios, nadie de esa Universidad entraría). Normalización y formato, como en `crearUniversidad()`. Dos 409 legibles: un dominio que ya es de otra Universidad, y quitar un dominio que usa algún `Profesor` de esta Universidad (el mensaje dice cuántos lo usan, por ejemplo "uneatlantico.es (lo usan 12 profesores)"). En los dos casos no cambia nada, tampoco el nombre.
- Qué dominio dar de alta (issue [#919](https://github.com/mmasias/pyCelda/issues/919), punto 5): el login compara el `hd` que devuelve Google, que es el dominio **principal** del Workspace de la cuenta, no el del email. Hay que dar de alta siempre el dominio principal del Workspace y, si los correos de los profesores usan dominios alias (emails `@alias` de un Workspace cuyo `hd` es el principal), también cada alias: el alta y la edición de `Profesor` comprueban el dominio del email. Hoy UNEATLANTICO tiene un solo dominio y coincide con su `hd`. Ojo al quitar: el 409 por dominio en uso cuenta por el dominio del **email** de los profesores, no por el `hd`; en un Workspace con alias, quitar el dominio principal no da 409 si ningún email lo usa, y deja fuera a todos los de esa Universidad (su `hd` es el principal). Un Admin no debe quitar el dominio principal del Workspace.
- Ediciones simultáneas con el mismo dominio (#919, punto 4): mismo 409 legible que la comprobación previa en vez de un 500 por la restricción de unicidad; no cambia nada.

## Referencias

- [Diagrama de contexto de Admin](/RUP/01-requisitos/01-actores-casos-uso/diagramaContextoAdmin.puml) -- `UNIVERSIDAD_ABIERTO --> UNIVERSIDAD_ABIERTO : editarUniversidad()`
- [actoresCasosUsoAdminCatalogos.puml](/RUP/01-requisitos/01-actores-casos-uso/actoresCasosUsoAdminCatalogos.puml) -- catálogo de casos de uso de `Admin` sobre `Universidad`
- [Modelo del dominio](/RUP/00-modelo-del-dominio/modeloDominio.puml) -- `Universidad` y sus `DominioUniversidad` (#917)

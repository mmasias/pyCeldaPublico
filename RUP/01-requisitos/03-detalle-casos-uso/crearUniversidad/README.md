<div align=right>

<sub>[Modelo del dominio](/RUP/00-modelo-del-dominio/README.md) / [Actores y casos de uso](/RUP/01-requisitos/01-actores-casos-uso/README.md) / [**Detalle**](/RUP/01-requisitos/03-detalle-casos-uso/README.md) / [Análisis](/RUP/02-analisis/casos-uso/crearUniversidad/README.md) / [Diseño](/RUP/03-diseño/casos-uso/crearUniversidad/README.md) / [Mockups navegables](/docs/PROPUESTA_WIREFRAME/README.md)</sub><br><sub>Subconjunto público de [pyCelda](https://github.com/mmasias/pyCelda) -- incluye modelo de dominio, requisitos, análisis y diseño completos; desarrollo solo para 5 casos de uso elegidos como ejemplo. Sin dashboard de seguimiento.</sub>

</div>

# pyCelda > crearUniversidad()

> |[🏠️](/README.md)|[DdC](/images/RUP/01-requisitos/01-actores-casos-uso/diagramaContextoAdmin.svg)|**Detalle**|[Análisis](/RUP/02-analisis/casos-uso/crearUniversidad/README.md)|[Diseño](/RUP/03-diseño/casos-uso/crearUniversidad/README.md)|Desarrollo|Pruebas|
> |-|-|-|-|-|-|-|

<div align=center>

|![](/images/RUP/01-requisitos/03-detalle-casos-uso/crearUniversidad/especificacion.svg)|
|-|
|<div align=right><sup>Código fuente: [especificacion.puml](especificacion.puml)</sup></div>|

</div>

<div align=center>

|![](/images/RUP/01-requisitos/03-detalle-casos-uso/crearUniversidad/wireframe.svg)|
|-|
|<div align=right><sup>Código fuente: [wireframes.puml](wireframes.puml)</sup></div>|

</div>

## Información del caso de uso

<div align=center>

|Atributo|Valor|
|-|-|
|**Actor**|`Admin`|
|**Objetivo**|Dar de alta una `Universidad` en el catálogo institucional|
|**Tipo**|Primario, esencial|
|**Nivel**|Objetivo de usuario|

</div>

## Notas de diseño y trazabilidad

- El botón "Crear Universidad" está activo en el listado de Universidades (issue [#625](https://github.com/mmasias/pyCelda/issues/625), activado en [#626](https://github.com/mmasias/pyCelda/issues/626)).
- La salida `<<include>> editarUniversidad()` no se materializa como paso automático: tras crear se navega al detalle de la Universidad, desde donde "Editar" (activo desde #917) abre `editarUniversidad()`.
- El formulario de la pantalla incluye también un botón "Cancelar" que vuelve al listado (con confirmación si hay cambios sin guardar). Se dibuja en el wireframe pero no se narra en la especificación, misma convención que [`crearPrograma()`](../crearPrograma/README.md) y [`crearMateria()`](../crearMateria/README.md).
- Wireframe alineado con la pantalla construida (#872): título "Crear universidad", campo en la misma línea que su etiqueta y botón "Cancelar" junto a "Crear".
- Dominios de correo (issue [#917](https://github.com/mmasias/pyCelda/issues/917), esquema 13): campo obligatorio, al menos uno, separados por comas. Se guardan en minúsculas, sin `@` y sin espacios, y se valida el formato de nombre de dominio (422 legible si no). Un dominio identifica a una sola Universidad: si alguno ya es de otra, 409 legible con el dominio ("El dominio X ya es de otra Universidad"). Los dominios deciden quién entra: el login de `Profesor`/`DirectorPrograma` solo admite cuentas de un dominio de su Universidad, y el alta de `Profesor` solo emails de uno de ellos. Mismo dato por script: `crear_universidad.py --nombre ... --dominio ...`.
- Qué dominio dar de alta (issue [#919](https://github.com/mmasias/pyCelda/issues/919), punto 5): el login compara el `hd` que devuelve Google, que es el dominio **principal** del Workspace de la cuenta, no el del email. Hay que dar de alta siempre el dominio principal del Workspace y, si los correos de los profesores usan dominios alias (emails `@alias` de un Workspace cuyo `hd` es el principal), también cada alias: el alta y la edición de `Profesor` comprueban el dominio del email. Hoy UNEATLANTICO tiene un solo dominio y coincide con su `hd`.
- Altas simultáneas con el mismo dominio (#919, punto 4): las dos pasan la comprobación previa y la segunda choca con la restricción de unicidad al guardar; se deshace y devuelve el mismo 409 legible, no un 500.

## Referencias

- [Diagrama de contexto de Admin](/RUP/01-requisitos/01-actores-casos-uso/diagramaContextoAdmin.puml) -- `UNIVERSIDADES_ABIERTO --> UNIVERSIDAD_ABIERTO : crearUniversidad()`
- [actoresCasosUsoAdminCatalogos.puml](/RUP/01-requisitos/01-actores-casos-uso/actoresCasosUsoAdminCatalogos.puml) -- catálogo de casos de uso de `Admin` sobre `Universidad`
- [Modelo del dominio](/RUP/00-modelo-del-dominio/modeloDominio.puml) -- `Universidad`, entidad raíz sin atributos de identificación en el diagrama (demasiado simple para listarlos, ver README de esa fase); `nombre` es el único dato real de trabajo

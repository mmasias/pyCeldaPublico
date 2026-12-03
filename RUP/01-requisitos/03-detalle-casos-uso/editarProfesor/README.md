<div align=right>

<sub>[Modelo del dominio](/RUP/00-modelo-del-dominio/README.md) / [Actores y casos de uso](/RUP/01-requisitos/01-actores-casos-uso/README.md) / [**Detalle**](/RUP/01-requisitos/03-detalle-casos-uso/README.md) / [Análisis](/RUP/02-analisis/casos-uso/editarProfesor/README.md) / [Diseño](/RUP/03-diseño/casos-uso/editarProfesor/README.md) / [Mockups navegables](/docs/PROPUESTA_WIREFRAME/README.md)</sub><br><sub>Subconjunto público de [pyCelda](https://github.com/mmasias/pyCelda) -- incluye modelo de dominio, requisitos, análisis y diseño completos; desarrollo solo para 5 casos de uso elegidos como ejemplo. Sin dashboard de seguimiento.</sub>

</div>

# pyCelda > editarProfesor()

> |[🏠️](/README.md)|[DdC](/images/RUP/01-requisitos/01-actores-casos-uso/diagramaContextoAdmin.svg)|**Detalle**|[Análisis](/RUP/02-analisis/casos-uso/editarProfesor/README.md)|[Diseño](/RUP/03-diseño/casos-uso/editarProfesor/README.md)|Desarrollo|Pruebas|
> |-|-|-|-|-|-|-|

<div align=center>

|![](/images/RUP/01-requisitos/03-detalle-casos-uso/editarProfesor/especificacion.svg)|
|-|
|<div align=right><sup>Código fuente: [especificacion.puml](especificacion.puml)</sup></div>|

</div>

<div align=center>

|![](/images/RUP/01-requisitos/03-detalle-casos-uso/editarProfesor/wireframe.svg)|
|-|
|<div align=right><sup>Código fuente: [wireframes.puml](wireframes.puml)</sup></div>|

</div>

## Información del caso de uso

<div align=center>

|Atributo|Valor|
|-|-|
|**Actor**|`Admin`|
|**Objetivo**|Editar nombre y email de un `Profesor` del catálogo institucional|
|**Tipo**|Primario, esencial|
|**Nivel**|Objetivo de usuario|

</div>

## Notas de diseño y trazabilidad

- Wireframe alineado con la pantalla construida (#872): añadido el desplegable obligatorio "Universidad" y el botón "Cancelar" junto a "Guardar".
- Email de un dominio de su Universidad (issue [#917](https://github.com/mmasias/pyCelda/issues/917)): misma regla y mismo 422 que en [`crearProfesor()`](../crearProfesor/README.md), comprobada en cada edición, aunque el email no cambie (también al cambiar de Universidad sin cambiar el email). No se valida a posteriori lo que ya existe: un `Profesor` con el email mal escrito solo se topa con la regla si alguien edita su ficha, y para guardar hay que corregirle el email.
- Una sola dirección de correo (issue [#919](https://github.com/mmasias/pyCelda/issues/919)): misma comprobación de formato que en [`crearProfesor()`](../crearProfesor/README.md) (exactamente una `@`, sin espacios), antes que la del dominio, con su 422 legible.

## Referencias

- [Diagrama de contexto de Admin](/RUP/01-requisitos/01-actores-casos-uso/diagramaContextoAdmin.puml) -- `PROFESOR_ABIERTO --> PROFESOR_ABIERTO : editarProfesor()`
- [actoresCasosUsoAdminCatalogos.puml](/RUP/01-requisitos/01-actores-casos-uso/actoresCasosUsoAdminCatalogos.puml) -- catálogo de casos de uso de `Admin` sobre `Profesor`
- Datos reales: `backend/app/data/seed/profesores.json` (repo privado)

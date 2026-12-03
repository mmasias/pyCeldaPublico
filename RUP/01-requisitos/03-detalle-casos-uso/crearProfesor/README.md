<div align=right>

<sub>[Modelo del dominio](/RUP/00-modelo-del-dominio/README.md) / [Actores y casos de uso](/RUP/01-requisitos/01-actores-casos-uso/README.md) / [**Detalle**](/RUP/01-requisitos/03-detalle-casos-uso/README.md) / [Análisis](/RUP/02-analisis/casos-uso/crearProfesor/README.md) / [Diseño](/RUP/03-diseño/casos-uso/crearProfesor/README.md) / [Mockups navegables](/docs/PROPUESTA_WIREFRAME/README.md)</sub><br><sub>Subconjunto público de [pyCelda](https://github.com/mmasias/pyCelda) -- incluye modelo de dominio, requisitos, análisis y diseño completos; desarrollo solo para 5 casos de uso elegidos como ejemplo. Sin dashboard de seguimiento.</sub>

</div>

# pyCelda > crearProfesor()

> |[🏠️](/README.md)|[DdC](/images/RUP/01-requisitos/01-actores-casos-uso/diagramaContextoAdmin.svg)|**Detalle**|[Análisis](/RUP/02-analisis/casos-uso/crearProfesor/README.md)|[Diseño](/RUP/03-diseño/casos-uso/crearProfesor/README.md)|Desarrollo|Pruebas|
> |-|-|-|-|-|-|-|

<div align=center>

|![](/images/RUP/01-requisitos/03-detalle-casos-uso/crearProfesor/especificacion.svg)|
|-|
|<div align=right><sup>Código fuente: [especificacion.puml](especificacion.puml)</sup></div>|

</div>

<div align=center>

|![](/images/RUP/01-requisitos/03-detalle-casos-uso/crearProfesor/wireframe.svg)|
|-|
|<div align=right><sup>Código fuente: [wireframes.puml](wireframes.puml)</sup></div>|

</div>

## Información del caso de uso

<div align=center>

|Atributo|Valor|
|-|-|
|**Actor**|`Admin`|
|**Objetivo**|Dar de alta un `Profesor` en el catálogo institucional|
|**Tipo**|Primario, esencial|
|**Nivel**|Objetivo de usuario|

</div>

Único caso de los 14 de este lote sin el patrón C→U (crear mínimo, transferir a editar): `Profesor` solo tiene dos atributos (`nombre`, `email`) y ambos son necesarios para que el alta tenga sentido -- no hay nada que diferir a `editarProfesor()`.

## Notas de diseño y trazabilidad

- Wireframe alineado con la pantalla construida (#872): añadido el desplegable obligatorio "Universidad" (preseleccionado cuando solo hay una) y el botón "Cancelar" junto a "Crear".
- Email de un dominio de su Universidad (issue [#917](https://github.com/mmasias/pyCelda/issues/917)): el dominio del email (lo que va tras la última `@`, sin distinguir mayúsculas) tiene que ser uno de los dominios de correo de la Universidad elegida; si no, 422 con motivo legible ("El email X no es de un dominio de <Universidad> (dominios admitidos: ...)"). Regla en el Modelo (`Universidad.admite_email()`), mensaje en el router. Se comprueba tras el 409 de email duplicado. Una Universidad inexistente da también 422. La pantalla no cambia: el mensaje sale en el aviso de error del formulario.
- Una sola dirección de correo (issue [#919](https://github.com/mmasias/pyCelda/issues/919), punto 3): antes del dominio se comprueba que el email tenga exactamente una `@` y ningún espacio (los de alrededor no cuentan); si no, 422 con motivo legible ("El email 'X' no tiene exactamente una @ ..." o "... lleva espacios ..."). Sin esto, un campo con dos direcciones (`"<dominio> <usuario>@<dominio>"`) pasaba la regla de dominio por lo que va tras la última `@`. Regla en el Modelo (`motivo_email_mal_formado()`, usada por `Universidad.admite_email()` y `Universidad.motivo_rechazo_email()`).
- Scripts de alta por lotes (#919, punto 1): `crear_profesor.py` exige `--universidad-id` y `asignar_profesor_a_asignatura_programa.py` toma la Universidad del Programa de la asignatura (Programa sin Facultad -> error). Los dos aplican la misma regla de email (formato y dominio) y, si no se cumple, terminan con error explícito sin escribir nada. Sin Universidad, el profesor creado recibiría 403 `universidad_no_resuelta` al entrar. `crear_profesor.py` tampoco escribe si el Profesor ya existe con otra Universidad (o sin ninguna): eso se corrige desde `editarProfesor()`. `seed_programa.py::get_or_create_profesor()` ya fijaba la Universidad del Programa (#482) y no aplica la regla de email: reconstruye datos ya existentes, que no se validan a posteriori.

## Referencias

- [Diagrama de contexto de Admin](/RUP/01-requisitos/01-actores-casos-uso/diagramaContextoAdmin.puml) -- `PROFESORES_ABIERTO --> PROFESOR_ABIERTO : crearProfesor()`
- [actoresCasosUsoAdminCatalogos.puml](/RUP/01-requisitos/01-actores-casos-uso/actoresCasosUsoAdminCatalogos.puml) -- catálogo de casos de uso de `Admin` sobre `Profesor`
- [Modelo del dominio](/RUP/00-modelo-del-dominio/modeloDominio.puml) -- `Profesor -u-|> Actor`; ni `Profesor` ni `Actor` muestran atributos en el diagrama de clases (`nombre`/`email` son datos reales de trabajo del seed, no están formalmente modelados -- ver nota de hallazgos pendientes en el README de la fase)

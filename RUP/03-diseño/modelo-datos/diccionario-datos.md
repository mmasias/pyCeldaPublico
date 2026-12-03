<div align=right>

<sub>[Modelo del dominio](/RUP/00-modelo-del-dominio/README.md) / [Actores y casos de uso](/RUP/01-requisitos/01-actores-casos-uso/README.md) / [Detalle](/RUP/01-requisitos/03-detalle-casos-uso/README.md) / [Análisis](/RUP/02-analisis/README.md) / **Diseño**</sub><br><sub>Subconjunto público de [pyCelda](https://github.com/mmasias/pyCelda) -- incluye modelo de dominio, requisitos, análisis y diseño completos; desarrollo solo para 5 casos de uso elegidos como ejemplo. Sin dashboard de seguimiento.</sub>

</div>

# Diccionario de datos

## Información del artefacto

- **Proyecto**: pyCelda
- **Fase RUP**: Elaboración
- **Disciplina**: Diseño
- **Versión**: 1.0
- **Fecha**: 2026-09-01
- **Autor**: Claude Sonnet 5 (vía Claude Code)

## Propósito

Vista relacional del almacén de datos (SQLite + SQLAlchemy, 23 tablas), complemento del [diagrama de clases de diseño](/RUP/03-diseño/diagrama-clases-diseño.puml) (vista OO, Fat Model). Documenta lo que la vista OO deja invisible: las 6 tablas de unión, las columnas FK reales y su nulabilidad, qué asociación es FK física y cuál lógica, tipos y defaults declarados. El diagrama entidad-relación que acompaña a este diccionario está en [`DER.puml`](DER.puml).

Nivel **lógico-físico híbrido**: los tipos se dan al nivel que declara SQLAlchemy (`String(20)`, `Numeric(4, 1)`, `Text`, `Integer`, `DateTime`, `Boolean`), sin bajar a las storage classes de SQLite.

## Dos capas, dos regímenes de mantenimiento

- **Capa estructural** (secciones por tabla, al final): **generada** por `backend/app/scripts/generar_modelo_datos.py` a partir de `SQLAlchemy.metadata`. Va entre los dos marcadores HTML `BEGIN GENERADO` / `END GENERADO`. No se edita a mano -- regenerar la reescribe entera.
- **Capa de intención de diseño** (la sección de aquí abajo y las notas del DER): escrita **a mano**, fuera de los marcadores. Recoge lo que `SQLAlchemy.metadata` no sabe -- dominios de los enum, FK lógica vs física, denormalizaciones, reglas de consistencia -- enlazando al [README del modelo de dominio](/RUP/00-modelo-del-dominio/README.md) en vez de reexplicar el "por qué".

Regla de mantenimiento: **un PR que toca `backend/app/models/` regenera el DER y este diccionario y revisa la capa de intención** -- misma obligación que actualizar el README del modelo de dominio. `generar_modelo_datos.py --check` falla si hay drift.

## Capa de intención de diseño

### Dominios de los enum (validados en capa de aplicación, no en el esquema)

Ninguna de estas columnas tiene `CHECK` ni tabla de catálogo en el esquema -- el dominio lo impone Pydantic / la lógica de negocio.

| columna | dominio | dónde se valida / referencia |
|---|---|---|
| `programas.estado`, `asignaturas.estado` | `{Vigente, Extinguido}` | [borrado lógico](/RUP/00-modelo-del-dominio/README.md) -- "Nada del catálogo se borra físicamente" |
| `asignaturas_programa.estado` | `{Activo, Extinguido}` | el código nace `'Activo'`; el README del modelo lo describe como Vigente/Extinguido -- discrepancia real de nomenclatura, no de comportamiento |
| `guias.estado` | `{Borrador, EnRevision, Aprobada, Rechazada}` | [diagrama de estados de Guia](/RUP/00-modelo-del-dominio/estados-entidades/guia.puml) |
| `sistemas_evaluacion.tipo` | `{Evaluación continua, Evaluación final}` | [modelo de dominio, `SistemaEvaluacion.tipo`](/RUP/00-modelo-del-dominio/README.md) (issue #14) |
| `resultados_aprendizaje.tipo` | `{Conocimientos o contenidos, Habilidades o destrezas, Competencias o capacidades, General}` | [modelo de dominio, `ResultadoAprendizaje`](/RUP/00-modelo-del-dominio/README.md) |
| `referencias_bibliograficas.tipo` | `{Basica, Complementaria, WebsReferencia, OtrasFuentes}` | [modelo de dominio, bibliografía](/RUP/00-modelo-del-dominio/README.md) -- el enum guarda el nombre técnico, la UI muestra la forma legible |
| `sesiones.tipo` | `{CLASE_TEORICA, CLASE_PRACTICA, CLASE_TEORICO_PRACTICA, CLASE_LABORATORIO, EVALUACION_CONTINUA, EVALUACION_PARCIAL}` | [modelo de dominio, `Sesion.tipo`](/RUP/00-modelo-del-dominio/README.md) (discussion #140; 6º valor `CLASE_TEORICO_PRACTICA` en la [#198](https://github.com/mmasias/pyCelda/discussions/198)) |
| `historial_cambios.autor_tipo` | `{profesor, director_programa, admin}` | desde el esquema 10 ([#838](https://github.com/mmasias/pyCelda/issues/838)); `admin` va siempre con `autor_id = 0` (centinela, Admin no tiene tabla). Migración de las filas anteriores (`migrar_autor_tipo_historial.py`): las de contenido sin fila hermana de corrección del Director quedaron como `profesor`, y algunas pueden seguir mal atribuidas (ediciones del Director en Borrador/Rechazada entre el 2026-10-02 y el 2026-10-07, y sesiones pendientes creadas, editadas o duplicadas por el Director en Borrador/Rechazada) |
| `historial_cambios.campo` | `{estado, contenido}` | `estado` desde el origen; `contenido` desde la [discussion #191](https://github.com/mmasias/pyCelda/discussions/191) |
| `asignaturas_programa.caracter` | texto libre en la práctica (`Básica`, `Obligatoria`, `Optativa`, ...) | dato del plan de estudios, sin enum cerrado |

### FK lógicas (asociación del dominio sin restricción física en el esquema)

| asociación | representación física | por qué |
|---|---|---|
| `Guia` -> `Programa` (`guias.programa_id`) | columna `Integer` nullable, **sin `FOREIGN KEY`** | denormalización: `programa_id` es derivable vía `asignatura_programa.materia.programa`; se guarda para las guías que nacen sin `AsignaturaPrograma`. Ver [modelo de dominio](/RUP/00-modelo-del-dominio/README.md) |
| `HistorialCambio` -> autor (`historial_cambios.autor_id`) | columna `Integer`, **sin `FOREIGN KEY`** | FK polimórfica: el autor es `Profesor`, `DirectorPrograma` o `Admin` -- el modelo lo resuelve por `Actor -> HistorialCambio`, no hay una tabla `actores` única. La tabla de la que sale el id la dice `historial_cambios.autor_tipo` (esquema 10, [#838](https://github.com/mmasias/pyCelda/issues/838)); hasta entonces se deducía de `campo` y las ediciones de contenido del Director se atribuían al `Profesor` con el mismo id. Sin `FOREIGN KEY` polimórfica: Admin no tiene tabla y complicaría el borrado de profesores |
| `AsignaturaPrograma` -> `Programa` (`AsignaturaPrograma.programa_id`) | **no es columna**: `@property` que devuelve `materia.programa_id` | la pertenencia al programa va por `materia`, no se duplica |

`AsignaturaPrograma` -> `Asignatura` (`asignaturas_programa.asignatura_id`) **ya no es FK lógica**: es FK física real y nullable desde el [issue #181](https://github.com/mmasias/pyCelda/issues/181) / [PR #250](https://github.com/mmasias/pyCelda/pull/250) -- trazabilidad hacia el catálogo, no vínculo vivo: `nombre`/`contenido`/`ects` en `asignaturas_programa` siguen siendo copias que pueden divergir a propósito del catálogo (patrón catálogo -> override -> materialización, [discussion #191](https://github.com/mmasias/pyCelda/discussions/191)). Queda `NULL` en las filas cuyo backfill (PR #250, `migrar_asignatura_catalogo_y_fk.py`) no encontró placeholder legado que reconciliar con el catálogo ([discussion #113](https://github.com/mmasias/pyCelda/discussions/113)).

### Denormalizaciones

| columna | qué duplica | por qué |
|---|---|---|
| `guias.programa_id` | `guia.asignatura_programa.materia.programa_id` | ver arriba, FK lógicas |
| `directores_programa.email` | `profesor.email` (el dominio modela `DirectorPrograma -\|> Profesor`) | esta tabla no reproduce la herencia como joined-table inheritance -- solo resuelve el email de sesión contra "es DirectorPrograma" o "es Profesor" de forma independiente ([#62](https://github.com/mmasias/pyCelda/issues/62)) |
| `historial_cambios.valor_anterior` / `valor_nuevo` (`String(50)`) | un resumen del valor real | para `campo="contenido"` el temario completo no cabe ni interesa en la auditoría -- el detalle vive en `guias.contenido` ([discussion #191](https://github.com/mmasias/pyCelda/discussions/191)). **Excepción:** en las filas de corrección del contrato (`campo="correccion_contrato"`, [#893](https://github.com/mmasias/pyCelda/issues/893)) se guardan **completos**, aunque pasen de 50 caracteres (p. ej. unos requisitos previos, que son `Text`): son la prueba de la corrección y SQLite no impone la longitud declarada. Si algún día la BD la impusiera, haría falta cambio de esquema. Auditoría los muestra recortados con "Ver completo" ([#900](https://github.com/mmasias/pyCelda/issues/900), punto 8) |

### Inconsistencias de declaración (no de comportamiento)

- `asignaturas.contenido` es `String` **sin longitud** (VARCHAR ilimitado), mientras que `asignaturas_programa.contenido` y `guias.contenido` son `Text`. El "espejo" del que habla la discussion #191 es semántico; la columna más antigua nunca se homogeneizó. SQLite no distingue, así que no hay efecto práctico.
- `asignaturas_programa.estado` nace `'Activo'` en el código; el README del modelo de dominio lo enuncia como `Vigente`/`Extinguido`.

### Reglas de consistencia no representadas en el esquema

Todas viven en la capa de aplicación y están razonadas en el [README del modelo de dominio](/RUP/00-modelo-del-dominio/README.md):

- `(Programa, Asignatura)` es único -- una asignatura no aparece dos veces en el mismo programa.
- La suma de `ponderacion` de las `PonderacionEvaluacion` de una guía da 100%, y la suma por `SistemaEvaluacion` cae en su rango `[ponderacion_minima, ponderacion_maxima]`. Las tres columnas son `Numeric(5, 2)` y esa suma y esas comparaciones son exactas: en el backend en `Decimal` (`app/core/ponderacion.py`), en el frontend en centésimas enteras (`enPantallaGuardado.ts`), nunca en coma flotante -- en float, `3.12 + 72.68 + 4.28 + 19.92` da `100.00000000000001` y bloqueaba el envío (issue [#849](https://github.com/mmasias/pyCelda/issues/849)).
- Una `Guia` no puede enviarse a revisión con menos de `asignaturas_programa.sesiones_minimas` `Sesion` vinculadas (regla c3 de `enviarGuiaARevision`, [discussion #206](https://github.com/mmasias/pyCelda/discussions/206)); el mínimo es config de la asignatura (editable por Admin y DirectorPrograma, cota 0-100) y la `Guia` lo lee en vivo (`Guia.sesiones_minimas`, property; 25 si la guía no tiene asignatura). La columna `guias.sesiones_minimas`, copia tomada al nacer la guía y resincronizada por el issue [#804](https://github.com/mmasias/pyCelda/issues/804), se retiró en el esquema 7 (issue [#808](https://github.com/mmasias/pyCelda/issues/808)).
- Los `ResultadoAprendizaje` de una `AsignaturaPrograma` son subconjunto de los de su `Materia`.
- El `SistemaEvaluacion` de cada `PonderacionEvaluacion` pertenece a la misma `Materia` que la `AsignaturaPrograma` de la guía.
- Un `Programa` no puede quedarse sin ningún `DirectorPrograma`.
- Las notificaciones al profesor se filtran por `Guia.semestre == CursoAcademico.semestreActivo` (`CursoAcademico` aún no está en el esquema).

### Restricciones reales en el esquema

Solo dos: `email` con `UNIQUE` + índice en `profesores` y en `directores_programa`. Ninguna otra tabla tiene `UNIQUE`, `CHECK` ni índice explícito. Las PK compuestas de las 6 tablas de unión (y de `metodologias_materia`) son la única otra garantía estructural.

### Entidades del dominio sin tabla

- **`CursoAcademico`** (y su relación con `Universidad`): en el modelo de dominio pero **no tiene tabla** -- el ciclo de curso académico no se ha construido todavía. `Guia` es clase de asociación de `(AsignaturaPrograma, CursoAcademico)` en el dominio; en el esquema solo lleva `asignatura_programa_id`.
- **`PlanificacionDocente`** (renombrado de `Cronograma`, discussion [#198](https://github.com/mmasias/pyCelda/discussions/198)): el [modelo de dominio](/RUP/00-modelo-del-dominio/README.md) la separa como entidad propia (`Guia *-- PlanificacionDocente` 1:1, `PlanificacionDocente *-- Sesion` 1:N -- "no `Guia *-- Sesion` directo", discussion [#140](https://github.com/mmasias/pyCelda/discussions/140)). En el esquema está **colapsada**: `sesiones.guia_id` apunta directamente a `guias`, sin tabla `planificaciones_docentes` intermedia. La composición 1:1 no aporta una fila propia y se resuelve como FK directa Sesion -> Guia.

---

## Capa estructural (generada)

<!-- BEGIN GENERADO -- introspección de SQLAlchemy.metadata, no editar a mano -->

### Estructura curricular

#### `universidades`

Institución. Hoy mono-institucional, pero modelada como entidad real. Lleva el logo y los textos institucionales que pinta el PDF de la guía (#910).

| columna | tipo | nulable | default | clave | dominio | nota |
|---|---|---|---|---|---|---|
| `id` | Integer | no | -- | PK | -- | -- |
| `nombre` | String(200) | no | -- | -- | -- | -- |
| `logo` | LargeBinary | sí | -- | -- | -- | Contenido del logo que pinta el PDF de la guía y de la planificación (#910); NULL = sin logo |
| `logo_tipo` | String(100) | sí | -- | -- | -- | -- |
| `texto_clausula_evaluacion` | Text | no | '' | -- | -- | Cláusula antes del apartado 5 de la guía (#910); '' = no se pinta |
| `texto_regimen_ia` | Text | no | '' | -- | -- | Régimen de uso de IA del apartado 5 (#910), párrafos separados por línea en blanco; '' = no se pinta el subapartado |

#### `plantillas_convocatoria`

Nombre y texto de una plantilla de convocatoria (apartado 5 de la guía) de una Universidad; los códigos y la composición siguen en código (#910).

| columna | tipo | nulable | default | clave | dominio | nota |
|---|---|---|---|---|---|---|
| `id` | Integer | no | -- | PK | -- | -- |
| `universidad_id` | Integer | no | -- | FK -> universidades.id | -- | -- |
| `codigo` | String(30) | no | -- | -- | -- | Uno de plantilla_evaluacion.CODIGOS_PLANTILLA; sin fila para un código, la Universidad no ofrece esa plantilla |
| `nombre` | String(100) | no | -- | -- | -- | -- |
| `texto` | Text | no | -- | -- | -- | -- |

#### `dominios_universidad`

| columna | tipo | nulable | default | clave | dominio | nota |
|---|---|---|---|---|---|---|
| `id` | Integer | no | -- | PK | -- | -- |
| `universidad_id` | Integer | no | -- | FK -> universidades.id | -- | -- |
| `dominio` | String(253) | no | -- | -- | -- | en minúsculas, sin @ ni espacios, con formato de nombre de dominio; único en toda la BD (un dominio identifica a una sola Universidad, #917) |

#### `facultades`

Facultad de una universidad.

| columna | tipo | nulable | default | clave | dominio | nota |
|---|---|---|---|---|---|---|
| `id` | Integer | no | -- | PK | -- | -- |
| `nombre` | String(200) | no | -- | -- | -- | -- |
| `universidad_id` | Integer | no | -- | FK -> universidades.id | -- | -- |

#### `programas_padre`

Agrupa las versiones sucesivas de un mismo Programa. Sin API ni UI todavía (discussion #533).

| columna | tipo | nulable | default | clave | dominio | nota |
|---|---|---|---|---|---|---|
| `id` | Integer | no | -- | PK | -- | -- |
| `nombre` | String(200) | no | -- | -- | -- | -- |

#### `programas`

Programa (titulación). `codigo` es identificador de catálogo (ej. GII).

| columna | tipo | nulable | default | clave | dominio | nota |
|---|---|---|---|---|---|---|
| `id` | Integer | no | -- | PK | -- | -- |
| `codigo` | String(20) | no | -- | unique | -- | -- |
| `nombre` | String(200) | no | -- | -- | -- | -- |
| `estado` | String(20) | no | 'Vigente' | -- | {Vigente, Extinguido} | -- |
| `facultad_id` | Integer | sí | -- | FK -> facultades.id | -- | -- |
| `programa_padre_id` | Integer | sí | -- | FK -> programas_padre.id | -- | -- |
| `codigo_ruct` | String(20) | sí | -- | unique | -- | código RUCT de la memoria; lo escribe la importación (#772) |
| `denominacion_oficial` | String(300) | sí | -- | -- | -- | denominación del RUCT; la escribe la importación (#772) |
| `norma` | String(20) | sí | -- | -- | -- | RD 1393/2007 o RD 822/2021, del campo Nivel del RUCT; la carga la migración de esquema 5; NULL = desconocida (#794) |

#### `materias`

Agrupación de asignaturas dentro del plan de un programa.

| columna | tipo | nulable | default | clave | dominio | nota |
|---|---|---|---|---|---|---|
| `id` | Integer | no | -- | PK | -- | -- |
| `nombre` | String(200) | no | -- | -- | -- | -- |
| `programa_id` | Integer | sí | -- | FK -> programas.id | -- | nullable a nivel de columna; en la práctica siempre presente |
| `modulo_id` | Integer | sí | -- | FK -> modulos.id | -- | nullable: 0..1 (#762); el módulo debe ser del mismo programa (validado en el router) |
| `codigo_ruct` | String(20) | sí | -- | -- | -- | codMateria del RUCT, único por programa; lo escribe la importación (#772) |
| `ects` | Numeric(5, 1) | sí | -- | -- | -- | ECTS aprobados en la memoria; los escribe la importación (#772) |

#### `asignaturas`

Catálogo institucional plano de asignaturas (nombre/ects/contenido por defecto).

| columna | tipo | nulable | default | clave | dominio | nota |
|---|---|---|---|---|---|---|
| `id` | Integer | no | -- | PK | -- | -- |
| `codigo` | String(20) | sí | -- | unique | -- | nullable a nivel de columna (placeholder legado de seed_asignaturas_desde_asignatura_programa.py sin reconciliar, issue #181); crearAsignatura lo exige vía Pydantic, fijo tras el alta |
| `nombre` | String(200) | no | -- | -- | -- | -- |
| `ects` | Integer | sí | -- | -- | -- | -- |
| `contenido` | String | no | '' | -- | -- | String sin longitud (VARCHAR ilimitado); asignaturas_programa.contenido y guias.contenido son Text -- inconsistencia de declaración |
| `estado` | String(20) | no | 'Vigente' | -- | {Vigente, Extinguido} | -- |

#### `asignaturas_programa`

Concreción de una asignatura en el plan de un programa (clase de asociación (Programa, Asignatura)).

| columna | tipo | nulable | default | clave | dominio | nota |
|---|---|---|---|---|---|---|
| `id` | Integer | no | -- | PK | -- | -- |
| `materia_id` | Integer | no | -- | FK -> materias.id | -- | -- |
| `asignatura_id` | Integer | sí | -- | FK -> asignaturas.id | -- | -- |
| `nombre` | String(200) | no | -- | -- | -- | -- |
| `curso` | Integer | no | -- | -- | -- | -- |
| `caracter` | String(50) | no | -- | -- | -- | -- |
| `idioma` | String(50) | no | -- | -- | -- | -- |
| `ects` | Numeric(4, 1) | no | -- | -- | -- | -- |
| `semestre_default` | Integer | no | -- | -- | -- | -- |
| `contenido` | Text | no | '' | -- | -- | semilla del temario al nacer la Guia (discussion #191) |
| `requisitos_previos` | Text | sí | -- | -- | -- | texto plano; render en vivo de la guía (sección 2) y editable por DirectorPrograma en editarAsignaturaPrograma; NULL normaliza la familia "No aplica" en el backfill; dato de la memoria: no se congela al aprobar, su edición es una corrección (#893, cierra #219; discussion #259, ítem 2 de #217) |
| `sesiones_minimas` | Integer | no | 25 | -- | 0-100 (validado en el router) | mínimo de Sesion vinculadas para enviar la Guia a revisión (regla c3, discussion #206); config editable por Admin y DirectorPrograma; la Guia lo lee en vivo (#808) |
| `estado` | String(20) | no | 'Activo' | -- | {Activo, Extinguido} | el modelo de dominio lo describe como Vigente/Extinguido; el código nace 'Activo' |

#### `sistemas_evaluacion`

Categoría de evaluación de una materia, con su rango de ponderación.

| columna | tipo | nulable | default | clave | dominio | nota |
|---|---|---|---|---|---|---|
| `id` | Integer | no | -- | PK | -- | -- |
| `materia_id` | Integer | no | -- | FK -> materias.id | -- | -- |
| `codigo` | String(20) | sí | -- | -- | -- | código de la memoria (E1...), NULL en los previos a la importación (#772) |
| `tipo` | String(50) | no | -- | -- | {Evaluación continua, Evaluación final} | -- |
| `descripcion` | String(300) | no | -- | -- | -- | -- |
| `ponderacion_minima` | Numeric(5, 2) | no | -- | -- | -- | -- |
| `ponderacion_maxima` | Numeric(5, 2) | no | -- | -- | -- | -- |

#### `metodologias_docentes`

Catálogo de metodologías docentes de un programa, con el código y la descripción de su memoria (#772).

| columna | tipo | nulable | default | clave | dominio | nota |
|---|---|---|---|---|---|---|
| `id` | Integer | no | -- | PK | -- | -- |
| `programa_id` | Integer | no | -- | FK -> programas.id | -- | -- |
| `codigo` | String(20) | no | -- | -- | -- | único por programa (UNIQUE programa_id, codigo), #772 |
| `descripcion` | String(500) | no | -- | -- | -- | -- |

#### `metodologias_materia`

Asociación (Materia, MetodologiaDocente) con descripción propia opcional.

| columna | tipo | nulable | default | clave | dominio | nota |
|---|---|---|---|---|---|---|
| `materia_id` | Integer | no | -- | PK,FK -> materias.id | -- | -- |
| `metodologia_docente_id` | Integer | no | -- | PK,FK -> metodologias_docentes.id | -- | -- |
| `descripcion_propia` | Text | no | '' | -- | -- | -- |

#### `resultados_aprendizaje`

Resultado de aprendizaje del catálogo de un programa (código + tipo + descripción).

| columna | tipo | nulable | default | clave | dominio | nota |
|---|---|---|---|---|---|---|
| `id` | Integer | no | -- | PK | -- | -- |
| `programa_id` | Integer | no | -- | FK -> programas.id | -- | -- |
| `codigo` | String(20) | no | -- | -- | -- | -- |
| `tipo` | String(50) | no | -- | -- | {Conocimientos o contenidos, Habilidades o destrezas, Competencias o capacidades, General} | -- |
| `descripcion` | String(500) | no | -- | -- | -- | -- |

#### `materias_resultados_aprendizaje`

Unión N:M Materia-ResultadoAprendizaje (reparto en cascada Programa->Materia).

| columna | tipo | nulable | default | clave | dominio | nota |
|---|---|---|---|---|---|---|
| `materia_id` | Integer | no | -- | PK,FK -> materias.id | -- | -- |
| `resultado_aprendizaje_id` | Integer | no | -- | PK,FK -> resultados_aprendizaje.id | -- | -- |

#### `asignaturas_programa_metodologias_docentes`

Unión N:M AsignaturaPrograma-MetodologiaDocente.

| columna | tipo | nulable | default | clave | dominio | nota |
|---|---|---|---|---|---|---|
| `asignatura_programa_id` | Integer | no | -- | PK,FK -> asignaturas_programa.id | -- | -- |
| `metodologia_docente_id` | Integer | no | -- | PK,FK -> metodologias_docentes.id | -- | -- |

#### `asignaturas_programa_resultados_aprendizaje`

Unión N:M AsignaturaPrograma-ResultadoAprendizaje (subconjunto de las de su materia).

| columna | tipo | nulable | default | clave | dominio | nota |
|---|---|---|---|---|---|---|
| `asignatura_programa_id` | Integer | no | -- | PK,FK -> asignaturas_programa.id | -- | -- |
| `resultado_aprendizaje_id` | Integer | no | -- | PK,FK -> resultados_aprendizaje.id | -- | -- |

#### `asignaturas_programa_profesores`

Unión N:M AsignaturaPrograma-Profesor: profesorado asignado como plantilla estable.

| columna | tipo | nulable | default | clave | dominio | nota |
|---|---|---|---|---|---|---|
| `asignatura_programa_id` | Integer | no | -- | PK,FK -> asignaturas_programa.id | -- | -- |
| `profesor_id` | Integer | no | -- | PK,FK -> profesores.id | -- | -- |
| `imparte` | Boolean | no | True | -- | -- | -- |
| `es_responsable` | Boolean | no | True | -- | -- | -- |

#### `competencias`

Competencia del catálogo de un programa (código + tipo + descripción), #761.

| columna | tipo | nulable | default | clave | dominio | nota |
|---|---|---|---|---|---|---|
| `id` | Integer | no | -- | PK | -- | -- |
| `programa_id` | Integer | no | -- | FK -> programas.id | -- | -- |
| `codigo` | String(20) | no | -- | -- | -- | único por programa (UNIQUE programa_id, codigo) |
| `tipo` | String(20) | no | -- | -- | {Básica, General, Transversal, Específica} | -- |
| `descripcion` | String(2000) | no | -- | -- | -- | -- |

#### `materias_competencias`

Unión N:M Materia-Competencia (reparto en cascada Programa->Materia).

| columna | tipo | nulable | default | clave | dominio | nota |
|---|---|---|---|---|---|---|
| `materia_id` | Integer | no | -- | PK,FK -> materias.id | -- | -- |
| `competencia_id` | Integer | no | -- | PK,FK -> competencias.id | -- | -- |

#### `asignaturas_programa_competencias`

Unión N:M AsignaturaPrograma-Competencia (subconjunto de las de su materia).

| columna | tipo | nulable | default | clave | dominio | nota |
|---|---|---|---|---|---|---|
| `asignatura_programa_id` | Integer | no | -- | PK,FK -> asignaturas_programa.id | -- | -- |
| `competencia_id` | Integer | no | -- | PK,FK -> competencias.id | -- | -- |

#### `modulos`

Módulo del plan de un programa: agrupa materias (0..1 por materia), #762.

| columna | tipo | nulable | default | clave | dominio | nota |
|---|---|---|---|---|---|---|
| `id` | Integer | no | -- | PK | -- | -- |
| `programa_id` | Integer | no | -- | FK -> programas.id | -- | -- |
| `codigo` | String(20) | no | -- | -- | -- | único por programa (UNIQUE programa_id, codigo) |
| `nombre` | String(200) | no | -- | -- | -- | -- |
| `descripcion` | String(2000) | no | '' | -- | -- | -- |

#### `actividades_formativas`

| columna | tipo | nulable | default | clave | dominio | nota |
|---|---|---|---|---|---|---|
| `id` | Integer | no | -- | PK | -- | -- |
| `programa_id` | Integer | no | -- | FK -> programas.id | -- | -- |
| `codigo` | String(10) | no | -- | -- | -- | único por programa (UNIQUE programa_id, codigo), #772 |
| `nombre` | String(200) | no | -- | -- | -- | -- |

#### `actividades_formativas_materia`

| columna | tipo | nulable | default | clave | dominio | nota |
|---|---|---|---|---|---|---|
| `materia_id` | Integer | no | -- | PK,FK -> materias.id | -- | -- |
| `actividad_formativa_id` | Integer | no | -- | PK,FK -> actividades_formativas.id | -- | -- |
| `horas` | Numeric(6, 2) | no | 0 | -- | -- | -- |
| `porcentaje_presencialidad` | Numeric(5, 2) | no | 0 | -- | -- | 0-100; vive en la Materia desde #772 (antes en la AsignaturaPrograma) |

#### `actividades_formativas_asignatura_programa`

| columna | tipo | nulable | default | clave | dominio | nota |
|---|---|---|---|---|---|---|
| `asignatura_programa_id` | Integer | no | -- | PK,FK -> asignaturas_programa.id | -- | -- |
| `actividad_formativa_id` | Integer | no | -- | PK,FK -> actividades_formativas.id | -- | -- |
| `horas` | Numeric(6, 2) | no | 0 | -- | -- | -- |

#### `cursos_academicos`

| columna | tipo | nulable | default | clave | dominio | nota |
|---|---|---|---|---|---|---|
| `id` | Integer | no | -- | PK | -- | -- |
| `inicio` | Date | no | -- | -- | -- | -- |
| `fin` | Date | no | -- | -- | -- | -- |
| `estado` | String(20) | no | 'Inactivo' | -- | -- | -- |
| `universidad_id` | Integer | sí | -- | FK -> universidades.id | -- | -- |
| `semestre_activo` | Integer | sí | -- | -- | -- | -- |

### Guía docente

#### `guias`

Guía docente: clase de asociación (AsignaturaPrograma, CursoAcademico), fase de impartición.

| columna | tipo | nulable | default | clave | dominio | nota |
|---|---|---|---|---|---|---|
| `id` | Integer | no | -- | PK | -- | -- |
| `estado` | String(20) | no | 'Borrador' | -- | {Borrador, EnRevision, Aprobada, Rechazada} | -- |
| `semestre` | Integer | sí | -- | -- | -- | -- |
| `contenido` | Text | no | '' | -- | -- | apartado propio de la fase de impartición (discussion #191) |
| `plantilla_evaluacion` | String(30) | sí | -- | -- | -- | -- |
| `instrumento_extraordinario` | String(300) | sí | -- | -- | -- | -- |
| `porcentaje_recuperable` | Integer | sí | -- | -- | -- | -- |
| `programa_id` | Integer | sí | -- | -- | -- | FK lógica, sin FK física; denormalizado |
| `asignatura_programa_id` | Integer | sí | -- | FK -> asignaturas_programa.id | -- | nullable: guías sin AsignaturaPrograma (huérfanas históricas / del programa dirigido) |
| `curso_academico_id` | Integer | no | -- | FK -> cursos_academicos.id | -- | -- |
| `fecha_creacion` | DateTimeUTC | sí | (runtime) | -- | -- | -- |
| `fecha_ultima_modificacion` | DateTimeUTC | no | (runtime) | -- | -- | -- |
| `fecha_generacion_pdf` | DateTimeUTC | sí | -- | -- | -- | -- |

#### `ponderaciones_evaluacion`

Instrumento concreto de evaluación de una guía, apuntando a un SistemaEvaluacion.

| columna | tipo | nulable | default | clave | dominio | nota |
|---|---|---|---|---|---|---|
| `id` | Integer | no | -- | PK | -- | -- |
| `guia_id` | Integer | no | -- | FK -> guias.id | -- | -- |
| `sistema_evaluacion_id` | Integer | no | -- | FK -> sistemas_evaluacion.id | -- | -- |
| `descripcion` | String(200) | no | -- | -- | -- | -- |
| `ponderacion` | Numeric(5, 2) | no | -- | -- | -- | -- |
| `vinculada` | Boolean | no | False | -- | -- | False = pendiente en la lista de trabajo del cliente; True = oficial de la Guia |

#### `referencias_bibliograficas`

Entrada de bibliografía de una guía, dentro de las 4 categorías fijas.

| columna | tipo | nulable | default | clave | dominio | nota |
|---|---|---|---|---|---|---|
| `id` | Integer | no | -- | PK | -- | -- |
| `guia_id` | Integer | no | -- | FK -> guias.id | -- | -- |
| `tipo` | String(30) | no | -- | -- | {Basica, Complementaria, WebsReferencia, OtrasFuentes} | -- |
| `referencia` | String(500) | no | -- | -- | -- | -- |
| `vinculada` | Boolean | no | False | -- | -- | idem ponderaciones_evaluacion.vinculada |

#### `sesiones`

Sesión de la planificación docente de una guía (numerada, tipada).

| columna | tipo | nulable | default | clave | dominio | nota |
|---|---|---|---|---|---|---|
| `id` | Integer | no | -- | PK | -- | -- |
| `guia_id` | Integer | no | -- | FK -> guias.id | -- | -- |
| `numero` | Integer | no | -- | -- | -- | -- |
| `tipo` | String(30) | no | -- | -- | {CLASE_TEORICA, CLASE_PRACTICA, CLASE_TEORICO_PRACTICA, CLASE_LABORATORIO, EVALUACION_CONTINUA, EVALUACION_PARCIAL} | -- |
| `descripcion` | String(500) | no | -- | -- | -- | -- |
| `vinculada` | Boolean | no | False | -- | -- | idem ponderaciones_evaluacion.vinculada |

#### `historial_cambios`

Auditoría de cambios de estado y de contenido de una guía.

| columna | tipo | nulable | default | clave | dominio | nota |
|---|---|---|---|---|---|---|
| `id` | Integer | no | -- | PK | -- | -- |
| `guia_id` | Integer | no | -- | FK -> guias.id | -- | -- |
| `autor_id` | Integer | no | -- | -- | -- | FK lógica polimórfica (Profesor | DirectorPrograma | Admin); sin FK física; la tabla la dice autor_tipo |
| `autor_tipo` | String(20) | no | -- | -- | {profesor, director_programa, admin} | de qué tabla sale autor_id (#838, esquema 10); admin va con autor_id = 0 |
| `campo` | String(50) | no | -- | -- | {estado, contenido} | -- |
| `valor_anterior` | String(50) | no | -- | -- | -- | resumen del valor; completo en las correcciones del contrato (campo correccion_contrato, #893): SQLite no impone la longitud |
| `valor_nuevo` | String(50) | no | -- | -- | -- | resumen del valor; completo en las correcciones del contrato (campo correccion_contrato, #893): SQLite no impone la longitud |
| `comentario` | String(200) | sí | -- | -- | -- | -- |
| `fecha` | DateTimeUTC | no | (runtime) | -- | -- | -- |

#### `guias_profesores`

Unión N:M Guia-Profesor: profesorado de esa guía ese curso con sus papeles (copia de la asignación al nacer, re-derivada al aprobar).

| columna | tipo | nulable | default | clave | dominio | nota |
|---|---|---|---|---|---|---|
| `guia_id` | Integer | no | -- | PK,FK -> guias.id | -- | -- |
| `profesor_id` | Integer | no | -- | PK,FK -> profesores.id | -- | -- |
| `imparte` | Boolean | no | True | -- | -- | -- |
| `es_responsable` | Boolean | no | True | -- | -- | -- |

#### `solicitudes_reapertura`

Solicitud del profesorado para que el DirectorPrograma revoque la aprobación de una guía, y su respuesta (#894).

| columna | tipo | nulable | default | clave | dominio | nota |
|---|---|---|---|---|---|---|
| `id` | Integer | no | -- | PK | -- | -- |
| `guia_id` | Integer | no | -- | FK -> guias.id | -- | -- |
| `profesor_id` | Integer | no | -- | FK -> profesores.id | -- | -- |
| `motivo` | String(200) | no | -- | -- | -- | -- |
| `estado` | String(20) | no | 'Pendiente' | -- | {Pendiente, Aceptada, Denegada, CerradaPorRevocacion} | una sola Pendiente por guía (lo impone el router, #894) |
| `fecha_solicitud` | DateTimeUTC | no | (runtime) | -- | -- | -- |
| `director_programa_id` | Integer | sí | -- | FK -> directores_programa.id | -- | quien la acepta, la deniega o revoca la guía; NULL mientras está Pendiente |
| `comentario_respuesta` | String(200) | sí | -- | -- | -- | solo si Denegada (obligatorio) |
| `fecha_respuesta` | DateTimeUTC | sí | -- | -- | -- | -- |

### Personas y roles

#### `profesores`

Profesor, identificado por email (cuenta Google).

| columna | tipo | nulable | default | clave | dominio | nota |
|---|---|---|---|---|---|---|
| `id` | Integer | no | -- | PK | -- | -- |
| `email` | String(200) | no | -- | unique | -- | -- |
| `nombre` | String(200) | sí | -- | -- | -- | nullable a nivel de columna (filas de seed antiguas); crearProfesor/editarProfesor lo exigen vía Pydantic |
| `universidad_id` | Integer | sí | -- | FK -> universidades.id | -- | -- |

#### `directores_programa`

Director de programa, identificado por email.

| columna | tipo | nulable | default | clave | dominio | nota |
|---|---|---|---|---|---|---|
| `id` | Integer | no | -- | PK | -- | -- |
| `email` | String(200) | no | -- | unique | -- | denormalizado: no reproduce DirectorPrograma -|> Profesor como herencia |

#### `programas_directores_programa`

Unión N:M Programa-DirectorPrograma (un programa puede tener varios directores).

| columna | tipo | nulable | default | clave | dominio | nota |
|---|---|---|---|---|---|---|
| `programa_id` | Integer | no | -- | PK,FK -> programas.id | -- | -- |
| `director_programa_id` | Integer | no | -- | PK,FK -> directores_programa.id | -- | -- |

#### `perfiles_profesor_curso`

| columna | tipo | nulable | default | clave | dominio | nota |
|---|---|---|---|---|---|---|
| `id` | Integer | no | -- | PK | -- | -- |
| `profesor_id` | Integer | no | -- | FK -> profesores.id | -- | -- |
| `curso_academico_id` | Integer | no | -- | FK -> cursos_academicos.id | -- | -- |
| `validado` | Boolean | no | False | -- | -- | -- |
| `orcid` | String(19) | sí | -- | -- | -- | -- |
| `enlace_cvn` | String(300) | sí | -- | -- | -- | -- |
| `enlace_foto` | String(300) | sí | -- | -- | -- | -- |
| `enlace_scholar` | String(300) | sí | -- | -- | -- | -- |
| `es_doctor` | Boolean | no | False | -- | -- | -- |
| `universidad_doctorado` | String(200) | sí | -- | -- | -- | -- |
| `anio_doctorado` | Integer | sí | -- | -- | -- | -- |
| `programa_doctorado` | String(200) | sí | -- | -- | -- | -- |
| `mencion_internacional` | Boolean | no | False | -- | -- | -- |
| `nivel_acreditacion_siiu` | Integer | sí | -- | -- | -- | -- |
| `organismo_acreditador` | String(10) | sí | -- | -- | -- | -- |
| `organismo_acreditador_otro` | String(200) | sí | -- | -- | -- | -- |
| `num_sexenios` | Integer | no | 0 | -- | -- | -- |
| `anio_ultimo_sexenio` | Integer | sí | -- | -- | -- | -- |
| `tramitando_sexenio` | Boolean | no | False | -- | -- | -- |
| `num_quinquenios` | Integer | no | 0 | -- | -- | -- |
| `anio_ultimo_quinquenio` | Integer | sí | -- | -- | -- | -- |
| `biografia` | String(2000) | sí | -- | -- | -- | -- |
| `anios_experiencia_docente` | Integer | sí | -- | -- | -- | -- |
| `anios_experiencia_docente_virtual` | Integer | sí | -- | -- | -- | -- |
| `anios_experiencia_profesional` | Integer | sí | -- | -- | -- | -- |
| `anios_experiencia_investigadora` | Integer | sí | -- | -- | -- | -- |

#### `registros_acceso`

Intento de login de Profesor/DirectorPrograma (con éxito o rechazado); Admin no se registra (#820).

| columna | tipo | nulable | default | clave | dominio | nota |
|---|---|---|---|---|---|---|
| `id` | Integer | no | -- | PK | -- | -- |
| `email` | String(200) | no | -- | -- | -- | email de la cuenta Google tal como llega; sin FK: un rechazo no_autorizado es un email que no está en profesores ni directores_programa |
| `exitoso` | Boolean | no | -- | -- | -- | -- |
| `motivo_rechazo` | String(30) | sí | -- | -- | {fuera_de_dominio, no_autorizado, universidad_incorrecta, universidad_no_resuelta} | solo si exitoso = False |
| `fecha` | DateTimeUTC | no | (runtime) | -- | -- | -- |

<!-- END GENERADO -->

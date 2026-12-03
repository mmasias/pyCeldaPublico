<div align=right>

<sub>[Modelo del dominio](/RUP/00-modelo-del-dominio/README.md) / [Actores y casos de uso](/RUP/01-requisitos/01-actores-casos-uso/README.md) / [**Detalle**](/RUP/01-requisitos/03-detalle-casos-uso/README.md) / [Análisis](/RUP/02-analisis/casos-uso/previsualizarGuia/README.md) / [Diseño](/RUP/03-diseño/casos-uso/previsualizarGuia/README.md) / [Mockups navegables](/docs/PROPUESTA_WIREFRAME/README.md)</sub><br><sub>Subconjunto público de [pyCelda](https://github.com/mmasias/pyCelda) -- incluye modelo de dominio, requisitos, análisis y diseño completos; desarrollo solo para 5 casos de uso elegidos como ejemplo. Sin dashboard de seguimiento.</sub>

</div>

# pyCelda > previsualizarGuia()

> |[🏠️](/README.md)|[DdC](/images/RUP/01-requisitos/01-actores-casos-uso/diagramaContextoProfesor.svg)|**Detalle**|[Análisis](/RUP/02-analisis/casos-uso/previsualizarGuia/README.md)|[Diseño](/RUP/03-diseño/casos-uso/previsualizarGuia/README.md)|Desarrollo|Pruebas|
> |-|-|-|-|-|-|-|

<div align=center>

|![](/images/RUP/01-requisitos/03-detalle-casos-uso/previsualizarGuia/especificacion.svg)|
|-|
|<div align=right><sup>Código fuente: [especificacion.puml](especificacion.puml)</sup></div>|

</div>

<div align=center>

|Borrador (con aviso)|Aprobada (sin aviso)|
|:-:|:-:|
|![](/images/RUP/01-requisitos/03-detalle-casos-uso/previsualizarGuia/wireframe-borrador.svg)|![](/images/RUP/01-requisitos/03-detalle-casos-uso/previsualizarGuia/wireframe-aprobada.svg)|
|||<div align=right><sup>Código fuente: [wireframes.puml](wireframes.puml)</sup></div>|

</div>

## Información del caso de uso

<div align=center>

|Atributo|Valor|
|-|-|
|**Actor**|`Profesor` (heredado por `DirectorPrograma`) y `Admin`|
|**Objetivo**|Ver la `Guia` renderizada con el formato de la guía docente oficial, en cualquier estado, como previsualización|
|**Tipo**|Primario, esencial|
|**Nivel**|Objetivo de usuario|

</div>

Nace del v1 del render real de la guía docente (discussion [#218](https://github.com/mmasias/pyCelda/discussions/218), pregunta P4). [`descargarGuiaPDF()`](../descargarGuiaPDF/README.md) sirve el PDF oficial, y solo cuando `fechaGeneracionPDF` tiene valor (guía `Aprobada` con `generarGuiasPDF()` ya ejecutado). `previsualizarGuia()` sirve la **misma guía renderizada con la misma plantilla**, pero como página HTML de solo lectura y en **cualquier estado** -- un `Profesor` quiere ver cómo va quedando su `Borrador`, un `DirectorPrograma` quiere revisar una `EnRevision` antes de aprobar. Si la `Guia` no está `Aprobada`, el sistema presenta un aviso de borrador no oficial.

**`previsualizarGuia`, verbo nuevo del catálogo**: no estaba en la lista de "Nomenclatura" de [`01-actores-casos-uso`](/RUP/01-requisitos/01-actores-casos-uso/README.md), se formaliza ahí como verbo propio -- mismo criterio con el que `selecciona` entró como cuarto verbo de Actor cuando la práctica destapó una distinción real (aquí: render de solo lectura de un artefacto compuesto, sin persistencia, disponible antes de la aprobación -- ni `abrir` una pantalla de gestión, ni `descargar` el artefacto oficial). El sustantivo es `Guia`, entidad del modelo, no "guía docente" -- el matiz "documento institucional renderizado" vive en la prosa, igual que el sufijo `PDF` de `descargarGuiaPDF()`.

**Self-loop de `GUIA_ABIERTO`, sin `<<choice>>`**: disponible en todos los estados de la `Guia` (`Borrador`, `EnRevision`, `Aprobada`, `Rechazada`), así que no hay bifurcación de validación que modelar. El aviso de borrador no oficial es presentación condicional dentro de la rama verde -- el documento se renderiza entero igual, solo se le añade la banda de aviso; no es una rama roja (no hay fallo de precondición). Sin persistencia, sin `HistorialCambio`.

**Actor y autorización**: `Profesor` (autor de la asignatura), `DirectorPrograma` (que dirige el programa de la guía) y `Admin` (cualquier guía, para monitorear la beta) -- **404 uniforme**. La discussion [#218](https://github.com/mmasias/pyCelda/discussions/218) P3 fijó el modelo de autorización como "el mismo que `descargarGuiaPDF()` (`Profesor` / `DirectorPrograma` / `Admin`, 404 uniforme)"; el v1 dejó a `Admin` **diferido** (§3, opción a) por una razón puramente técnica -- la auth de `Admin` no existía todavía en `routers/guia.py`. La construyó [#238](https://github.com/mmasias/pyCelda/issues/238) para `descargarGuiaPDF()` (cerrando la deriva [#220](https://github.com/mmasias/pyCelda/issues/220)); el issue [#262](https://github.com/mmasias/pyCelda/issues/262) aplica el mismo gate a `previsualizarGuia()` -- gemelo del #220. El portal público de guías para alumnos sigue siendo backlog aparte (D1), no este CU.

Wireframe con datos de ejemplo (GII, Programación I, profesorado ficticio). La pantalla **con aviso** muestra una guía `EnRevision` (la banda de aviso aplica); la pantalla **Aprobada** ilustra la ausencia del aviso. Los bloques de resultados de aprendizaje, metodologías y bibliografía se dejan esquemáticos en el mockup (la maqueta real es trabajo de la plantilla, no del wireframe). La cabecera es logo + "GUÍA DOCENTE 2026-2027", como las guías actuales. El año sale de una **constante de config** (`Settings.curso_academico_vigente`, env var `CURSO_ACADEMICO_VIGENTE`, default `"2026-2027"`) porque el backend del v1 no modela `CursoAcademico` -- issue [#222](https://github.com/mmasias/pyCelda/issues/222) para sustituirla cuando se modele.

**Profesorado: lee la copia congelada, igual que el PDF (issue [#254](https://github.com/mmasias/pyCelda/issues/254))**: la previsualización comparte `_contexto()` con `descargarGuiaPDF()`, así que la sección 1 renderiza `Guia -- Profesor` (la copia de la última aprobación), no la plantilla en vivo -- sin ramas por estado. Para una `Guia` que nunca se aprobó la copia está vacía y la fila `DOCENTE` sale "No aplica": aceptable, esa guía nunca fue oficial y la banda de aviso ya deja claro que es un borrador. Las vistas de gestión (`abrirGuia()`) sí muestran el profesorado en vivo; la previsualización, no, porque enseña "cómo quedará el documento oficial".

**Requisitos previos como dato real (v4, discussion [#259](https://github.com/mmasias/pyCelda/discussions/259))**: la plantilla compartida con [`descargarGuiaPDF()`](../descargarGuiaPDF/README.md) deja de rendir el literal `_REQUISITOS_PREVIOS_AQUI_` en la sección 2 y lee `AsignaturaPrograma.requisitosPrevios` (atributo de texto plano nuevo) **en vivo**, igual que los RA -- "No aplica" si está vacío o nulo. Ítem 2 del backlog de #217. Que editar el campo altere guías `Aprobada` es deliberado, igual que con los RA: decidido en [#893](https://github.com/mmasias/pyCelda/issues/893) (cierra [#219](https://github.com/mmasias/pyCelda/issues/219)), es un dato de la memoria y su edición es una corrección, con aviso previo y fila de historial en las aprobadas.

**Párrafo institucional fijo entre secciones 4 y 5 (issue [#270](https://github.com/mmasias/pyCelda/issues/270))**: cláusula formal idéntica para todas las guías (trazabilidad de la autoría, mínimo del 10 % de horas lectivas a actividades evaluables con evidencias). Aparece igual en la vista HTML de este CU y en el PDF de [`descargarGuiaPDF()`](../descargarGuiaPDF/README.md). Boilerplate, no un flag por-guía.

**Control de saltos de página del PDF (v5, issue [#268](https://github.com/mmasias/pyCelda/issues/268))**: los `<thead>` nuevos en las tablas de secciones 4 y 5 de la plantilla compartida y las reglas `break-*` / `@page` son **paged media** -- **no afectan a esta vista HTML** (no paginada). El único cambio que sí llega aquí es estructural (dos `<tr><th>` sueltos pasan a `<thead>`), invisible en el flujo continuo.

**Maquetación al formulario oficial (v2, discussion [#224](https://github.com/mmasias/pyCelda/discussions/224))**: la plantilla compartida con [`descargarGuiaPDF()`](../descargarGuiaPDF/README.md) se alinea al formulario oficial en blanco `docs/PROPUESTA_PLANTILLA/Plantilla-GuiaDocente.pdf`. La vista HTML de este caso de uso **no es paginada**: no lleva cabecera repetida ni numeración de página (paged media, solo del PDF de `descargarGuiaPDF()`). Cuando la `Guia` no está `Aprobada`, el HTML lleva la banda de aviso roja al principio del documento y también la marca de agua diagonal "BORRADOR - NO OFICIAL", fija en el centro de la ventana. Que un `Ctrl+P` del navegador sobre esta vista se parezca o no al PDF de WeasyPrint es mejor esfuerzo, no un objetivo de v2 (cerrado con Manuel en #224).

## Notas de diseño y trazabilidad

- Procedencia de los datos del documento: el temario sale de `Guia.contenido` (propio de la Guía); los resultados de aprendizaje, un bloque único leído en vivo de `AsignaturaPrograma.resultados_aprendizaje`; las metodologías docentes, de `AsignaturaPrograma.metodologias_docentes`; la bibliografía, de las `Guia.referencias` vinculadas, agrupadas por tipo y, dentro de cada tipo, en orden alfabético (issue [#876](https://github.com/mmasias/pyCelda/issues/876), misma regla que la ficha de la guía: ver [`abrirReferenciasBibliograficas()`](../abrirReferenciasBibliograficas/README.md#notas-de-diseño-y-trazabilidad)).

- Apartado 5, sistema de evaluación (issues [#610](https://github.com/mmasias/pyCelda/issues/610), [#791](https://github.com/mmasias/pyCelda/issues/791)): se compone del texto de convocatorias de la Guía (`Guia.texto_convocatorias`: la plantilla aplicada con el instrumento y el porcentaje de la convocatoria extraordinaria, "pendiente de concretar" si faltan), partido por el marcador `[TABLA]` -- la parte anterior se pinta antes de la tabla de ponderaciones y la posterior después --, y termina siempre con un párrafo fijo "RÉGIMEN DE USO DE INTELIGENCIA ARTIFICIAL EN LAS ACTIVIDADES DE EVALUACIÓN", idéntico para toda Guía, sin dato por-guía. La plantilla y sus campos se eligen en [`editarTextoSistemaEvaluacion()`](../editarTextoSistemaEvaluacion/README.md); los hereda cada curso al activarse ([`activarCursoAcademico()`](../activarCursoAcademico/README.md)).
- Logo, nombre y textos institucionales por Universidad (#910): mismo render que [`descargarGuiaPDF()`](../descargarGuiaPDF/README.md) -- logo, texto alternativo, cláusula del 10 %, régimen de uso de IA y plantillas de convocatoria son de la Universidad de la guía; el régimen de IA vacío no se pinta.

- Regla de presentación: "[ logo Universidad Europea del Atlántico ]" es un placeholder de dibujo (Salt no inserta imágenes); en la pantalla real es el logotipo de la Universidad. En la variante Aprobada el documento es el mismo que en la no oficial, sin la banda de aviso (la Guía está Aprobada).

- Wireframe alineado con la pantalla construida (#857): la previsualización se abre en una pestaña nueva del navegador, así que no tiene botón "Volver a la guía" (se cierra la pestaña); retirado de las dos variantes. Banda de aviso con su texto completo ("... El documento oficial es el PDF que se genera cuando la guía está Aprobada."), que muestra el estado con su nombre interno (`EnRevision`); marca de agua "BORRADOR - NO OFICIAL" (en cursiva en el dibujo: en pantalla es diagonal, grande y tenue); secciones numeradas como en la plantilla (1. Datos generales, con las filas ASIGNATURA, TITULACIÓN, CENTRO, CARÁCTER, ECTS, CURSO, SEMESTRE, IDIOMA, DOCENTE y EMAIL; 2. Datos específicos, con requisitos previos y contenidos; 3 a 6); tabla de evaluación con columnas "Actividades de evaluación" y "Ponderación", agrupada por sistema. Se retira el marcador `ACTIVIDADES_FORMATIVAS_AQUI` y los datos de una persona real; los "..." marcan lo que no se dibuja.

## Referencias

- [Diagrama de contexto de Profesor](/RUP/01-requisitos/01-actores-casos-uso/diagramaContextoProfesor.puml) -- `GUIA_ABIERTO --> GUIA_ABIERTO : previsualizarGuia()`
- [Diagrama de contexto de DirectorPrograma](/RUP/01-requisitos/01-actores-casos-uso/diagramaContextoDirectorPrograma.puml) -- misma transición, heredada de `Profesor`
- [actoresCasosUsoProfesor.puml](/RUP/01-requisitos/01-actores-casos-uso/actoresCasosUsoProfesor.puml) -- catalogado en el paquete de salida de la guía, junto a `descargarGuiaPDF()`
- [`descargarGuiaPDF()`](../descargarGuiaPDF/README.md) -- misma plantilla, salida PDF oficial (solo `Aprobada` con PDF generado)
- [`generarGuiasPDF()`](../generarGuiasPDF/README.md) -- caso de uso de `Admin` que produce `fechaGeneracionPDF`, sin relación con esta previsualización
- [Modelo del dominio](/RUP/00-modelo-del-dominio/README.md) -- `Guia`, cascada `AsignaturaPrograma`/`Materia`/`Programa`/`Facultad`, `ResultadoAprendizaje` leído en vivo; `Guia -- Profesor` (copia congelada, issue #254)
- [Issue #254](https://github.com/mmasias/pyCelda/issues/254) / [discussion #255](https://github.com/mmasias/pyCelda/discussions/255) -- el profesorado de la previsualización lee la copia, no la plantilla en vivo
- [Discussion #217](https://github.com/mmasias/pyCelda/discussions/217) / [#218](https://github.com/mmasias/pyCelda/discussions/218) -- plantilla oficial de guía docente y motor de render del v1
- [Discussion #224](https://github.com/mmasias/pyCelda/discussions/224) -- v2: maquetación al formulario oficial en blanco; divergencia HTML (no paginada, banda roja) / PDF (paginado, marca de agua)
- [Discussion #227](https://github.com/mmasias/pyCelda/discussions/227) -- v3: la tabla de actividades formativas (sección 4, compartida con [`descargarGuiaPDF()`](../descargarGuiaPDF/README.md)) pasa de blanco a datos reales de `(AsignaturaPrograma, ActividadFormativa)`; desde el issue [#772](https://github.com/mmasias/pyCelda/issues/772), horas de la `AsignaturaPrograma` y presencialidad de la `Materia`
- [Discussion #259](https://github.com/mmasias/pyCelda/discussions/259) -- v4: `AsignaturaPrograma.requisitosPrevios` (texto plano en vivo) sustituye el marcador de la sección 2 (ítem 2 de #217)
- [Issue #268](https://github.com/mmasias/pyCelda/issues/268) -- v5: control de saltos de página del PDF (paged media, sin efecto en esta vista salvo `<thead>` estructural)

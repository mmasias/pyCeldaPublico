<div align=right>

<sub>[Modelo del dominio](/RUP/00-modelo-del-dominio/README.md) / [Actores y casos de uso](/RUP/01-requisitos/01-actores-casos-uso/README.md) / [Detalle](/RUP/01-requisitos/03-detalle-casos-uso/README.md) / [Análisis](/RUP/02-analisis/README.md) / **Diseño**</sub><br><sub>Subconjunto público de [pyCelda](https://github.com/mmasias/pyCelda) -- incluye modelo de dominio, requisitos, análisis y diseño completos; desarrollo solo para 5 casos de uso elegidos como ejemplo. Sin dashboard de seguimiento.</sub>

</div>

# pyCelda > importarContenidoDeGuiaHermana() > Diseño

> |[🏠️](/README.md)|[DdC](/images/RUP/01-requisitos/01-actores-casos-uso/diagramaContextoProfesor.svg)|[Detalle](/RUP/01-requisitos/03-detalle-casos-uso/importarContenidoDeGuiaHermana/README.md)|[Análisis](/RUP/02-analisis/casos-uso/importarContenidoDeGuiaHermana/README.md)|**Diseño**|Desarrollo|Pruebas|
> |-|-|-|-|-|-|-|

## Información del artefacto

- **Proyecto**: pyCelda
- **Fase RUP**: Elaboración
- **Disciplina**: Diseño
- **Versión**: 1.0
- **Fecha**: 2026-10-03
- **Autor**: Claude Sonnet 5.5 (vía Claude Code)

## Propósito

Bajada a diseño de [`importarContenidoDeGuiaHermana()`](/RUP/02-analisis/casos-uso/importarContenidoDeGuiaHermana/README.md) (issue [#409](https://github.com/mmasias/pyCelda/issues/409)): reutiliza **al completo** la infraestructura de [`importarBibliografiaDeGuiaHermana()`](/RUP/03-diseño/casos-uso/importarBibliografiaDeGuiaHermana/README.md) (issue [#184](https://github.com/mmasias/pyCelda/issues/184)) -- mismo router (`routers/importar_guia_hermana.py`), mismo `GET /api/v1/guias/{guia_id}/importables`, mismos helpers de autorización y de revalidación del origen, mismo schema de entrada -- y añade **un único endpoint**: `POST /api/v1/guias/{guia_id}/importar-contenido`. A diferencia de sus gemelos, no hay colección que reemplazar: el `contenido` es un campo escalar de la `Guia`, así que no interviene ningún repositorio de colección. Sin capa Service (discussion [#58](https://github.com/mmasias/pyCelda/discussions/58)): la función del router coordina repositorios y el Fat Model `Guia`.

## Diagrama de secuencia de diseño

<div align=center>

|![](/images/RUP/03-diseño/casos-uso/importarContenidoDeGuiaHermana/secuencia.svg)|
|-|
|<div align=right><sup>Código fuente: [secuencia.puml](secuencia.puml)</sup></div>|

</div>

## Endpoints

| Método | Ruta | Cuerpo | Respuesta | Autorización |
|-|-|-|-|-|
| `GET` | `/api/v1/guias/{guia_id}/importables` | -- | `list[GuiaHermanaImportableResponse]` | `get_current_profesor_id` + `esta_asignado(destino.asignatura_programa_id, profesor_id)` -- reutilizado, ver [`importarBibliografiaDeGuiaHermana()`](/RUP/03-diseño/casos-uso/importarBibliografiaDeGuiaHermana/README.md) |
| `POST` | `/api/v1/guias/{guia_id}/importar-contenido` | `{origen_guia_id: int}` | `GuiaResponse` | ídem + revalidación de que `origen_guia_id` pertenece al conjunto de guías importables de hermanas del curso activo (`Aprobada`, o `EnRevision` que el profesor también imparte; issue [#740](https://github.com/mmasias/pyCelda/issues/740)) |

Sin schema nuevo: se reutilizan `ImportarDeGuiaHermanaRequest` y `GuiaResponse`.

## Participantes

- **Vista (React)**: `ImportarContenidoDeGuiaHermanaView` -- **sin fichero ni ruta propios**: es un control inline en `AbrirGuia.tsx` (select de origen + botón "Importar contenido" tras el campo de texto de Contenido), alimentado por `listarGuiasImportables(guiaId)`; cada opción lleva el estado del origen con su fecha vía `textoEstadoHermana()` (`frontend/src/guiaHermana.ts`). `importarContenido()` llama a `importarContenidoDeGuiaHermana(guiaId, origenGuiaId)` y asigna `respuesta.contenido` al estado local del campo de texto. No se ofrece en modo revisión ni si `listarGuiasImportables` no devuelve nada o falla (se trata como "sin importables").
- **API**: `routers/importar_guia_hermana.py::importar_contenido(guia_id, datos)` -- función suelta. Helpers compartidos: `_guia_destino_o_404()`, `_guias_hermanas_importables()`, `_origen_o_404()`, `_identificador_origen()`, y el propio de este caso de uso, `_resumen_contenido()`.
- **Repositorios** (reutilizados de la familia #184, sin cambio): `AsignaturaProgramaRepository.esta_asignado()` (también para filtrar orígenes `EnRevision`) / `.listar_hermanas()`; `GuiaRepository.listar_importables_de_asignaturas_programa(ids, curso_academico_id)`; `CursoAcademicoRepository.activo(universidad_id)`.
- **Modelo**:
  - `Guia.actualizar_contenido(contenido)` -- ya existente (lo usa también `guardarBorradorGuia()`); devuelve el valor anterior si el texto cambió, `None` si llega igual.
  - `Guia.confirmar_guardado()` -- reutilizado sin cambios: `fecha_ultima_modificacion = now()`, sin cambio de estado. `Guia.motivo_solo_lectura(como_director=False)` -- decide si el destino admite la escritura del `Profesor` (ver "Guía destino congelada" abajo).
  - `HistorialCambio.registrar(campo="contenido", ...)` -- una fila, **solo si hubo cambio**; `valor_anterior`/`valor_nuevo` = resumen corto del temario, `comentario = "contenido importado desde {programa} / {codigo}"`.

## Decisiones de diseño

- **Un solo commit por importación**, igual que bibliografía/planificación: el handler confirma una vez al final, tras `actualizar_contenido()` + `HistorialCambio` + `confirmar_guardado()`. Si algo falla, rollback completo.
- **Una fila de `HistorialCambio` solo si el contenido cambió**: `actualizar_contenido()` devuelve el valor anterior únicamente si el texto es distinto; importar un temario idéntico no genera fila ("no-op sin fila") -- el historial arranca con la primera acción humana real.
- **`confirmar_guardado()` se ejecuta siempre, haya o no cambio de contenido**: está fuera del `if` del Router, así que importar un temario idéntico actualiza igualmente `fecha_ultima_modificacion`, aunque no quede fila de auditoría (no cambia el estado: el destino solo puede estar en `Borrador` o `Rechazada`). Es el comportamiento implementado; documentado aquí para que no cambie en silencio.
- **`campo="contenido"` compartido con la edición manual**: no suma etiqueta nueva a la Auditoría de [`consultarHistorialCambios()`](/RUP/03-diseño/casos-uso/consultarHistorialCambios/README.md); a diferencia de `"bibliografia"`/`"planificacion_docente"`, que sí son campos propios de sus importaciones.
- **Resumen corto en `valor_anterior`/`valor_nuevo`**: el temario es texto largo y esas columnas son `String(50)`; `_resumen_contenido()` colapsa los espacios y trunca a 47 caracteres + `"..."`. El detalle completo del cambio no vive en la auditoría, vive en `Guia.contenido`. (`_resumen_contenido()` duplica la de `guia.py` -- es privada de ese módulo, no se importa cruzada.)
- **Revalidación server-side del origen y 404 uniforme**: el `origen_guia_id` del cliente nunca se confía; `_origen_o_404()` recalcula el conjunto de guías importables de hermanas **del curso activo** (`Aprobada`, o `EnRevision` que el profesor también imparte, issue #740) y comprueba pertenencia -- mismo `"Guia no encontrada"` si el `Profesor` no imparte la guía destino que si el origen no es una hermana importable válida. Sin selector de curso (issue [#443](https://github.com/mmasias/pyCelda/issues/443)): importar es una escritura, el abanico de orígenes es deliberadamente estrecho.
- **Reemplazo total, no fusión**: el `contenido` del destino se sustituye por completo por el del origen; la copia es de valor (texto), no un enlace -- editar, rechazar o revocar luego el origen no afecta al destino.
- **Guía destino congelada** (issue [#892](https://github.com/mmasias/pyCelda/issues/892)): `_guia_destino_o_404()` comprueba que el `Profesor` imparte la guía (`404` uniforme si no) y después llama a `exigir_guia_editable(guia, como_director=False)`, que traduce `Guia.motivo_solo_lectura()` a `409`: destino `EnRevision` o `Aprobada` (congelada para el `Profesor`) o de un curso académico inactivo. El rechazo llega antes de tocar nada; sobre `Borrador`/`Rechazada` la importación no cambia el estado. El endpoint es solo de `Profesor` (`get_current_profesor_id`): el `DirectorPrograma` no importa, ni como corrección excepcional. Lo fijan `test_importar_de_guia_hermana.py::test_importar_a_guia_en_revision_o_aprobada_da_409` y `test_importar_a_guia_de_curso_inactivo_da_409`, parametrizados por las tres importaciones de guía hermana. *Hasta el 2026-11-29*: no había gate de estado en el destino; importar sobre una `EnRevision` cambiaba el contenido sin cambiar el estado y sobre una `Aprobada` la degradaba a `Borrador`.
- **Sin deuda de PDF obsoleto**: la importación nunca saca una guía de `Aprobada`, y `descargarGuiaPDF()` solo sirve guías `Aprobada` (issue #892). *Hasta el 2026-11-29* se anotaba aquí como deuda que, al degradar `Aprobada -> Borrador`, `fecha_generacion_pdf` seguía puesta.
- **Punto crítico en la Vista**: el campo de texto de Contenido vive en estado local hasta `guardarBorradorGuia()`; sin asignar `respuesta.contenido` tras importar, un guardado posterior pisaría el contenido recién importado con el valor viejo que seguía en pantalla.
- **`GuiaResponse` (escalar), no `AbrirGuiaResponse`**: el `POST` devuelve solo los campos propios de la `Guia`, con el `estado` sin cambios.

## Referencias

- [`importarContenidoDeGuiaHermana()` en Análisis](/RUP/02-analisis/casos-uso/importarContenidoDeGuiaHermana/README.md) -- diagrama de colaboración origen.
- [Especificación de Requisitos](/RUP/01-requisitos/03-detalle-casos-uso/importarContenidoDeGuiaHermana/README.md).
- [`importarBibliografiaDeGuiaHermana()` en Diseño](/RUP/03-diseño/casos-uso/importarBibliografiaDeGuiaHermana/README.md) -- plantilla: mismo router, `GET` de importables y helpers.
- [`importarPlanificacionDocenteDeGuiaHermana()` en Diseño](/RUP/03-diseño/casos-uso/importarPlanificacionDocenteDeGuiaHermana/README.md) -- el otro gemelo de la familia #184.
- [`guardarBorradorGuia()` en Diseño](/RUP/03-diseño/casos-uso/guardarBorradorGuia/README.md) -- `actualizar_contenido()` y `confirmar_guardado()` reutilizados.
- [`abrirGuia()` en Diseño](/RUP/03-diseño/casos-uso/abrirGuia/README.md) -- pantalla que aloja el control inline.
- Discussion [#58](https://github.com/mmasias/pyCelda/discussions/58) -- sin capa Service.

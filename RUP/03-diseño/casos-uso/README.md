<div align=right>

<sub>[Modelo del dominio](/RUP/00-modelo-del-dominio/README.md) / [Actores y casos de uso](/RUP/01-requisitos/01-actores-casos-uso/README.md) / [Detalle](/RUP/01-requisitos/03-detalle-casos-uso/README.md) / [Análisis](/RUP/02-analisis/README.md) / **Diseño**</sub><br><sub>Subconjunto público de [pyCelda](https://github.com/mmasias/pyCelda) -- incluye modelo de dominio, requisitos, análisis y diseño completos; desarrollo solo para 5 casos de uso elegidos como ejemplo. Sin dashboard de seguimiento.</sub>

</div>

# Casos de uso en diseño

Recuento actual (verificado contra las carpetas, issue [#662](https://github.com/mmasias/pyCelda/issues/662); 105 en el [#660](https://github.com/mmasias/pyCelda/issues/660) más 13 de la deuda cerrada en el #662): 118 carpetas con ficha, incluidas las 5 del clúster `ActividadFormativa` (`abrirActividadesFormativas()`, `abrirActividadFormativa()`, `crearActividadFormativa()`, `editarActividadFormativa()`, `eliminarActividadFormativa()`). Recuento histórico: 96 fichas: 93 de los 102 casos del catálogo más las tres primitivas de navegación (`iniciarSesion()`, `abrirPanelAdministracion()`, `abrirInicio()`), mismas que [Análisis](/RUP/02-analisis/casos-uso/README.md). Cada caso baja su `colaboracion.puml` de Análisis a un `secuencia.puml` con orden temporal explícito, Vista -> API -> Modelo -> Repositorio -> BD, sin capa Service -- ver discussion [#58](https://github.com/mmasias/pyCelda/discussions/58). Los 3 del clúster de `ActividadFormativa` (discussion [#227](https://github.com/mmasias/pyCelda/discussions/227)) y los 3 de importación/arranque entre hermanas (familia del issue [#184](https://github.com/mmasias/pyCelda/issues/184)) llegan a Diseño en el checkpoint de prosa RUP correspondiente; `consultarEstadoActividadesFormativasMateria()` quedó en 🚧 (Diseño escrito, código en el PR posterior).

## Hilo `Guia` (L7-L9)

|Caso|Estado|
|-|-|
|[`abrirGuia()`](abrirGuia/README.md)|Hecho|
|[`crearReferenciaBibliografica()`](crearReferenciaBibliografica/README.md)|Hecho|
|[`crearPonderacionEvaluacion()`](crearPonderacionEvaluacion/README.md)|Hecho|
|[`editarPonderacionEvaluacion()`](editarPonderacionEvaluacion/README.md)|Hecho|
|[`eliminarPonderacionEvaluacion()`](eliminarPonderacionEvaluacion/README.md)|Hecho -- sin endpoint de backend|
|[`eliminarReferenciaBibliografica()`](eliminarReferenciaBibliografica/README.md)|Hecho -- sin endpoint de backend|
|[`guardarBorradorGuia()`](guardarBorradorGuia/README.md)|Hecho|
|[`enviarGuiaARevision()`](enviarGuiaARevision/README.md)|Hecho|
|[`aprobarGuia()`](aprobarGuia/README.md)|Hecho|
|[`abrirPonderacionesEvaluacion()`](abrirPonderacionesEvaluacion/README.md)|Hecho|
|[`abrirPonderacionEvaluacion()`](abrirPonderacionEvaluacion/README.md)|Hecho -- sin endpoint nuevo, reutiliza el de `editarPonderacionEvaluacion()`|
|[`abrirReferenciasBibliograficas()`](abrirReferenciasBibliograficas/README.md)|Hecho|
|[`abrirReferenciaBibliografica()`](abrirReferenciaBibliografica/README.md)|Hecho|
|[`editarReferenciaBibliografica()`](editarReferenciaBibliografica/README.md)|Hecho|
|[`consultarEstadoGuias()`](consultarEstadoGuias/README.md)|Hecho|
|[`rechazarGuia()`](rechazarGuia/README.md)|Hecho|
|[`escalarGuiaAAprobada()`](escalarGuiaAAprobada/README.md)|Hecho|
|[`revocarAprobacionGuia()`](revocarAprobacionGuia/README.md)|Hecho|
|[`retirarGuiaDeRevision()`](retirarGuiaDeRevision/README.md)|Hecho|
|[`solicitarReaperturaGuia()`](solicitarReaperturaGuia/README.md)|Hecho|
|[`aceptarSolicitudReapertura()`](aceptarSolicitudReapertura/README.md)|Hecho|
|[`denegarSolicitudReapertura()`](denegarSolicitudReapertura/README.md)|Hecho|
|[`notificarGuiasActualizadas()`](notificarGuiasActualizadas/README.md)|Hecho -- sin endpoint que toque base de datos|
|[`descargarGuiaPDF()`](descargarGuiaPDF/README.md)|Hecho -- render real WeasyPrint (v1, [#218](https://github.com/mmasias/pyCelda/discussions/218))|
|[`previsualizarGuia()`](previsualizarGuia/README.md)|Hecho -- vista HTML, misma plantilla que `descargarGuiaPDF()`|

## Resto del catálogo de `DirectorPrograma` (L2-L6)

|Caso|Estado|
|-|-|
|[`abrirProgramas()`](abrirProgramas/README.md)|Hecho|
|[`abrirPrograma()`](abrirPrograma/README.md)|Hecho|
|[`abrirMaterias()`](abrirMaterias/README.md)|Hecho|
|[`abrirMateria()`](abrirMateria/README.md)|Hecho|
|[`abrirAsignaturasPrograma()`](abrirAsignaturasPrograma/README.md)|Hecho -- reutiliza `GuiaRepository.listar_del_programa()`|
|[`abrirAsignaturaPrograma()`](abrirAsignaturaPrograma/README.md)|Hecho|
|[`abrirResultadosAprendizaje()`](abrirResultadosAprendizaje/README.md)|Hecho|
|[`abrirResultadoAprendizaje()`](abrirResultadoAprendizaje/README.md)|Hecho|
|[`crearResultadoAprendizaje()`](crearResultadoAprendizaje/README.md)|Hecho|
|[`editarResultadoAprendizaje()`](editarResultadoAprendizaje/README.md)|Hecho|
|[`eliminarResultadoAprendizaje()`](eliminarResultadoAprendizaje/README.md)|Hecho|
|[`asociarMetodologiaDocenteAMateria()`](asociarMetodologiaDocenteAMateria/README.md)|Hecho|
|[`desasociarMetodologiaDocenteMateria()`](desasociarMetodologiaDocenteMateria/README.md)|Hecho|
|[`editarAsociacionMetodologiaDocenteMateria()`](editarAsociacionMetodologiaDocenteMateria/README.md)|Hecho|
|[`asociarResultadoAprendizajeAMateria()`](asociarResultadoAprendizajeAMateria/README.md)|Hecho|
|[`desasociarResultadoAprendizajeAMateria()`](desasociarResultadoAprendizajeAMateria/README.md)|Hecho|
|[`asociarMetodologiaDocenteAAsignaturaPrograma()`](asociarMetodologiaDocenteAAsignaturaPrograma/README.md)|Hecho|
|[`desasociarMetodologiaDocenteAsignaturaPrograma()`](desasociarMetodologiaDocenteAsignaturaPrograma/README.md)|Hecho|
|[`asociarResultadoAprendizajeAAsignaturaPrograma()`](asociarResultadoAprendizajeAAsignaturaPrograma/README.md)|Hecho|
|[`desasociarResultadoAprendizajeAsignaturaPrograma()`](desasociarResultadoAprendizajeAsignaturaPrograma/README.md)|Hecho|
|[`editarAsignaturaPrograma()`](editarAsignaturaPrograma/README.md)|Hecho -- reutiliza `GuiaRepository.existe_alguna_de()`|
|[`editarActividadesFormativasMateria()`](editarActividadesFormativasMateria/README.md)|Diseño hecho -- `GET`/`PUT /api/v1/materias/{id}/actividades-formativas`, rejilla de un submit, `422` transaccional (clúster `ActividadFormativa`, discussion [#227](https://github.com/mmasias/pyCelda/discussions/227))|
|[`editarActividadesFormativasAsignaturaPrograma()`](editarActividadesFormativasAsignaturaPrograma/README.md)|Diseño hecho -- mismo patrón sobre `asignaturas-programa/{id}`, con `porcentaje_presencialidad` (rango 0-100)|
|[`consultarEstadoActividadesFormativasMateria()`](consultarEstadoActividadesFormativasMateria/README.md)|Diseño hecho, código 🚧 -- `GET .../actividades-formativas/validacion`, medidor blando `AfM = Σ AfAdM` en `Materia.discrepancias_actividades_formativas()`|

## Catálogo de `Admin`, autenticación y `PlanificacionDocente` (L0-L1, L10)

|Caso|Estado|
|-|-|
|[`abrirActividadesFormativas()`](abrirActividadesFormativas/README.md)|Hecho|
|[`abrirActividadFormativa()`](abrirActividadFormativa/README.md)|Hecho|
|[`abrirAsignatura()`](abrirAsignatura/README.md)|Hecho|
|[`abrirAsignaturas()`](abrirAsignaturas/README.md)|Hecho|
|[`abrirFacultad()`](abrirFacultad/README.md)|Hecho|
|[`abrirFacultades()`](abrirFacultades/README.md)|Hecho|
|[`abrirMetodologiaDocente()`](abrirMetodologiaDocente/README.md)|Hecho|
|[`abrirMetodologiasDocentes()`](abrirMetodologiasDocentes/README.md)|Hecho|
|[`abrirInicio()`](abrirInicio/README.md)|Hecho -- sin endpoint propio; compone `abrirAsignaturasPrograma()`/`abrirProgramas()` (endpoints `_opcional` -> `[]`); discussion #274; desde el issue #894, `GET /api/v1/pendientes-de-revision` para el bloque "Pendientes de tu revisión"|
|[`abrirPanelAdministracion()`](abrirPanelAdministracion/README.md)|Hecho -- sin endpoint de backend (menú resuelto en el cliente, sin fetch)|
|[`abrirPlanificacionDocente()`](abrirPlanificacionDocente/README.md)|Hecho|
|[`abrirProfesor()`](abrirProfesor/README.md)|Hecho|
|[`abrirProfesores()`](abrirProfesores/README.md)|Hecho|
|[`abrirSistemaEvaluacion()`](abrirSistemaEvaluacion/README.md)|Hecho|
|[`abrirSistemasEvaluacion()`](abrirSistemasEvaluacion/README.md)|Hecho|
|[`abrirUniversidad()`](abrirUniversidad/README.md)|Hecho|
|[`abrirUniversidades()`](abrirUniversidades/README.md)|Hecho|
|[`asignarProfesorAAsignaturaPrograma()`](asignarProfesorAAsignaturaPrograma/README.md)|Hecho|
|[`crearActividadFormativa()`](crearActividadFormativa/README.md)|Hecho|
|[`crearAsignatura()`](crearAsignatura/README.md)|Hecho|
|[`crearAsignaturaPrograma()`](crearAsignaturaPrograma/README.md)|Hecho|
|[`crearFacultad()`](crearFacultad/README.md)|Hecho|
|[`crearPrograma()`](crearPrograma/README.md)|Hecho|
|[`crearMateria()`](crearMateria/README.md)|Hecho|
|[`crearMetodologiaDocente()`](crearMetodologiaDocente/README.md)|Hecho|
|[`crearProfesor()`](crearProfesor/README.md)|Hecho|
|[`crearSesion()`](crearSesion/README.md)|Hecho|
|[`crearSistemaEvaluacion()`](crearSistemaEvaluacion/README.md)|Hecho|
|[`crearUniversidad()`](crearUniversidad/README.md)|Hecho|
|[`definirDirectorPrograma()`](definirDirectorPrograma/README.md)|Hecho|
|[`cambiarRolesProfesorAsignaturaPrograma()`](cambiarRolesProfesorAsignaturaPrograma/README.md)|Hecho|
|[`desasignarProfesorAsignaturaPrograma()`](desasignarProfesorAsignaturaPrograma/README.md)|Hecho|
|[`editarActividadFormativa()`](editarActividadFormativa/README.md)|Hecho|
|[`editarAsignatura()`](editarAsignatura/README.md)|Hecho|
|[`editarFacultad()`](editarFacultad/README.md)|Hecho|
|[`editarPrograma()`](editarPrograma/README.md)|Hecho|
|[`editarMateria()`](editarMateria/README.md)|Hecho|
|[`editarMetodologiaDocente()`](editarMetodologiaDocente/README.md)|Hecho|
|[`editarProfesor()`](editarProfesor/README.md)|Hecho|
|[`editarSesion()`](editarSesion/README.md)|Hecho|
|[`editarSistemaEvaluacion()`](editarSistemaEvaluacion/README.md)|Hecho|
|[`editarUniversidad()`](editarUniversidad/README.md)|Hecho|
|[`eliminarActividadFormativa()`](eliminarActividadFormativa/README.md)|Hecho|
|[`eliminarAsignatura()`](eliminarAsignatura/README.md)|Hecho|
|[`eliminarAsignaturaPrograma()`](eliminarAsignaturaPrograma/README.md)|Hecho|
|[`eliminarFacultad()`](eliminarFacultad/README.md)|Hecho|
|[`eliminarPrograma()`](eliminarPrograma/README.md)|Hecho|
|[`eliminarMetodologiaDocente()`](eliminarMetodologiaDocente/README.md)|Hecho|
|[`eliminarProfesor()`](eliminarProfesor/README.md)|Hecho|
|[`eliminarSesion()`](eliminarSesion/README.md)|Hecho -- sin endpoint de backend (mutación de lista de trabajo en cliente)|
|[`eliminarSistemaEvaluacion()`](eliminarSistemaEvaluacion/README.md)|Hecho|
|[`iniciarSesion()`](iniciarSesion/README.md)|Hecho -- rama Admin con endpoint separado y whitelist, sin `AdminRepository`|
|[`quitarDirectorPrograma()`](quitarDirectorPrograma/README.md)|Hecho|

## Fichas añadidas tras el último recuento

Existían como carpeta con ficha pero no figuraban en este índice (sincronizado en el issue [#658](https://github.com/mmasias/pyCelda/issues/658)).

|Caso|Estado|
|-|-|
|[`activarCursoAcademico()`](activarCursoAcademico/README.md)|Hecho|
|[`crearCursoAcademico()`](crearCursoAcademico/README.md)|Hecho|
|[`generarPlanificacionDocenteGenerica()`](generarPlanificacionDocenteGenerica/README.md)|Hecho|
|[`importarBibliografiaDeGuiaHermana()`](importarBibliografiaDeGuiaHermana/README.md)|Hecho|
|[`importarPlanificacionDocenteDeGuiaHermana()`](importarPlanificacionDocenteDeGuiaHermana/README.md)|Hecho|
|[`importarPlanificacionDocenteDesdeTexto()`](importarPlanificacionDocenteDesdeTexto/README.md)|Hecho|
|[`abrirCursoAcademico()`](abrirCursoAcademico/README.md)|Hecho|
|[`abrirCursosAcademicos()`](abrirCursosAcademicos/README.md)|Hecho|
|[`activarSemestre()`](activarSemestre/README.md)|Hecho|
|[`editarCursoAcademico()`](editarCursoAcademico/README.md)|Hecho|
|[`editarPerfilPropio()`](editarPerfilPropio/README.md)|Hecho|
|[`consultarCopiasSeguridad()`](consultarCopiasSeguridad/README.md)|Hecho|
|[`comprobarCopiasSeguridad()`](comprobarCopiasSeguridad/README.md)|Hecho|
|[`crearCopiaSeguridad()`](crearCopiaSeguridad/README.md)|Hecho|
|[`restaurarCopiaSeguridad()`](restaurarCopiaSeguridad/README.md)|Hecho|
|[`consultarHistorialCambios()`](consultarHistorialCambios/README.md)|Hecho|
|[`consultarRegistroAccesos()`](consultarRegistroAccesos/README.md)|Hecho|
|[`importarContenidoDeGuiaHermana()`](importarContenidoDeGuiaHermana/README.md)|Hecho|
|[`duplicarSesion()`](duplicarSesion/README.md)|Hecho|
|[`editarTextoSistemaEvaluacion()`](editarTextoSistemaEvaluacion/README.md)|Hecho|
|[`importarActividadesFormativasDeAsignaturaProgramaPrima()`](importarActividadesFormativasDeAsignaturaProgramaPrima/README.md)|Hecho|

## Competencia y Módulo (issues [#761](https://github.com/mmasias/pyCelda/issues/761), [#762](https://github.com/mmasias/pyCelda/issues/762))

13 fichas nuevas (recuentos de este documento sin recalcular): 9 de `Competencia`, actores `Admin` y `DirectorPrograma`; 4 de `Modulo`, solo `Admin`.

|Caso|Estado|
|-|-|
|[`abrirCompetencias()`](abrirCompetencias/README.md)|Hecho|
|[`abrirCompetencia()`](abrirCompetencia/README.md)|Hecho|
|[`crearCompetencia()`](crearCompetencia/README.md)|Hecho|
|[`editarCompetencia()`](editarCompetencia/README.md)|Hecho|
|[`eliminarCompetencia()`](eliminarCompetencia/README.md)|Hecho|
|[`asociarCompetenciaAMateria()`](asociarCompetenciaAMateria/README.md)|Hecho|
|[`desasociarCompetenciaAMateria()`](desasociarCompetenciaAMateria/README.md)|Hecho|
|[`asociarCompetenciaAAsignaturaPrograma()`](asociarCompetenciaAAsignaturaPrograma/README.md)|Hecho|
|[`desasociarCompetenciaAsignaturaPrograma()`](desasociarCompetenciaAsignaturaPrograma/README.md)|Hecho|
|[`abrirModulos()`](abrirModulos/README.md)|Hecho|
|[`crearModulo()`](crearModulo/README.md)|Hecho|
|[`editarModulo()`](editarModulo/README.md)|Hecho|
|[`eliminarModulo()`](eliminarModulo/README.md)|Hecho|

## Catálogos de `MetodologiaDocente` y `ActividadFormativa` por `Programa` (issue [#772](https://github.com/mmasias/pyCelda/issues/772))

3 fichas retiradas, ninguna nueva: 131 carpetas con ficha tras el #772 (verificado contra las carpetas). Se retiran `asociarMetodologiaDocenteAPrograma()` y `desasociarMetodologiaDocentePrograma()` (desaparece la habilitación de una metodología del catálogo de `Universidad` en el `Programa`) y `abrirMetodologiasDocentesPrograma()`, absorbido por [`abrirMetodologiasDocentes()`](abrirMetodologiasDocentes/README.md). Los CRUD de `MetodologiaDocente` y `ActividadFormativa` pasan a catálogo del `Programa`, actores `Admin` y `DirectorPrograma`. Retocadas sin caso de uso nuevo: [`crearSistemaEvaluacion()`](crearSistemaEvaluacion/README.md), [`editarSistemaEvaluacion()`](editarSistemaEvaluacion/README.md) y [`abrirSistemaEvaluacion()`](abrirSistemaEvaluacion/README.md) (`codigo`), [`abrirPrograma()`](abrirPrograma/README.md) y [`abrirMateria()`](abrirMateria/README.md) (identidad RUCT de solo lectura; en la materia, además, presencialidad y comprobación de horas frente a 25 h × ECTS).

## Retirada de `editarSemestreGuia()` (issue [#782](https://github.com/mmasias/pyCelda/issues/782))

1 ficha retirada, ninguna nueva: 130 carpetas con ficha (verificado contra las carpetas). Se retira `editarSemestreGuia()`: la `Guia` no puede cambiar de semestre: la referencia es la memoria del `Programa` (`AsignaturaPrograma.semestreDefault`), decisión de Calidad en [#743](https://github.com/mmasias/pyCelda/issues/743). Al activar un curso, cada `Guia` nueva toma el semestre de su `AsignaturaPrograma`, no el de la `Guia` anterior.

## Horas por ECTS en la asignatura y materias con optatividad (issue [#786](https://github.com/mmasias/pyCelda/issues/786))

Ninguna ficha nueva ni retirada: 130 carpetas con ficha. Retocadas sin caso de uso nuevo: [`abrirAsignaturaPrograma()`](abrirAsignaturaPrograma/README.md) y [`editarActividadesFormativasAsignaturaPrograma()`](editarActividadesFormativasAsignaturaPrograma/README.md) (comprobación informativa de las horas de la asignatura frente a 25 h × ECTS, `AsignaturaPrograma.comprobacion_horas_ects()`), [`consultarEstadoActividadesFormativasMateria()`](consultarEstadoActividadesFormativasMateria/README.md) y [`abrirMateria()`](abrirMateria/README.md) (`Materia.con_optatividad()`: con optatividad, la regla `AfM = Σ AfAdM` no se compara).

## Texto de convocatorias por plantilla (issue [#791](https://github.com/mmasias/pyCelda/issues/791))

Ninguna ficha nueva ni retirada: 130 carpetas con ficha. Rehecha: [`editarTextoSistemaEvaluacion()`](editarTextoSistemaEvaluacion/README.md) (plantilla y dos campos en lugar de texto libre; `Guia.texto_convocatorias`, esquema versión 6). Retocada: [`enviarGuiaARevision()`](enviarGuiaARevision/README.md) (regla `c4`, `Guia.bloqueo_convocatoria()`).

## Descarga de la planificación docente

1 ficha nueva: 131 carpetas con ficha. [`descargarPlanificacionDocentePDF()`](descargarPlanificacionDocentePDF/README.md): PDF propio de la planificación docente, en cualquier estado de la guía (marca de agua en `Borrador` y `Rechazada`), para `Profesor`, `DirectorPrograma` y `Admin`.

## Registro de accesos (issue [#820](https://github.com/mmasias/pyCelda/issues/820))

1 ficha nueva: 132 carpetas con ficha. [`consultarRegistroAccesos()`](consultarRegistroAccesos/README.md): bloque "Últimos accesos" de la Auditoría de `Admin`, últimos 25 intentos de inicio de sesión de `Profesor`/`DirectorPrograma`. Retocada: [`iniciarSesion()`](iniciarSesion/README.md) (registra cada intento de acceso académico; el de `Admin` no).

## Roles del profesorado (issue [#824](https://github.com/mmasias/pyCelda/issues/824))

1 ficha nueva: 133 carpetas con ficha. [`cambiarRolesProfesorAsignaturaPrograma()`](cambiarRolesProfesorAsignaturaPrograma/README.md): papel de un `Profesor` asignado a una `AsignaturaPrograma` (responsable, imparte o ambas), con la regla "al menos uno imparte". Retocadas: [`asignarProfesorAAsignaturaPrograma()`](asignarProfesorAAsignaturaPrograma/README.md) y [`desasignarProfesorAsignaturaPrograma()`](desasignarProfesorAsignaturaPrograma/README.md).

## Guía congelada para el profesor (issue [#892](https://github.com/mmasias/pyCelda/issues/892))

1 ficha nueva: 134 carpetas con ficha. [`retirarGuiaDeRevision()`](retirarGuiaDeRevision/README.md) (issue [#892](https://github.com/mmasias/pyCelda/issues/892)): el `Profesor` retira de revisión su guía `EnRevision` para volver a editarla.

## Solicitud de reapertura de una guía aprobada (issue [#894](https://github.com/mmasias/pyCelda/issues/894))

3 fichas nuevas: 137 carpetas con ficha. [`solicitarReaperturaGuia()`](solicitarReaperturaGuia/README.md) (`Profesor`), [`aceptarSolicitudReapertura()`](aceptarSolicitudReapertura/README.md) y [`denegarSolicitudReapertura()`](denegarSolicitudReapertura/README.md) (`DirectorPrograma`), sobre la entidad nueva `SolicitudReapertura`. Retocadas: [`revocarAprobacionGuia()`](revocarAprobacionGuia/README.md) (cierra la solicitud pendiente), [`abrirGuia()`](abrirGuia/README.md) y [`abrirInicio()`](abrirInicio/README.md).

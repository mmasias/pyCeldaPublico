<div align=right>

<sub>[Modelo del dominio](/RUP/00-modelo-del-dominio/README.md) / [Actores y casos de uso](/RUP/01-requisitos/01-actores-casos-uso/README.md) / [Detalle](/RUP/01-requisitos/03-detalle-casos-uso/README.md) / [**Análisis**](/RUP/02-analisis/README.md) / [Diseño](/RUP/03-diseño/README.md)</sub><br><sub>Subconjunto público de [pyCelda](https://github.com/mmasias/pyCelda) -- incluye modelo de dominio, requisitos, análisis y diseño completos; desarrollo solo para 5 casos de uso elegidos como ejemplo. Sin dashboard de seguimiento.</sub>

</div>

# Casos de uso en análisis

Recuento actual (verificado contra las carpetas, issue [#658](https://github.com/mmasias/pyCelda/issues/658), más las 5 del clúster `ActividadFormativa`, issue [#660](https://github.com/mmasias/pyCelda/issues/660), más las 11 de la deuda cerrada en el issue [#662](https://github.com/mmasias/pyCelda/issues/662): 8 de la familia `CursoAcademico` y afines, 3 de asociaciones/acciones): 118 carpetas con ficha. Lo que sigue hasta la tabla describe la construcción histórica por lotes; las 102 fichas del recuento anterior más las posteriores están en la tabla y en «Fichas añadidas tras el último recuento». Recuento histórico anterior: 99 carpetas con ficha (incluye `importarActividadesFormativasDeAsignaturaProgramaPrima()`, issue [#529](https://github.com/mmasias/pyCelda/issues/529), 1 CU del catálogo de `DirectorPrograma`); el resto de esta introducción describe la construcción original de 96 fichas: 93 de los 102 casos del catálogo más las tres primitivas de navegación (`iniciarSesion()`, `abrirPanelAdministracion()`, `abrirInicio()`, fuera del catálogo). Construidas en cinco grupos, los dos primeros por olas de fase y el resto por pipeline vertical por CU -- mismo artefacto, mismo formato. Los 3 del clúster de `ActividadFormativa` (discussion [#227](https://github.com/mmasias/pyCelda/discussions/227)) y los 3 de importación/arranque entre hermanas (familia del issue [#184](https://github.com/mmasias/pyCelda/issues/184): `importarBibliografiaDeGuiaHermana()`, `importarPlanificacionDocenteDeGuiaHermana()`, `generarPlanificacionDocenteGenerica()`) se especifican de Requisitos a Diseño en un mismo checkpoint.

Ciclo de vida completo de `Guia` (L7-L9): los 9 primeros cubren de principio a fin el ciclo de edición desde el punto de vista del `Profesor` -- abrir, crear/editar/eliminar hijos con CRUD real e inmediato, sincronizar su vinculación (como borrador o a revisión), y la aprobación del `DirectorPrograma`; ya pasaron por Diseño y Desarrollo real. Los 12 siguientes completan la entidad: el CRUD completo (listado, detalle, edición) de `PonderacionEvaluacion`/`ReferenciaBibliografica`, y el resto del ciclo de revisión del `DirectorPrograma` -- rechazar, escalar, revocar, editar semestre, notificar y descargar PDF; también cerrados hasta Desarrollo (PR [#68](https://github.com/mmasias/pyCelda/pull/68)). `previsualizarGuia()` (discussion [#218](https://github.com/mmasias/pyCelda/discussions/218)) se añade después, en la misma rebanada que el v1 del render real de `descargarGuiaPDF()`: vista HTML de la guía renderizada, comparte `RenderizadorGuiaDocente` con la salida PDF.

Importación entre `AsignaturaPrograma` hermanas (L8/L10, issue [#184](https://github.com/mmasias/pyCelda/issues/184), 2 CU): [`importarBibliografiaDeGuiaHermana()`](importarBibliografiaDeGuiaHermana/README.md) / [`importarPlanificacionDocenteDeGuiaHermana()`](importarPlanificacionDocenteDeGuiaHermana/README.md) -- actor `Profesor` de la `AsignaturaPrograma` destino, heredado por `DirectorPrograma`. Copia con reemplazo total de la colección (`ReferenciaBibliografica` / `Sesion`) de una `Guia` importable de una hermana (`Aprobada`; desde el issue [#740](https://github.com/mmasias/pyCelda/issues/740), también `EnRevision` si el `Profesor` imparte el origen), real e inmediata contra el repositorio (`reemplazarDesde`), solo sobre una guía destino en `Borrador` o `Rechazada` (en `EnRevision` o `Aprobada` está congelada para el `Profesor` y se rechaza; hasta el 2026-11-29, issue [#892](https://github.com/mmasias/pyCelda/issues/892), una destino `Aprobada` se degradaba a `Borrador`) y registrando una fila de `HistorialCambio`. `Profesor` deja de estar en 0 CU restantes -- estos dos son los primeros CU de `Profesor` fuera del hilo `Guia` original.

A partir de aquí, resto del catálogo real de `DirectorPrograma` (L2-L6): 21 casos que completan su catálogo propio -- CRUD de `ResultadoAprendizaje`, las cuatro asociaciones `MetodologiaDocente`/`ResultadoAprendizaje` con `Materia` y `AsignaturaPrograma`, `editarAsignaturaPrograma()`, y la navegación de lectura (`abrirProgramas()`, `abrirPrograma()`, `abrirMaterias()`, `abrirMateria()`, `abrirAsignaturaPrograma()`, `abrirAsignaturasPrograma()`) que reutiliza CU compartidos con `Admin` o que es exclusiva de `DirectorPrograma`. `Profesor` estuvo en 0 CU restantes hasta el issue #184 (arriba). Más el clúster de `ActividadFormativa` (discussion [#227](https://github.com/mmasias/pyCelda/discussions/227), 3 CU): `editarActividadesFormativasMateria()` / `editarActividadesFormativasAsignaturaPrograma()` (rejilla de un submit sobre las 10 filas de asociación, siempre presentes) y `consultarEstadoActividadesFormativasMateria()` (medidor blando de `AfM = Σ AfAdM`, `Materia.discrepanciasActividadesFormativas()` en el modelo).

|Caso|Patrón que representa|
|-|-|
|[`abrirGuia()`](abrirGuia/README.md)|Entrada de la sesión de edición, solo lectura: fusiona lo ya vinculado a la `Guia` con lo pendiente-sin-vincular de sus hijos. Sin `<<choice>>`|
|[`crearReferenciaBibliografica()`](crearReferenciaBibliografica/README.md)|CRUD simple sin `<<choice>>` ("el delgado"): formulario mínimo, crea real e inmediato contra `ReferenciaBibliograficaRepository`, sin tocar `Guia`, salida a `<<include>>` de edición|
|[`crearPonderacionEvaluacion()`](crearPonderacionEvaluacion/README.md)|CRUD con validación puntual: `<<choice>>` de máximo individual por `SistemaEvaluacion` (sin suma de hermanas), crea real e inmediato sin tocar `Guia`, dos salidas (éxito a `<<include>>`, fallo al listado)|
|[`editarPonderacionEvaluacion()`](editarPonderacionEvaluacion/README.md)|Misma validación de máximo puntual, sin exclusión del valor anterior (ya no hace falta, no hay suma de la que excluir): self-loop de salida en éxito y en fallo, sin `<<include>>`|
|[`eliminarPonderacionEvaluacion()`](eliminarPonderacionEvaluacion/README.md)|Confirmación sin `<<choice>>`, sin ninguna clase de Modelo: solo quita el ítem de la lista de trabajo de la sesión, sin tocar la fila ni `Guia`. Flujo numerado por tener dos caminos (confirmar/cancelar) al mismo estado de salida|
|[`eliminarReferenciaBibliografica()`](eliminarReferenciaBibliografica/README.md)|Mismo patrón que `eliminarPonderacionEvaluacion()`, sobre `ReferenciaBibliografica`|
|[`guardarBorradorGuia()`](guardarBorradorGuia/README.md)|Sincronización por diff de `PonderacionEvaluacion`/`ReferenciaBibliografica`/`Sesion`: recibe la lista completa deseada de cada colección y vincula/desvincula contra lo ya vinculado -- desvincular borra la fila (issue #93). `409` si la guía está congelada para el `Profesor` o el curso está cerrado (#892); la corrección del `DirectorPrograma` dispara su transición|
|[`enviarGuiaARevision()`](enviarGuiaARevision/README.md)|Precondición de "sin pendientes" + `<<choice>>` de rango por `SistemaEvaluacion` y suma total = 100%, contra lo ya vinculado -- sin vincular ni crear nada él mismo|
|[`aprobarGuia()`](aprobarGuia/README.md)|Ciclo de vida: transición de estado `EnRevision -> Aprobada` que la `Guia` aplica sobre su propia máquina de estados, con `HistorialCambio` y persistencia real|
|[`abrirPonderacionesEvaluacion()`](abrirPonderacionesEvaluacion/README.md)|Listado de solo lectura, misma fusión vinculado+pendiente que `abrirGuia()`, aplicada a una única colección|
|[`abrirPonderacionEvaluacion()`](abrirPonderacionEvaluacion/README.md)|Detalle de solo lectura, reutiliza `cargarPonderacionEvaluacion()` ya introducido por `editarPonderacionEvaluacion()`|
|[`abrirReferenciasBibliograficas()`](abrirReferenciasBibliograficas/README.md)|Simétrico a `abrirPonderacionesEvaluacion()`, sobre `ReferenciaBibliografica`|
|[`abrirReferenciaBibliografica()`](abrirReferenciaBibliografica/README.md)|Detalle de solo lectura, introduce `ReferenciaBibliograficaRepository.obtener()`, reutilizado después por `editarReferenciaBibliografica()`|
|[`editarReferenciaBibliografica()`](editarReferenciaBibliografica/README.md)|CRUD sin `<<choice>>` de negocio (a diferencia de `editarPonderacionEvaluacion()`): cierra la asimetría del diagrama consolidado con `ReferenciaBibliografica.actualizar()`|
|[`consultarEstadoGuias()`](consultarEstadoGuias/README.md)|Listado agregado de `Guia` por `Programa`, primer método de listado de `GuiaController`; entrada al ciclo de revisión del `DirectorPrograma`|
|[`rechazarGuia()`](rechazarGuia/README.md)|Ciclo de vida: `EnRevision -> Rechazada`, comentario opcional del actor registrado en `HistorialCambio` -- misma familia que `aprobarGuia()`|
|[`escalarGuiaAAprobada()`](escalarGuiaAAprobada/README.md)|Ciclo de vida: `{Borrador,Rechazada} -> Aprobada`, comentario fijo sin pedir nada al actor -- misma familia que `aprobarGuia()`|
|[`revocarAprobacionGuia()`](revocarAprobacionGuia/README.md)|Ciclo de vida: `Aprobada -> Borrador`, comentario opcional -- misma forma que `rechazarGuia()`|
|[`retirarGuiaDeRevision()`](retirarGuiaDeRevision/README.md)|Ciclo de vida: `EnRevision -> Borrador` a manos del `Profesor`, para volver a editar; origen comprobado por la `Guia`|
|[`solicitarReaperturaGuia()`](solicitarReaperturaGuia/README.md)|`Profesor` pide la reapertura de su `Guia` `Aprobada`: nace una `SolicitudReapertura` `Pendiente`; la `Guia` no cambia|
|[`aceptarSolicitudReapertura()`](aceptarSolicitudReapertura/README.md)|Ciclo de vida: `Aprobada -> Borrador` (es revocar) y la solicitud a `Aceptada`, comentario fijo; sin pantalla propia|
|[`denegarSolicitudReapertura()`](denegarSolicitudReapertura/README.md)|La solicitud a `Denegada` con comentario obligatorio; la `Guia` sigue `Aprobada` -- misma forma que `revocarAprobacionGuia()`|
|[`notificarGuiasActualizadas()`](notificarGuiasActualizadas/README.md)|Self-loop sin ninguna clase de Modelo: notificación al `Admin`, mecanismo de infraestructura fuera del dominio|
|[`descargarGuiaPDF()`](descargarGuiaPDF/README.md)|Único `<<choice>>` real del lote: bloquea si no hay PDF generado, salvaguarda estructural nunca disparada desde la interfaz. En la rama verde, `RenderizadorGuiaDocente` produce el PDF real (v1, [#218](https://github.com/mmasias/pyCelda/discussions/218))|
|[`previsualizarGuia()`](previsualizarGuia/README.md)|Vista de solo lectura que renderiza la `Guia` con el formato de la guía docente oficial (mismo `RenderizadorGuiaDocente` que `descargarGuiaPDF()`, salida HTML); sin `<<choice>>`, aviso de borrador no oficial si no `Aprobada`|
|[`abrirProgramas()`](abrirProgramas/README.md)|Listado de solo lectura, variante `DirectorPrograma` (filtrada a sus propios Programas) de un CU compartido con `Admin`|
|[`abrirPrograma()`](abrirPrograma/README.md)|Detalle de solo lectura, agrega la tabla de `AsignaturaPrograma` del `Programa` agrupada por `Materia`|
|[`abrirMaterias()`](abrirMaterias/README.md)|Listado de solo lectura, `DirectorPrograma` navega el CRUD de `Admin` para llegar a sus propios casos de asociación|
|[`abrirMateria()`](abrirMateria/README.md)|Detalle de solo lectura, fusiona tres colecciones asociadas: `MetodologiaDocente`, `ResultadoAprendizaje`, `AsignaturaPrograma`|
|[`asociarMetodologiaDocenteAMateria()`](asociarMetodologiaDocenteAMateria/README.md)|CRUD sin `<<choice>>`, crea la clase de asociación `MetodologiaMateria` con `descripcionPropia` vacía|
|[`desasociarMetodologiaDocenteMateria()`](desasociarMetodologiaDocenteMateria/README.md)|`<<choice>>` bloqueante por uso en `AsignaturaPrograma` de la `Materia` (primer escalón de cascada)|
|[`editarAsociacionMetodologiaDocenteMateria()`](editarAsociacionMetodologiaDocenteMateria/README.md)|CRUD sin `<<choice>>`, único campo editable: `descripcionPropia`, patrón catálogo+override|
|[`editarActividadesFormativasMateria()`](editarActividadesFormativasMateria/README.md)|Rejilla de un submit sobre las 10 filas `ActividadFormativaMateria` (siempre presentes); `<<choice>>` de validación de entrada (`horas` negativas); regla `AfM = Σ` fuera del choice|
|[`consultarEstadoActividadesFormativasMateria()`](consultarEstadoActividadesFormativasMateria/README.md)|Solo lectura, sin `<<choice>>`; medidor blando de `AfM = Σ AfAdM`, cálculo en `Materia.discrepanciasActividadesFormativas()` (Fat Model), compuesto desde `abrirMateria()`|
|[`asociarResultadoAprendizajeAMateria()`](asociarResultadoAprendizajeAMateria/README.md)|CRUD sin `<<choice>>`, agregación simple sin clase de asociación (a diferencia de `MetodologiaDocente`)|
|[`desasociarResultadoAprendizajeAMateria()`](desasociarResultadoAprendizajeAMateria/README.md)|`<<choice>>` bloqueante por uso en `AsignaturaPrograma` de la `Materia`|
|[`abrirAsignaturaPrograma()`](abrirAsignaturaPrograma/README.md)|Detalle de solo lectura, dos entradas y un único retorno, fusiona profesorado + `MetodologiaDocente` + `ResultadoAprendizaje` asociados|
|[`abrirAsignaturasPrograma()`](abrirAsignaturasPrograma/README.md)|Listado agregado exclusivo de `DirectorPrograma`, reutiliza `GuiaRepository.listarDelPrograma()` ya existente para el estado de cada fila|
|[`editarAsignaturaPrograma()`](editarAsignaturaPrograma/README.md)|CRUD sin `<<choice>>`, único caso de edición del catálogo, compartido por `DirectorPrograma` y `Admin` (#602); hallazgo de bloqueo pendiente sobre `semestreDefault`, no resuelto|
|[`asociarMetodologiaDocenteAAsignaturaPrograma()`](asociarMetodologiaDocenteAAsignaturaPrograma/README.md)|CRUD sin `<<choice>>`, segundo escalón de la cascada `MetodologiaDocente`|
|[`desasociarMetodologiaDocenteAsignaturaPrograma()`](desasociarMetodologiaDocenteAsignaturaPrograma/README.md)|Sin `<<choice>>` bloqueante (último escalón), advertencia condicional no bloqueante|
|[`asociarResultadoAprendizajeAAsignaturaPrograma()`](asociarResultadoAprendizajeAAsignaturaPrograma/README.md)|CRUD sin `<<choice>>`, segundo escalón de la cascada `ResultadoAprendizaje`|
|[`desasociarResultadoAprendizajeAsignaturaPrograma()`](desasociarResultadoAprendizajeAsignaturaPrograma/README.md)|Sin `<<choice>>` bloqueante (último escalón), advertencia condicional no bloqueante|
|[`importarActividadesFormativasDeAsignaturaProgramaPrima()`](importarActividadesFormativasDeAsignaturaProgramaPrima/README.md)|Copia con reemplazo total in place contra `ActividadFormativaAsignaturaPrograma.actualizar()`; primas por `materia_id` (`AsignaturaProgramaRepository.listarPrimas()`); `<<choice>>` de candidatas configuradas, estado vacío sin botón|
|[`editarActividadesFormativasAsignaturaPrograma()`](editarActividadesFormativasAsignaturaPrograma/README.md)|Rejilla de un submit sobre las 10 filas `ActividadFormativaAsignaturaPrograma`; `<<choice>>` de validación (`horas` negativas / `porcentajePresencialidad` fuera de 0-100); nivel que consume el render de la `Guia`|
|[`abrirResultadosAprendizaje()`](abrirResultadosAprendizaje/README.md)|Listado de solo lectura, catálogo propio del `Programa`, no institucional|
|[`abrirResultadoAprendizaje()`](abrirResultadoAprendizaje/README.md)|Detalle de solo lectura|
|[`crearResultadoAprendizaje()`](crearResultadoAprendizaje/README.md)|Sin patrón C→U, entidad demasiado minimalista para deferir campos -- pide `codigo`+`tipo`+`descripcion` de una vez|
|[`editarResultadoAprendizaje()`](editarResultadoAprendizaje/README.md)|CRUD sin `<<choice>>`, `codigo` editable (a diferencia de `MetodologiaDocente`)|
|[`eliminarResultadoAprendizaje()`](eliminarResultadoAprendizaje/README.md)|`<<choice>>` bloqueante por uso en `Materia` o `AsignaturaPrograma`, borrado físico, dos niveles de cascada en una consulta|

## Catálogo de `Admin`, autenticación y `PlanificacionDocente` (L0-L1, L10)

Los grupos tercero y cuarto: el CRUD del catálogo estructural que `Admin` gestiona (universidad/facultad/programa/materia/asignatura/metodologías/sistemas de evaluación/profesorado, dirección de programa, profesorado de `AsignaturaPrograma`), el login real (`iniciarSesion()`, Google OAuth2/OIDC sin auto-registro) y la planificación docente del `Profesor` (L10).

|Caso|Patrón que representa|
|-|-|
|[`abrirActividadesFormativas()`](abrirActividadesFormativas/README.md)|Solo lectura: listado de `ActividadFormativa` de una `Universidad` (`codigo`, `nombre`), sin `<<choice>>`|
|[`abrirActividadFormativa()`](abrirActividadFormativa/README.md)|Detalle de solo lectura de `ActividadFormativa` (`codigo`, `nombre`), sin catálogo hijo|
|[`abrirAsignatura()`](abrirAsignatura/README.md)|Detalle de solo lectura de `Asignatura` (`nombre`, `ects`, `estado`, `contenido`), sin catálogo hijo|
|[`abrirAsignaturas()`](abrirAsignaturas/README.md)|Listado plano del catálogo `Asignatura` bajo `SISTEMA_DISPONIBLE`, sin composición padre|
|[`abrirFacultad()`](abrirFacultad/README.md)|Detalle de solo lectura de `Facultad`; puerta a `abrirProgramas()` (hueco de wireframe corregido)|
|[`abrirFacultades()`](abrirFacultades/README.md)|Listado de `Facultad` de una `Universidad`; composición real, no catálogo plano|
|[`abrirMetodologiaDocente()`](abrirMetodologiaDocente/README.md)|Detalle de solo lectura de `MetodologiaDocente` (`codigo`, `descripcion`), sin catálogo hijo|
|[`abrirMetodologiasDocentes()`](abrirMetodologiasDocentes/README.md)|Listado plano del catálogo `MetodologiaDocente`, reutilizado por `Materia` y `AsignaturaPrograma`|
|[`abrirInicio()`](abrirInicio/README.md)|Primitiva de navegación: compone "Mis guías" (`<<include>>` de `abrirAsignaturasPrograma()`) y "Mis programas" (`<<include>>` de `abrirProgramas()`), sin Controlador ni Modelo propios; discussion #274|
|[`abrirPanelAdministracion()`](abrirPanelAdministracion/README.md)|Primitiva de navegación pura: menú fijo de seis enlaces, sin Controlador ni Modelo|
|[`abrirPlanificacionDocente()`](abrirPlanificacionDocente/README.md)|Listado de solo lectura de `Sesion` de la `Guia`, fusionando vinculado+pendiente, ordenado por `numero`|
|[`abrirProfesor()`](abrirProfesor/README.md)|Detalle de `Profesor` más sección "Programas que dirige" (rol resuelto por email)|
|[`abrirProfesores()`](abrirProfesores/README.md)|Listado plano del catálogo `Profesor` (top-level), reutilizado por `AsignaturaPrograma.profesorado`|
|[`abrirSistemaEvaluacion()`](abrirSistemaEvaluacion/README.md)|Detalle de solo lectura de `SistemaEvaluacion`; destino del alta de `crearSistemaEvaluacion()`|
|[`abrirSistemasEvaluacion()`](abrirSistemasEvaluacion/README.md)|Listado de `SistemaEvaluacion` de una `Materia`; composición real bajo padre|
|[`abrirUniversidad()`](abrirUniversidad/README.md)|Detalle de solo lectura de `Universidad`; puerta a `abrirFacultades()` (wireframe corregido)|
|[`abrirUniversidades()`](abrirUniversidades/README.md)|Listado completo de `Universidad`; primer nivel de la estructura curricular|
|[`asignarProfesorAAsignaturaPrograma()`](asignarProfesorAAsignaturaPrograma/README.md)|Asignación libre `AsignaturaPrograma -- Profesor`; completa `Guia.profesorado` si nació vacía|
|[`crearActividadFormativa()`](crearActividadFormativa/README.md)|CRUD `codigo`+`nombre` dentro de una `Universidad`, sin patrón C->U; salida al detalle, no `<<include>>`|
|[`crearAsignatura()`](crearAsignatura/README.md)|CRUD nombre-only con patrón C->U; `estado` nace `Vigente`, salida vía `<<include>> editarAsignatura()`|
|[`crearAsignaturaPrograma()`](crearAsignaturaPrograma/README.md)|Creación desde selectores `Materia`+`Asignatura` con herencia overrideable; nace `Guia` vacía|
|[`crearFacultad()`](crearFacultad/README.md)|CRUD nombre-only bajo composición `Universidad`; salida vía `<<include>> editarFacultad()`|
|[`crearPrograma()`](crearPrograma/README.md)|CRUD `codigo`+`nombre` obligatorios; primera escritura de `Admin` sobre `Programa`|
|[`crearMateria()`](crearMateria/README.md)|CRUD nombre-only anidado bajo `Programa`; salida vía `<<include>> editarMateria()`|
|[`crearMetodologiaDocente()`](crearMetodologiaDocente/README.md)|CRUD `codigo`+`descripcion`, sin patrón C->U; salida al detalle, no `<<include>>`|
|[`crearProfesor()`](crearProfesor/README.md)|CRUD `nombre`+`email`, único del lote sin C->U; salida al detalle|
|[`crearSesion()`](crearSesion/README.md)|CRUD `Sesion` con `numero` correlativo automático; nace pendiente-sin-vincular hasta guardar la `Guia`|
|[`crearSistemaEvaluacion()`](crearSistemaEvaluacion/README.md)|CRUD de cuatro campos bajo `Materia`, sin C->U; rango validado en Vista|
|[`crearUniversidad()`](crearUniversidad/README.md)|CRUD nombre-only, el patrón original; salida vía `<<include>> editarUniversidad()`|
|[`definirDirectorPrograma()`](definirDirectorPrograma/README.md)|Alta del rol `DirectorPrograma` sobre `Profesor`; resuelto por email, idempotente, sin `<<choice>>`|
|[`cambiarRolesProfesorAsignaturaPrograma()`](cambiarRolesProfesorAsignaturaPrograma/README.md)|Responsable / imparte de un `Profesor` asignado; regla "al menos uno imparte"; mismo efecto sobre la `Guia` activa|
|[`desasignarProfesorAsignaturaPrograma()`](desasignarProfesorAsignaturaPrograma/README.md)|Retira `Profesor` de `AsignaturaPrograma` sin bloqueo; nunca toca `Guia -- Profesor`|
|[`editarActividadFormativa()`](editarActividadFormativa/README.md)|`codigo` de solo lectura tras crear; efectivamente solo `nombre` cambia|
|[`editarAsignatura()`](editarAsignatura/README.md)|CRUD sin `<<choice>>`; `estado` fuera del formulario; destino del `<<include>>` de crear|
|[`editarFacultad()`](editarFacultad/README.md)|CRUD nombre-only, mismo patrón que `editarUniversidad()`; destino del `<<include>>` de crear|
|[`editarPrograma()`](editarPrograma/README.md)|Solo `nombre` editable; `codigo` congelado (identificador real), `estado` fuera|
|[`editarMateria()`](editarMateria/README.md)|CRUD nombre-only; la composición con `Programa` no se muta aquí|
|[`editarMetodologiaDocente()`](editarMetodologiaDocente/README.md)|`codigo` de solo lectura tras crear; efectivamente solo `descripcion` cambia|
|[`editarProfesor()`](editarProfesor/README.md)|`nombre` y `email` siempre editables; guardián de unicidad de email (excluye propio)|
|[`editarSesion()`](editarSesion/README.md)|Solo `tipo` y `descripcion` editables; `numero` correlativo permanece sin cambios|
|[`editarSistemaEvaluacion()`](editarSistemaEvaluacion/README.md)|Cuatro campos editables, sin campo fijo; rango es validación de forma|
|[`editarUniversidad()`](editarUniversidad/README.md)|CRUD nombre-only; `Universidad.actualizar(nombre)`, destino del `<<include>>` de crear|
|[`eliminarActividadFormativa()`](eliminarActividadFormativa/README.md)|`<<choice>>` bloqueante: borrado físico salvo horas > 0 en `Materia`/`AsignaturaPrograma` (dos tablas)|
|[`eliminarAsignatura()`](eliminarAsignatura/README.md)|Borrado lógico sin `<<choice>>`: `extinguir()` pasa `estado` a `Extinguido`|
|[`eliminarAsignaturaPrograma()`](eliminarAsignaturaPrograma/README.md)|Borrado lógico sin `<<choice>>`, mismo patrón que `eliminarPrograma()`; desde tabla embebida del `Programa`|
|[`eliminarFacultad()`](eliminarFacultad/README.md)|`<<choice>>` bloqueante: borrado físico si tiene `Programa`s asociados|
|[`eliminarPrograma()`](eliminarPrograma/README.md)|Borrado lógico sin `<<choice>>`; preserva `Guia` históricas vía `estado`|
|[`eliminarMetodologiaDocente()`](eliminarMetodologiaDocente/README.md)|`<<choice>>` bloqueante: borrado físico si asociada a `Materia` (una sola tabla basta)|
|[`eliminarProfesor()`](eliminarProfesor/README.md)|`<<choice>>` bloqueante con tres motivos: `AsignaturaPrograma` asignadas, `Guia` históricas, rol `DirectorPrograma`|
|[`eliminarSesion()`](eliminarSesion/README.md)|Confirmación simple sin Modelo: quita de lista de trabajo, sin tocar fila ni `Guia`|
|[`eliminarSistemaEvaluacion()`](eliminarSistemaEvaluacion/README.md)|`<<choice>>` bloqueante por conteo de `PonderacionEvaluacion`; borrado físico bajo `Materia`|
|[`importarBibliografiaDeGuiaHermana()`](importarBibliografiaDeGuiaHermana/README.md)|Copia con reemplazo total contra `ReferenciaBibliograficaRepository.reemplazarDesde()`; hermandad por `AsignaturaPrograma.asignatura_id`+`codigo`; rechaza el destino `EnRevision`/`Aprobada` (congelado para el `Profesor`) y registra una fila de `HistorialCambio`; relajación acotada de la 404-uniforme|
|[`importarPlanificacionDocenteDeGuiaHermana()`](importarPlanificacionDocenteDeGuiaHermana/README.md)|Gemelo del anterior sobre `Sesion`; `SesionRepository.reemplazarDesde()` renumera `1..N` en persistencia sin tocar `Guia.sesiones_minimas`|
|[`iniciarSesion()`](iniciarSesion/README.md)|Dos ramas `<<extend>>` (`abrirInicio()` para Profesor/DirectorPrograma, `abrirPanelAdministracion()` para Admin); OAuth Google contra catálogo, sin auto-registro; guard de rol `director_programa` = dirige `>= 1` Programa (discussion #274)|
|[`quitarDirectorPrograma()`](quitarDirectorPrograma/README.md)|`<<choice>>` bloqueante: un `Programa` no puede quedarse sin `DirectorPrograma`|

## Fichas añadidas tras el último recuento

Existían como carpeta con ficha pero no figuraban en este índice (sincronizado en el issue [#658](https://github.com/mmasias/pyCelda/issues/658)).

|Caso|Estado|
|-|-|
|[`activarCursoAcademico()`](activarCursoAcademico/README.md)|Hecho|
|[`crearCursoAcademico()`](crearCursoAcademico/README.md)|Hecho|
|[`editarTextoSistemaEvaluacion()`](editarTextoSistemaEvaluacion/README.md)|Hecho|
|[`generarPlanificacionDocenteGenerica()`](generarPlanificacionDocenteGenerica/README.md)|Hecho|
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

Ninguna ficha nueva ni retirada: 130 carpetas con ficha. Retocadas sin caso de uso nuevo: [`abrirAsignaturaPrograma()`](abrirAsignaturaPrograma/README.md) y [`editarActividadesFormativasAsignaturaPrograma()`](editarActividadesFormativasAsignaturaPrograma/README.md) (comprobación informativa de las horas de la asignatura frente a 25 h × ECTS, `AsignaturaPrograma.comprobacionHorasEcts()`), [`consultarEstadoActividadesFormativasMateria()`](consultarEstadoActividadesFormativasMateria/README.md) y [`abrirMateria()`](abrirMateria/README.md) (`Materia.conOptatividad()`: con optatividad, la regla `AfM = Σ AfAdM` no se compara).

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

# Caso de estudio: el requisito es un elemento vivo -- fuentes

Volver: [Al caso de estudio](requisitoVivo.md) / [Al inicio](/README.md)

Los issues y discussions de pyCelda viven en un repositorio privado. Aquí se transcriben los que cita el [caso de estudio](requisitoVivo.md), cada uno con su ancla, para que la traza se pueda seguir sin acceso al privado.

Criterios de la transcripción:

- Se transcribe el cuerpo y, cuando aporta, los comentarios.
- Se quitan los datos de personas (nombres, usuarios), las cifras de producción y los detalles de infraestructura y de organización interna del trabajo.
- Los números de issue sin enlace remiten a otros elementos del privado que no se transcriben.
- Una de las fuentes ([#908](#discussion-908)) se resume en vez de transcribirse.

## Índice

| Ancla | Tipo | Título |
|-|-|-|
| [discussion-62](#discussion-62) | Discussion | #62 Login real con cuenta de Google: dominio institucional, sin auto-registro, hueco de Admin.email |
| [issue-296](#issue-296) | Issue | #296 Hallazgo beta: las mutaciones de contenido del profesor no gatean el estado (EnRevisión) ni registran en historial (CRUD suelto) |
| [issue-892](#issue-892) | Issue | #892 Guía congelada para el profesor en En revisión y Aprobada; transiciones según el diagrama; aprobar a criterio del director con aviso (#296) (v0.11.64) |
| [issue-894](#issue-894) | Issue | #894 Solicitar reapertura de una guía aprobada y avisos dentro de la aplicación (esquema 11, v0.11.66; tras #893) |
| [discussion-908](#discussion-908) | Discussion | #908 Primera universidad además de UNEATLANTICO |
| [issue-917](#issue-917) | Issue | #917 Dominios de correo por Universidad; login de varias universidades sin entrar en la equivocada (esquema 13, v0.11.69) |
| [issue-791](#issue-791) | Issue | #791 Evaluación asignatura - Texto convocatoria |
| [issue-910](#issue-910) | Issue | #910 Logo, nombre y textos institucionales por Universidad en el PDF (esquema 12, v0.11.68; #908) |

---

<a id="discussion-62"></a>

## Discussion #62 Login real con cuenta de Google: dominio institucional, sin auto-registro, hueco de Admin.email

<sub>Fecha: 2026-08-18. Transcripción del repositorio privado de pyCelda. [Volver al caso de estudio](requisitoVivo.md) / [Volver al índice](#índice)</sub>

Publicado antes de tocar `core/auth.py`, mismo criterio que #58/#60: la autenticación deja de ser stub y pasa a ser login real con cuenta de Google -- decisiones cerradas con el usuario, registradas aquí para trazabilidad antes de construir.

## Por qué encaja sin reabrir Requisitos

`iniciarSesion()` ya está modelado con actor `UsuarioNoLogueado` y "validar credenciales" genérico -- corregido en discussion #47 + issues #48-#51, con `<<extend>>` condicional hacia el destino de cada rol (`Profesor`/`DirectorGrado`/`Admin`). "Validar credenciales" nunca se comprometió a un mecanismo concreto -- login con Google OAuth encaja ahí sin tocar el catálogo ni el statechart ya cerrados.

## Decisiones cerradas con el usuario

1. **Restringido al dominio institucional de Workspace** (parámetro `hd` de Google OAuth) -- no cualquier cuenta de Gmail, solo las del dominio de la universidad.
2. **Sin auto-registro**: si el email de la cuenta de Google no coincide con ningún `Profesor`/`DirectorGrado`/`Admin` ya existente en la base de datos (creados por `Admin` vía `crearProfesor()`, etc.), el login se rechaza -- coherente con que nadie se auto-registra en este sistema, mismo principio que ya rige el resto del catálogo.

## Hueco de dominio encontrado al verificar, antes de construir nada

`RUP/00-modelo-del-dominio/modeloDominio.puml`: `Profesor.email` ya está formalizado (cerrado en discussion #18, `DirectorGrado` lo hereda) -- pero **`Admin` no tiene ningún atributo, ni `email` ni ningún otro**. Si el login empareja por email de Google, falta el campo contra el que emparejar la cuenta de `Admin`. Se formaliza aquí antes de construir, mismo patrón que ya usó #18 (formalizar en el diagrama, no dejarlo como nota suelta).

**Alcance de esta pieza**: los 7 endpoints reales de la rebanada actual son todos `Profesor`/`DirectorGrado` -- ninguno de `Admin` (`Admin` no tiene todavía ni un caso de uso implementado, ver reflexión pendiente sobre mini-rebanada de `Admin` antes de escalar). Se añade el campo `email` a `Admin` en el modelo de dominio ahora (barato, cierra el hueco), pero el cableado real de login para `Admin` se prueba cuando exista esa mini-rebanada -- mismo criterio de "validar el mecanismo con lo mínimo antes de escalar" que ya se aplicó al resto de esta rebanada.

## Mecanismo técnico propuesto

- OAuth2/OIDC "Sign in with Google" -- librería estándar del ecosistema FastAPI (`Authlib` u homóloga), no una implementación manual del protocolo.
- Sesión vía JWT en cookie `httpOnly`, sin almacén de sesión en servidor.
- `core/auth.py` deja de lanzar `NotImplementedError` fuera de tests: `get_current_profesor_id()`/`get_current_director_grado_id()` pasan a resolver la identidad real desde el JWT verificado, buscando el email en `Profesor`/`DirectorGrado` -- 404/401 si no hay coincidencia.
- El Client ID/Secret de Google se registra contra una URL de callback real -- para desarrollo local, `http://localhost:8000/auth/callback` sirve.

## Siguiente paso

Formalizar `Admin.email` en `modeloDominio.puml`, implementar el flujo real en `core/auth.py`, sustituir el stub en los routers existentes. Sin tocar el catálogo de casos de uso ni los diagramas de contexto -- esto es Diseño/Desarrollo, no Requisitos.

### Respuesta (mismo día), tras implementarlo

Implementado, commit `8c5db63`:

**1. `Admin.email`** formalizado en `modeloDominio.puml`, mismo patrón que `Profesor.email` en #18 -- documentado en `RUP/00-modelo-del-dominio/README.md`.

**2. `core/auth.py`** deja de ser stub: "Sign in with Google" real vía `Authlib`, restringido al dominio institucional (parámetro `hd`), sin auto-registro -- `routers/auth.py::callback` rechaza con `403` si el email no coincide con ningún `Profesor`/`DirectorGrado` ya existente. Sesión vía JWT en cookie `httpOnly` (`joserfc`, no `authlib.jose` -- deprecada desde la propia Authlib en favor de esa librería). `get_current_profesor_id()`/`get_current_director_grado_id()` resuelven la identidad real desde el JWT verificado; los 7 routers existentes no cambiaron ni una línea, `Depends()` resolvió la nueva implementación de forma transparente.

Modelos mínimos nuevos `Profesor`/`DirectorGrado` (solo `id`/`email`) -- la herencia UML `DirectorGrado -u-|> Profesor` no se modela como joined-table inheritance en SQLAlchemy, documentado como simplificación explícita: ningún endpoint de esta rebanada necesita atravesar esa jerarquía.

**3. Alcance respetado**: solo `Profesor`/`DirectorGrado` se prueban de verdad (11 tests nuevos, 26/26 en total) -- `Admin.email` queda formalizado pero sin cablear hasta la mini-rebanada de `Admin`. `GET /auth/login` no tiene test de la redirección real (Authlib resuelve el descubrimiento OIDC de Google en la primera llamada, exige red) -- queda como verificación manual, documentado así en `RUP/04-desarrollo/README.md`, no omitido en silencio.

**Bug real encontrado y corregido durante la pieza**: `core/config.py` definía los defaults de `Settings` como expresiones de clase, evaluadas una sola vez al importar el módulo -- cambiar la variable de entorno después (como hacen los tests) no tenía efecto. Corregido con `Field(default_factory=...)`.

Variables de entorno documentadas en `configuracion-proyecto.md` + `backend/.env.example` (plantilla, sin secretos reales; `.env` en `.gitignore`).

Con esto, el criterio de #62 queda aplicado.

---

<a id="issue-296"></a>

## Issue #296 Hallazgo beta: las mutaciones de contenido del profesor no gatean el estado (EnRevisión) ni registran en historial (CRUD suelto)

<sub>Fecha: 2026-09-07. Transcripción del repositorio privado de pyCelda. [Volver al caso de estudio](requisitoVivo.md) / [Volver al índice](#índice)</sub>

hallazgo de la beta de profesores. Se pidió a los profesores que intentaran romperlo; uno de ellos probó dos cosas.

## Contexto: lo que probó el profesor

1. **Inyección HTML** en `Sesion.descripcion` (`<strong>revisión</strong>`). **Falló correctamente**: `guia_docente.py:89` usa `Environment(autoescape=select_autoescape(["html"]))` y el frontend React escapa por defecto. El `<strong>` se guarda crudo pero se renderiza escapado en todas las superficies. Residual menor a verificar: que ninguna plantilla del render se salte el autoescape (nombre no-`.html`, `| safe`, `Markup()`) -- grep de `| safe` no encontró nada.
2. **Escritura por API con la guía en `EnRevisión`**: creó una `Sesion` llamando a `POST /guias/{id}/sesiones` directamente. **Funcionó.** Autenticado (su cookie de Google, es Profesor de esa AsignaturaGrado -- `imparte()` gatea, 404 uniforme si no; sin IDOR). La sesión persiste, aparece en la planificación, saldría en el PDF.

## El hueco

`EnRevisión` debería significar "entregada al director, congelada". No lo es: **las mutaciones de contenido del profesor no comprueban el estado de la guía**, y el **CRUD suelto no deja rastro en `HistorialCambio`**.

Verificado en código:
- `crear_sesion` (`routers/sesion.py:60-79`) + `SesionRepository.crear`: auth + `imparte`, luego `db.add; db.commit`. **Sin chequeo de estado, sin `HistorialCambio`, sin `confirmar_guardado()`.**
- `routers/ponderacion_evaluacion.py` y `routers/referencia_bibliografica.py`: **ni siquiera importan `HistorialCambio`**. Mismo patrón (auth + `imparte`, sin estado, sin log).
- Solo `generar_planificacion_docente_generica` y los endpoints de import (#184) registran en historial y llaman `confirmar_guardado()`.
- `Guia.confirmar_guardado()` degrada `Aprobada -> Borrador` pero **no toca `EnRevisión`** -- deuda asumida en el debate de #184, con test que fija el comportamiento actual.

## Consecuencia

- El director puede aprobar una guía que cambió después de su lectura, sin señal.
- No hay rastro de que se añadió/editó algo por la vía API-directa.
- No es brecha de seguridad (usuario autorizado, su propia guía, capacidad legítima). Es integridad de flujo.

## A decidir / hacer

1. **Gate de estado en las mutaciones de contenido del profesor.** Opción preferida: extender `Guia.confirmar_guardado()` para degradar también `EnRevisión -> Borrador` (como ya hace con `Aprobada`) -- cualquier edición devuelve la guía al tejado del profesor, el director ve que salió de su cola. Transición ya válida en la máquina de estados ("el profesor se retira"). Alternativa: `409` duro "retira la guía de revisión primero".
2. **`HistorialCambio` en el CRUD suelto** de `Sesion`/`PonderacionEvaluacion`/`ReferenciaBibliografica` (o decidir explícitamente que el rastro solo se genera en el `sync` -- pero la vía API-directa lo salta).
3. **Auditoría del clúster completo**: CRUD de `PonderacionEvaluacion`, CRUD + import de `ReferenciaBibliografica`, CRUD + import + `generar-genericas` de `Sesion`, `editarSemestreGuia`, edición de `Guia.contenido`, `guardarBorradorGuia`. Dos ejes por endpoint: gate de estado + rastro en historial.
4. Verificar el residual del autoescape (punto 1.1).

## Relación

- **#219** (RA leídos en vivo alteran guías aprobadas) -- sus pendientes ya listan "sin gate de estado en el destino para editar/importar sobre una guía `EnRevisión`". Este issue puede plegarse en ese pase o ir suelto.
- **#184** -- el debate que asumió la deuda.

### Comentario (2026-09-08)

un segundo profesor reprodujo esto de forma independiente en un informe de pruebas (7-8 sep 2026) y lo amplía. Corresponde a sus hallazgos **H-2** (seguridad, prioridad alta) y **H-13** (seguridad, media-baja).

## Lo que añade sobre el alcance ya descrito

- **No es solo la vía API-directa.** Con la guía en `EnRevisión`, la propia UI deja **todos los controles activos**: el `textarea` de contenido y los botones "Guardar borrador" y "Enviar a revisión". El profesor editó y guardó contenido *desde la interfaz normal*, sin tocar el API, y el cambio persiste tras recargar. La ausencia de gate no tiene ni la barrera cosmética del render condicional.
- **H-13 -- sanitización en entrada vs. escapado en salida.** El informe confirma que `<script>`, `<img onerror>` y etiquetas HTML se guardan literalmente en la BD y hoy no son explotables (React + Jinja autoescape + las sesiones ni llegan al PDF, ver H-6/#297). Pero es defensa en un solo punto: cualquier vista futura que pinte sin escapar reactiva el vector. El informe recomienda **sanear en entrada**.

## A sumar al punto 1 y al punto 4 de este issue

- **Eje frontend**: además del gate de backend, decidir qué controles se desactivan y en qué estados (la UI debe reflejar "esta guía está congelada").
- **Decisión de diseño sobre H-13** (para el responsable del proyecto): sanear/rechazar HTML al guardar (defensa en profundidad, la BD queda limpia) **vs.** mantener "guardar crudo, escapar siempre en salida" como contrato explícito y documentado (preserva el dato literal, un solo punto de disciplina permanente).

### Comentario (2026-11-28)

Decidido el 2026-11-28, punto a punto: guía congelada para el profesor en En revisión y Aprobada (con "Retirar de revisión"), transiciones según el diagrama, aprobar y escalar a criterio del director con aviso de incumplimientos, cursos cerrados en solo lectura, PDF solo de guías aprobadas y contrato del HTML (se guarda literal, se escapa en la salida). Encargo en #892 (v0.11.64); este issue se cierra con su PR.

---

<a id="issue-892"></a>

## Issue #892 Guía congelada para el profesor en En revisión y Aprobada; transiciones según el diagrama; aprobar a criterio del director con aviso (#296) (v0.11.64)

<sub>Fecha: 2026-11-28. Transcripción del repositorio privado de pyCelda. [Volver al caso de estudio](requisitoVivo.md) / [Volver al índice](#índice)</sub>

## Problema

Estado a `87516fbb`, verificado leyendo el código y con una sonda sobre los fixtures de los tests:

- Con la guía `EnRevision` el profesor sigue editando todo lo que se aplica en el acto (contenido, ediciones de ponderaciones, referencias y sesiones vinculadas, texto de convocatorias, las cuatro importaciones), por API y desde la UI: ningún control depende del estado. La guía sigue `EnRevision` y el director no ve ninguna señal (el envío no deja fila de historial ni mueve la fecha). `importar-planificacion-docente-desde-texto` deja una guía `EnRevision` con 0 sesiones vinculadas, y aprobarla no exige nada.
- Con la guía `Aprobada`, cualquier escritura del profesor la devuelve sola a `Borrador` (`aplicar_regla_de_estado_por_escritura`, `routers/guia.py:144-178`; `Guia.confirmar_guardado`, `models/guia.py:455-458`).
- Las transiciones no comprueban el estado de origen (`models/guia.py:527`, `:565`, `:574`): `POST /aprobar` sobre una `Borrador` da 200; `POST /rechazar` sobre una `Aprobada`, también.
- Las guías de cursos inactivos admiten escrituras y transiciones: ningún endpoint mira el curso.
- `fecha_generacion_pdf` no se borra al revocar: una guía que fue aprobada y vuelve a `Borrador` sigue sirviendo `/pdf` (con marca de agua), contra `RUP/01-requisitos/03-detalle-casos-uso/descargarGuiaPDF/README.md:61`.
- Huecos menores: el envío no deja fila de historial; el alta de ponderaciones y referencias tampoco; descartar al guardar un pendiente nunca vinculado se cuenta como "quitada" y el recuento sale negativo (`routers/guia.py:385`, `:405`); `vincular`/`desvincular` hacen commit ítem a ítem, así que el borrador no es atómico.

## Decisiones tomadas (2026-11-28)

1. **Guía congelada para el profesor en `EnRevision` y `Aprobada`.** Toda escritura del profesor sobre la guía (contenido, sesiones, ponderaciones, referencias, texto de convocatorias, importaciones, generar genéricas, guardar borrador) responde 409 en esos dos estados, y la UI del profesor los muestra en solo lectura (sin textarea editable, sin Guardar borrador, sin Gestionar, sin Añadir/Duplicar/Importar), con un aviso que explique por qué.
   - En `EnRevision`, botón nuevo **"Retirar de revisión"**: `EnRevision -> Borrador`, caso de uso nuevo `retirarGuiaDeRevision()` (transición que ya está en `guia.puml`). Deja fila de historial.
   - En `Aprobada`, el profesor no tiene acción: si detecta un error, lo pide al director, que revoca la aprobación (ya existe). Un futuro botón "Solicitar reapertura" queda fuera de este issue.
   - Desaparecen de `guia.puml` las transiciones del Profesor `Aprobada -> Borrador` y `Aprobada -> EnRevision`; `EnRevision -> EnRevision` ("corrige y reenvía") pasa a ser retirar y reenviar.
   - La corrección excepcional del director no cambia.
2. **Transiciones solo desde los estados del diagrama**, 409 en otro caso:

   | Acción | Actor | Solo desde |
   |-|-|-|
   | Enviar a revisión | Profesor | Borrador, Rechazada |
   | Retirar de revisión (nueva) | Profesor | EnRevision |
   | Aprobar | DirectorPrograma | EnRevision |
   | Rechazar | DirectorPrograma | EnRevision |
   | Escalado directo a Aprobada | DirectorPrograma | Borrador, Rechazada |
   | Revocar aprobación | DirectorPrograma | Aprobada |

   Las del Admin no cambian: la incidencia al generar el PDF sigue sin endpoint (#606) y el cambio de profesorado (#254) se mantiene.
3. **Aprobar y escalar a criterio del director, con aviso.** El director puede aprobar o escalar una guía que no cumple las condiciones de completitud del envío (c2-c4 de `enviarGuiaARevision`), pero antes pasa por una **pantalla de confirmación** que lista lo que falta (patrón de `QuitarDirectorPrograma.tsx`, #886). Si confirma, la fila de historial de la aprobación lleva en el comentario "aprobada con incumplimientos: <lista>". Si no hay incumplimientos, la confirmación es la de siempre.
   - **Los pendientes no se avisan: bloquean.** Aprobar o escalar con ítems pendientes responde 409; el director los guarda como corrección o pide al profesor que los resuelva.
4. **Guías de cursos inactivos: solo lectura para todos** (Profesor, DirectorPrograma, Admin). 409 a toda escritura y transición; la UI sin controles de edición. Se consultan, se previsualizan y, si están aprobadas, se descarga su PDF.
5. **PDF solo de guías `Aprobada`.** `descargarGuiaPDF()` responde 409 en cualquier otro estado, aunque la guía haya estado aprobada antes. Las demás se consultan con la previsualización, que sigue con marca de agua.
6. **HTML del usuario: no se sanea al guardar.** Texto con etiquetas es contenido legítimo (temarios de Programación Web). Contrato escrito en el RUP: se guarda literal y se escapa siempre en la salida. Test que falle si aparece `| safe`, `Markup(`, `autoescape false` o `from_string` en `backend/app`, o `dangerouslySetInnerHTML` / `innerHTML` en `frontend/src`.
7. **Defectos que entran sin más decisión:** fila de historial al enviar y al retirar; historial en el alta de ponderaciones y referencias (como ya hacen las sesiones); recuento correcto al descartar un pendiente; guardar borrador atómico (una transacción, sin commit por ítem).

## Qué se pide

- **RUP antes del código:**
  - `RUP/00-modelo-del-dominio/estados-entidades/guia.puml` según el punto 1 y la tabla del punto 2.
  - Caso de uso nuevo `retirarGuiaDeRevision()` en requisitos (detalle, wireframe), análisis y diseño, con su sitio en los diagramas de contexto del profesor.
  - Precondiciones de estado y curso activo en los casos de uso afectados: `guardarBorradorGuia`, `enviarGuiaARevision`, `aprobarGuia`, `escalarGuiaAAprobada`, `rechazarGuia`, `revocarAprobacionGuia`, las importaciones, las ediciones de sesión/ponderación/referencia, el texto de convocatorias, `descargarGuiaPDF` (punto 5) y los de Admin que escriben en guías. Nombres exactos de los casos de uso según el RUP actual.
  - Pantalla de confirmación de aprobar/escalar con la lista de incumplimientos: wireframe y notas.
  - Wireframes de la guía del profesor en solo lectura (`EnRevision`, `Aprobada`, curso inactivo) y de la ficha del director en curso inactivo.
  - Contrato del HTML (punto 6) en el modelo del dominio o en el diseño del render.
  - Manuales de usuario del profesor y del director: guía congelada, "Retirar de revisión", cómo pedir la corrección de una guía aprobada, aprobar con incumplimientos, cursos cerrados.
- **Backend:** un único punto que decida si la guía admite escrituras del profesor (estado y curso), usado por todas las rutas de escritura; precondiciones de origen en las transiciones del modelo o del router; endpoint de retirar; endpoint o campo que devuelva los incumplimientos para la pantalla de confirmación (reutilizar las comprobaciones de `enviarGuiaARevision` y el resumen de completitud de #504, sin duplicar reglas); 409 por pendientes en aprobar/escalar; `descargar_guia_pdf` solo `Aprobada`.
- **Frontend:** solo lectura por estado y curso en `AbrirGuia.tsx`, `PlanificacionDocente.tsx`, `PonderacionesEvaluacion.tsx`, `ReferenciasBibliograficas.tsx` y subpantallas; `AvisoEstadoGuia.tsx` explica el congelado; botón "Retirar de revisión"; pantalla de confirmación de aprobar/escalar; sin botón de PDF salvo `Aprobada`.
- **Tests:** reescribir los que fijan el comportamiento actual (`tests/test_edicion_guia_aprobada.py:103` y `:350`, `tests/test_importar_de_guia_hermana.py:407`, `tests/test_autoria_guia.py:168`). Nuevos: 409 del profesor en cada ruta de escritura con `EnRevision` y `Aprobada`; retirar; matriz de transiciones (cada acción desde cada estado); aprobar/escalar con incumplimientos (comentario del historial) y con pendientes (409); curso inactivo (escritura y transición, los tres actores); PDF por estado; contrato del HTML; recuento del borrador; atomicidad del borrador (un fallo a mitad no deja vínculos parciales).
- Versión **v0.11.64** en los 5 sitios habituales.
- Suite completa en verde (`uv run --python 3.12 --extra dev pytest`), `tsc` y `vite build`.

## Entrega

Una rama y una PR que cierre este issue y [#296](#issue-296). Sin migración de esquema. El despliegue se encarga aparte.

---

<a id="issue-894"></a>

## Issue #894 Solicitar reapertura de una guía aprobada y avisos dentro de la aplicación (esquema 11, v0.11.66; tras #893)

<sub>Fecha: 2026-11-28. Transcripción del repositorio privado de pyCelda. [Volver al caso de estudio](requisitoVivo.md) / [Volver al índice](#índice)</sub>

## Problema

Con #892, una guía `Aprobada` queda congelada para el profesor: si detecta un error, tiene que pedirle al director que revoque la aprobación, y hoy no hay forma de pedirlo dentro de la aplicación (no existe ningún aviso entre usuarios; `notificarGuiasActualizadas` responde sin enviar nada, #859).

## Decisiones tomadas (2026-11-28)

1. **Canal:** aviso dentro de la aplicación ahora, guardado en base de datos; correo más adelante, sobre el mismo registro. El sitio donde cada uno ve sus avisos es común y lo reutilizarán `notificarGuiasActualizadas` y el correo cuando se construyan.
2. **Quién solicita:** cualquier profesor con acceso a la guía (los mismos que pueden editarla en Borrador), con **motivo obligatorio**. Si ese profesor es además director del programa, no ve el botón: revoca él mismo desde la vista de Dirección.
3. **Una sola solicitud abierta por guía**, no por profesor: mientras haya una pendiente, nadie ve el botón y todos ven la solicitud pendiente.
4. **Respuesta del director:**
   - **Aceptar** = revocar la aprobación (caso de uso existente `revocarAprobacionGuia`): la guía vuelve a Borrador.
   - **Denegar**, con comentario obligatorio: la guía sigue `Aprobada`.
   - Si el director revoca por su cuenta con una solicitud pendiente, la solicitud se cierra sola.
5. **Estados y lo que ve el profesor en su guía:**

   | Estado | Cuándo | Texto |
   |-|-|-|
   | Pendiente | Enviada, sin respuesta | "Solicitud enviada el <fecha>, pendiente de respuesta" |
   | Aceptada | El director pulsa Aceptar | "Aceptada el <fecha>: la guía vuelve a Borrador" |
   | Denegada | El director pulsa Denegar | "Denegada el <fecha>: <comentario>" |
   | Cerrada por revocación | El director revoca sin responder | "La guía se reabrió el <fecha> por revocación del director" |

6. **Historial:** todo queda en el historial de la guía (solicitud con autor, fecha y motivo; respuesta con autor, fecha y comentario), distinguiendo si la reapertura la causó la solicitud o fue una revocación por cuenta del director.
7. **Dónde se ve:**
   - **Inicio del director:** bloque nuevo "Pendientes de tu revisión" con las guías `EnRevision` de sus programas y las solicitudes de reapertura pendientes, con enlace a cada guía. Solo el bloque: el resto del punto 8 de #740 (curso vigente, recuento por estado) queda fuera.
   - **Ficha de la guía:** el director ve la solicitud pendiente con su motivo y los botones Aceptar/Denegar; el profesor ve el estado de la última solicitud.
   - **Inicio del profesor:** marca en "Mis guías" junto a la guía cuando su solicitud ha sido respondida.

## Qué se pide

- **RUP antes del código:** casos de uso nuevos `solicitarReaperturaGuia()` (Profesor), `aceptarSolicitudReapertura()` y `denegarSolicitudReapertura()` (DirectorPrograma), nombres a ajustar a la convención del RUP; entidad nueva en el modelo del dominio con su diagrama de estados; cambios en `revocarAprobacionGuia` (cierra la solicitud pendiente), `abrirInicio` (bloque del director y marca del profesor) y `abrirGuia` (ambas variantes); wireframes; diagramas de contexto; manuales del profesor y del director.
- **Backend:** tabla nueva (esquema 10 -> 11, script `migrar_*` con `plan`/`apply` siguiendo el patrón de las migraciones anteriores); endpoints de solicitar, aceptar y denegar con sus precondiciones (guía `Aprobada` de curso activo, acceso, una abierta por guía, director no ve su propia guía como profesor); cierre automático al revocar; filas de historial.
- **Frontend:** botón y formulario de solicitud, estado en la ficha del profesor, bloque y acciones del director, marca en "Mis guías" (`Inicio.tsx`, `AbrirGuia.tsx`).
- **Tests:** ciclo completo en los cuatro estados; una sola abierta por guía con dos profesores; profesor-director sin botón; revocación directa cierra la pendiente; precondiciones (409 fuera de `Aprobada`, curso inactivo, sin motivo o sin comentario); historial.
- Versión **v0.11.66** en los 5 sitios habituales (v0.11.65 es #893).
- Suite completa en verde, `tsc` y `vite build`.

## Entrega

Una rama y una PR que cierre este issue. La migración de esquema se aplica en el despliegue, revisando su `plan` antes del `apply`.

---

<a id="discussion-908"></a>

## Discussion #908 Primera universidad además de UNEATLANTICO

<sub>Fecha: 2026-12-03. Transcripción del repositorio privado de pyCelda. [Volver al caso de estudio](requisitoVivo.md) / [Volver al índice](#índice)</sub>

**Resumen, no transcripción.** La discussion contiene documentación interna de otra universidad del grupo y no se publica. Lo relevante para este caso:

- Se plantea dar entrada en pyCelda a una segunda universidad del grupo, con documentos docentes de estructura distinta a la de UNEATLANTICO.
- La consultoría que la acompaña separa lo común a cualquier universidad de lo que es propio de cada una (textos institucionales, plantillas, calendario, sistema de créditos) y lista la deuda que solo aparece cuando conviven dos universidades en la misma base de datos: consultas sin aislar por universidad, unicidades globales y textos institucionales escritos en el código.
- Decisiones del responsable del proyecto tomadas en esa conversación y recogidas en [#917](#issue-917): cada profesor es de una sola universidad; los dominios de correo son un dato de la Universidad y se dan de alta con ella; un profesor no puede entrar nunca en una universidad que no es la suya.


---

<a id="issue-917"></a>

## Issue #917 Dominios de correo por Universidad; login de varias universidades sin entrar en la equivocada (esquema 13, v0.11.69)

<sub>Fecha: 2026-12-03. Transcripción del repositorio privado de pyCelda. [Volver al caso de estudio](requisitoVivo.md) / [Volver al índice](#índice)</sub>

Login con cuentas de varias universidades. Hoy el login solo admite un dominio, fijado en la variable de entorno `GOOGLE_HD=uneatlantico.es` (`backend/app/routers/auth.py`: `hd=` en `/login` y `/admin/login`, comprobación en `/callback` línea 51 y `/admin/callback` línea 105). Decisión del responsable del proyecto (2026-12-03, consultoría de la discussion [#908](#discussion-908)): **los dominios de correo son un dato de la Universidad y se especifican al darla de alta**. Todas las universidades del grupo usan Google Workspace, así que el proveedor sigue siendo Google.

Regla que el login tiene que hacer cumplir, también decisión suya: **un profesor no puede entrar en una universidad que no es la suya**. Cada Profesor tiene una sola Universidad y un email único. Quien imparte en dos universidades entra con el correo de cada una y es dos Profesor.

Fuera de este encargo: el paso de la pantalla de consentimiento de Google de `Internal` a `External`. Se hace a mano en Google Cloud Console.

## Diseño (cerrado)

- **Esquema 13.** Tabla nueva de dominios por universidad: `universidad_id`, `dominio`. El `dominio` es **único en toda la BD**, de modo que un dominio identifica a una sola universidad. Se guarda en minúsculas, sin `@` y sin espacios, y se valida el formato de nombre de dominio. Nombres finales a criterio del constructor, siguiendo las convenciones del repo.
- **Migración** `migrar_dominios_universidad.py` con `plan` / `apply`, mismo patrón que `migrar_textos_institucionales_universidad.py`:
  - crea la tabla y siembra `uneatlantico.es` para la Universidad 1 (UNEATLANTICO);
  - sube `user_version` 12 -> 13;
  - `plan` informa además de cuántos Profesor tienen un email cuyo dominio no pertenece a su universidad. **No es motivo para abortar ni se corrige**: en producción hay profesores con el email mal escrito (erratas de dominio, textos como "pendiente" o "n/a", varios correos en el mismo campo). Esos profesores ya no pueden entrar hoy; el encargo no los toca.
- **Login de profesor y director (`/login`, `/callback`):**
  - En la redirección a Google, `hd=` lleva el dominio si en la BD hay exactamente uno, y `"*"` si hay más (Google solo admite un valor; `"*"` excluye las cuentas personales de Gmail).
  - En el callback, en este orden:
    1. `hd` ausente o que no está en ningún dominio dado de alta -> 403, motivo `fuera_de_dominio` (como hoy).
    2. Email desconocido -> 403, motivo `no_autorizado` (como hoy).
    3. `hd` que no pertenece a la universidad de quien entra -> 403 con motivo nuevo (por ejemplo `universidad_incorrecta`) y mensaje legible.
  - Comparar el `hd` que devuelve Google (dato verificado por Google), no el texto tras la `@`.
  - Universidad de un DirectorPrograma: la del Profesor con su mismo email. Si un director no tiene fila de Profesor, la de sus programas (Programa -> Facultad -> Universidad). Si no se resuelve una única universidad -> 403 legible, nunca 500 y nunca dejarlo pasar. Explicar en la PR qué caso se da en los datos.
- **Login de Admin (`/admin/login`, `/admin/callback`):** Admin sigue siendo global. Se exige que el `hd` esté entre los dominios dados de alta (de cualquier universidad) y que el email esté en `ADMIN_EMAILS`, como hoy.
- **`GOOGLE_HD` desaparece** del código, de `config.py` y de `.env.example`. Sin dominios en la BD, nadie entra: el login falla cerrado, nunca abierto.
- **Alta y edición de Universidad** (CU `crearUniversidad` / `editarUniversidad`: `CrearUniversidadAdmin.tsx`, la pantalla de edición, `POST`/`PUT /universidades`, `crear_universidad.py`):
  - Campo de dominios de correo, **al menos uno** al crear.
  - Un dominio que ya tiene otra universidad -> 409 legible.
  - Al editar, quitar un dominio que usa algún Profesor de esa universidad -> 409 legible, con cuántos lo usan.
  - `crear_universidad.py` recibe los dominios por argumento.
- **Alta y edición de Profesor:** el dominio del email tiene que ser uno de los de la universidad del Profesor, si no -> 422 con motivo legible (regla en el Modelo y `HTTPException(detail=str)` en el router, como en #303). No se valida a posteriori lo que ya existe: los profesores con el email mal escrito solo se toparán con la regla si alguien edita su ficha.
- **Registro de accesos (Auditoría, `HistorialCambios.tsx`):** etiqueta para el motivo nuevo, en la línea de "Rechazado: fuera de dominio". Actualizar `MotivoRechazoAcceso` en `api.ts`.

## La ventana entre el despliegue y el `apply`

Con la imagen nueva y la BD en esquema 12, `create_all()` crea la tabla de dominios **vacía**, así que **todo login nuevo se rechaza** hasta el `apply`. Las sesiones ya abiertas (cookie) siguen funcionando. Dejarlo dicho en el docstring de la migración y en la línea `Deploy:` del commit. Si la ventana afecta a algo más, decirlo también.

## RUP y documentación

- Modelo de dominio: la entidad de dominio por Universidad.
- `crearUniversidad` y `editarUniversidad`: wireframe, especificación y README con el campo de dominios y los dos 409.
- CU de alta y edición de Profesor: README con el 422.
- El README del CU del registro de accesos con el motivo nuevo, y su wireframe si pinta las etiquetas de motivo.
- Manual de Admin (`docs/MANUAL_USUARIO/`): alta de universidad con dominios.
- `DEPLOY.md` o la documentación de configuración que hable de `GOOGLE_HD`.

## Tests

- Login con dos universidades: una cuenta de la U1 entra; una del dominio de la U2 con email de un Profesor de la U1 recibe el motivo nuevo; un dominio sin dar de alta da `fuera_de_dominio`; `hd` ausente da `fuera_de_dominio`.
- Valor de `hd` en la redirección con un dominio y con dos.
- Admin: dominio dado de alta con email en `ADMIN_EMAILS` entra; dominio sin dar de alta no entra.
- Universidad: alta sin dominios -> 422; dominio repetido entre universidades -> 409; quitar un dominio en uso -> 409.
- Profesor: alta con email de un dominio que no es de su universidad -> 422.
- Migración: idempotente; `plan` sobre una BD de esquema 12 con profesores de email mal escrito informa del recuento y no aborta.
- Ningún test depende de `GOOGLE_HD`.

## Entrega

- Versión **v0.11.69**, **esquema 13**.
- Una rama y una PR que cierre este issue.
- Suite completa, `tsc` y `vite build` en verde.
- No regenerar SVG: declarar en el PR cuáles quedan pendientes.
- No se despliega ni se toca producción.
- Declarar en el PR qué se verificó de verdad y qué no.

---

<a id="issue-791"></a>

## Issue #791 Evaluación asignatura - Texto convocatoria

<sub>Fecha: 2026-10-19. Transcripción del repositorio privado de pyCelda. [Volver al caso de estudio](requisitoVivo.md) / [Volver al índice](#índice)</sub>

<sub>Abierto por una responsable académica a partir de la revisión de guías reales.</sub>

- [ ] Falta una plantilla para "Trabajo Fin de Grado/Máster", a no ser que esta esté asociada por el carácter de la asignatura.
- [ ] No debería ser editable el texto para el Profesor, pero podría mostrárselo.
- [ ] Profesor debería poder marcar la plantilla a aplicar "Asignatura normal" "Prácticas externas" "Prácticas de laboratorio" "Trabajo Fin de Grado/Máster"
- [ ] En el texto aparece dos veces "pendiente de concretar": La convocatoria extraordinaria tendrá lugar durante el mes de julio (consúltese el calendario académico fijado por la universidad). Esta consistirá en la realización de un "pendiente de concretar" con un valor del "pendiente de concretar "% de la nota final de la asignatura. El resto de la nota se complementará con la calificación obtenida en la evaluación continua de la convocatoria ordinaria.
  - [ ] Primer "pendiente de concretar", suele ser "Prueba final"
  - [ ] Segundo "pendiente de concretar", es la suma del % asignado en los instrumentos que tributan a "Evaluación final"

ADICIONAL:
Detectado error en la plantilla de prácticas de laboratorio, en este caso si hay convocatoria extraordinaria, lo que pasa es que lo han escrito todo ya en la parte de ordinaria. Debería incluirse el mismo párrafo de convocatoria extraordinaria que en la plantilla "asignatura normal".

NOTA: si no se puede automatizar esta particularización, se podría implantar dos campos a rellenar por el profesor:
- [ ] "Instrumento de evaluación extraordinaria", donde se pondría "prueba final" "trabajo" o lo que corresponda.
- [ ] "% recuperable en evaluación extraordinaria", donde el profesor pondría la parte recuperable en extraordinaria.

### Comentario del responsable del proyecto (2026-10-20)

La especificidad de algunos sistemas de evaluación hace que no pueda ser tan automático el determinar lo  de la prueba final. Te pongo dos casos:

### En informática

Por la forma en que se han configurado los sistemas de evaluación, tenemos SE1 Pruebas teóricas finales y SE2 Pruebas prácticas finales. 

### En TIC (varios grados) y en otros casos como Lingüística aplicada a la tecnología

Tengo entendido que el examen extraordinario evalúa solo la parte que ha suspendido (WTF!). Tienen un texto tal que: 

_La convocatoria extraordinaria tendrá lugar durante el mes de julio (consúltese el calendario académico fijado por la universidad). Esta consistirá en la recuperación de los módulos no superados._

## Propuesta

Me inclino por una plantilla por tipo con tres campos personalizables: [TABLA], [INSTRUMENTO_EXTRAORDINARIO] y [PORCENTAJE_RECUPERABLE]

### Comentario (2026-10-20), tras el despliegue

Desplegado en producción con v0.11.43 (PR #801, esquema 6). El texto de convocatorias ya no se edita: en **Gestionar evaluación**, al final, se elige la plantilla y se rellenan el instrumento y el porcentaje de la convocatoria extraordinaria.

**Lo que se ha hecho, punto por punto:**
- **Plantillas:** cinco. Asignatura normal, Prácticas externas, Prácticas de laboratorio, Trabajo Fin de Grado/Máster y **Recuperación por partes**. Esta última es para los programas en los que la extraordinaria recupera solo los módulos no superados (TIC, Lingüística aplicada).
- **Texto no editable:** nadie edita el texto, ni el Profesor ni el Director; ambos lo ven completo con los datos sustituidos.
- **Plantilla elegida por el Profesor:** la elige el Profesor, o el Director como corrección excepcional. Mientras nadie elige, se aplica la del carácter de la asignatura: "Prácticas Externas" da prácticas externas, "Trabajo Fin de Grado" da TFG/TFM y el resto, asignatura normal.
- **Los dos "pendiente de concretar":** pasan a ser dos campos, el **instrumento** ("la prueba de evaluación final (Examen final teórico-práctico)", con su artículo) y el **porcentaje recuperable**.
  - **Propuesta:** el sistema propone ambos a partir de los instrumentos de tipo "Evaluación final" de la guía, y avisa si el porcentaje no coincide con su suma.
  - **No es automático:** con dos sistemas finales, como en Informática, la propuesta los nombra a los dos y el Profesor la ajusta.
- **Envío a revisión:** con la plantilla normal o la de laboratorio, la guía **no se puede enviar a revisión** sin los dos campos. Así el "pendiente de concretar" ya no llega a una guía aprobada.
- **Plantilla de laboratorio:**
  - **Convocatoria extraordinaria:** ahora lleva el mismo párrafo que la asignatura normal (antes, "No aplica").
  - **Errata corregida:** "puntuación igual a superior" pasa a "igual o superior".

**Quedan tres cosas del lado académico:**
1. **El texto de la plantilla Trabajo Fin de Grado/Máster.** Hasta tenerlo, esas guías muestran "TEXTO PENDIENTE" en el apartado 5.
2. **Recuperación por partes:** su convocatoria ordinaria es la de la asignatura normal, incluida la frase de la nota mínima de 4,0 en el instrumento de la evaluación final. ¿Aplica en esos grados o hay que quitarla?
3. **Texto literal de las plantillas:** si alguna de las demás tiene que cambiar, basta con decirnos el texto exacto.

---

<a id="issue-910"></a>

## Issue #910 Logo, nombre y textos institucionales por Universidad en el PDF (esquema 12, v0.11.68; #908)

<sub>Fecha: 2026-12-03. Transcripción del repositorio privado de pyCelda. [Volver al caso de estudio](requisitoVivo.md) / [Volver al índice](#índice)</sub>

Segunda entrega del punto 5 de la consultoría de la discussion #908: el PDF de la guía y de la planificación docente deja de llevar UNEATLANTICO en duro. Decisión del responsable del proyecto (2026-12-03): entran **logo, nombre y textos**. Es la primera pieza del "marco de universidad" del punto 4 de #908; el resto de ese marco (sistema de créditos, calendario, catálogos por universidad) **no** entra aquí.

Independiente del otro encargo del mismo punto (v0.11.67, sin esquema). Si ese ya está fusionado al empezar, partir de él; si no, partir de `main` y mantener igualmente la versión de abajo: el conflicto de número de versión lo resuelve quien fusione la segunda PR.

## Qué pasa a ser de la Universidad

Inventario de lo institucional que hoy está en código (verificar contra `main` que no falta nada más con un grep de `UNEATLANTICO`, `Universidad Europea del Atlántico` y `Atlántico` en `backend/app/templates/`, `backend/app/render/`, `backend/app/models/plantilla_evaluacion.py` y en el frontend que pinte el texto de convocatorias):

| Hoy | Dónde | Pasa a |
|---|---|---|
| Logo (`app/static/UNEATLANTICO_logo.svg`) | `render/guia_docente.py::_logo_data_uri()`, usado en guía y planificación | Logo de la Universidad (contenido binario + tipo MIME, para admitir SVG o PNG) |
| `alt="Universidad Europea del Atlántico"` | `guia_docente.html`, `planificacion_docente.html` | `Universidad.nombre` |
| Cláusula del 10 % de horas lectivas para actividades con evidencias | `guia_docente.html`, antes del apartado 5 | Texto de la Universidad (vacío = no se pinta) |
| Régimen de uso de IA (tres párrafos) | `guia_docente.html`, apartado 5 | Texto de la Universidad (vacío = no se pinta el subapartado) |
| Textos de las cinco plantillas de convocatoria | `models/plantilla_evaluacion.py::_PLANTILLAS` | Texto por (Universidad, código de plantilla) |

## Diseño (cerrado)

- **Esquema 12.** `Universidad` gana `logo` (binario, nulo), `logo_tipo` (MIME, nulo), `texto_clausula_evaluacion` (texto, vacío por defecto) y `texto_regimen_ia` (texto, vacío por defecto; párrafos separados por línea en blanco). Tabla nueva para las plantillas de convocatoria por universidad: `universidad_id`, `codigo`, `nombre`, `texto`, con unicidad (`universidad_id`, `codigo`). Nombres finales a criterio del constructor siguiendo las convenciones del repo.
- **Los códigos de plantilla siguen siendo los cinco de hoy y siguen en código** (`CODIGOS_PLANTILLA`, `_PLANTILLA_POR_CARACTER`, marcadores y la lógica de composición con `instrumento_extraordinario` / `porcentaje_recuperable`). Solo el `nombre` y el `texto` salen a la BD. Una universidad sin fila para un código no ofrece esa plantilla.
- **Resolución de la universidad de una guía.** Usar la vía que ya use el código para aislar por universidad (#471: `CursoAcademico.universidad_id`, o Programa -> Facultad -> Universidad); si hay dos vías posibles, elegir una y justificarla en el PR. Si una guía no resuelve universidad, el render falla con error explícito: no se pinta un logo o un texto por defecto.
- **Migración** `migrar_*` con `plan` / `apply`, mismo patrón que `migrar_solicitudes_reapertura.py`: crea columnas y tabla, y **siembra la fila de UNEATLANTICO con los textos actuales tal cual, byte a byte**, y el logo actual. `plan` informa además de cuántas guías no resuelven universidad; si hay alguna, `apply` aborta sin tocar nada. Sube `user_version` 11 -> 12. Se aplica en el despliegue, revisando el `plan` antes del `apply`.
- **Sin pantallas de edición en esta entrega.** Logo y textos de una universidad nueva se cargan por script, como el resto del alta de catálogo de Admin. Dejar un script de carga (`cargar_textos_universidad.py` o similar, con dry-run) que reciba universidad, logo y textos desde ficheros. La pantalla de Admin para editarlos queda fuera: si al construir parece imprescindible, decirlo en el PR, no construirla.
- **Criterio de aceptación central:** para UNEATLANTICO, el HTML de la guía y de la planificación generado antes y después del cambio es idéntico salvo el `alt` del logo si cambiara de texto (no debería). Test que lo compruebe sobre al menos una guía de cada plantilla. Y un test con una segunda universidad de prueba con su propio logo y textos: su guía pinta los suyos, y la de UNEATLANTICO no cambia.

## RUP y documentación

- Modelo de dominio (`RUP/00-modelo-del-dominio/modeloDominio.puml` y `modeloDominioSimple.puml` si aplica): Universidad con sus textos y logo, y la entidad nueva de plantilla de convocatoria por universidad.
- `README.md` de `descargarGuiaPDF` (y del CU de planificación si documenta el logo): de dónde salen ahora logo y textos.
- Ninguna pantalla cambia: no hay wireframes que tocar. Si alguna pantalla muestra el texto de las plantillas (la elección de plantilla del profesor), debe seguir mostrando exactamente lo mismo.

## Entrega

- Versión **v0.11.68**, **esquema 12**.
- Una rama y una PR que cierre este issue.
- No regenerar SVG: declarar en el PR cuáles quedan pendientes.
- No se despliega ni se toca producción.
- Declarar en el PR qué se verificó de verdad y qué no.

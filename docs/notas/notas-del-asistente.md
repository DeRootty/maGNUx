# Notas del asistente — cuaderno de inferencias ad hoc

> [Notas de investigación](README.md) · [Documentación](../README.md) · [Inicio de maGNUx](../../README.md) · [Método de maduración](metodologia-investigacion.md) · [Pendientes](PENDIENTES.md)

**Apertura:** 07-12-2026, por instrucción expresa del autor. **Responsable editorial de las notas:** asistente de IA que colabora en maGNUx (Alfazeth como denominación de colaboración, no instancia sistémica implementada). **Base documental examinada:** [3e8c8e15](https://github.com/DeRootty/maGNUx/commit/3e8c8e15e1a11bfd5ac2a8fdae0cb83d6d0c71ce).

## Mandato permanente

Registrar todas las inferencias ad hoc planteadas por el asistente en las conversaciones de maGNUx, incluidas las que resulten incorrectas, rechazadas, incompatibles o pendientes de contrastar. No registrar como propias las aportaciones del autor. Cada nota debe declarar los puntos de conexión que justifican la inferencia, la razón de esa conexión, sus límites y su evolución. La publicación en este cuaderno no constituye aceptación por el autor, modificación del manifiesto ni prueba experimental.

El cuaderno es una memoria externa de trabajo y control de avance, no una reproducción de conversaciones privadas. Solo se incorporan formulaciones pertinentes al proyecto y su contexto técnico necesario. No se publican datos personales, transcripciones privadas ni referencias de acceso a conversaciones sin autorización específica.

**Regla de cierre de cada sesión:** detectar inferencias nuevas y rectificaciones, cotejar el registro, añadir o actualizar las notas que procedan y comprobar sus enlaces. Si no se tiene acceso a una conversación o no se puede acreditar la publicación, declarar el límite y dejar el trabajo pendiente. No afirmar exhaustividad histórica. Las notas no sustituyen los cuadernos GCC, el epílogo, RRPAC o PENDIENTES: los relacionan por sus IDs, versiones y destinos.

## Protocolo de cada nota

- ID estable NA-XXXX, fecha de formulación (o intervalo provisional), fecha de registro y revisión.
- Procedencia: conversación identificada por tema/fecha, acceso directo o recuperación parcial R; referencias documentales versionadas cuando se puedan identificar.
- Premisa del autor o fuente documentada, claramente separada de la inferencia del asistente.
- Puntos de conexión: enlaces a los documentos pertinentes y explicación de cómo se relacionan con la inferencia; un enlace por sí solo no justifica una deducción.
- Inferencia y angulación: qué se deduce, qué no se deduce, alcance, supuestos, alternativas y condiciones de refutación o contraste.
- Estado de recuperación, estado editorial, estado de validación por el autor y estado experimental independientes.
- Historial de revisiones, resultado y conexión con otras notas, decisiones, RRPAC, pendientes o evidencia; conservar la formulación previa cuando cambie el criterio.

Se mantiene la clasificación [H/D/A/I/P/E/T y R](metodologia-investigacion.md#2-dos-ejes-de-clasificación). Toda inferencia de este registro es I, aunque su destino sea una hipótesis H o una prueba P. **R** indica recuperación parcial, no prueba ni aceptación. Estados de revisión: propuesta, en contraste, aceptada expresamente, rectificada, rechazada, sustituida. La aceptación de una idea no acredita su ejecución. No confundir «documentada» con «aceptada».

## Registro inicial de avance

| ID | Tema | Procedencia | Estado de revisión |
|---|---|---|---|
| [NA-0001](#na-0001--simetría-y-punto-cero) | Simetría documental, punto cero y expansión de ejes | Diálogo directo, 07-12 | Propuesta; corrección del autor incorporada |
| [NA-0002](#na-0002--impresión-3d-y-control-de-calidad) | Producción asistida frente a certificación | Diálogo directo, 06-12 | Propuesta metodológica |
| [NA-0003](#na-0003--hélice-del-método) | Evolución del método y del verificador | Diálogo directo, 06-12; antecedente R 01–02-12 | Documentada parcialmente; aplicación por contrastar |
| [NA-0004](#na-0004--testigos-y-evidencia) | Correspondencia entre auditorías y testigos | Diálogo directo, 06-12 | Propuesta de analogía |
| [NA-0005](#na-0005--fundamento-root-y-constitución-comm) | Distinción observación material/identidad sistémica | Diálogo directo, 07-12 | Delimitación publicada; ABI pendiente |
| [NA-0006](#na-0006--ram-semiótica-y-límites-materiales) | Coexistencia, identidad funcional y falsa compartición | R, 28–29-11 | Recuperación y pruebas pendientes |
| [NA-0007](#na-0007--continuidad-identitaria-y-ventana-testigo) | Ventana temporal y especialización IPU | R, 28-11–02-12 | Rectificada: IPU no requisito |
| [NA-0008](#na-0008--clasificación-y-validación-independiente) | Separación de tipos y autoridades de revisión | R, 01–02-12; registro documental | Método aprobado en corpus; pruebas pendientes |
| [NA-0009](#na-0009--contratos-y-arquetipos) | Taxonomía contractual y ámbitos de ingeniería | R, 05-12; P-002–006 | Documentada; formalización pendiente |
| [NA-0010](#na-0010--semix-y-portabilidad-contractual) | Modalidades, equivalencia contractual y analogías | R, 05-12; P-007, P-011, P-014–016 | Nombre aprobado; alternativas abiertas |
| [NA-0011](#na-0011--rectificación-de-la-competencia-de-licencia) | Agentes de valoración del relicenciamiento | R, 02-12; R-017 | Rectificada; no competencia propia de maGNUx |
| [NA-0012](#na-0012--antecedentes-por-recuperar) | Inferencias anteriores sobre nodos, repositorios y continuidad | R, mayo–noviembre 2026 | Candidatos para desglosar y cotejar |

| [NA-0013](#na-0013--suficiencia-semiótica-de-linux) | Contraste de capacidades existentes antes de proponer parches | Diálogo directo, 07-12 | P01 ejecutada; alcance limitado |
| [NA-0014](#na-0014--mutación-de-sysvinit-y-admisión-semiótica) | Mutación funcional de SysVinit y separación de admisión/disponibilidad | Diálogo directo, 07-12 | P02 modelo ejecutado; SysVinit real pendiente |

| [NA-0015](#na-0015--contratos-hardware-como-primer-objetivo) | Prioridad del registro contractual hardware sobre la admisión | Diálogo directo, 07-12 | Rectificación del autor; contraste pendiente |

| [NA-0016](#na-0016--semiosis-hardware-y-contratos-de-driver) | Frontera hardware/driver y procedencia contractual | Diálogo directo, 07-12 | Formulación del autor; alternativas de implementación pendientes |
| [NA-0017](#na-0017--canal-opcional-para-semix) | Canal material opcional para SEMIX sin semantizar Linux | Diálogo directo, 07-12 | Propuesta condicionada; sin implementación |
| [NA-0018](#na-0018--disección-constitutiva-del-arranque) | Disección retrospectiva desde login y redistribución por competencia | Diálogo directo, 07-12 | Propuesta de investigación; contraste documental parcial |
| [NA-0019](#na-0019--rootland-y-umbrales-constitutivos) | Rootland preparado por xMETUpeD | Diálogo directo, 07-12 | Precisión del autor; perímetro por definir |
| [NA-0020](#na-0020--pluralidad-de-gestores-en-adminland) | Gestor administrativo especializado para entidades externas | Diálogo directo, 07-12 | Hipótesis; nombre Botnel provisional |
| [NA-0021](#na-0021--sistema-base-común-y-topologías-comm) | Contextualización o especialización ADMIN; sistema central y grupo de trabajo | Diálogo directo, 07-12 | Hipótesis abierta; sin topología aprobada |
| [NA-0022](#na-0022--comm-centralizado-y-estaciones-operativas) | xGNUpeD central, Dernel y Trilobytes propios por estación | Diálogo directo, 07-12 | Precisión del autor; arranque material por definir |
| [NA-0023](#na-0023--reconocimiento-de-soberanías-en-el-grupo-de-trabajo) | Reconocimiento conmutativo y distributivo de estaciones con xGNUpeD propio | Diálogo directo, 07-12 | Precisión del autor; extensión de topología por contrastar |
| [NA-0024](#na-0024--red-federativa-de-computadoras) | Autoridad central máxima o soberanía por computadora en red federativa | Diálogo directo, 07-12 | Formulación del autor; modelo contractual pendiente |
| [NA-0025](#na-0025--política-contractual-y-regímenes-de-soberanía) | Política computacional en monarquía y federación | Diálogo directo, 07-12 | Precisión del autor; formalización pendiente |
| [NA-0026](#na-0026--corte-funcional-del-logon-tty) | Frontera SysVinit, agetty, login y sesión | Diálogo directo, 07-12 | Lectura de fuentes; hipótesis de corte |
| [NA-0027](#na-0027--validación-de-competencia-en-cuatro-modos) | Autenticación, autorización y permisos efectivos en cuatro contextos | Diálogo directo, 07-12 | Hipótesis de diseño; sin implementación |
| [NA-0028](#na-0028--separación-de-secretos-y-acreditaciones) | Texto constitutivo y credenciales independientes | R, 07-12; contraste 09-12 | Principio publicado; diseño no validado |
| [NA-0029](#na-0029--agente-y-autoridad-en-la-evidencia) | Dualidad de agentes y trazabilidad | R/D, 07–08-12; contraste 09-12 | Propuesta de modelado; sin ensayo |
| [NA-0030](#na-0030--portage-y-confinamiento-contractual) | Comparación de superficie con Flatpak | R, 08-12; contraste 09-12 | Hipótesis comparativa; no validada |

| [NA-0038](#na-0038--tabla-de-asignación-y-resolución-de-destinos) | Tabla de asignación y resolución de destinos | Diálogo directo, 09–10-12 | Propuesta; contraste pendiente |
| [NA-0039](#na-0039--excepción-homeostática-y-suministro) | Excepción homeostática y suministro | Diálogo directo, 09–10-12 | Propuesta; contraste pendiente |
| [NA-0040](#na-0040--metacontrato-y-soberanía-de-autoría) | Metacontrato y soberanía de autoría | Diálogo directo, 09–10-12 | Propuesta; contraste pendiente |
| [NA-0041](#na-0041--mgxframework-y-continuidad-de-procedencia) | MGXFramework y continuidad de procedencia | Diálogo directo, 09–10-12 | Propuesta; contraste pendiente |
| [NA-0042](#na-0042--testigo-independiente-y-laboratorio-mínimo) | Testigo independiente y laboratorio mínimo | Diálogo directo, 09–10-12 | Propuesta; contraste pendiente |
| [NA-0043](#na-0043--dimensiones-del-id-y-vigencia-contractual) | Dimensiones del ID y vigencia contractual | Diálogo directo, 09–10-12 | Propuesta; contraste pendiente |
| [NA-0044](#na-0044--constitución-criptográfica-y-autonomía-operativa) | Constitución criptográfica y autonomía operativa | Diálogo 10-12; R complementaria | Propuesta; contraste pendiente |
| [NA-0045](#na-0045--conmutación-protegida-y-operaciones-pendientes) | Conmutación protegida y operaciones pendientes | Diálogo 10-12; R complementaria | Propuesta; contraste pendiente |
| [NA-0046](#na-0046--bytecode-y-estabilidad-de-significado) | Bytecode y estabilidad de significado | Diálogo 10-12; R complementaria | Propuesta; contraste pendiente |
| [NA-0047](#na-0047--soberanía-virtual-y-compatibilidad-dernelizada) | Soberanía virtual y compatibilidad dernelizada | Diálogo 10-12; R complementaria | Propuesta; contraste pendiente |
| [NA-0048](#na-0048--homeostasis-del-método-de-colaboración) | Homeostasis del método de colaboración | Diálogo 10-12; R complementaria | Propuesta; contraste pendiente |

### NA-0001 — Simetría y punto cero

**Premisa del autor:** los sufijos bis, tri y siguientes expresan simetrías argumentales, no inserciones editoriales. El punto 4 es punto cero, centro común y justificación dimensional; 4 bis declara el primer eje y sus estados referenciales; 4 tri declara el segundo desde su angulación; el conjunto admite n ejes. ROOT, Host y xMETUpeD ilustran posibles coargumentos conceptualmente aislados. **Corrección conservada:** el asistente había interpretado inicialmente el punto sin sufijo como primer eje; el autor corrigió esa interpretación. La convención de grafía de sufijos y su aplicación exacta en índices aún no están cerradas; no se renumeran aquí.

**Inferencias ad hoc (I):** expansión longitudinal (cada eje desarrolla sus derivas y referencias sin reescribir los demás); expansión dimensional (incorporar un eje exige justificar su dimensión en el centro común); rectificación transversal (si cambia el fundamento o el vínculo entre ejes, contrastar los coargumentos afectados). El punto cero como «contrato de coherencia dimensional» es una analogía del asistente, no un contrato ejecutable ni una definición matemática aprobada. El aislamiento conceptual no implica independencia material o ausencia de relaciones.

**Puntos de conexión:** [índice vigente del manifiesto](../manifesto/README.md) muestra sufijos usados en la organización previa; [ROOT/COMM/ADMIN](../arquitectura/03-estratos.md) distingue competencias; [Host y Guest](../identidad/10-host-guest.md) delimita identidad; [xMETUpeD](../../zalty/components/xMETUpeD/README.md) delimita interlocución material. Estos tres enfoques permiten contrastar un centro común con diferentes ejes sin equipararlos. [Metodología](metodologia-investigacion.md) proporciona separación de inferencia y decisión.

**Contraste pendiente:** inventariar sufijos reales, identificar centro, ejes, estados referenciales y relaciones justificadas; proponer una matriz antes de renumerar. Si solo existe una continuación temática, no conceder simetría por conveniencia editorial. Estado I/P, sin aprobación de las tres inferencias adicionales.

### NA-0002 — Impresión 3D y control de calidad

**Premisa del autor (06-12):** el resultado de asistencia se parece a una impresión 3D que aún necesita acabado antes de venderse. **I:** distinguir planteamiento, interpretación, generación, retirada de redundancias, ajuste de tolerancias conceptuales, pruebas y aceptación. Una pieza bien impresa puede reproducir un diseño equivocado; coherencia formal no acredita fidelidad semántica. La eficiencia de producción no confiere competencia de certificación.

**Conexiones:** [GCC-R01](../laboratorios/gentoo/aula-gcc/rectificaciones-r01.md) distingue cobertura de fidelidad; [informe de enlaces](../../LINK_CHECK_REPORT.md) acredita controles técnicos acotados, no contenido; [método](metodologia-investigacion.md) separa I, P, E y T. El paralelismo es metodológico, no equivalencia entre fabricación y razonamiento. **Contraste:** revisión humana independiente, muestra bilingüe y criterios explícitos de aceptación. Estado I, pendiente de evaluación general.

### NA-0003 — Hélice del método

**Premisa:** el autor pide incorporar la experiencia de asistencia al efecto hélice. **I:** conservar patrimonios constitutivo, experimental y metodológico diferenciados; mejorar también los mecanismos de producción y verificación, no solo el producto. La detección y corrección de un defecto en el propio generador del árbol es un caso documental concreto, no prueba de una IA sistémica autónoma.

**Conexiones:** [hélice](../manifesto/04-helice-alfa-continuidad.md) describe evolución de métodos y validación independiente; [ME-P01–03](metodologia-investigacion.md#5-pruebas-de-método-p) propone contraste y rechazo; [pulido técnico](../../LINK_CHECK_REPORT.md) registra el defecto de escapes y la prueba de regresión. **Estado:** antecedente metodológico documentado; falta medir transferencia a Zalty y beneficio frente a controles convencionales.

### NA-0004 — Testigos y evidencia

**Premisa:** [testigos de ejecución](../manifesto/horizonte-testigos-semix.md) propone acordar puntos críticos, guardar ID–Action–Reaction y comparar éxitos/fallos. **I (06-12):** historial Git y auditorías son analogías de memoria semiótica, Feed y testigos; criterios de aceptación corresponden a puntos críticos; rectificar auditores ilustra evolución del motor de la hélice. No se afirma que Git implemente la memoria semiótica ni que las auditorías sean SEMIX.

**Conexiones:** [testigos SEMIX](../manifesto/horizonte-testigos-semix.md) fundamenta la selección de evidencia; [Alfa y observabilidad](../propuesta-tecnica/04-alfa-observabilidad-spec.md) delimita informes; [política de navegación](../NAVIGATION.md) establece invariantes verificables. **Contraste:** declarar condición esperada, observación y versión; comparar casos exitosos/negativos. Estado I, analogía candidata.

### NA-0005 — Fundamento ROOT y constitución COMM

**Premisa:** el autor detectó ausencia de xMETUpeD en el resumen ejecutivo. **I (07-12):** delimitar observación material y semiosis mínima ROOT frente a composición de identidad sistémica COMM; conservar HostID v0.1 como antecedente sin asignarle el reparto vigente de autoridad. No se deduce automáticamente una estructura de datos, dos credenciales soberanas ni un ABI.

**Conexiones:** [resumen ejecutivo](../propuesta-tecnica/00-resumen-ejecutivo.md) y [xGNUpeD](../propuesta-tecnica/01-xgnuped-spec.md) delimitan las dos responsabilidades; [anillos](../arquitectura/08-anillos-anclajes-arranque.md) fija precedencias y competencias; [hito ROOT](../../zalty/reingenieria/constitucion-userland/01-hito-root.md) define el corte experimental. **Evolución:** [3e8c8e15](https://github.com/DeRootty/maGNUx/commit/3e8c8e15e1a11bfd5ac2a8fdae0cb83d6d0c71ce) publica la rectificación editorial; falta acreditar interfaces y distribución de campos HostID. Estado integrado editorialmente, prueba pendiente; no aprobación tácita de un ABI.

### NA-0006 — RAM semiótica y límites materiales

**R (28–29-11):** recuperar el diálogo íntegro. Premisa: coexistencia de semiosis y negociación bajo contrato. **I recuperadas:** vincular recursos a actividad, semiosis, contrato, autoridad y continuidad; distinguir identidad funcional de dirección, tamaño y representación material; una independencia semiótica no garantiza independencia material, por ejemplo por falsa compartición de caché. No constituye prueba de que una carga concreta sufra ese problema.

**Conexiones:** [estratos y RAM semiótica](../arquitectura/03-estratos.md) describe atribución y coexistencia; [identidad xGNUpeD](../identidad/07-xgnuped.md) delimita conmutación y demonios; [cuaderno GCC](gcc/README.md) contiene GCC-N32 y N33 sobre representación e interferencia de caché. **Contraste:** medir interferencia, asignación, presupuestos y ABI con cargas controladas; distinguir ROOT material, COMM interpretativo y Alfa observador. Estado R/I/P; aprobación y procedencia exacta pendientes de cotejo.

### NA-0007 — Continuidad identitaria y ventana testigo

**R (28-11–02-12):** ventana temporal y especialización identitaria IPU como propuestas de horizonte; distinguir referencias temporales, tolerancias, degradación y retorno a Trilobytes. **I:** conservar referencias comparables y no actualizar unilateralmente la base ante anomalías; una IPU podría especializar operaciones, pero su existencia no garantiza identidad ni inferencia.

**Conexiones:** [identidad temporal](../manifesto/05-horizonte-identidad-temporal.md) contiene la ventana testigo y programa falsable; [horizonte hardware](horizonte-hardware-zalty.md) acota IPU; [RRPAC R-015](registro-rectificaciones-rrpac.md) recoge la rectificación del autor de que IPU no condiciona Alfa. **Estado:** rectificación documentada; atribución detallada R y pruebas pendientes.

### NA-0008 — Clasificación y validación independiente

**R (01–02-12):** el asistente propuso separar hipótesis, fundamentación, postulado, inferencia, procedimiento, evidencia e integración; R como calidad de recuperación, no categoría conceptual. **I:** la automatización evolutiva no autoriza modificaciones; proponente, verificador y autoridad competente deben distinguirse.

**Conexiones:** [método de maduración](metodologia-investigacion.md) recoge la clasificación y pruebas ME-P01–03; [hélice](../manifesto/04-helice-alfa-continuidad.md) describe la evolución de métodos; [anillos](../arquitectura/08-anillos-anclajes-arranque.md) separa actividad, invocación y concesión. **Estado:** método aprobado según su documento; ejecución pendiente, recuperación de conversación parcial.

### NA-0009 — Contratos y arquetipos

**R (05-12):** el autor distingue aplicaciones y servicios sistémicos y propone derivación tangencial. **I recuperadas:** plantillas por naturaleza de objeto, distinción entre consumo y provisión (compatibles), clasificación constitutivo/arquetípico/derivado y separación de ingeniería, ensayo, acreditación e incorporación. No añadir campos obligatorios al token ni otorgar permisos mediante derivación.

**Conexiones:** [derivación contractual](../relaciones/derivacion-contractual.md) fundamenta trazabilidad y límites; [ámbitos Zamework](../../zalty/components/Dernel/zamework/ambitos-ingenieria.md) desarrolla decisiones separadas; [P-002–006](PENDIENTES.md#p-001-a-p-016--integración-de-este-corte) conserva origen y estado. **Contraste:** probar derivaciones no habilitadas y revocadas; estado R/I, documentado sin implementación acreditada.

### NA-0010 — SEMIX y portabilidad contractual

**R (05-12):** el autor plantea lenguaje/estándar por herencia semiótica y compatibilidad material heterogénea. **I:** nombre SEMIX (aprobado expresamente), modalidades nativa/portable, adaptación por equivalencia contractual y contraste con JVM, Wine/Proton y WebAssembly/WASI como analogías, no identidad de mecanismos. No hay elección de formato, compilador ni gramática.

**Conexiones:** [SEMIX](../lenguajes/semix/README.md) declara modalidades y límites; [máquina](../lenguajes/semix/maquina-semiotica.md) y [compatibilidad](../lenguajes/semix/compatibilidad.md) desarrollan criterios; [antecedentes](../lenguajes/semix/antecedentes.md) distingue mecanismos existentes; [P-007, P-011 y P-014–016](PENDIENTES.md) registra atribuciones. **Contraste:** demostrar equivalencia de capacidades y rechazo de incompatibilidades; nombre aprobado no implica aprobación de implementación.

### NA-0011 — Rectificación de la competencia de licencia

**R (02-12):** la propuesta del asistente de desarrollar agentes especializados de valoración de cumplimiento fue rectificada por el autor. **I anterior:** incluir ese desarrollo en maGNUx; **rectificación:** maGNUx declara las condiciones de inferencia, auditoría y emancipación de licencia, no prescribe ni desarrolla los agentes especializados de valoración.

**Conexiones:** [RRPAC R-017](registro-rectificaciones-rrpac.md) conserva corrección explícita; [política de inferencia](../../LICENSING-AI.md) y [AGENTS](../../AGENTS.md) delimitan competencia. **Estado:** rectificada; conservar como ejemplo de inferencia que excedió el alcance y no reintroducirla sin autorización.

### NA-0012 — Antecedentes por recuperar

**R (mayo–noviembre 2026):** candidatos recuperados parcialmente: versión base como estado/contrato con firmas y migración; repositorios de transición y distinción maGNUx declara/Zalty ensaya; nodo técnico más lectura declarativa de identidad, contrato, autoridad, traza y estado; emergencia de inteligencia a partir de arquetipo y evidencia de continuidad. No se afirma que estos enunciados coincidan literalmente con el diálogo original ni que todos sigan vigentes.

**Conexiones iniciales:** [epílogo](../manifesto/EPILOGO.md) como genealogía; [bus de arranque](../arquitectura/05-bus-arranque.md) para nodos y contratos; [Zortage y repositorios](../../zalty/components/xMETUpeD/zortage/repositorios.md) para mantenimiento; [hélice](../manifesto/04-helice-alfa-continuidad.md) para continuidad. Son puntos de búsqueda, no acreditación del origen. **Siguiente paso:** desglosar cada inferencia con ID individual tras recuperar su fuente y diferenciar aceptación, rectificación o descarte.

### NA-0013 — Suficiencia semiótica de Linux

**Premisa del autor (07-12):** una IA ya puede comenzar a demostrar si Linux soporta la semiosis. **Inferencia I:** invertir la pregunta experimental: acreditar qué capacidades existentes soportan operaciones semióticas antes de proponer modificaciones al kernel. Interpretar ID–Action–Reaction en userland no obliga a que Linux interprete su significado.

**Conexiones:** [fundamento general del kernel](kernel-fundamento-magnux.md), [superficies Linux](../kernel/superficies-expuestas/README.md), [xMETUpeD](../../zalty/components/xMETUpeD/README.md), [hito ROOT](../../zalty/reingenieria/constitucion-userland/01-hito-root.md). Delimitan capacidades materiales, interpretación de contrato y criterio para un eventual anclaje.

**E de alcance local (P01):** Linux 6.18.64 x86_64; se comprobaron memfd, sellado, credenciales de interlocución y transferencia de descriptor; el contrato de prueba denegó ID desconocido y escritura no autorizada; el kernel rechazó pwrite y truncate sobre el objeto sellado (EPERM); SHA-256 del objeto no cambió. Una ejecución comprobada con UID 65534. Fuente SHA-256 df661d22566da5552c5c99d868cd6e20a1d50f3fa3aa75b5244345c8d8be71ee; registro sin privilegios SHA-256 ac0eac573671d4f9668477863dd99a4bf808e8666217d12a6d1c62e4cba72d90. Artefactos entregados en la conversación, todavía no depositados en GitHub. No acredita aislamiento integral, procedencia vanilla del kernel ni arranque real. Estado I/E parcial; reproducción independiente pendiente.

### NA-0014 — Mutación de SysVinit y admisión semiótica

**Premisa del autor (07-12):** abordar xMETUpeD como mutación de SysVinit. **I original:** conservar las responsabilidades materiales de PID 1; comenzar por la decisión de admisión de una operación, separando solicitud, autorización, lanzamiento, disponibilidad y paso al siguiente consumidor. **Rectificación de prioridad:** el autor fija primero el registro de contratos hardware en /boot/metal/; véase [NA-0015](#na-0015--contratos-hardware-como-primer-objetivo). P02 conserva su valor como ensayo posterior. No sustituir fork/exec ni confundir runlevel con autoridad semiótica. Un proceso activo no acredita que esté listo.

**Conexiones:** [práctica 02](../../zalty/reingenieria/constitucion-userland/practicas/02-sysvinit-a-xmetuped.md) define el primer corte fuera de PID 1; [SysVinit 3.01 init.c](https://github.com/slicer69/sysvinit/blob/3.01/src/init.c) (blob 86142824b2f9953448313bc2c038041350570552), start_if_needed, startup y boot_transitions, selecciona entradas, aplica reglas y transita estados; [hito ROOT](../../zalty/reingenieria/constitucion-userland/01-hito-root.md) exige preservar la semilla; [regla de demonios xMETUpeD](../../zalty/components/xMETUpeD/README.md) distingue disponibilidad y retención.

**E de alcance local (P02):** modelo independiente en C17, GCC 14.2.0, Linux 6.18.64 x86_64, UID 65534, dos ejecuciones con seis casos cada una: ausencia de solicitud, denegación, autorización y disponibilidad, vencimiento, piloto ausente y salida previa a confirmación. Solo el caso autorizado y disponible lanzó el consumidor inocuo, con productor vivo al comprobarlo; recuperación simulada disponible y todos los hijos lanzados recogidos. SHA-256 fuente a7e6d5fe942dafdf093d820dcbb9210cbda07d02da18d79de399e38b904883bc. Artefactos de fuente y logs entregados en conversación, no depositados en GitHub. Autorización y ausencia del piloto son entradas simuladas, no autenticación contractual ni fallo real de demonio; la recuperación es otro proceso inocuo, no una TTY. No se modificó ni ejecutó SysVinit, no se arrancó VM, no se ensayó PID 1. No acredita semiosis mínima completa ni éxtasis real del kernel. Siguiente contraste: A/B sobre la semilla y después una mutación aislada, si la evidencia lo justifica. Estado I/E local; aceptación y acreditación Zalackware pendientes.

### NA-0015 — Contratos hardware como primer objetivo

**Postulado del autor (07-12):** el primer objetivo de SysVinit en su transformación a xMETUpeD es dejar constancia en /boot/metal/ de los contratos hardware. Rectifica la prioridad inferida en [NA-0014](#na-0014--mutación-de-sysvinit-y-admisión-semiótica), sin invalidar los resultados locales de P02.

**I:** distinguir inventario material de declaración contractual, y declaración persistente de observación viva. Antes de admitir un consumidor, debe existir una referencia de la capacidad, su operación y su resultado contrastable. El contrato no nace simplemente de la presencia de hardware ni equivale a una concesión automática. Proponer un primer contraste sobre una capacidad no destructiva, identificar fase de disponibilidad y acceso autorizado a /boot/metal/, registrar la declaración y contrastarla; conservar evidencia negativa sin inventar ni sobrescribir contratos. No se decide aquí el formato, la identidad hardware universal, la forma de concesión ni si el registro lo realiza PID 1 o un auxiliar.

**Puntos de conexión:** [hito ROOT](../../zalty/reingenieria/constitucion-userland/01-hito-root.md) ya sitúa ID–Action–Reaction en /boot/metal/; [bus de arranque](../arquitectura/05-bus-arranque.md) diferencia declaración persistente y estado vivo; [superficie de xMETUpeD](../../zalty/components/xMETUpeD/superficies/README.md) distingue observación, invocación y capacidades declaradas; [práctica SysVinit](../../zalty/reingenieria/constitucion-userland/practicas/02-sysvinit-a-xmetuped.md) establece la semilla y el corte experimental; [NA-0013](#na-0013--suficiencia-semiótica-de-linux) exige justificar carencias antes de parchear el kernel.

**Estado:** prioridad declarada expresamente por el autor; inferencias de diseño pendientes de contraste. No se ha escrito ningún contrato hardware real ni mutado SysVinit en esta revisión.

### NA-0016 — Semiosis hardware y contratos de driver

**Formulación del autor (07-12):** existe semiosis hardware, seguida de semiosis software de primer nivel y sucesivos estratos hasta Trilobytes. La semiosis hardware puede situarse a nivel de driver; los drivers deberían incorporar contratos semióticos.

**I:** el driver constituye una frontera de interlocución entre el comportamiento material y su exposición al software. No confundir el dispositivo, su instancia, el driver, la capacidad concreta y el identificador de un contrato. El contrato de origen material expresa ID–Action–Reaction con condiciones y límites verificables; xMETUpeD reconoce, contrasta y deja constancia de esas declaraciones en /boot/metal/. Una capacidad expuesta no equivale a autorización de uso. La Reaction esperada se distingue del resultado observado. Los estratos superiores consumen y componen capacidades sin exigir que el driver conozca sus entidades funcionales emergentes. Esta semiosis escalonada es una interpretación de diseño, no una propiedad acreditada de Linux.

**Puntos de conexión:** [NA-0015](#na-0015--contratos-hardware-como-primer-objetivo) establece el registro hardware como primera mutación de SysVinit; [hito ROOT](../../zalty/reingenieria/constitucion-userland/01-hito-root.md) delimita declaración y evidencia; [xMETUpeD](../../zalty/components/xMETUpeD/README.md) establece el criterio de carencia demostrada antes de modificar Linux; [superficies Linux](../kernel/superficies-expuestas/README.md) distingue ABI y exposición; [estratos](../arquitectura/03-estratos.md) fundamenta composición de entidades superiores. Contraste técnico D: [modelo de dispositivos Linux](https://docs.kernel.org/driver-api/driver-model/overview.html), [vinculación de drivers](https://docs.kernel.org/driver-api/driver-model/binding.html), [reglas de acceso a sysfs](https://docs.kernel.org/admin-guide/sysfs-rules.html) y [ABI Linux](https://docs.kernel.org/admin-guide/abi.html). Estos mecanismos ofrecen evidencia e interfaces, no implementan los contratos maGNUx.

**P:** distinguir dos vías: descriptor contractual asociado externamente al driver existente, como adaptación experimental sin parchear el kernel; y declaración nativa por drivers o subsistemas futuros, si se justifica la necesidad. No se decide formato, ABI, ubicación interna, identificador universal ni mecanismo de concesión. Candidato inicial: una capacidad de lectura no destructiva, documentar procedencia, versión, vinculación efectiva, condiciones, resultado esperado y observado; probar incompatibilidad y desaparición del recurso sin inventar disponibilidad. No todas las capacidades hardware tienen driver individual ni se exponen por sysfs; pueden proceder de firmware, buses o subsistemas del kernel.

**Estado:** propuesta del autor registrada, inferencias y alternativas pendientes de revisión; ninguna modificación de drivers, escritura real en /boot/metal/ ni prueba nueva ejecutada.

### NA-0017 — Canal opcional para SEMIX

**Planteamiento del autor (07-12):** Linux no necesita ser semiótico; si se requiere un canal de comunicación específico, estudiar su incorporación como opción de configuración, ejemplificada mediante CONFIG_SEMIX.

**I:** separar soporte material, transporte de declaraciones y significado contractual. Priorizar interfaces existentes (sysfs, ioctl, Generic Netlink, según necesidad); si una carencia imprescindible queda demostrada, estudiar una interfaz mínima, genérica, versionada y opcional. CONFIG_SEMIX=y sería una hipótesis de nombre de símbolo Kconfig, no una opción existente acreditada ni una implementación. Un símbolo bool puede habilitar o excluir código mediante Kbuild; un tristate permitiría m solo si el diseño admite módulo y sus dependencias y fase de arranque lo permiten. No basta añadir una línea a .config: requiere código, integración, permisos, ABI y pruebas. El canal no interpreta todo SEMIX, no incorpora política distributiva y no concede competencias por activación. Linux conserva arbitraje y protección; xMETUpeD interpreta y registra contratos en /boot/metal/ y los estratos superiores componen su significado. Una extensión genérica no debería imponer dependencia de maGNUx a los demás usuarios del kernel.

**Puntos de conexión:** [NA-0013](#na-0013--suficiencia-semiótica-de-linux) exige acreditar primero las interfaces existentes; [NA-0016](#na-0016--semiosis-hardware-y-contratos-de-driver) delimita descriptor asociado y declaración nativa; [xMETUpeD](../../zalty/components/xMETUpeD/README.md) condiciona los anclajes a carencias demostradas; [SEMIX](../lenguajes/semix/README.md) separa lenguaje/estándar de implementación y no exige Linux; [superficies](../kernel/superficies-expuestas/README.md) diferencia Kconfig, ABI y Netlink. Contraste documental: [Kconfig 6.18](https://docs.kernel.org/6.18/kbuild/kconfig-language.html) y [Netlink](https://docs.kernel.org/userspace-api/netlink/intro.html).

**P:** definir una necesidad concreta y probar interfaz nativa, alternativa modular y, solo si insuficientes, anclaje mínimo. Comparar arranque y operación con opción desactivada/activada, ausencia del consumidor, acceso denegado, versiones incompatibles y coste. No se aprueba nombre, ABI, transporte, parche ni dependencia de arranque. Estado I/P, sin ejecución.

### NA-0018 — Disección constitutiva del arranque

**Planteamiento del autor (07-12):** diferenciar el aparato que habilita el login como punto final de la constitución del Userland; localizar su inicio y aislar el tramo que corresponda a Trilobytes como servicio logon. Identificar las operaciones de montaje de nodos sobre anclajes ya disponibles para atribuirlas a Dernel. Aislar las competencias de comunicación, protocolos internos e intercambio de datos de sesión para xGNUpeD, cuando se encuentren en el recorrido SysVinit.

**I:** investigar retrospectivamente desde el login hasta el kernel siguiendo el grafo de dependencias efectivo, y después reconstruir por competencias en orden constitutivo. No presuponer cuatro bloques contiguos de init.c: distinguir decisión, ejecución delegada, recurso, precondición, resultado y autoridad. Separar el inicio técnico del espacio de usuario Linux (primer /init o /sbin/init) del umbral Userland definido en maGNUx. Dernel habilita este último mediante licencia y organización; Trilobytes verifica condiciones y presenta logon, no crea por ello todo el Userland ni sustituye necesariamente autenticación y credenciales. Examinar el intervalo de preparación de sesión sin atribuir de antemano todos sus mecanismos a Trilobytes. El montaje de fundamento material y los anclajes indispensables para /boot/metal/ pertenecen a ROOT; la composición y política de montaje de nodos administrativos sobre recursos disponibles son candidatos de ADMIN; la ejecución material sigue bajo kernel. COMM constituye canales, identidades y relaciones comunicativas; el driver y el transporte material permanecen bajo ROOT, la configuración administrativa de demonios bajo Dernel, la representación y apertura de sesión bajo Trilobytes. El idioma de las aplicaciones debe desglosarse en ABI, protocolos y formatos de intercambio, no presumir que SysVinit los implementa.

**Puntos de conexión:** [estratos](../arquitectura/03-estratos.md) distingue Adminland, Userland y atribución de recursos; [xGNUpeD](../identidad/07-xgnuped.md) define constitución distributiva y negociación; [Dernel](../identidad/09-dernel.md) define administración; [Trilobytes](../identidad/08-trilobytes.md) define representación; [práctica SysVinit](../../zalty/reingenieria/constitucion-userland/practicas/02-sysvinit-a-xmetuped.md) identifica selección/lanzamiento de procesos; [NA-0015](#na-0015--contratos-hardware-como-primer-objetivo) mantiene prioridad de registro hardware. Contraste D: [inittab Slackware64 15.0](https://slackware.nl/slackware/slackware64-15.0/source/a/sysvinit-scripts/scripts/inittab) declara rc.S, rc.M, agetty y rc.4; [rc.M](https://slackware.nl/slackware/slackware64-15.0/source/a/sysvinit-scripts/scripts/rc.M) invoca rc.inet1, rc.messagebus, rc.elogind o rc.consolekit y montajes adicionales, mostrando competencias mezcladas en un script. No equivale al mapa efectivo de una instalación; rc.S no pudo inspeccionarse directamente en esta revisión.

**P:** construir mapa por operación (fuente y versión, llamador, ejecutor, interfaces, entradas, efectos, dependencias, fase, competencia candidata, evidencia, destino y criterio de conservación/extracción). Contrastar con arranque de semilla y traza hasta login; preservar obligaciones PID 1, rescate y apagado. Identificar cortes y comprobarlos de forma aislada antes de trasladar código. Estado I/P, sin ejecución ni asignación definitiva de archivos. No altera la prioridad de contratos hardware ni los postulados vigentes del manifiesto.

### NA-0019 — Rootland y umbrales constitutivos

**Precisión del autor (07-12):** xMETUpeD prepara Rootland. **I:** distinguir cada dominio constituido del componente que lo prepara y del siguiente consumidor: kernel → xMETUpeD → Rootland → xGNUpeD → Adminland → Dernel → Userland → Trilobytes → sesión. Los dominios no son necesariamente particiones físicas de RAM, espacios de nombres Linux ni directorios; Rootland no equivale a /root. No se afirma que cada dominio solo pueda albergar un consumidor.

**Conexiones:** [NA-0015](#na-0015--contratos-hardware-como-primer-objetivo) establece el patrimonio contractual material; [NA-0018](#na-0018--disección-constitutiva-del-arranque) propone localizar umbrales mediante disección de la semilla; [estratos](../arquitectura/03-estratos.md) distingue Adminland y Userland; [xMETUpeD](../../zalty/components/xMETUpeD/README.md) delimita competencias y continuidad hacia COMM. **Estado:** denominación y preparación de Rootland expresadas por el autor; definición completa y criterios de disponibilidad pendientes. No se modifica la arquitectura canónica desde esta nota.

### NA-0020 — Pluralidad de gestores en Adminland

**Planteamiento del autor (07-12):** si Dernel (duped 01), cargado en Adminland, quiere habilitar capacidades mecánicas a un servicio externo y ofrecerle una interfaz de sesión, estudiar la carga en Adminland de otro gestor de naturaleza Dernel, con denominaciones candidatas Botnel, Andernel, Andrernel o Mernel.

**I:** distinguir el dominio administrativo de su gestor constitutivo; Adminland podría albergar gestores especializados que ejercen competencias delimitadas para distintos tipos de entidades operativas. Botnel es nombre provisional para un gestor de sesiones/operación de máquinas o servicios externos, no una nueva autoridad soberana. Distinguir gestión y licencia de la capacidad (ADMIN), interlocución y protocolo (COMM), recurso físico y arbitraje (ROOT), y presentación de una interfaz de sesión (Trilobytes o modalidad por determinar). Una sesión de máquina no necesita GUI ni login humano, pero sí identidad comprobada, ámbito, condiciones, vigencia, resultado observable y revocación. La mera conexión no concede acceso a actuadores. No se decide si la instancia especializada recibe delegación de Dernel, es un gestor paralelo con contrato propio, comparte código o se implementa como servicio; estas son alternativas de diseño. Tampoco se asigna duped 02, que ya es identificador de trabajo de Zamework.

**Puntos de conexión:** [NA-0019](#na-0019--rootland-y-umbrales-constitutivos) separa dominio y constituyente; [Dernel](../identidad/09-dernel.md) expresa licencia operativa, límites y revocación, y admite actividad no interactiva; [componente Dernel](../../zalty/components/Dernel/README.md) conserva duped 01 como servicio constitutivo y delimita ADMIN; [Trilobytes](../../zalty/components/Trilobytes/README.md) distingue sesión, representación e intermediación; [derivación contractual](../relaciones/derivacion-contractual.md) impide que una derivación amplíe unilateralmente competencia; [estratos](../arquitectura/03-estratos.md) separa control material, comunicación y administración. La posibilidad de gestores paralelos no está acreditada por estos documentos: constituye una nueva línea de investigación.

**P:** modelar un servicio externo con operación inocua y resultado observable, identidad propia y capacidad limitada; contrastar acceso admitido, fuera de alcance, revocado, caída del gestor y coexistencia con Dernel sin interferir en sesiones independientes. Definir autoridad de admisión, relación entre gestores, dependencia de xGNUpeD y quién materializa el logon de máquina antes de asignar código o nuevos identificadores. No se han ejecutado ensayos ni cambiado componentes. Estado I/P.

### NA-0021 — Sistema base común y topologías COMM

**Planteamiento del autor (07-12):** estudiar tanto una interfaz administrativa diferenciada como la contextualización de la carga mediante un argumento de duped 01; preferencia por aislar las distintas naturalezas que se comunican con el sistema base. Para varias computadoras con base común, distinguir servidor centralizado, que arranca xMETUpeD y carga xGNUpeD, y trabajo en grupo, en el que cada miembro aporta su propio xGNUpeD. Queda por definir cómo se manifiestan las máquinas en el servidor y cómo se relacionan las workstation.

**I:** separar identidad material local, pertenencia al sistema común, competencia comunicativa y licencia operativa. Una base común no implica un kernel físico único, identidad material indistinta ni autoridad ROOT remota automática. En una topología centralizada, estudiar xGNUpeD central como punto de constitución/coordinación y distintas formas de representación de estaciones; no se presupone que carezcan de soporte local. En grupo, estudiar interlocución entre instancias xGNUpeD con identidad propia, acuerdos de pertenencia, capacidades ofrecidas y límites; no se presupone simetría de permisos, consenso distribuido ni ausencia de coordinador. Contextualizar duped 01 y especializar gestores son alternativas de implementación, eventualmente complementarias: aislamiento de competencias no obliga a duplicar mecanismos. Un argumento contextual no constituye permiso. La naturaleza de una entidad, su función en la topología y su interfaz de sesión son dimensiones distintas.

**Conexiones:** [NA-0020](#na-0020--pluralidad-de-gestores-en-adminland) estudia gestores especializados; [NA-0019](#na-0019--rootland-y-umbrales-constitutivos) separa dominio y constituyente; [xGNUpeD](../identidad/07-xgnuped.md) define identidad sistémica y constitución distributiva; [componente COMM](../../zalty/components/xGNUpeD/README.md) delimita negociación y precedencias; [Host/Guest](../identidad/10-host-guest.md) distingue entidad material y actividad delegada (sus diagramas históricos deben leerse con la prioridad vigente de xMETUpeD); [estratos](../arquitectura/03-estratos.md) delimita competencias. Estas conexiones fundamentan la pregunta, no acreditan una red maGNUx.

**P:** definir casos de servidor central y grupo de trabajo sobre dos o más máquinas, especificar identidad y autoridad local, quién declara el sistema común, procedimiento de incorporación, exposición de capacidades, retirada y comportamiento ante desconexión. Separar pertenencia de autorización de uso. No se asignan protocolos, daemon IDs, topología definitiva ni código. Estado I/P, sin ejecución; la conversación queda abierta.

### NA-0022 — COMM centralizado y estaciones operativas

**Precisión del autor (07-12):** si existe un xGNUpeD centralizado, cada estación conectada solo debe cargar su Dernel y Trilobytes. Esta formulación delimita la alternativa centralizada de [NA-0021](#na-0021--sistema-base-común-y-topologías-comm): no se requiere una instancia constitutiva propia de xGNUpeD en cada estación, a diferencia del trabajo en grupo.

**I:** separar unidad sistémica COMM de pluralidad operativa ADMIN y de sesión. El xGNUpeD central proporciona el fundamento comunicativo común y las condiciones de habilitación del Adminland que consumen los Dernel de las estaciones; cada Dernel habilita su Userland y cada Trilobytes presenta su sesión. Adminland común expresa una relación lógica, no necesariamente memoria, permisos ni espacio de procesos compartidos. Cada Dernel requiere identidad y ámbito delimitados, sin deducir una autoridad indiscriminada sobre otras estaciones. La expresión «solo cargar Dernel y Trilobytes» se refiere a los componentes constitutivos maGNUx de la estación: no elimina la necesidad de soporte material local, arranque, ejecución y comunicación inicial. No se decide aquí si la estación emplea un auxiliar mínimo, arranque por red, un adaptador o algún otro mecanismo para acceder al fundamento central, ni cómo se reconocen sus recursos locales. No se presupone que el ROOT del servidor pueda arbitrar directamente hardware remoto.

**Puntos de conexión:** [NA-0021](#na-0021--sistema-base-común-y-topologías-comm) distingue topologías; [NA-0019](#na-0019--rootland-y-umbrales-constitutivos) separa dominio y componente constitutivo; [NA-0020](#na-0020--pluralidad-de-gestores-en-adminland) admite estudiar pluralidad de gestores; [xGNUpeD](../../zalty/components/xGNUpeD/README.md) delimita habilitación del tramo ADMIN; [Dernel](../../zalty/components/Dernel/README.md) delimita licencia operativa; [Trilobytes](../../zalty/components/Trilobytes/README.md) delimita apertura de sesión. La topología centralizada es una precisión nueva, no una funcionalidad ya acreditada de esos componentes.

**P:** investigar la incorporación de una estación con soporte material mínimo, sin xGNUpeD constitutivo propio, el acceso a la semiosis de COMM central, la delimitación de recursos y sesiones, y la pérdida/restauración de conexión. Contrastar dos estaciones concurrentes y rechazo de solicitudes cruzadas no autorizadas. No se fija protocolo, modalidad de arranque, ABI ni dependencia de disponibilidad permanente. Estado I/P, sin ejecución; la precisión del autor se conserva sin alterar todavía los documentos constitutivos.

### NA-0023 — Reconocimiento de soberanías en el grupo de trabajo

**Precisión del autor (07-12):** cuando cada estación dispone de su propio xGNUpeD, el servidor debe estar habilitado, mediante sus propiedades conmutativa y distributiva, para reconocer cada máquina y su configuración soberana y semiótica. No es el supuesto centralizado de [NA-0022](#na-0022--comm-centralizado-y-estaciones-operativas), donde las estaciones consumen el xGNUpeD central.

**I:** extender el reconocimiento de diversidad distributiva y compatibilidad conmutativa desde el contexto de una máquina al de relaciones entre máquinas. Distinguir declaración de identidad y configuración de cada estación, reconocimiento de esa declaración por el servidor, contraste de compatibilidad y autorización de una relación concreta. Reconocer una configuración no implica conmutar a ella, modificarla, absorber su soberanía ni aceptar todos sus contratos. La propiedad asociativa y la comunicativa pueden aportar condiciones de pertenencia e interlocución, sin añadir nuevas propiedades a xGNUpeD. El servidor puede actuar como interlocutor de configuraciones heterogéneas; no se le presume competencia ROOT o ADMIN remota. Mantener el límite vigente: el conjunto conmutativo admitido se delimita al compilar xGNUpeD y se apoya en recursos /LoaD/; no deducir reconocimiento operativo universal de una declaración desconocida ni cargar código ajeno automáticamente. La extensión a redes es una hipótesis nueva, no una capacidad implementada.

**Puntos de conexión:** [NA-0021](#na-0021--sistema-base-común-y-topologías-comm) distingue topologías; [NA-0022](#na-0022--comm-centralizado-y-estaciones-operativas) precisa la alternativa centralizada; [identidad xGNUpeD](../identidad/07-xgnuped.md) define las cuatro propiedades de una identidad sistémica y distingue linaje y compatibilidad; [compatibilidad conmutativa y /LoaD/](load-compatibilidad-xgnuped.md) delimita conjunto admitido y recursos; [componente COMM](../../zalty/components/xGNUpeD/README.md) delimita interlocución y competencia; [Host/Guest](../identidad/10-host-guest.md) separa identidad material y actividad delegada. Las referencias fundamentan la inferencia, no acreditan todavía el reconocimiento entre hosts.

**P:** definir un contraste con dos estaciones de configuración distinta, un perfil conocido y otro no admitido o incompatible, y comprobar reconocimiento diferenciado, rechazo o relación limitada según contrato, coexistencia sin sustitución de configuraciones y retirada/reincorporación. Separar identidad declarada de autenticidad y vigencia comprobadas. No se asignan protocolos, formatos de intercambio, régimen de confianza ni facultades de administración remota. Estado I/P, sin ejecución; la precisión del autor queda registrada sin alterar el manifiesto.

### NA-0024 — Red federativa de computadoras

**Planteamiento del autor (07-12):** configurar un servidor como autoridad máxima o cada computadora como soberana dentro de una red denominada red federativa de computadoras.

**I:** distinguir topología física, distribución de componentes y régimen de autoridad. Un servidor puede coordinar una federación sin adquirir por ello soberanía sobre cada miembro; en el régimen centralizado su autoridad máxima se ejerce dentro del ámbito constitutivo declarado, sin presumir control material ilimitado sobre hardware remoto. En el régimen federativo cada Host conserva su identidad y autoridad propia, aporta su xGNUpeD y establece relaciones de asociación mediante contratos entre sistemas. La autoridad sobre recursos compartidos o servicios comunes puede delimitarse por acuerdo explícito; no se presume igualdad de permisos, consenso distribuido ni aceptación automática. Diferenciar pertenencia a la red, reconocimiento de configuración, concesión de capacidad y revocación. Esta distinción permite estudiar la distribución de soberanía como dimensión independiente de la presencia de un servidor físico.

**Puntos de conexión:** [NA-0021](#na-0021--sistema-base-común-y-topologías-comm) distingue topologías; [NA-0022](#na-0022--comm-centralizado-y-estaciones-operativas) precisa COMM central y estaciones; [NA-0023](#na-0023--reconocimiento-de-soberanías-en-el-grupo-de-trabajo) extiende reconocimiento distributivo/conmutativo; [xGNUpeD](../identidad/07-xgnuped.md) define las cuatro propiedades; [Host/Guest](../identidad/10-host-guest.md) separa identidad material y operación delegada; [derivación contractual](../relaciones/derivacion-contractual.md) fundamenta límites de competencias derivadas; [NA-0001](#na-0001--simetría-y-punto-cero) ofrece criterio candidato para tratar los regímenes centralizado y federativo como ejes documentales distintos bajo un centro común, sujeto a revisión del índice.

**P:** definir autoridad de ingreso y salida, autenticidad, capacidades ofrecidas, acuerdo y revocación, conflicto de decisiones, continuidad durante desconexión y reconciliación al retorno. Comparar un régimen centralizado y uno federativo sin confundir coordinación con soberanía. No se asigna protocolo, autoridad federativa adicional, arquitectura de consenso ni topología definitiva. Estado I/P, sin ejecución; la denominación del autor se conserva y no se modifica aún el manifiesto.

### NA-0025 — Política contractual y regímenes de soberanía

**Precisión del autor (07-12):** los modos de soberanía computacional se denominan monarquía y federación. Sus políticas se refieren a los contratos que se habilitan para cada modo. El significado de política computacional es distinto del de la política de gobiernos en un contexto geográfico. Se rectifica la formulación previa del asistente que excluía el carácter político y reducía estos términos a analogías arquitectónicas.

**I:** distinguir soberanía (titularidad de autoridad constitutiva), régimen (organización de autoridades y relaciones), política (criterios que gobiernan la habilitación y el ejercicio de competencias), contrato (expresión semiótica de condiciones de una relación) y competencia (capacidad legítimamente concedida). En monarquía, la política contractual deriva de la autoridad central dentro de su ámbito; en federación, cada computadora conserva su soberanía y las relaciones comunes se habilitan por acuerdos entre autoridades competentes. La política no equivale a la mera conectividad ni a una implementación de transporte. La topología material, la distribución de componentes y el régimen de autoridad son dimensiones distinguibles, aunque sus realizaciones puedan depender entre sí. No se presupone que los dos regímenes admitan idénticas operaciones, transición dinámica o conmutación sin reconstrucción.

**Puntos de conexión:** [NA-0024](#na-0024--red-federativa-de-computadoras) distingue regímenes de autoridad; [NA-0022](#na-0022--comm-centralizado-y-estaciones-operativas) y [NA-0023](#na-0023--reconocimiento-de-soberanías-en-el-grupo-de-trabajo) delimitan las dos configuraciones; [xGNUpeD](../identidad/07-xgnuped.md) define las propiedades asociativa, conmutativa, distributiva y comunicativa; [estratos](../arquitectura/03-estratos.md) distingue competencias; [derivación contractual](../relaciones/derivacion-contractual.md) impide ampliar unilateralmente las capacidades delegadas; [NA-0001](#na-0001--simetría-y-punto-cero) fundamenta una familia documental candidata con centro común de regímenes de soberanía, eje monarquía y eje federación.

**P:** definir y comparar políticas de incorporación, concesión, ejercicio y revocación en ambos regímenes, incluyendo rechazo, desacuerdo entre autoridades y pérdida de conexión. Contrastar que un cambio de política no atribuya automáticamente competencias materiales ni altere una soberanía sin autorización. No se define aún lenguaje de políticas, formato contractual, protocolo ni transición entre regímenes. Estado I/P, sin ejecución; la precisión del autor queda registrada en el cuaderno, no incorporada aún al manifiesto.

### NA-0026 — Corte funcional del Logon TTY

**Origen:** el autor pide iniciar la disección por login, con destino candidato Trilobytes. Se toma Slackware64 15.0 original como referencia documental, no su conjunto actualizado de paquetes.

**D:** [inittab](https://slackware.nl/slackware/slackware64-15.0/source/a/sysvinit-scripts/scripts/inittab) declara runlevel 3, rc.S sysinit, rc.M wait y c1–c6 respawn agetty. [SysVinit 3.01 init.c](https://github.com/slicer69/sysvinit/blob/3.01/src/init.c) líneas 1877–1917 selecciona por runlevel y flags; 1326–1356 startup marca WAITING para WAIT y llama spawn; 1265–1306 registra INIT_PROCESS y ejecuta el programa. WAIT acredita terminación, no disponibilidad semiótica del entorno. [Paquete original util-linux 2.37.3](https://packages.slackware.com/?f=&p=util-linux-2.37.3-x86_64-1.txz&r=slackware64-15.0) contiene sbin/agetty y bin/login. [agetty.c v2.37.3](https://github.com/util-linux/util-linux/blob/v2.37.3/term-utils/agetty.c) 406–439 procesa argumentos, abre TTY y configura termios; 498–524 recibe y comprueba nombre; 550–571 ejecuta login mediante execv. [login.c v2.37.3](https://github.com/util-linux/util-linux/blob/v2.37.3/login-utils/login.c) 937–969 autenticación PAM, 1001–1027 estado de cuenta, 1044–1064 credenciales y sesión PAM, 1405–1524 consulta cuenta, grupos, entorno, fork, setuid y shell; 1105–1133 supervisión de hijo y limpieza PAM. Se inspeccionaron fuentes upstream de las etiquetas indicadas y listado de paquete, no se verificó equivalencia binaria ni parches efectivos de la semilla.

**I:** separar activación del servicio Logon, diálogo de identificación, autenticación, licencia administrativa, materialización de credenciales, preparación y presentación de sesión, y cierre. Trilobytes puede constituir la interfaz Logon sobre util-linux sin reinventar PAM ni trasladar potestades ADMIN/ROOT; Dernel define condiciones de habilitación del Userland y autorización de sesión; el kernel materializa credenciales y protege TTY; conservar ciclo PID 1/respawn, limpieza y rescate. Primer punto de estudio: entrada c1 y el relevo agetty→login. No es un corte lineal de init.c: los programas de acceso pertenecen a util-linux.

**Puntos de conexión:** [NA-0018](#na-0018--disección-constitutiva-del-arranque) propone disección retrospectiva; [NA-0019](#na-0019--rootland-y-umbrales-constitutivos) distingue dominios; [Trilobytes](../../zalty/components/Trilobytes/README.md) distingue apertura y representación de sesión; [Dernel](../../zalty/components/Dernel/README.md) habilita Userland; [práctica SysVinit](../../zalty/reingenieria/constitucion-userland/practicas/02-sysvinit-a-xmetuped.md) conserva PID 1 y semilla; [NA-0015](#na-0015--contratos-hardware-como-primer-objetivo) mantiene prioridad de la primera mutación de xMETUpeD.

**P:** primero fijar versión y configuración reales de paquetes en VM semilla, PAM efectiva y dependencias; observar árbol de procesos y transiciones TTY disponible, identidad presentada, autenticación, licencia, sesión, cierre y relanzamiento, incluyendo rechazo y pérdida de disponibilidad. Contrastar el servicio Logon candidato mediante intermediación acotada sin eludir autenticación, sin modificar PID 1 ni trasladar código hasta acreditar semilla. No hay ejecución ni nueva implementación. No se asigna pid físico ni se confunde proceso de sesión Linux con dominio semiótico.

### NA-0027 — Validación de competencia en cuatro modos

**Planteamiento del autor (07-12):** cuatro accesos posibles a estados del arranque (ROOT, COMM, ADMIN y USER) sugieren cuatro formas de validación respecto de los permisos habilitados ante el kernel.

**I:** separar autenticación de identidad, disponibilidad del dominio, autorización contextual por la autoridad competente y materialización/limitación efectiva por Linux. No se requieren cuatro bases de contraseñas ni cuatro mecanismos de autenticación; pueden estudiarse perfiles PAM diferenciados y un mecanismo común de autenticación con políticas distintas, sin decidir su implementación. Elegir modo, disponer de TTY, invocar demonio o recibir un prompt no concede competencia. USER es operación ordinaria bajo licencia, no cuarta autoridad soberana; pid 01 no concede delegaciones en nombre de ROOT, COMM o ADMIN. En ROOT/COMM/ADMIN el acceso de mantenimiento debe conservar dependencias mínimas y no exigir Trilobytes ya operativo. No se presume que un modo herede automáticamente todas las competencias de los anteriores. Linux valida credenciales y permisos efectivos (UID/GID, capabilities, controles de acceso, según recurso), no conoce por defecto los nombres semióticos; los contratos requieren mediación y restricciones exigibles. Una shell con privilegios root irrestrictos podría eludir controles de userland: no basta con cambiar prompt, UID nominal ni etiquetas. La elección de modo tampoco modifica CPL x86.

**Conexiones:** [anillos y regla de invocación](../arquitectura/08-anillos-anclajes-arranque.md) delimita los cuatro modos, demonios y concesión no automática; [NA-0026](#na-0026--corte-funcional-del-logon-tty) separa agetty, autenticación PAM, credenciales y shell; [Dernel](../../zalty/components/Dernel/README.md) delimita licencia; [Trilobytes](../../zalty/components/Trilobytes/README.md) distingue función básica y triple delegación de intermediación; [credenciales Linux](https://docs.kernel.org/security/credentials.html) y [capabilities(7)](https://man7.org/linux/man-pages/man7/capabilities.7.html) fundamentan la separación entre autorización semiótica y aplicación material; [pam(3)](https://man.archlinux.org/man/pam.3.en) distingue autenticación, cuenta y sesión.

**P:** definir una matriz sujeto/modo/acción/recurso/condición/resultado esperado y observado, con casos de identidad válida sin competencia, modo no disponible, acción fuera de alcance, revocación y recuperación sin capas superiores. Ensayar primero con semilla y operaciones inocuas, sin cambiar SysVinit ni crear perfiles PAM reales hasta delimitar credenciales y mecanismos de aplicación. No se decide reparto de capabilities, identificadores, políticas de seguridad, número de contraseñas ni formato de contrato. Estado I/P, sin ejecución.

### NA-0028 — Separación de secretos y acreditaciones

**Premisa del autor:** material textual aportado durante instalación para la protección de accesos máquina ROOT, COMM y ADMIN; contraseña orgánica establecida en primer acceso humano autorizado. Recuperación parcial de la respuesta del 07-12, 17:31 UTC, y revisión del 08-12; no se dispone del diálogo íntegro.

**I:** un texto literario conocido no garantiza entropía secreta. Separar material constitutivo, secretos efectivos por autoridad y credenciales orgánicas; estudiar aleatoriedad independiente y almacenamiento protegido. Independencia no significa eliminar el vínculo constitutivo de la acreditación máquina. Cambiar una contraseña humana no debe por sí solo invalidar servicios autónomos autorizados. Distinguir autenticación, cifrado y autorización; no registrar secretos en evidencia.

**Conexiones y evidencia:** [anillos, sección 6](../arquitectura/08-anillos-anclajes-arranque.md#6-dualidad-de-acreditación-orgánica-y-computacional) recoge expresamente el principio aprobado y las condiciones criptográficas pendientes; [NA-0027](#na-0027--validación-de-competencia-en-cuatro-modos) distingue acreditación y permiso efectivo. La aprobación documental del principio no acredita algoritmos ni todas las inferencias.

**P:** contrastar separación, primer acceso autorizado, renovación y recuperación, y continuidad de servicios al revocar una sesión humana. Sin algoritmo, KDF, custodia o implementación aprobados; sin ensayo.

### NA-0029 — Agente y autoridad en la evidencia

**Premisa del autor:** dualidad orgánica/computacional para identidades funcionales y posterior ampliación a Metal Users ROOT, COMM, ADMIN y Alfa. Recuperación parcial de respuestas del 07-12 y revisión del 08-12; contraste documental.

**I:** distinguir carga, constitución, habilitación, acreditación del agente y concesión de competencia; no son necesariamente simultáneas. Distinguir origen del acto, autoridad ejercida y contrato en evidencia. Origin, Authority y Contract son metadatos candidatos, no campos aprobados de ID–Action–Reaction. La sesión orgánica no sustituye al usuario máquina. La clasificación anterior de USER en NA-0027 se lee a la luz de la ampliación Metal Users, sin borrar la formulación histórica ni convertir Alfa en cuarta autoridad soberana.

**Conexiones y evidencia:** [anillos, secciones 6 y 7](../arquitectura/08-anillos-anclajes-arranque.md) documentan dualidad, ampliación y propuesta de trazabilidad; [Metal Users](../identidad/12-usuario-alfa.md) distingue agentes e identidades; [RRPAC](registro-rectificaciones-rrpac.md) R-019 registra la ampliación; [NA-0026](#na-0026--corte-funcional-del-logon-tty) y [NA-0027](#na-0027--validación-de-competencia-en-cuatro-modos) delimitan sesión y permiso.

**P:** comprobar procedencia verificable y rechazo de atribución autodeclarada; no confundir fallo de Trilobytes con aborto automático de la soberanía. Sin formato aprobado ni evidencia experimental.

### NA-0030 — Portage y confinamiento contractual

**Premisa del autor:** aplicar las jerarquías de privilegios maGNUx a Portage y reconsiderar su superficie de vulnerabilidad frente a Flatpak.

**I recuperada:** separar protección de recursos constitutivos ROOT, descarga y verificación de procedencia COMM, autorización de configuración/dependencias/instalación ADMIN y solicitud/uso ordinario USER. Compilar sin privilegios cuando sea viable, instalar mediante autorización contractual y aplicar límites efectivos mediante mecanismos Linux. Instalar una capacidad no concede autoridad de ejecución. Podría estudiarse confinamiento de aplicaciones nativas comparable al de Flatpak, pero los demonios, intérpretes y mediadores también agregan superficie. No se demuestra menor exposición ni equivalencia de aislamiento.

**Límite y rectificación preventiva:** el reparto es candidato para el sistema con estratos disponibles; no sustituye el mantenimiento ROOT autónomo ni el alcance limitado de Zortage en R1. La verificación de origen no garantiza ausencia de código malicioso. No se presume que Portage ya implemente contratos ni que toda compilación o fase de instalación pueda ejecutarse sin privilegios.

**Conexiones y evidencia:** recuperación parcial de respuesta del 08-12, 19:44 UTC. [Zortage](../../zalty/components/xMETUpeD/zortage/README.md) delimita mantenimiento ROOT, perfiles y plan autorizado; [traza Portage](../laboratorios/gentoo/03-traza-portage.md) aporta método de inspección de fases y dependencias; [derivación contractual](../relaciones/derivacion-contractual.md) separa capacidad y autorización; [NA-0027](#na-0027--validación-de-competencia-en-cuatro-modos) exige aplicación material de permisos.

**P:** comparar amenazas de suministro, construcción, instalación y ejecución por separado, con versiones, configuración y permisos equivalentes; medir accesos efectivos, rechazos y componentes privilegiados. Sin pruebas, ranking de seguridad ni decisión de implementación aprobada.

### NA-0031 — Dernelización y reporte

**Fecha y procedencia:** 09-12-2026, diálogo directo sobre dernelización; registro en la misma fecha. Base documental 33aca4c2904735b1e5733f803513d6d3bc9b0f7f.

**Premisa del autor:** Continuidad de aplicaciones no Z y reporte de todas las capas sobre el binario original.

**I e historial:** La primera lectura como extracción de competencias del kernel fue insuficiente; también se rectifica la equiparación entre falta de participación nativa y ausencia de semiosis. El mapa acumulativo puede apoyar refactorización, no garantiza reconstrucción.

**Conexiones:** [desarrollo integral](../manifesto/horizonte-dernelizacion.md) reúne la premisa y sus límites; [compatibilidad](../lenguajes/semix/compatibilidad.md) separa portabilidad y autorización; [xGNUpeD](../identidad/07-xgnuped.md) delimita COMM; [hélice](../manifesto/04-helice-alfa-continuidad.md) fundamenta continuidad; NA-0029 y NA-0030 aportan separación de autoridad y permiso efectivo.

**Estado y evidencia:** Rectificada por el autor; alcance posterior documentado, mecanismos pendientes. Evidencia documental y diálogo directo, sin ensayos. Publicación autorizada, no aprobación automática de inferencias. Contrastes candidatos en el documento integral.

### NA-0032 — Observación soberana y frontera COMM

**Fecha y procedencia:** 09-12-2026, diálogo directo sobre dernelización; registro en la misma fecha. Base documental 33aca4c2904735b1e5733f803513d6d3bc9b0f7f.

**Premisa del autor:** La máquina testimonia su dominio; xGNUpeD marca fronteras interdominios.

**I e historial:** Se retira la propuesta de que el paquete imponga límites de observación. Separar ejecución, inferencia y explotación/exportación; la soberanía técnica no elimina obligaciones legales.

**Conexiones:** [desarrollo integral](../manifesto/horizonte-dernelizacion.md) reúne la premisa y sus límites; [compatibilidad](../lenguajes/semix/compatibilidad.md) separa portabilidad y autorización; [xGNUpeD](../identidad/07-xgnuped.md) delimita COMM; [hélice](../manifesto/04-helice-alfa-continuidad.md) fundamenta continuidad; NA-0029 y NA-0030 aportan separación de autoridad y permiso efectivo.

**Estado y evidencia:** Rectificación expresa; separación contractual detallada pendiente. Evidencia documental y diálogo directo, sin ensayos. Publicación autorizada, no aprobación automática de inferencias. Contrastes candidatos en el documento integral.

### NA-0033 — Telemetría como proyección

**Fecha y procedencia:** 09-12-2026, diálogo directo sobre dernelización; registro en la misma fecha. Base documental 33aca4c2904735b1e5733f803513d6d3bc9b0f7f.

**Premisa del autor:** Pluralidad de intereses técnicos, comerciales y especulativos.

**I e historial:** La telemetría puede proyectar evidencia preexistente para una finalidad autorizada. Clasificación de paquetes y contraprestación son propuestas, no decisiones.

**Conexiones:** [desarrollo integral](../manifesto/horizonte-dernelizacion.md) reúne la premisa y sus límites; [compatibilidad](../lenguajes/semix/compatibilidad.md) separa portabilidad y autorización; [xGNUpeD](../identidad/07-xgnuped.md) delimita COMM; [hélice](../manifesto/04-helice-alfa-continuidad.md) fundamenta continuidad; NA-0029 y NA-0030 aportan separación de autoridad y permiso efectivo.

**Estado y evidencia:** Propuesta asistida; sin validación específica. Evidencia documental y diálogo directo, sin ensayos. Publicación autorizada, no aprobación automática de inferencias. Contrastes candidatos en el documento integral.

### NA-0034 — Inferencia retrospectiva y homeostasis

**Fecha y procedencia:** 09-12-2026, diálogo directo sobre dernelización; registro en la misma fecha. Base documental 33aca4c2904735b1e5733f803513d6d3bc9b0f7f.

**Premisa del autor:** Subconsciente homeostático y revelación por Alfabeth a través de Alfa.

**I e historial:** Distinguir testimonio original de interpretación posterior; semiosis homeostática y revelada como denominaciones candidatas. La máquina puede conservar indicios antes de reconocer su relevancia.

**Conexiones:** [desarrollo integral](../manifesto/horizonte-dernelizacion.md) reúne la premisa y sus límites; [compatibilidad](../lenguajes/semix/compatibilidad.md) separa portabilidad y autorización; [xGNUpeD](../identidad/07-xgnuped.md) delimita COMM; [hélice](../manifesto/04-helice-alfa-continuidad.md) fundamenta continuidad; NA-0029 y NA-0030 aportan separación de autoridad y permiso efectivo.

**Estado y evidencia:** Premisa del autor documentada; terminología asistida pendiente. Evidencia documental y diálogo directo, sin ensayos. Publicación autorizada, no aprobación automática de inferencias. Contrastes candidatos en el documento integral.

## Control de cobertura y revisión

Corte inicial: 12 registros (11 notas temáticas y un lote de recuperación histórica). No equivalen a 12 inferencias individuales ni al censo exhaustivo. El [catálogo de fichas GCC](gcc/catalogo-fichas.md), [RRPAC](registro-rectificaciones-rrpac.md), [PENDIENTES](PENDIENTES.md) y [epílogo](../manifesto/EPILOGO.md) son fuentes de recuperación adicionales; conservar sus IDs y no duplicar notas completas sin motivo. El alcance histórico anterior queda abierto, y el inventario de simetrías se mantiene pendiente de contraste específico.

En cada revisión anotar fecha, conversaciones y versiones realmente examinadas, notas nuevas/rectificadas, conexiones verificadas, evidencias y faltantes. Si se recuperan más inferencias, añadir IDs sin reutilizar los anteriores. El historial Git conserva los cambios; no borrar una inferencia porque haya sido rechazada.

**Registro de avance — 07-12-2026:** apertura, recuperación parcial y registro inicial; las notas de simetría, impresión 3D, hélice y rectificación ROOT/COMM proceden del diálogo disponible. El resto de antecedentes se cotejó con el corpus publicado en el alcance señalado; falta recuperación íntegra de conversaciones y revisión individual de las inferencias dispersas. No se han ejecutado ensayos de Zalty ni renumerado los índices por esta apertura.

**Registro de avance — 07-12-2026 (continuación):** NA-0013 y NA-0014 añadidas; 14 registros temáticos acumulados, no censo exhaustivo. P01/P02 son contrastes locales, no hitos acreditados de Zalty.

**Registro de avance — 07-12-2026 (continuación):** NA-0015 registra la rectificación del autor; 15 registros temáticos. La prioridad de la primera mutación se refleja también en el hito ROOT y en la práctica 02. P02 queda como ensayo auxiliar posterior.

**Registro de avance — 07-12-2026 (continuación):** NA-0016 añade la semiosis estratificada y la frontera contractual hardware/driver; 16 registros temáticos. Se conserva la distinción entre objetivo arquitectónico y adaptación experimental sin parches.

**Registro de avance — 07-12-2026 (continuación):** NA-0017, 17 registros temáticos. Se conserva Linux vanilla como referencia y el canal opcional como hipótesis condicionada.

**Registro de avance — 07-12-2026 (continuación):** NA-0018 incorpora disección retrospectiva y contraste parcial con inittab/rc.M de Slackware 15.0; 18 registros temáticos. Pendiente inspección de rc.S y reconstrucción efectiva de la semilla.

**Registro de avance — 07-12-2026 (continuación):** NA-0019 y NA-0020; 20 registros temáticos. Rootland y pluralidad candidata de gestores administrativos, sin incorporación de nuevos postulados al manifiesto.

**Registro de avance — 07-12-2026 (continuación):** NA-0021, 21 registros temáticos. Diferenciación candidata de topologías central y de grupo y contextualización de gestores, sin modificar especificaciones constitutivas.

**Registro de avance — 07-12-2026 (continuación):** NA-0022, 22 registros temáticos. Precisión de la topología centralizada y separación lógica entre COMM compartido y ADMIN/sesión por estación; soporte material y mecanismo de incorporación pendientes.

**Registro de avance — 07-12-2026 (continuación):** NA-0023, 23 registros temáticos. Precisión de la topología de grupo con reconocimiento distributivo y conmutativo por el servidor; extensión a redes pendiente de contraste.

**Registro de avance — 07-12-2026 (continuación):** NA-0024, 24 registros temáticos. Red federativa de computadoras y autoridad intercomputacional; especificación y contraste pendientes.

**Registro de avance — 07-12-2026 (continuación):** NA-0025, 25 registros temáticos. Precisión de política computacional y denominación de regímenes monárquico y federativo; formalización pendiente.

**Registro de avance — 07-12-2026 (publicación de horizonte):** el autor autoriza integrar esta línea como desarrollo futuro. [Regímenes de soberanía intercomputacional](../manifesto/horizonte-soberania-intercomputacional.md) refunde NA-0019 a NA-0025, con punto cero y ejes bis/tris. Autorización editorial del horizonte, no aprobación de cada inferencia ni acreditación experimental.

**Registro de avance — 07-12-2026 (continuación):** NA-0026, lectura del aparato Logon de consola; contraste estático de SysVinit 3.01 y util-linux 2.37.3; ensayo efectivo pendiente.

**Registro de avance — 07-12-2026 (continuación):** NA-0027, cuatro contextos de validación y separación de identidad, autorización y permisos efectivos; contraste documental, implementación pendiente.

**Registro de avance — 09-12-2026:** recuperación parcial de respuestas del 07–08-12, cotejo con base 3087b98348b109622dca539ba0e1eeeb51b51887; NA-0028 a NA-0030, 30 registros temáticos. Se conservan las formulaciones previas y las rectificaciones documentadas en RRPAC; no se recuperó íntegramente el diálogo sobre las demás rectificaciones del 08-12 ni se dispone de acceso a conversaciones de Alfazeth. Sin ensayos ni aprobación nueva. Solo se actualiza este cuaderno.

**Registro de avance — 09-12-2026 (continuación):** NA-0031–NA-0034, 34 registros temáticos. Diálogo directo; se conservan rectificaciones. Sin acreditación experimental.

## NA-0035 — Estados peer y memoria interpretativa (09-12-2026)

**Procedencia:** diálogo directo, recuperación de antecedentes peer de otra cuenta mediante resúmenes aportados por el autor. **Premisa del autor:** peer-in son semáforos de entrada a la memoria interpretativa por tarea; peer-out es bloque resuelto; FIFO/LIFO y demás atienden flujos. **Inferencia y rectificación:** la primera lectura como tareas complementarias de negociación y estados de autorización no describe la precisión vigente. La separación recepción/interpretación y buffer/caché es útil, pero el buffer no es mero tráfico: atiende ActionNN unitariamente. FIFO=LILO y LIFO=FILO en estructuras convencionales; no se postulan cuatro algoritmos distintos. **Conexión:** [resolución peer](../arquitectura/resolucion-peer.md), [bus](../arquitectura/05-bus-arranque.md). **Validación pendiente:** admisión, orden, dependencias, saturación y ausencia de pérdida; no se acredita implementación.

## NA-0036 — Resolución unitaria y totalidad (09-12-2026)

**Premisa del autor:** xMETUpeD atiende ActionNN secuencialmente, deposita resultados en caché y entrega ActionTT a Reaction por peer-out-task. **Inferencia asistida:** carga/resolución/retorno como estados candidatos, registros ID/IP/IR/ST/WR/RR/TT como nombres provisionales, composición mediante operador abstracto, posible encadenamiento de bloques y relación con homeostasis. No se ha decidido si la caché requiere una segunda máquina ni su titularidad física. **Conexión:** [resolución peer](../arquitectura/resolucion-peer.md), [hélice](../manifesto/04-helice-alfa-continuidad.md). **Contraste:** terminación, fallos, composición, trazabilidad y coste; tres estados no demuestran completitud de Turing. No se confunde simulación didáctica con ensayo.

## NA-0037 — Frontera de exposición y acoplamiento (09-12-2026)

**Premisa del autor:** kernel motor, xMETUpeD materializa semiosis; modo protegido con interlocución exclusiva; Dernel expuesto al userland; posibles propuestas de adaptación frontera a Linux. **Inferencia asistida:** independencia evolutiva, compatibilidad ABI como ámbito de investigación del frontend, estudiar observabilidad, sincronización, identificación y terminación antes de proponer cambios. La alternativa asistida de acceso directo por capacidades no queda adoptada: no debe diluir la exposición exclusiva establecida por el autor. **Conexión:** [dernelización](../manifesto/horizonte-dernelizacion.md), [Dernel](../identidad/09-dernel.md). **Contraste:** ausencia de bypass, compatibilidad de binarios, coste, arranque y recuperación; Linux vanilla no acredita hoy el modo integral. Sin propuesta upstream enviada.

**Registro de avance — 09-12-2026 (continuación):** NA-0035–NA-0037, 37 registros temáticos según el último recuento; autorización editorial del autor para integrar el desarrollo, no acreditación experimental ni aprobación de cada inferencia.

### NA-0038 — Tabla de asignación y resolución de destinos

**Fecha y procedencia:** 09-12-2026, diálogo directo sobre dernelización y SEMIX; registro 10-12-2026. **Premisa del autor:** xGNUpeD tiene competencia criptográfica, escribe la tabla al arrancar y Dernel la utiliza; una invocación sin autorización o metacontrato se eleva y puede quedar sin destino resoluble.

**I:** La tabla puede representar correspondencias entre interfaces condicionadas por legitimidad contractual. Integridad criptográfica no implica coherencia con capacidades reales; conocer la interfaz no concede acceso. Distinguir escucha, resolución y materialización. La denegación puede generar Reaction; no equivale a ataque DoS.

**Conexiones:** [xGNUpeD](../identidad/07-xgnuped.md) delimita identidad COMM; [Dernel](../identidad/09-dernel.md) licencia operativa; [dernelización](../manifesto/horizonte-dernelizacion.md) continuidad y fronteras; NA-0037 y NA-0027 exigen ausencia de bypass y aplicación efectiva.

**Límites y contraste:** Probar identidad efectiva de invocación, suplantación, destinos obsoletos, revocación y ausencia de bypass. No se fija ABI, formato, renovación por sesión ni mecanismo de intercepción; Linux vanilla no garantiza esa exclusividad.

**Estado y evidencia:** recuperación directa del tramo disponible; propuesta asistida registrada editorialmente, sin aceptación específica del autor ni evidencia experimental. Evidencia: diálogo técnico disponible y contraste documental de los destinos citados; no se publica transcripción.

### NA-0039 — Excepción homeostática y suministro

**Fecha y procedencia:** 09-12-2026, diálogo directo sobre dernelización y SEMIX; registro 10-12-2026. **Premisa del autor:** Un binario compatible, incluso con declaración telemétrica, pero sin consentimiento de Trilobytes debe ser contenido y abortado por las capas sin desestabilizar el sistema; caso de suministro comprometido.

**I:** No es necesario clasificar previamente el binario como malware para rechazar una actividad no legitimada. Separar contención reglada de inferencia retrospectiva por Alfabeth; una aplicación autorizada también puede ser comprometida y su consentimiento no legitima cada acción.

**Conexiones:** [dernelización](../manifesto/horizonte-dernelizacion.md) distingue reporte y homeostasis; [testigos](../manifesto/horizonte-testigos-semix.md) fundamenta Reaction; NA-0034, NA-0030 y NA-0038 conectan inferencia posterior, suministro y resolución.

**Límites y contraste:** Probar contención, recursos liberados, operaciones pendientes, efectos parciales y recuperación. No garantiza reversión de efectos ni detección universal; no se acredita aborto seguro.

**Estado y evidencia:** recuperación directa del tramo disponible; propuesta asistida registrada editorialmente, sin aceptación específica del autor ni evidencia experimental. Evidencia: diálogo técnico disponible y contraste documental de los destinos citados; no se publica transcripción.

### NA-0040 — Metacontrato y soberanía de autoría

**Fecha y procedencia:** 09-12-2026, diálogo directo sobre dernelización y SEMIX; registro 10-12-2026. **Premisa del autor:** Incluso con consentimiento, la ausencia de metacontrato telemétrico provoca excepción; si se acredita desarrollo por el propietario, la soberanía de la identidad asume dicho contrato.

**I:** Distinguir observación inherente, tratamiento contractual y comunicación interdominios. La autoría soberana podría suplir el metacontrato, no el consentimiento (inferencia pendiente de confirmación). Herencia contractual en SEMIX es candidata, no permiso general.

**Conexiones:** [dernelización](../manifesto/horizonte-dernelizacion.md) distingue observación y exportación; [SEMIX](../lenguajes/semix/README.md) separa framework y resolución; NA-0032 y NA-0033 conservan rectificación sobre observación y proyección telemétrica.

**Límites y contraste:** Contrastar ausencia de contrato, autoría acreditada y consentimiento por separado; precisar finalidad y alcance del contrato asumido. Irregularidad contractual interna no equivale a ilicitud jurídica; no confundir tratamiento con exportación.

**Estado y evidencia:** recuperación directa del tramo disponible; propuesta asistida registrada editorialmente, sin aceptación específica del autor ni evidencia experimental. Evidencia: diálogo técnico disponible y contraste documental de los destinos citados; no se publica transcripción.

### NA-0041 — MGXFramework y continuidad de procedencia

**Fecha y procedencia:** 09-12-2026, diálogo directo sobre dernelización y SEMIX; registro 10-12-2026. **Premisa del autor:** MGXFramework v0.1 es denominación inicial del framework SEMIX con acreditación implícita de autoría; compilación genera binario compatible con Linux condicionado a dependencias, archivo objeto contractual y certificado del usuario desarrollador; carpetas auxiliares para Reaction aún abiertas.

**I:** Vincular criptográficamente los tres objetos para detectar sustituciones; distinguir generación, transporte, almacenamiento e interpretación de Reaction; estudiar interfaz abstracta de emisión y trazabilidad de dependencias, compilaciones e intervenciones de Alfabeth sin borrar autoría previa. Compatibilidad bidireccional como objetivo, no resultado.

**Conexiones:** [SEMIX](../lenguajes/semix/README.md) separa lenguaje, framework y máquina; [dernelización](../manifesto/horizonte-dernelizacion.md) fundamenta continuidad de ecosistema; [testigos](../manifesto/horizonte-testigos-semix.md) fundamenta almacenamiento y evidencia; NA-0010 y NA-0040.

**Límites y contraste:** Probar sustitución de objetos, atribución y ejecución convencional con dependencias. No se decide cuarto objeto, extensiones, gramática, relación con Zamework ni formato criptográfico. Certificado no garantiza seguridad ni autoría intelectual por sí solo.

**Estado y evidencia:** recuperación directa del tramo disponible; propuesta asistida registrada editorialmente, sin aceptación específica del autor ni evidencia experimental. Evidencia: diálogo técnico disponible y contraste documental de los destinos citados; no se publica transcripción.

### NA-0042 — Testigo independiente y laboratorio mínimo

**Fecha y procedencia:** 09-12-2026, diálogo directo sobre dernelización y SEMIX; registro 10-12-2026. **Premisa del autor:** SEMIX habilita ID–Action–Reaction; ID identifica, Action expresa actividad y Reaction testimonia lo sucedido; implementación todavía abierta.

**I:** Distinguir Reaction autodeclarado de observación independiente sin añadir campos constitutivos. Una escritura que devuelve seis bytes no acredita persistencia. Estudiar instrumentación, trazas, correlación y registros verificables; empezar con C o Go y operación inocua antes de diseñar gramática. Secuencia candidata: operación, testigo, contraste, ActionNN/TT, contratos, acreditación, entorno y objetos de compilación.

**Conexiones:** [testigos](../manifesto/horizonte-testigos-semix.md) exige evidencia comparable; [SEMIX](../lenguajes/semix/README.md) no fija runtime; NA-0004, NA-0035 y NA-0036 conectan evidencia y resolución unitaria.

**Límites y contraste:** Probar discrepancias, fallo de escritura, persistencia y límites de observación. No se elige eBPF ni tecnología obligatoria; no se modifica camino crítico vanilla/SysVinit. Ejemplo ilustrativo, no ensayo.

**Estado y evidencia:** recuperación directa del tramo disponible; propuesta asistida registrada editorialmente, sin aceptación específica del autor ni evidencia experimental. Evidencia: diálogo técnico disponible y contraste documental de los destinos citados; no se publica transcripción.

### NA-0043 — Dimensiones del ID y vigencia contractual

**Fecha y procedencia:** 09–10-12-2026, diálogo directo sobre dernelización y SEMIX; registro 10-12-2026. **Premisa del autor:** ID provisional declarado por el autor: nombre, proveedor, desarrollador, mantenedor, versión, fecha de creación, fecha de última actualización, hash o firma del binario; el 10-12 añade número de licencia y fecha de expiración o revocación.

**I:** Clasificación candidata identificativa, relacional, temporal, material y de vigencia contractual; vincular Reaction histórico con versión/binario efectivo. Distinguir declaración y acreditación de identidad, hash y firma. Una licencia expirada o revocada podría motivar excepción aun con consentimiento e integridad.

**Conexiones:** [testigos](../manifesto/horizonte-testigos-semix.md) relaciona ID y evidencia; [Dernel](../identidad/09-dernel.md) distingue licencia operativa y revocación; NA-0011 conserva rectificación de competencia de relicenciamiento; NA-0040 y NA-0041 conectan legitimidad y procedencia.

**Límites y contraste:** No equiparar licencia de software con permiso operativo ni inferir revocabilidad de derechos libres; representar licencias perpetuas, revocaciones sobrevenidas y autoridad competente queda abierto. No decidir hash y firma simultáneos, cardinalidad ni campos nuevos.

**Estado y evidencia:** recuperación directa del tramo disponible; propuesta asistida registrada editorialmente, sin aceptación específica del autor ni evidencia experimental. Evidencia: diálogo técnico disponible y contraste documental de los destinos citados; no se publica transcripción.

**Registro de avance — 10-12-2026:** NA-0038–NA-0043, 43 registros temáticos según recuento acumulado. Cotejo del cuaderno (blob d30fd2de1a6e5dd3a24453e442b46e975b68943c) y documentos enlazados; diálogo directo disponible del 09–10-12 y recuperación parcial complementaria. Sin acceso íntegro a otras conversaciones ni a Alfazeth. Se mantienen las rectificaciones anteriores, sin modificar postulados ni acreditar ensayos. Solo se actualiza este cuaderno.

### NA-0044 — Constitución criptográfica y autonomía operativa

**Fecha y procedencia:** 10-12-2026, diálogo sobre arquitectura soberana y método; registro 11-12-2026. Recuperación directa del tramo disponible y parcial complementaria (R).

**Premisa del autor:** xGNUpeD constituye criptografía por sesión después de que xMETUpeD levante semiosis, evitando política prematura en el kernel conforme a Unix. xMETUpeD no debe consultar COMM por cada Action; Dernel sirve a Trilobytes.

**I e historial:** Separar constitución y utilización operativa; vista de bajo nivel exclusiva de xMETUpeD y vista compatible del Dernel como propuesta inicial. Proteger referencia material, no necesariamente significado de Action. La explicación asistida por competencia comunicativa se complementa con la razón Unix del autor. NA-0047 restringe la propuesta de dos tablas.

**Conexiones:** [xGNUpeD](../identidad/07-xgnuped.md) delimita COMM; [dernelización](../manifesto/horizonte-dernelizacion.md) fija exposición exclusiva. NA-0037 y NA-0038.

**Límites y contraste:** No se decide si Dernel establece o expone la vista, ni acceso interno protegido. Cifrado no basta para autenticar o autorizar. No retirar criptografía legítima de Linux. Contrastar autonomía, revocación y bypass.

**Estado y evidencia:** registro editorial; validación específica del autor pendiente. Evidencia de diálogo y contraste documental, sin ensayo ni resultado experimental.

### NA-0045 — Conmutación protegida y operaciones pendientes

**Fecha y procedencia:** 10-12-2026, diálogo sobre arquitectura soberana y método; registro 11-12-2026. Recuperación directa del tramo disponible y parcial complementaria (R).

**Premisa del autor:** El autor identifica transición y operaciones pendientes como riesgo crítico.

**I e historial:** Peer-in como semáforo de admisión; transición como Action contractual: restringir nuevas invocaciones, resolver pendientes, acreditar interfaz protegida, conmutar y verificar exclusividad; Reaction testimonia. Dependencia constitutiva no implica dependencia operativa permanente.

**Conexiones:** [resolución peer](../arquitectura/resolucion-peer.md) aporta admisión; [dernelización](../manifesto/horizonte-dernelizacion.md) fija frontera. NA-0035, NA-0036, NA-0039 y NA-0044.

**Límites y contraste:** Secuencia candidata, no protocolo atómico demostrado. Contrastar concurrencia, operaciones no detenibles, rutas alternativas, fallo y recuperación sin perder control ni reabrir accesos indebidos.

**Estado y evidencia:** registro editorial; validación específica del autor pendiente. Evidencia de diálogo y contraste documental, sin ensayo ni resultado experimental.

### NA-0046 — Bytecode y estabilidad de significado

**Fecha y procedencia:** 10-12-2026, diálogo sobre arquitectura soberana y método; registro 11-12-2026. Recuperación directa del tramo disponible y parcial complementaria (R).

**Premisa del autor:** Peer-in/out-task fundamenta VM; SEMIX soberano compila a bytecode y compatible a binario con capacidad soberana desacoplada en librerías y contratos. Repertorio basado en interfaz no cifrada del kernel, por madurar. Bajo nivel semiótico e intermedio respecto al silicio.

**I e historial:** Distinguir instrucción semiótica estable e invocación material protegida; resolución dinámica podría evitar recompilar Action por sesión. Dos referencias de nivel, no anillos físicos. Propuesta inicial de tabla de bajo nivel condicionada por NA-0047.

**Conexiones:** [resolución peer](../arquitectura/resolucion-peer.md) aporta cinta y registros; [máquina semiótica](../lenguajes/semix/maquina-semiotica.md) distingue lenguaje, runtime y autorización. NA-0010, NA-0036, NA-0041, NA-0044.

**Límites y contraste:** No se fija ISA virtual, formato, intérprete ni completitud de Turing. No se presupone que una syscall sea instrucción suficiente ni equivalencia de modalidades. Contrastar semántica y estabilidad entre sesiones.

**Estado y evidencia:** registro editorial; validación específica del autor pendiente. Evidencia de diálogo y contraste documental, sin ensayo ni resultado experimental.

### NA-0047 — Soberanía virtual y compatibilidad dernelizada

**Fecha y procedencia:** 10-12-2026, diálogo sobre arquitectura soberana y método; registro 11-12-2026. Recuperación directa del tramo disponible y parcial complementaria (R).

**Premisa del autor:** Toda soberanía sostenida por VM; modo compatible requiere servicios dernelizados. Acceso directo al kernel encuentra criptografía; acceso directo a VM no requiere servicios de tabla de asignación.

**I e historial:** Dernelización como ingeniería de compatibilidad y VM como ingeniería de soberanía. Rectificar dependencia de la tabla de compatibilidad en vía soberana; no elimina controles de legitimidad ni materialización ante kernel protegido.

**Conexiones:** [máquina semiótica](../lenguajes/semix/maquina-semiotica.md) distingue resolución y autoridad; [dernelización](../manifesto/horizonte-dernelizacion.md) preserva ecosistema y frontera. NA-0037, NA-0038, NA-0044 y NA-0046.

**Límites y contraste:** No se decide mecanismo interno VM–kernel ni se afirma ausencia de toda correspondencia interna. Contrastar acceso no autorizado a VM, aislamiento, contratos efectivos y autonomía de xMETUpeD.

**Estado y evidencia:** registro editorial; validación específica del autor pendiente. Evidencia de diálogo y contraste documental, sin ensayo ni resultado experimental.

### NA-0048 — Homeostasis del método de colaboración

**Fecha y procedencia:** 10-12-2026, diálogo sobre arquitectura soberana y método; registro 11-12-2026. Recuperación directa del tramo disponible y parcial complementaria (R).

**Premisa del autor:** El autor solicita ordenar inferencias en cuaderno, evitar dispersión y advertir degradación del razonamiento.

**I e historial:** Separar inferencia principal de derivaciones secundarias; detectar pérdida de contexto, reiteración de errores rectificados, contradicciones, falta de procedencia y saturación. Recuperar corpus y contrastar antes de atribuir degradación a recursos del modelo. Revisión independiente como contraste, no autoridad automática.

**Conexiones:** [método](metodologia-investigacion.md) separa proponente, verificador y autoridad; NA-0003 y NA-0008 conectan hélice metodológica y revisión independiente.

**Límites y contraste:** No hay monitorización infalible ni garantía de detectar todos los errores. No deducir cambio de herramientas sin evidencia comparativa. Contrastar errores observables y conservación de rectificaciones; no función implementada de Alfa.

**Estado y evidencia:** registro editorial; validación específica del autor pendiente. Evidencia de diálogo y contraste documental, sin ensayo ni resultado experimental.

**Registro de avance — 11-12-2026:** NA-0044–NA-0048; 48 registros temáticos. Base del cuaderno: blob e05eb6b699026231d7027fdf44c2476c3e2d45fc. Cotejados resolución peer, dernelización, xGNUpeD, máquina semiótica y metodología. Sin acceso íntegro a otras conversaciones ni a Alfazeth. Solo se modifica cuaderno e índice interno; no se modifican postulados ni se acredita implementación.

### NA-0049 — Autoridad constitutiva y fabricante (11-12-2026)

**Premisa del autor:** cuestionar soberanía del fabricante sobre el OS; estudiar Android distributivamente. **Inferencia:** separar autoría, propiedad y raíces de confianza; seguridad no equivale a exclusividad del fabricante. **Contraste:** firmware, desbloqueo y licencias por dispositivo; no universalizar Android. [Consolidación](../manifesto/horizonte-constitucion-soberana.md). Pendiente de validación; diálogo, no ensayo.

### NA-0050 — Host y autoridad de ejecución (11-12-2026)

**Premisa del autor:** host soberano único, guest, tabla inicial xMETUpeD y transformación peer-out por COMM. **Inferencia:** capacidad no equivale a autoridad; preservar significado de instrucción frente a materialización. **Contraste:** bypass, transición, aislamiento y procedencia; no se decide referencias frente a código. [Consolidación](../manifesto/horizonte-constitucion-soberana.md). Pendiente de validación; diálogo, no ensayo.

### NA-0051 — Identidades y procedencia (11-12-2026)

**Premisa del autor:** R homeostática, DER humana privilegiada no delegada, Alfabeth siempre delegada. **Inferencia:** sesión DER no sustituye identidad R; distinguir origen de Action y Reaction. **Contraste:** autenticación, concurrencia, delegación y sesiones RALFA; no fijar DERALFA. [Consolidación](../manifesto/horizonte-constitucion-soberana.md). Pendiente de validación; diálogo, no ensayo.

### NA-0052 — Intermediación y fricción en hélice (11-12-2026)

**Premisa del autor:** Alfabeth intermedia si habilitada, RALFA advierte si no; ignorar advertencias puede desestabilizar; minimizar fricciones en hélice. **Inferencia:** homeostasis no depende de IA; correlacionar advertencia, decisión y fallo, sin presumir causalidad; reducir intervenciones sin menoscabar soberanía. **Contraste:** fallos pese a recomendaciones, falsas alarmas, recuperación y conflictos irreversibles. [Consolidación](../manifesto/horizonte-constitucion-soberana.md). Pendiente de validación; diálogo, no ensayo.

**Registro 11-12-2026:** 52 registros temáticos. Recuperación del diálogo accesible, no auditoría de todas las conversaciones. Publicación editorial autorizada, no aprobación automática de inferencias.

### NA-0053 — Lenguajes por criticidad y acreditación SEMIX (12-12-2026)

**Premisa del autor:** sysBinit/sysXinit en C; xMETUpeD estable Rust por criticidad; xGNUpeD Go; Dernel y Trilobytes inicial Go o Rust sin decidir; Trilobytes finalmente SEMIX tras madurez razonable y depuración del motor. Rectifica el traslado generalizado a Go del 11-12.

**Inferencia asistida aprobada expresamente por el autor:** Rust prioriza seguridad de memoria y control de recursos sin recolector obligatorio en xMETUpeD; Go encaja con concurrencia y comunicación de xGNUpeD; decidir Dernel tras disección; Go/Rust instrumentales en Trilobytes. Sostener el entorno de usuario mediante SEMIX constituye hito de acreditación de la máquina semiótica.

**Contraste y límites:** seguridad no garantizada por lenguaje; medir recursos, equivalencia, aislamiento y madurez del motor; sin elección definitiva de Dernel/Trilobytes inicial, sin ensayos ni umbrales fijados. [Plan sysXinit](../laboratorios/aula-estudios/sysxinit.md), [SEMIX](../lenguajes/semix/README.md), [constitución soberana](../manifesto/horizonte-constitucion-soberana.md). Evidencia: diálogo directo y aprobación expresa del 12-12-2026, no acreditación experimental.

**Registro 12-12-2026:** 53 registros temáticos; actualización autorizada de hoja de ruta e inferencia NA-0053.

### NA-0054 — Dureza semiótica y justificación del motor (12-12-2026)

**Premisa del autor:** comprender Android y la máquina que ejecuta Kotlin; demostrar ventajas semióticas de SEMIX frente a motores existentes cambiando la lógica del programa, sin presumir dureza.

**Inferencia asistida autorizada para publicación:** distinguir programar la semiosis y ejecutar semióticamente; contrastar motor existente, adaptado y propio con iguales requisitos, lógica auxiliar, legitimidad, fidelidad Reaction, elusión y coste. Perfiles ART como precedente de realimentación, no equivalencia con hélice. Priorizar reutilización si satisface requisitos.

**Límites:** hipótesis y programa de contraste, no superioridad ni necesidad de motor propio demostradas; no confundir Kotlin, ART y seguridad Android. Licencias y revisiones pendientes de auditoría. [SEMIX](../lenguajes/semix/README.md), [programa experimental](../lenguajes/semix/programa-experimental.md), [Aula](../laboratorios/aula-estudios/README.md). Evidencia: diálogo directo y autorización editorial; sin ensayo.

**Registro 12-12-2026:** 54 registros temáticos.


### NA-0055 — Binder, periférico lógico y RAM semiótica

**Fecha y procedencia:** 13-12-2026, diálogo directo sobre Binder; registro 14-12-2026.
**Premisa del autor:** interpretar aplicaciones como periféricos lógicos comunicados por IPC; incorporar Binder al estudio del formateo lógico de RAM semiótica.
**I:** Binder como bus lógico heurístico; distinguir búferes de transacción de gestión general de RAM, objetos/servicios expuestos de aplicaciones completas, transporte de autorización y significado. Estudiar propiedad, ciclo de vida, referencias, credenciales, concurrencia y fallos antes de inferir estructuras ID–Action–Reaction. La distribución kernel/transporte, COMM/negociación y ADMIN/política es una hipótesis, no traslado aprobado de competencias.
**Conexiones:** [Aula](../laboratorios/aula-estudios/README.md) fija la ruta Binder; [máquina semiótica](../lenguajes/semix/maquina-semiotica.md) distingue resolución y autoridad; NA-0035, NA-0042 y NA-0054 vinculan memoria interpretativa, evidencia y contraste de motores.
**Límites:** Binder incluye identidad y controles de seguridad; AIDL define interfaces, no equivale a contrato maGNUx. No todo proceso expone un servicio. No se decide formato, residencia ni dependencia.
**Estado y evidencia:** estudio autorizado por autor, inferencias pendientes de validación técnica; diálogo directo y [publicación de Aula](https://github.com/DeRootty/maGNUx/commit/17a08c017dda415325010c8531db465994b6ab2c); sin auditoría de código ni ensayo.

### NA-0056 — Privilegios físicos frente a competencias semióticas

**Fecha y procedencia:** 13-12-2026, diálogo directo sobre rings x86; registro 14-12-2026.
**Premisa del autor:** abordar rings físicos 1 y 2 cuando las circunstancias sean favorables, en horizonte tecnológico.
**I:** separar estratos lógicos de CPL físicos; uso de rings intermedios compromete portabilidad y requiere revisar supuestos Linux de entrada/salida, paginación, ABI y planificación. El bit U/S convencional no aísla por sí solo CPL 0, 1 y 2. Mantener semilla vanilla y considerar laboratorio separado únicamente cuando se autorice.
**Conexiones:** [anillos](../arquitectura/08-anillos-anclajes-arranque.md) separa estratos y privilegios físicos; [Aula](../laboratorios/aula-estudios/README.md) conserva aplazamiento; NA-0027 y NA-0037 distinguen autorización efectiva y frontera.
**Límites:** no se acredita incompatibilidad binaria universal ni aislamiento; no se asigna xMETUpeD a CPL0 ni se prescribe modificar kernel. Otros mecanismos de protección requieren contraste por arquitectura.
**Estado y evidencia:** aplazamiento decidido por autor; inferencia técnica pendiente, diálogo y publicación de Aula; sin ensayo.

### NA-0057 — Horizonte Oscuro y rectificación de alcance

**Fecha y procedencia:** 13-12-2026, diálogo directo sobre Neuralese y SEMIX; registro 14-12-2026.
**Premisa del autor:** ideas cuya naturaleza entre ciencia ficción y ciencia límite no se puede determinar; exposición no equivale a investigación ni desarrollo.
**I e historial:** propuesta inicial de incorporar Neuralese al horizonte tecnológico, posteriormente retirada; también se rectifica entender el Horizonte Oscuro como catálogo de futuras investigaciones. Distinción editorial entre estudio, horizonte tecnológico y exposición especulativa sin autoridad sobre ingeniería. No existe obligación de promoción.
**Conexiones:** [Horizonte Oscuro](../manifesto/horizonte-oscuro.md) constituye el espacio; NA-0054 exige demostrar necesidad de motor, no anticiparla.
**Límites:** no convierte ideas en pendientes, requisitos, pruebas ni compromisos de recursos.
**Estado y evidencia:** rectificación expresa del autor; publicación autorizada y [commit](https://github.com/DeRootty/maGNUx/commit/4162098ab7559eaf97bc8ce1e4d47a6ea18c4607); sin evidencia experimental.

### NA-0058 — Aplicación como comunicación ejecutable y Neuralese

**Fecha y procedencia:** 13-12-2026, diálogo directo; registro 14-12-2026.
**Premisa del autor:** formalizar SEMIX como lenguaje IA; A propone aplicación a B, que elabora respuesta según Reactions; analogía Neuralese con lenguaje de bajo nivel entre IA.
**I e historial:** propuesta asistida de formalización mediante ontología, semántica, gramática, tipos, ejecución y evidencia; no se aprueba nuevo postulado constitutivo. Aplicación como unidad de comunicación ejecutable, soberanía de B, aceptación/denegación local y contrapropuestas en hélice. Diferenciar representación latente y semántica operativa; envoltura contractual hipotética delimitaría efectos, no resolvería opacidad. Se rectifica la sugerencia de elevar la comunicación IA a objetivo de investigación.
**Conexiones:** [HO-001 y HO-002](../manifesto/horizonte-oscuro.md) contienen las hipótesis sin duplicar su desarrollo; [SEMIX](../lenguajes/semix/README.md) conserva especificación vigente; NA-0042, NA-0046, NA-0054 y NA-0057.
**Límites:** analogías RPC, código móvil y ensamblador no prueban novedad, interoperabilidad ni viabilidad. Código recibido no confiere autoridad; aislamiento y límites de recursos son condiciones hipotéticas, no requisitos aprobados.
**Estado y evidencia:** exposición editorial autorizada, no investigación ni desarrollo; diálogo directo y documento HO cotejado; sin ensayo. No se atribuye al autor la formulación asistida como postulado aprobado.

### NA-0059 — Economía semiótica de comunicación IA

**Fecha y procedencia:** 13-12-2026, recuperación parcial R de conversación sobre comunicación IA y eficiencia; registro 14-12-2026.
**Premisa del autor:** semiosis como factor común; comunicación computacional orientada a ahorro de procesos, energía y seguridad, sin necesidad de lenguaje oral humano.
**I:** evitar presuponer óptimo el lenguaje natural; procurar eficiencia semiótica con mínimo coste computacional y energético compatible con seguridad, integridad y legitimidad. Considerar coste total de interpretación, ejecución, verificación y comunicación; objetivos pueden entrar en tensión. No atribuir necesidades biológicas a IA.
**Conexiones:** [HO-003](../manifesto/horizonte-oscuro.md) desarrolla esta exposición y vincula HO-001/002; NA-0057 y NA-0058 delimitan alcance; NA-0054 impide presumir superioridad del motor.
**Límites:** no se acredita ahorro, métrica común ni necesidad de SEMIX; no se autorizan pruebas ni cambios de especificación.
**Estado y evidencia:** autorización editorial recuperada parcialmente y corroborada por HO-003 vigente (blob 7d54d16d0414b89f16527971a28985d54c488d47); no aprobación científica ni experimental.

**Registro 14-12-2026:** NA-0055–NA-0059, 59 registros temáticos. Base cotejada: a8c63881b0d688e90eaece6f2b42fa61178e460c. Recuperación directa y parcial de conversaciones del 13-12; sin acceso íntegro a todas las conversaciones ni a Alfazeth. Solo se actualiza el cuaderno; se conservan rectificaciones y estados de exposición, sin modificar postulados, prioridades ni acreditar ensayos.

### NA-0060 — Desacoplamiento de inicialización y servicios

**Fecha y procedencia:** 15-12-2026, diálogo directo sobre Artix y Slackware.
**Premisa del autor:** evaluar aportación de Artix sin abandonar la semilla Linux vanilla + SysVinit.
**I:** comparar adaptaciones de servicios separadas del paquete funcional; posible antecedente para Zortage, no equivalencia contractual. LFS para constitución mínima, Slackware para organización SysVinit y Artix para contraste de sustitución.
**Conexiones:** [Aula avanzada](../laboratorios/aula-estudios/ram-semiotica.md) y NA-0018, NA-0030: disección y empaquetado.
**Límites:** no se acredita equivalencia de espacios de usuario ni ahorro; fijar versiones y medir dependencias, supervisión y costes. Artix como referente propuesto, no dependencia.
**Estado y evidencia:** publicación editorial autorizada; diálogo directo, sin auditoría de paquetes ni ensayo.

### NA-0061 — Relevo constitutivo del PID 1

**Fecha y procedencia:** 15-12-2026, diálogo directo sobre PID 1.
**Premisa del autor:** relevar PID 1 como testigo de una carrera; explorar si sería suficiente como adaptación.
**I:** execve permite probar continuidad de PID sin parche; distinguir autoridad constitutiva y funcional, condicionar relevo a evidencia contractual y preservar responsabilidades de supervisión.
**Conexiones:** [Aula avanzada](../laboratorios/aula-estudios/ram-semiotica.md), [anillos](../arquitectura/08-anillos-anclajes-arranque.md), NA-0014, NA-0018 y NA-0019: umbrales de arranque.
**Límites y rectificación:** PID 1 no se transfiere entre procesos independientes mediante execve; se sustituye imagen, no se conserva código anterior ni se transfieren automáticamente competencias. No se asigna definitivamente PID 1 a Trilobytes ni se modifica la nomenclatura lógica vigente. Contrastar señales, hijos, credenciales, fallo y recuperación.
**Estado y evidencia:** hipótesis autorizada para documentación y reservada a especialización; diálogo directo, sin prueba.

### NA-0062 — Clase funcional y protección de memoria

**Fecha y procedencia:** 15-12-2026, diálogo directo sobre tareas, PID y RAM.
**Premisa del autor:** distinguir aplicaciones de gobierno del metal y servicio al usuario; sus privilegios de RAM no deben ser equivalentes.
**I:** separar identidad, competencia y continuidad; distinguir privilegio de instrucción, memoria y legitimidad; estudiar clasificación autorizada antes de ejecución y dominios de protección ajustados a competencia.
**Conexiones:** [Aula avanzada](../laboratorios/aula-estudios/ram-semiotica.md), NA-0006, NA-0013, NA-0055 y NA-0056: memoria, suficiencia vanilla, Binder y CPL.
**Límites y rectificaciones:** PID no es clase ni posición de RAM; task_struct representa tarea, no lanzador; matriz es heurística. Linux ya aísla procesos Ring 3 mediante memoria virtual y políticas; no se presume acceso general para gobierno, dos estructuras distintas ni parche necesario. Contrastar clasificación, herencia, revocación y accesos cruzados.
**Estado y evidencia:** distinción planteada por autor; inferencia de implementación pendiente de contraste, publicación autorizada; sin ensayo.

### NA-0063 — Gradualidad y especialización

**Fecha y procedencia:** 15-12-2026, diálogo directo sobre aula de último curso y accesibilidad del manifiesto.
**Premisa del autor:** mantener ruta principal, reservar cuestiones avanzadas a aula especializada y hacer asequible el manifiesto de forma gradual.
**I:** seis niveles editoriales de comprensión; analogía de cuatro cursos sin calendario oficial; demostrar innecesaria una modificación tiene valor de acreditación. Separar aportación diferencial hipotética de suma de ingenierías existentes.
**Conexiones:** [manifiesto](../manifesto/01-manifiesto.md), [entrada gradual](../../README.md), [Aula avanzada](../laboratorios/aula-estudios/ram-semiotica.md), NA-0003, NA-0008, NA-0054: maduración y contraste.
**Límites:** no se crea titulación, requisito de entrada, nuevo postulado constitutivo ni cambio de prioridad; novedad técnica no demostrada.
**Estado y evidencia:** publicación y organización pedagógica autorizadas expresamente; diálogo directo y actualización documental, no acreditación experimental.

**Registro 15-12-2026:** NA-0060–NA-0063; continuidad de IDs hasta 0063. Se conserva el registro anterior y se actualizan manifiesto, navegación y aula por autorización expresa del autor. No se auditan conversaciones ajenas a este diálogo ni se acredita implementación.

### NA-0064 — Contraste externo y estabilidad del ensayo

**Fecha y procedencia:** 15-12-2026, diálogo directo; evaluación atribuida a Meta AI trasladada por autor, sesión original no disponible.
**Premisa del autor:** objetivo inicial corpus teórico filosóficamente sostenible; autoriza mejoras tras contraste.
**I:** estabilizar criterios de cada ensayo en vez de congelar vocabulario; glosario de analogías limitadas; distinguir inteligibilidad externa de validación científica y separar estado protegido de evidencia de denegación.
**Conexiones:** [contraste](contraste-externo-ia-20261215.md), [método](metodologia-investigacion.md), NA-0008 y NA-0063: revisión y gradualidad.
**Límites:** sin aval de Meta, sin auditoría global, sin prueba ni revisión jurídica; no se alteran licencias ni prioridades.
**Estado y evidencia:** actualización editorial autorizada, contraste comunicado por autor; inferencias técnicas pendientes de ensayo.

### NA-0065 — Primacía de la finalidad sobre la continuidad del proyecto

**Fecha y procedencia:** 15-12-2026, diálogo directo.
**Premisa del autor:** maGNUx es corpus, Zalty OS una materialización particular; una realización independiente que alcance soberanía semiótica haría prescindible maGNUx. Abandona la traducción de comentarios del kernel como objetivo activo.
**I:** pluralidad de realizaciones, primacía de finalidad sobre perpetuación, colaboración sin adhesión; convergencia independiente puede corroborar intuiciones sin validar todo el corpus.
**Conexiones:** [manifiesto](../manifesto/01-manifiesto.md), [inicio](../../README.md), NA-0064: contraste externo y revisión.
**Límites:** no se acredita equivalencia de ningún sistema existente, no se define certificación, no se cambian licencias ni se ordena borrar historia o cancelar GCC.
**Estado y evidencia:** formulación filosófica aprobada expresamente por autor; actualización documental, sin ensayo.


### NA-0066 — Identidad como rastro íntegro de la hélice

**Fecha y procedencia:** 15-12-2026, diálogo directo sobre emancipación, identidad e impacto.
**Premisa del autor:** la identidad es el rastro completo de la hélice; el impacto se percibe en el presente. El histórico permite evaluar el perfil de honestidad.
**I y rectificación:** identificador, puntero de interacción, estado e impacto no equivalen a identidad. La genealogía no es accesoria; las rectificaciones pertenecen al rastro. La emancipación modifica dependencias sin exigir ocultar procedencia. La continuidad de conocimiento del proyecto es una posible aplicación de la hélice.
**Conexiones:** NA-0064 y NA-0065; [manifiesto](../manifesto/01-manifiesto.md).
**Límites:** registro observable no necesariamente íntegro; no garantiza conducta futura ni modifica derechos o licencias. La analogía del ego no constituye definición psicológica.
**Estado y evidencia:** definición del autor explícita; inferencias documentadas con autorización de registro, no acreditación experimental.

### NA-0067 — Legitimidad del cotejo entre soberanías

**Fecha y procedencia:** 15-12-2026, diálogo directo.
**Premisa del autor:** para inferir atributos de identidad, las soberanías deben ser compatibles y configurar contratos equivalentes en las bases concretas del cotejo.
**I:** equivalencia local no exige identidad global de contratos; falta de equivalencia limita la inferencia, no demuestra deshonestidad. Distinguir observación, inferencia y confianza revisable.
**Conexiones:** NA-0066, NA-0064 y [manifiesto](../manifesto/01-manifiesto.md).
**Límites:** no se define algoritmo de equivalencia, ni se impide crítica provisional o evaluación de consecuencias observables.
**Estado y evidencia:** premisa explícita del autor; inferencias pendientes de formalización, sin ensayo.

### NA-0068 — Momento cero y dimensionalidad del origen

**Fecha y procedencia:** 15-12-2026, diálogo directo sobre gestación y arranque.
**Premisa del autor:** toda hélice tiene un momento de arranque. El trabajo de constitución del corpus maGNUx persigue dotarlo de un momento cero con valor dimensional, referencia para el resto de la dinámica conceptual. El suelo identitario y contractual debe poder constituirse y declararse antes de un juicio semiótico definitivo.
**I y rectificación:** cero no significa vacío ni ausencia de historia; es referencia constitutiva de la dinámica posterior. Distinguir gestación, declaración de condiciones de arranque y ejercicio de competencias; la hélice no termina al declarar su arranque. La analogía de coordenadas explica la función referencial, no fija todavía una métrica. No confundir momento cero conceptual del corpus con arranque técnico de Zalty OS.
**Conexiones:** NA-0066, NA-0067, NA-0063, NA-0065; [manifiesto](../manifesto/01-manifiesto.md), [anillos y anclajes](../arquitectura/08-anillos-anclajes-arranque.md).
**Límites:** no se declara alcanzado el cero en nombre del autor, ni se fijan dimensiones formales, fecha de cierre, contratos ejecutables o nueva prioridad. La crítica provisional no equivale a imponer un juicio definitivo.
**Estado y evidencia:** propósito constitutivo explícito del autor; registro autorizado, inferencias pendientes de formalización y sin ensayo.


### NA-0069 — Expresión SEMIX y revelado sistémico

**Fecha y procedencia:** 15-12-2026, conversación recuperada parcialmente sobre SEMIX y revelado.
**Premisa del autor:** SEMIX es el lenguaje de programación; el proceso de revelado del sistema materializa RAW en RGBA.
**I y rectificación:** separar expresión, ejecución y revelado. Se retira la atribución al lenguaje de la producción autónoma de testigos; los puntos de control y las evidencias de ejecución corresponden a mecanismos sistémicos cuya realización queda por determinar.
**Conexiones:** [máquina semiótica](../lenguajes/semix/maquina-semiotica.md), que ya distingue lenguaje, resolución y autoridad; NA-0054, NA-0058.
**Límites:** RAW y RGBA se conservan como términos del autor, sin imponer formatos, semántica formal, protocolo ni implementación. No se presupone que los puntos de control estén especificados.
**Estado y evidencia:** rectificación explícita del autor recuperada mediante extractos; inferencia de separación funcional pendiente de formalización, sin ensayo.

### NA-0070 — Comunicación ejecutable y soberanía receptora

**Fecha y procedencia:** 15-12-2026, conversación recuperada parcialmente sobre comunicación entre IA.
**Premisa del autor:** SEMIX sería el lenguaje empleado para plantear qué pueden compartir dos IA; distinguir lenguaje de revelado sistémico.
**I y rectificación:** complementar NA-0058: una unidad de comunicación podría contener código ejecutable, pero la validación, ejecución y revelado corresponderían al sistema receptor soberano y semiótico, no al lenguaje ni a la voluntad del emisor. No deducir transferencia de soberanía de la recepción.
**Conexiones:** [Horizonte Oscuro, HO-001 y HO-003](../manifesto/horizonte-oscuro.md), NA-0057–NA-0059, NA-0067 y NA-0069: alcance especulativo, equivalencia contractual y separación de funciones.
**Límites:** no se fija empaquetado binario, sintaxis, protocolo, interoperabilidad ni seguridad efectiva; se conserva el rechazo de su promoción a investigación o desarrollo.
**Estado y evidencia:** exposición exclusivamente conceptual; extractos recuperados, sin nueva autorización de promoción ni ensayo.

**Registro 16-12-2026:** cotejadas NA-0066–NA-0068 ya publicadas; añadidas NA-0069–NA-0070. Base: d397fd3069ddca4bf3c5b0a2283c4fd3844efb73. Recuperación parcial de conversaciones del 15-12; sin acceso a Alfazeth ni a transcripciones completas. Las alusiones recuperadas a dominio, campo, información y frontera no permiten reconstruir con precisión nuevas relaciones ni premisas; se reserva su eventual registro. No se alteran postulados ni prioridades.

### NA-0071 — Continuidad identitaria ante cambios de identificador público

**Fecha y procedencia:** 16-12-2026, diálogo directo sobre políticas de nombres de usuario en una plataforma externa.
**Premisa del autor:** cuestiona la rigidez del cambio de nombre y plantea posibles dependencias entre identificadores y relaciones de bases de datos; la causa concreta es una hipótesis, no un hecho acreditado.
**I y rectificación:** aplicación de NA-0066 a un servicio de cuentas: separar identificador interno estable, identificador público modificable, nombre visible y fecha de constitución. Las relaciones internas podrían referenciar la clave estable sin exigir la extinción de la identidad al cambiar el nombre público. Los cambios podrían quedar sujetos a condiciones de trazabilidad y prevención de suplantación; distinguir continuidad de la identidad y continuidad de sus referencias externas.
**Conexiones:** NA-0066, por la distinción entre identidad y puntero de interacción; NA-0067, por los límites de inferir atributos sin evidencia suficiente; [manifiesto](../manifesto/01-manifiesto.md), como marco conceptual, no como especificación de cuentas.
**Límites:** no se conoce la arquitectura interna de la plataforma ni se acredita manipulación de antigüedad, intención comercial o defecto de base de datos. Una clave estable no resuelve por sí sola enlaces, menciones, cachés, moderación ni abuso. No se prescribe un esquema de almacenamiento para Zalty ni se identifica la clave con la totalidad de la hélice.
**Estado y evidencia:** inferencia del asistente recuperada del diálogo directo del 16-12; pendiente de validación del autor y contraste técnico, sin ensayo. Se omiten datos de cuenta y circunstancias personales.

**Registro 17-12-2026:** añadida NA-0071 como aplicación concreta, sin duplicar NA-0066. Recuperación parcial; no se dispone de conversaciones completas de Alfazeth. No se alteran postulados ni prioridades.


**Rectificación de pertinencia — 18-12-2026 (NA-0071).** Procedencia: recuperación parcial R del diálogo del 17-12. El autor exige separar conversaciones ajenas a maGNUx y autorización expresa para incorporar aportaciones externas. Se retira la consideración de NA-0071 como aplicación semiótica pertinente: es una analogía de ingeniería convencional, a lo sumo referible a ventanas pasadas, sin validación constitutiva. Se conserva el texto anterior únicamente como historial de la rectificación; no constituye propuesta activa ni antecedente autorizado para nuevas deducciones. NA-0066 y NA-0067 permanecen independientes. La semejanza conceptual no acredita pertinencia contextual. Estado: rectificada y excluida del desarrollo; evidencia conversacional parcial, sin ensayo. No se incorporan otras inferencias de conversaciones externas sin autorización expresa.

**Registro 18-12-2026:** rectificación de NA-0071; recuperación parcial de diálogos del 17-12. No se asigna ID a inferencias externas de pertinencia no autorizada. Sin modificación de postulados ni prioridades.


### NA-0072 — Clasificación funcional no exclusiva de la API externa

**Fecha y procedencia:** 19-12-2026, conversación sobre API del kernel Linux; recuperación parcial R y registro 20-12-2026.
**Premisa del autor:** distribuir el conocimiento de la API expuesta al espacio de usuario entre rcomm (comunicaciones distributivas y criptográficas de xGNUpeD), radmin (administración y mantenimiento de Dernel) y Trilobytes en modo Alfa (usuario y login seguro). Examinar la API interna solo cuando resulte inevitable y justificándolo.
**I:** la distribución propuesta puede ser una clasificación conceptual del conocimiento y las competencias, no una partición física del kernel. Una misma llamada al sistema puede servir a varios ámbitos; clasificar sus usos por competencia, finalidad y condiciones de autorización, sin imponer exclusividad por nombre de syscall.
**Conexiones:** [biblioteca de API externa](../kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/README.md) proporciona el corpus de partida; [anillos y anclajes](../arquitectura/08-anillos-anclajes-arranque.md) distingue disponibilidad, invocación y concesión contractual. NA-0027, NA-0037 y NA-0056 delimitan competencia, exposición y privilegio físico; esta nota aplica esas distinciones a la clasificación documental, sin sustituirlas.
**Límites:** no se deduce una política de autorización ejecutable, exclusividad de interfaces, suficiencia de Linux vanilla ni necesidad de parche. El cotejo de manuales no demuestra aislamiento ni comportamiento efectivo; la clasificación concreta y los casos compartidos quedan por contrastar.
**Estado y evidencia:** I/R, propuesta recuperada de extracto de respuesta del 19-12; premisa explícita del autor, inferencia sin aceptación individual acreditada ni ensayo. Referencias documentales cotejadas el 20-12: blobs e546269e8c60f2bd79ecc1b0accf669772116bca (biblioteca) y 74d6af70b0fe2d7ae62ca322a3c7eaa6df0a0b1f (anillos).

**Registro 20-12-2026:** añadida NA-0072, 72 registros históricos. Recuperación parcial de conversaciones del 19–20-12; sin acceso a Alfazeth. Las alusiones a access(2) no permiten recuperar una inferencia arquitectónica específica con precisión suficiente; se reservan. Se excluyen resultados ordinarios de cotejo y no se alteran postulados ni prioridades.


### NA-0073 — Dualidad declarativa y runtime; SpinTensor y frontera instrumental pendiente

**Fecha y procedencia:** 24-12-2026, diálogo directo; registro expresamente autorizado por el autor.

**Premisas del autor:** reproducir la relación maGNUx (declaración filosófica) / Zalty OS (materialización) en los ámbitos Metal Host / xMETUpeD, Distro Hopping / xGNUpeD, Dernel / xDERNELUpeD y Trilobytes / xUSRUpeD. El autor contempla renombrar xSPINTCKUpeD como SpinTensor en el plano filosófico y xRIPPUpeR en el runtime. Su finalidad propuesta es proporcionar en tiempo real las llamadas al kernel dernelizado. La máscara pública del Dernel ocuparía frente a Userland el lugar de la interfaz nativa del kernel; la analogía de la rotonda expresa mediación y encaminamiento, no una topología ejecutiva acreditada. El autor manifiesta incertidumbre sobre los alcances de ingeniería del aislamiento kernel/Dernel.

**I — inferencias del asistente:** distinguir necesidad declarada de realización técnica; investigar aislamiento frente a elusión, conservación de semántica y contexto de llamadas, y latencia y garantías temporales. seccomp, ptrace, namespaces, LSM, io_uring, IPC y virtualización son candidatos de estudio, no soluciones elegidas ni suficientes por sí mismos. No confundir rapidez con tiempo real. La posición de SpinTensor/xRIPPUpeR respecto de xDERNELUpeD y xMETUpeD, la habilitación de Userland y la sustitución efectiva de la interfaz nativa quedan abiertas; el esquema conversacional no fija una cadena de ejecución.

**Dependencias y prioridad expresa del autor:** antes de otras tareas pendientes de maGNUx, auditar la coherencia y continuidad pedagógica de la [base axiomática de idoneidad instrumental](../manifesto/base-axiomatica-idoneidad-instrumental.md) en todo el corpus, incluyendo calidad funcional y documental, contradicciones, navegación y recuento actualizado de fichas de syscalls respecto de las 501 páginas originales. Primer contraste de nueve documentos; auditoría integral y recuento pendientes. No promover SpinTensor a ingeniería consolidada por anticipación. Conservar la prioridad práctica de Linux vanilla + SysVinit hasta login.

**Control de continuidad solicitado por el autor:** antes de materializar avances que puedan depender de cuestiones abiertas, consultar este cuaderno y el estado de sus dependencias; advertir al autor de posibles contradicciones, premisas pendientes o saltos de maduración, incluso si una nueva propuesta parece olvidar una cuestión anterior. Distinguir advertencia de veto: el autor conserva la decisión de revisar prioridades o autorizar la promoción explícitamente. No bloquear tareas independientes ni convertir toda nota histórica en requisito. Mantener trazabilidad de la resolución o aplazamiento de cada dependencia pertinente.

**Conexiones:** [Dernel](../identidad/09-dernel.md), [dernelización](../manifesto/horizonte-dernelizacion.md), [método de investigación](metodologia-investigacion.md), NA-0072 y [biblioteca de API externa](../kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/README.md).

**Estado y evidencia:** propuestas del autor e inferencias del asistente diferenciadas; registro autorizado, denominaciones provisionales para SpinTensor/xRIPPUpeR, sin ensayo ni acreditación de aislamiento, intermediación o tiempo real. No modifica el manifiesto ni asigna competencias nuevas.

**Registro 24-12-2026:** añadida NA-0073 por autorización directa; se registra la prioridad urgente y el control de dependencias solicitado por el autor.


### NA-0074 — Enjaulamiento instrumental compuesto mediante namespaces

**Fecha y procedencia:** 24-12-2026, diálogo directo; registro expresamente autorizado por el autor.

**Premisas del autor:** investigar xMETUpeD como interfaz de enjaulamiento que traduzca la abstracción de Jail de FreeBSD a composiciones de mecanismos Linux. Dominios propuestos: MetalContract (Metal Host/xMETUpeD, root, Rootland/derootty); DistroHopping (Distro Hopping/xGNUpeD, rcomm, Commland/dercommtty); DernelAction (Dernel/xDERNELUpeD, radmin, Adminland/deradmintty); TrilobytesSovereignty (Trilobytes/xUSRUpeD, Alfa, Userland/derusertty; grafía inglesa corregida). Investigar seccionamiento de directorios anclados en /, aislamiento de red y competencias privilegiadas. El autor plantea mayor resolución y posible rendimiento respecto de Jails.

**I — hipótesis instrumental:** un dominio nombrado por maGNUx sería una composición de namespaces y políticas, no un nuevo tipo de namespace Linux. Evaluar por separado user (UID/GID, capacidades y alcance de autoridad), PID (visibilidad, init y recolección de hijos), mount (vista de montajes), network (interfaces, rutas, sockets, firewall y conectividad), IPC (System V y colas POSIX), UTS (hostname/dominio NIS), cgroup (vista de jerarquía, no cuotas por sí sola) y time (relojes virtualizables). clone/clone3, unshare y setns son candidatos sujetos a sus precondiciones. No todos los tipos admiten la misma jerarquía; no fijar anidamiento de los cuatro dominios. Un user namespace descendiente no confiere autoridad en el inicial; estudiar autoridad descendente, mapeos UID/GID, grupos y capacidades, operaciones globales no delegables. xMETUpeD necesitaría autoridad instrumental suficiente para constituir y mantener los entornos; no se presupone que su propio confinamiento pueda concedérsela.

**Raíz y persistencia:** inventariar rutas ya declaradas por el proyecto (incluidos /boot/metal/, /LoaD/xGNUpeD, /LoaD/Dernel y /sys/trilobytes como referencias históricas, no diseño de montaje aprobado; /sys suele ser sysfs y no debe reutilizarse sin contrastar). Estudiar raíces privadas por dominio mediante mount namespaces, bind mounts selectivos, propagación privada o controlada, pivot_root cuando proceda y desmontaje de raíz anterior. Un mount namespace por sí solo conserva inicialmente la vista heredada; chroot por sí solo no es frontera de seguridad. Distinguir almacenamiento persistente del anfitrión, rutas visibles dentro del dominio y canales compartidos explícitos. Evaluar permisos DAC/ACL, montajes de solo lectura y nosuid/nodev/noexec cuando proceda (noexec no impide toda ejecución indirecta), /proc coherente con PID namespace, /sys y /dev mínimos, dispositivos, enlaces, montajes heredados, descriptores abiertos, cwd y referencias a raíz anterior. No exponer sockets de administración ni rutas de control del anfitrión por defecto. No mover ni crear directorios reales todavía.

**Red y comunicación:** definir por dominio si requiere red propia, ausencia de conectividad o canales autorizados; estudiar loopback, pares veth, puentes/rutas, filtrado y DNS; no asumir que aislamiento de red equivale a aislamiento de todos los IPC. Revisar sockets Unix de ruta, descriptores transferidos, memoria compartida y canales de administración. Definir identidad y autorización de extremos, revocación y evidencias; no fijar topología ni protocolos. 

**Seguridad y ciclo de vida:** complementar namespaces con capacidades mínimas, no_new_privs cuando proceda, seccomp, LSM disponibles y configurados, cgroups v2 para límites de recursos, permisos y control de dispositivos. Investigar creación, admisión de procesos, persistencia de referencias a namespaces, retirada de autoridad, terminación, limpieza y recuperación tras fallo. Considerar recursos compartidos y superficie común del kernel; no equiparar confinamiento a aislamiento de hipervisor. No atribuir a namespaces tablas privadas de syscalls ni mediación semiótica no eludible. Distinguir enjaulamiento de dernelización.

**Contraste con FreeBSD:** mayor granularidad compositiva de Linux frente a la abstracción integrada Jail es una hipótesis razonable de diseño, no superioridad universal. Jails también admiten configuración, jerarquía y VNET. No inferir rendimiento, seguridad ni equivalencia de garantías del nivel de abstracción. Comparar cargas equivalentes, configuración, hardware, versiones, latencia, throughput, memoria, CPU, creación/destrucción, aislamiento y coste de mediación, con controles y repetición. Estudiar fuentes de referencia: https://man7.org/linux/man-pages/man7/namespaces.7.html ; https://man7.org/linux/man-pages/man7/mount_namespaces.7.html ; https://man7.org/linux/man-pages/man7/user_namespaces.7.html ; https://docs.freebsd.org/en/books/handbook/jails/ . Referencias propuestas, no cotejadas en este registro.

**Pruebas pendientes:** tras caracterizar Linux vanilla + SysVinit hasta login, verificar incrementalmente visibilidad de archivos y procesos, autoridad local/global, propagación de montajes, acceso a dispositivos, rutas de red e IPC, descriptores heredados, límites y limpieza, y ausencia de accesos cruzados no autorizados bajo modelo de amenazas explícito. Registrar Action/Reaction, condiciones y resultados negativos; distinguir fallo de teoría, integración, configuración e instrumento. La correspondencia HostID–Action–Reaction 1:1 propuesta por el autor requiere precisar ABI y resultados parciales/asíncronos; no se acredita por el enjaulamiento.

**Conexiones y prioridad:** NA-0072, NA-0073, [base axiomática](../manifesto/base-axiomatica-idoneidad-instrumental.md), [Dernel](../identidad/09-dernel.md), [método](metodologia-investigacion.md). Se mantiene la auditoría integral prioritaria; el registro de esta hipótesis no autoriza su promoción, no resuelve SpinTensor/xRIPPUpeR ni altera el manifiesto.

**Estado y evidencia:** premisas del autor e inferencias diferenciadas; hipótesis de ingeniería autorizada para registro, no ensayada. Sin cambios de arquitectura, código, rutas ni configuración.

**Registro 24-12-2026:** añadida NA-0074 por autorización directa; pendientes de contraste y sin modificación de prioridades.

### NA-0075 — Continuidad pedagógica de la referencia instrumental y contraste piloto

**Fecha y procedencia:** 26-12-2026; auditoría documental solicitada por el autor, revisión base [0355a288](https://github.com/DeRootty/maGNUx/commit/0355a288934abff63a697f77fbc81b48af4c0534).

**Premisa del autor:** mantener la auditoría integral de la idoneidad instrumental como prioridad y corregir su continuidad pedagógica, sin convertir la idealización de laboratorio en una afirmación de perfección efectiva.

**I — continuidad editorial:** el recorrido de fundamentación, arquetipado, método, idoneidad instrumental, arquitectura y ensayo debe hacer comprensible por qué se establece una referencia del comportamiento esperado antes de intervenir. Se incorporan los enlaces y transiciones en los tres índices principales, la hipótesis central, el arquetipado, el método, la base instrumental, su referencia en el manifiesto y la semilla Zalackware. La modificación editorial está autorizada; no cambia los siete axiomas, el reparto de competencias ni el orden de acreditación.

**I — cuestiones aún abiertas:** hacer explícita la cognoscibilidad de las garantías y límites documentados del instrumento como posible condición transversal, no como octavo axioma aprobado. El cotejo de [close](../kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/close.md), [dup](../kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/dup.md) y [fsync](../kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/fsync.md) permite distinguir retorno de una operación, efecto sobre referencias compartidas y persistencia de datos. No identificar automáticamente Reaction exitosa con culminación material de todo el servicio; precisar esta relación en NA-0073/NA-0074 cuando se estudie la interfaz. Es inferencia documental, no definición nueva de Reaction ni resultado de ejecución.

**Evidencia documental y alcance:** árbol íntegro de la revisión base: 1809 objetos de archivo, 1079 Markdown con extensión .md; cribado textual de 60 documentos conceptuales (12931 líneas, 45 coincidencias en 21 documentos) y lectura contextual selectiva. Las coincidencias no son un recuento de contradicciones demostradas. En el [manual español](../kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/README.md) se cotejan 501 entradas únicas de índice contra 501 fichas existentes (260 canónicas y 241 relativas a constantes/tipos), además de `README.md` y `metodo.md`; no son 501 syscalls distintas ni acreditación del comportamiento. Falta revisión semántica integral del corpus.

**Conexiones, límites y estado:** [base axiomática](../manifesto/base-axiomatica-idoneidad-instrumental.md), [arquetipado](../manifesto/horizonte-arquetipado.md), [método](metodologia-investigacion.md), [Zalackware](../../zalty/zalackware/README.md), NA-0072–NA-0074. Corrección pedagógica autorizada; inferencias técnicas y documentales anotadas para contraste, no elevadas a postulado. No se resuelven aquí las divergencias constitutivas de dominios, no se promueve SpinTensor ni se modifica la prioridad Linux vanilla + SysVinit hasta login. La auditoría axiomática integral permanece abierta.

### NA-0076 — Auditoría axiomática integral: cobertura de inventario, contraste y rectificaciones

**Fecha y procedencia:** 26-12-2026. Prioridad máxima solicitada por el autor, continuidad de NA-0073 a NA-0075. Revisión auditada [79b361e](https://github.com/DeRootty/maGNUx/commit/79b361e9d7f16c857b240faa9aa215c50231b8bb), árbol Git `480837fd4bcff908d37ae2650944c82db0b66bc8`. Este registro comunica resultados de contraste documental; no es una modificación de los postulados ni una certificación técnica.

#### Cobertura y método

| Universo del corte | Recuperados y cribados | Líneas (incluye separadores y líneas vacías) |
|---|---:|---:|
| Markdown conceptual, notas, índices y proyectos (excluye las bibliotecas de referencia delimitadas abajo) | 172/172 | 26299 |
| Markdown de kernel, GCC, aula-GCC y notas GCC | 908/908 | 203436 |
| Originales, manifiestos de evidencia, código, configuración y otros archivos no Markdown | 729/729 | 265621 |
| **Total** | **1809/1809** | **495356** |

Se obtuvo el árbol recursivo no truncado; se recuperó el contenido por revisión fijada y se contrastó el blob comunicado con el inventario; un fallo de lectura de la práctica de alumno se resolvió por su blob identificado. Se incluye el archivo con extensión .MD en los 1080 Markdown. Los 154 JSON se pudieron interpretar sintácticamente; esto no acredita sus esquemas, hashes internos, conclusiones ni semántica. El cribado de referencias técnicas buscó terminología propia de maGNUx e idoneidad/atribuciones; en el bloque conceptual se localizaron 26 líneas sobre perfección/idoneidad en 14 documentos, 56 coincidencias de constitución de dominios en 28 documentos y 62 de delegación en 31 documentos. Los recuentos se solapan y no representan errores confirmados. Se contrastaron contextualmente las afirmaciones decisivas, sus rectificaciones y controles. No se hizo una nueva revisión frase a frase de todos los originales/las traducciones ni una ejecución de código; cobertura de recuperación y cribado del corte 100 %, validación semántica exhaustiva pendiente.

#### Contraste de las siete asunciones

| Asunción | Relación documentada | Límite o punto abierto |
|---|---|---|
| Reconocimiento | [Arquetipado, capacidades](../manifesto/horizonte-arquetipado.md#4-capacidades-lo-posible-dentro-del-hardware-vivo) y [protocolo semilla, P01–P03](../../zalty/reingenieria/constitucion-userland/02-protocolo-semilla.md) distinguen detección, integración, configuración y acceso. | Reconocer hardware no constituye soberanía ni garantiza disponibilidad utilizable. |
| Abstracción | [Superficies expuestas](../kernel/superficies-expuestas/README.md) distingue construcción, arranque, ABI/UAPI, diagnóstico y límites. | No confundir objeto nativo, referencia semiótica y recursos físicos; no toda función interna se exporta. |
| Actuación | [Dernel](../identidad/09-dernel.md) distingue traducción y autorización de ejecución; [close](../kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/close.md) distingue cierre, referencias y escritura diferida. | Retorno exitoso no prueba el fin de todo el servicio ni persistencia, y un error puede coexistir con efectos parciales. |
| Separabilidad | [Fundamento Linux](kernel-fundamento-magnux.md) y [SysVinit hacia xMETUpeD](../../zalty/reingenieria/constitucion-userland/practicas/02-sysvinit-a-xmetuped.md) distinguen mecanismo de política, decisión de lanzamiento y ejecución. | Distinción lógica no demuestra separación física ni posibilidad de traslado; los casos acoplados requieren contraste. |
| Gobernabilidad | [Fundamento Linux](kernel-fundamento-magnux.md), [metaconfiguración](metaconfiguracion-xgnuped.md) y NA-0074 delimitan configuración, arbitraje, autoridad local y mecanismos no delegables. | La existencia de una interfaz no confiere permiso, delegación ni capacidad de mediación completa. |
| Observabilidad | [Alfa y observabilidad](../propuesta-tecnica/04-alfa-observabilidad-spec.md), [diferencial Landlock](../kernel/superficies-expuestas/linux-7.3.10/revision-semantica/landlock.md) y [registro de evidencia](../../zalty/reingenieria/constitucion-userland/03-registro-evidencia.md) distinguen evento, estado y resultado. | Una traza parcial no acredita culminación; la ausencia de evento no demuestra por sí sola ausencia de operación. |
| Reproducibilidad | [Método de investigación](metodologia-investigacion.md) y [protocolo semilla, P08](../../zalty/reingenieria/constitucion-userland/02-protocolo-semilla.md) fijan fuentes, controles y condiciones, distinguen VM y máquina física. | No exigir identidad bit a bit ni determinismo donde no procede; no hay aquí resultados de ejecución del kernel de referencia. |

**Dictamen I:** no se identifica una contradicción interna entre las siete asunciones en la formulación publicada. Su carácter es metodológico y revisable; una herramienta conforme puede ser insuficiente sin ser defectuosa. No se declara perfección de los instrumentos, ni se acredita empíricamente el conjunto. La coherencia de las aplicaciones de la base en todo el corpus no está cerrada.

#### Hallazgos y cola prioritaria de rectificación

| ID | Hallazgo y evidencia | Tratamiento |
|---|---|---|
| AX-01 | La [constitución vigente del 24-12](../manifesto/01-manifiesto.md#constitución-de-la-distribución-y-habilitación-de-dominios) distingue kernel instrumental, xMETUpeD/ROOT/Rootland, xGNUpeD/COMM/Commland, Dernel/ADMIN/Adminland y Trilobytes/Alfa/Userland. [Estratos](https://github.com/DeRootty/maGNUx/blob/79b361e9d7f16c857b240faa9aa215c50231b8bb/docs/arquitectura/03-estratos.md#L100), [Inicio](https://github.com/DeRootty/maGNUx/blob/79b361e9d7f16c857b240faa9aa215c50231b8bb/docs/arquitectura/04-inicio-sistema.md#L338-L364), [anillos](https://github.com/DeRootty/maGNUx/blob/79b361e9d7f16c857b240faa9aa215c50231b8bb/docs/arquitectura/08-anillos-anclajes-arranque.md#L170), [xGNUpeD](https://github.com/DeRootty/maGNUx/blob/79b361e9d7f16c857b240faa9aa215c50231b8bb/docs/identidad/07-xgnuped.md#L22-L28), [Trilobytes](https://github.com/DeRootty/maGNUx/blob/79b361e9d7f16c857b240faa9aa215c50231b8bb/docs/identidad/08-trilobytes.md#L17), [Dernel](https://github.com/DeRootty/maGNUx/blob/79b361e9d7f16c857b240faa9aa215c50231b8bb/docs/identidad/09-dernel.md#L13), [hipótesis](https://github.com/DeRootty/maGNUx/blob/79b361e9d7f16c857b240faa9aa215c50231b8bb/docs/manifesto/02-hipotesis-central.md#L280-L290) y [especificación Dernel](https://github.com/DeRootty/maGNUx/blob/79b361e9d7f16c857b240faa9aa215c50231b8bb/docs/propuesta-tecnica/02-dernel-spec.md#L6-L20) mantienen formulaciones de habilitación anteriores. También aparecen en resúmenes, glosario, hélice e índices. | Prioridad constitutiva: actualizar formulaciones vigentes distinguiendo preparar condiciones, capacitar la identidad de dominio y conceder licencias; preservar textos históricos fechados y la separación de autoridades, no reemplazar todas las coincidencias mecánicamente. |
| AX-02 | [Trilobytes](https://github.com/DeRootty/maGNUx/blob/79b361e9d7f16c857b240faa9aa215c50231b8bb/docs/identidad/08-trilobytes.md#L13-L15), [Alfa](https://github.com/DeRootty/maGNUx/blob/79b361e9d7f16c857b240faa9aa215c50231b8bb/docs/identidad/12-usuario-alfa.md#L23) y [mediación](https://github.com/DeRootty/maGNUx/blob/79b361e9d7f16c857b240faa9aa215c50231b8bb/docs/propuesta-tecnica/03-trilobytes-mediacion-spec.md#L19-L36) autorizan funcionamiento básico y existencia de Alfa sin triple delegación. [Reciprocidad](https://github.com/DeRootty/maGNUx/blob/79b361e9d7f16c857b240faa9aa215c50231b8bb/docs/manifesto/03-reciprocidad-economica-computacional.md#L45) y [Volumen II](https://github.com/DeRootty/maGNUx/blob/79b361e9d7f16c857b240faa9aa215c50231b8bb/docs/manifesto/volumen-ii-commonwealth-del-silicio.md#L675) todavía condicionan el arranque ordinario a las tres delegaciones. El [manifiesto](https://github.com/DeRootty/maGNUx/blob/79b361e9d7f16c857b240faa9aa215c50231b8bb/docs/manifesto/01-manifiesto.md#L549) identifica el Volumen II como antecedente, pero debe aclararse la diferencia al lector. | Rectificar exposición vigente y marcar alcance histórico: sesión y protección básica distintas de mediación activa con tres delegaciones positivas y mandato. No convertir ausencia de IA o de transparencia en ausencia de soberanía ordinaria. |
| AX-03 | [Arranque soberano](https://github.com/DeRootty/maGNUx/blob/79b361e9d7f16c857b240faa9aa215c50231b8bb/docs/sovereignBoot.md#L146-L165) describe un modo futuro de cerraduras por defecto, no Linux vanilla actual. [Fundamento Linux](https://github.com/DeRootty/maGNUx/blob/79b361e9d7f16c857b240faa9aa215c50231b8bb/docs/notas/kernel-fundamento-magnux.md#L60-L62) y [dernelización](https://github.com/DeRootty/maGNUx/blob/79b361e9d7f16c857b240faa9aa215c50231b8bb/docs/manifesto/horizonte-dernelizacion.md#L43-L49) exigen estudiar mecanismos existentes antes del parche. El [prototipo v0.1](../../zalty/initramfs/prototipo-hostid-v0.1/README.md) ya declara correctamente su alcance histórico; no se debe reescribir su código para fingir conformidad. | Identificar estado de cada formulación (antecedente, propuesta, evidencia); hacer explícita la precedencia de la semilla. No convertir requisitos futuros en propiedades nativas, ni invalidar testimonios históricos. |
| AX-04 | [Acreditación Z-R102](https://github.com/DeRootty/maGNUx/blob/79b361e9d7f16c857b240faa9aa215c50231b8bb/zalty/zalackware/acreditacion.md#L12) dice que un rechazo no cambia el estado. Una denegación observable puede generar un testigo; el propio diferencial Landlock distingue autorización de registro. | I: especificar el estado protegido que no debe alterarse por una operación denegada, sin prohibir testigos autorizados, contabilidad o efectos previamente definidos. Distinguir rechazo contractual previo de error de una actuación ya iniciada. No cambiar aquí el criterio de aceptación. |
| AX-05 | NA-0075 detecta la condición documental transversal: las garantías de referencia solo son contrastables si su alcance, versión, configuración, precondiciones y límites pueden identificarse. [Superficies expuestas](../kernel/superficies-expuestas/README.md#familias-de-superficies) ya distingue estabilidad, inventario y prueba. | I: explicitar suficiencia/cognoscibilidad documental como condición transversal del contraste, no como octavo axioma aprobado ni exigencia de documentación perfecta o exhaustiva. Registrar insuficiencia o indeterminación cuando no pueda establecerse el contrato instrumental. |
| AX-06 | [Grafo del corte](https://github.com/DeRootty/maGNUx/actions/runs/51942678258): 1080 alcanzables, 0 huérfanos, 1079 retornos a raíz, pero 739 sin retorno directo, 136 sin retorno al índice padre, 125 sin entrada desde el padre y 746 cambios requeridos por el generador. [Corte anterior](https://github.com/DeRootty/maGNUx/actions/runs/51635887971): 747 cambios requeridos; el problema precede a NA-0075. [Auditoría de enlaces](https://github.com/DeRootty/maGNUx/actions/runs/51942678149): 12286 enlaces internos correctos, un ancla rota, cuatro HTTP 404 externos y resultados inciertos. | Vincular con T-005: regenerar bloques y TREE con el generador del repositorio y verificar tras el ajuste; no declarar certificada la navegación. Se corrigen en este corte el ancla listns y dos enlaces a archivos inexistentes en la revisión kernel base, mediante contraste de sus directorios de ambas revisiones; las otras referencias externas y el grafo quedan abiertos. |

#### Recuento técnico y condiciones de cierre

[Manual 6.20](../kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/README.md): 501 fichas existentes e indexadas (260 canónicas vinculadas a syscalls x86 y 241 complementarias), cotejo directo documental declarado completo, no validación humana o de ejecución. [Diferencial 7.3.10](../kernel/superficies-expuestas/linux-7.3.10/README.md): 470 → 473 nombres en catálogos x86; 64 entradas temáticas únicas y existentes distribuidas en [14 lotes](../kernel/superficies-expuestas/linux-7.3.10/revision-semantica/README.md); lote 015 pendiente. No sumar fichas del manual, entradas de revisión, nombres ABI y lotes como una magnitud única, ni convertir cobertura de inventario en igualdad semántica.

**Estado:** cierre del inventario y cribado del corte; auditoría integral sustantiva y rectificaciones AX-01 a AX-06 abiertas. Registrar cada cambio con fuente y contraste posterior; corroborar que las declaraciones históricas están delimitadas, que las formulaciones vigentes no se contradicen y que los límites documentales permanecen visibles. Realizar nuevo corte después de las rectificaciones y no declarar acreditada una propiedad instrumental sin su ensayo. Se mantiene la prioridad documental antes de SpinTensor, namespaces y otras derivaciones. Semilla Linux vanilla + SysVinit hasta login sigue siendo la primera prueba de ingeniería. No se ha modificado la formulación de los axiomas, el reparto constitutivo ni el código de ejecución.


### NA-0077 — AX-01: coherencia constitutiva de los dominios

**Fecha:** 26-12-2026. **Procedencia:** rectificación constitutiva del autor del 24-12 en el [manifiesto](../manifesto/01-manifiesto.md#constitución-de-la-distribución-y-habilitación-de-dominios), hallazgo AX-01 de [NA-0076](#na-0076--auditoría-axiomática-integral-cobertura-de-inventario-contraste-y-rectificaciones) y autorización expresa de proceder con la corrección. Corte base: [`52fa5e2b0f40`](https://github.com/DeRootty/maGNUx/commit/52fa5e2b0f409139b5128cd4a49eb4868968849e). La corrección editorial no es una nueva definición del autor.

| Instrumento o capa | Identidad | Dominio | Terminal |
|---|---|---|---|
| Kernel Linux | Instrumento material, no autoridad semiótica por sí solo | — | — |
| xMETUpeD | `root` (ROOT) | Rootland | `derootty` |
| xGNUpeD | `rcomm` (COMM) | Commland | `dercommtty` |
| Dernel | `radmin` (ADMIN) | Adminland | `deradmintty` |
| Trilobytes | Alfa | Userland | `derusertty` |

**Criterio aplicado (I, derivado del postulado vigente):** preparar las condiciones de constitución del sucesor no equivale a constituir su identidad, a conferir acceso efectivo ni a transferir autoridad automáticamente. Dernel conserva la licencia operativa, sin sustituir la constitución de Userland por Trilobytes. El cuarto dominio no es una cuarta soberanía; UID, PID, anillos físicos, nombres de demonio, cuentas y terminales no se identifican entre sí por mera analogía. La terminal ordinaria no es otra terminal privilegiada. Los nombres de ejecutable históricos no se migran.

**Intervención documental:** 40 archivos de contenido, más cuaderno y cola de tareas. Se rectificaron diagramas y descripciones vigentes del manifiesto, arquitectura, identidades, propuestas, glosario e índices, componentes y programa Zalackware. Se preservaron las formulaciones fechadas del [Epílogo](../manifesto/EPILOGO.md), [Volumen II](../manifesto/volumen-ii-commonwealth-del-silicio.md), [anillos](../arquitectura/08-anillos-anclajes-arranque.md), [fundamento Linux](kernel-fundamento-magnux.md), [constitución soberana](../manifesto/horizonte-constitucion-soberana.md) y [ADR histórico](../propuesta-tecnica/adr-0001-composicion-rgba.md), con delimitación y referencias para no confundir antecedente con formulación vigente. Se retiene la pregunta histórica deralfatty, aclarando que la denominación vigente de la representación ordinaria es derusertty. No se altera el reparto R–DER ni el diseño de acreditación de agentes.

**Contraste documental:** sobre el inventario de NA-0076, se volvió a examinar el bloque de 172 documentos conceptuales, notas e índices mediante búsqueda de atribuciones, secuencias y equivalencias, contrastando las coincidencias con su contexto. Se comprobaron los 40 archivos de contenido contra los blobs del corte, su estructura de encabezados, delimitadores de bloques y marcadores HTML; se verificaron los 13 enlaces internos nuevos de esos archivos, incluidas sus anclas cuando procedía. Los residuos de equivalencias y habilitaciones antiguas corresponden a antecedentes explícitamente delimitados y registros históricos (no se borran). Este control es dirigido a AX-01: no es una prueba formal de todas las inferencias ni revisión frase a frase de las referencias Linux/GCC. No se declara implementado o acreditado ningún dominio ni se ha ejecutado Linux.

**Estado:** rectificación documental AX-01 y contraste de regresión dirigido realizados; esta nota forma parte del mismo cambio atómico que las rectificaciones. No se modifica la [base de siete asunciones](../manifesto/base-axiomatica-idoneidad-instrumental.md), el código, los prototipos ni los criterios de acreditación. No se resuelve por anticipado la condición de triple delegación (AX-02), aunque se señala la formulación histórica en reciprocidad y los índices. AX-02 es la siguiente rectificación; AX-03–AX-06 y revisión integral de cierre permanecen pendientes. T-014 mantiene prioridad máxima. La navegación global no está certificada y sigue en T-005/AX-06.


### NA-0078 — AX-02: arranque, sesión y transparencia de Trilobytes

**Fecha:** 26-12-2026. **Procedencia:** autorización del autor para ejecutar AX-02; hallazgo de [NA-0076](#na-0076--auditoría-axiomática-integral-cobertura-de-inventario-contraste-y-rectificaciones) y continuidad de [NA-0077](#na-0077--ax-01-coherencia-constitutiva-de-los-dominios). Corte base: [`b645b76a0088`](https://github.com/DeRootty/maGNUx/commit/b645b76a008864658047ef3df7f59245d9820f38). Fuentes constitutivas: [transversalidad y protección del 02-12](../arquitectura/09-transversalidad-semiotica.md#3-la-protección-anterior-a-la-transparencia), [Metal Users del 08-12](../identidad/12-usuario-alfa.md) y [constitución del 24-12](../manifesto/01-manifiesto.md#constitución-de-la-distribución-y-habilitación-de-dominios). No se crea un postulado nuevo.

| Plano | Condición de lectura | No implica por sí mismo |
|---|---|---|
| Constitución y protección básica | Condiciones propias de Trilobytes satisfechas; puede constituir Alfa/Userland sin transparencia transversal | Login autorizado, mediación o IA |
| Sesión ordinaria | Identidad, autenticación, licencia, estado y autorización aplicables, comprobados por componentes competentes | Intermediación, elevación de privilegios o IA |
| Transparencia transversal | Tres concesiones positivas, independientes, explícitas y vigentes de ROOT, COMM y ADMIN | Mandato, permiso de operación irrestricto o disponibilidad de IA |
| Intermediación activa | Transparencia transversal, mandato válido y autorización específica aplicable | Autoridad nueva o ejecución sin verificación |
| Mediación IA | Las condiciones de intermediación más inferencia, soporte, recursos, presupuesto y política conformes, según contrato | Existencia de Alfa (que no depende de la IA) |

**Inferencia (I) aplicada:** revocar una concesión de transparencia suspende o limita la intermediación en su ámbito, no revoca automáticamente una sesión ordinaria que siga cumpliendo sus condiciones; si fallan las propias condiciones de acceso, se deniega o retiene conforme al contrato. La IA Alfabeth puede estar ausente, suspendida o no autorizada sin que ello suprima Alfa. La escala de representación RGBA no es el contrato de triple transparencia ni una escala de privilegios. No se asignan facultades a las seis combinaciones intermedias, no se presume protección perfecta y no se sustituye el enforcement por el renderizador.

**Contraste dirigido:** se examinó el bloque de 172 documentos conceptuales, notas e índices del inventario NA-0076 (89 líneas en 33 archivos en la búsqueda de concesiones e intermediación; búsquedas complementarias sobre sesión, Alfa y dependencia de IA, con coincidencias solapadas). Se rectificaron 28 documentos de contenido, incluidos manifiesto, transversalidad, identidades, horizontes, especificaciones, índices, componentes y matriz de Zalackware. Se preservaron los textos históricos del Volumen II, Epílogo y propuestas RGBA; se añadieron notas de lectura en los puntos de conflicto. Z-R402 mantiene su exigencia original de probar el modo sin IA y la intermediación con mandato y tres concesiones: solo se precisa el nombre Alfabeth frente al anterior Alfa. Z-R102 permanece intacto para AX-04. Se corrige además la lectura histórica de ROOT en el contrato de transparencia conforme a AX-01, sin asignar semiosis al kernel.

**Control lógico (I/P, no E):** se enumeraron ocho combinaciones binarias de concesiones y cinco condiciones abstractas independientes (constitución básica, autorización ordinaria, mandato, autorización específica y soporte IA), 256 combinaciones en total. El chequeo del modelo ilustrativo no encontró contraejemplos a las distinciones enunciadas: con sesión legítima, los casos 000–110 conservan la posibilidad de sesión básica sin intermediación; el caso 111 no basta sin mandato y autorización específica. Con autorización ordinaria ausente no se deduce sesión de 111; revocar una parte no implica por sí solo pérdida de la sesión. La disponibilidad de IA no condiciona la identidad Alfa. Este ejercicio verifica la consistencia de las condiciones elegidas, no acredita que el kernel o Zalty las hagan cumplir, ni define un ABI, árbol de procesos o máquina de estados. Las pruebas TS-P01–TS-P06 conservan su carácter propuesto; no se ejecutó Linux.

**Regresión editorial:** se comprobaron los 28 archivos de contenido contra el corte, sin cambios de encabezados, delimitadores o marcadores HTML; siete enlaces internos nuevos verificados, incluidas sus anclas cuando procede. Se mantienen los siete axiomas, el código, los prototipos y las condiciones sustantivas de acreditación. No se realizó una nueva revisión frase a frase de todos los manuales Linux/GCC. AX-02 rectificado y contrastado documentalmente; AX-03 es el siguiente procedimiento. AX-04–AX-06 y revisión integral de cierre pendientes. T-014 mantiene prioridad máxima; la navegación global no está certificada.

### NA-0079 — AX-03: capacidades nativas, idoneidad y estado experimental

**Fecha:** 26-12-2026. **Procedencia:** autorización del autor para ejecutar AX-03 y continuidad de [NA-0076](#na-0076--auditoría-axiomática-integral-cobertura-de-inventario-contraste-y-rectificaciones), NA-0077 y NA-0078. Corte base: [`706f95fa4497`](https://github.com/DeRootty/maGNUx/commit/706f95fa4497969dc0f30b0170ff839aa9fb6695). Fuentes rectoras: [base axiomática de idoneidad instrumental](../manifesto/base-axiomatica-idoneidad-instrumental.md), [fundamento general Linux](kernel-fundamento-magnux.md), [horizonte de dernelización](../manifesto/horizonte-dernelizacion.md) y [programa Zalackware](../../zalty/zalackware/README.md).

**Inferencia (I) editorial:** para recorrer el corpus sin confundir los órdenes de conocimiento, mantener las siguientes distinciones (no se crean axiomas, taxonomía formal nueva ni criterios de acreditación):

| Plano | Ejemplo | Qué no demuestra |
|---|---|---|
| Referencia nativa | Kconfig y las interfaces expuestas de Linux describen soporte configurable, operaciones y condiciones | Disponibilidad efectiva en cualquier plataforma, credencial o proceso |
| Asunción instrumental | Esperar actuación conforme a la interfaz, bajo precondiciones válidas | Ausencia de defectos reales o suficiencia universal |
| Postulado arquitectónico | Exclusividad de xMETUpeD frente al kernel en modo protegido, Dernel frontend | Que Linux vanilla ya ofrezca esa frontera; ni que se haya elegido su implementación |
| Propuesta de ensayo | Semilla convencional, contraste de mecanismos existentes y, si el resultado lo justifica, estudio de una intervención | Resultado favorable o necesidad de un fork |
| Artefacto | Fuentes históricas HostID v0.1, scripts, configuraciones o ejemplos de contrato | Arranque QEMU acreditado, constitución ROOT o release Zalackware |
| Evidencia (E) | Resultado efectivamente observado, con sus condiciones y límites | Generalización a todo hardware, operación o distribución |

**Contraste dirigido:** se cribaron los 172 documentos conceptuales, notas e índices inventariados en NA-0076, con búsquedas específicas de formulaciones de perfección, cerraduras, gobierno, implementación, prototipos y acreditación (30 y 46 documentos con coincidencias en las dos búsquedas de referencia, solapados). Se rectificaron 28 documentos de contenido. Se conservaron los modelos históricos de [arranque soberano](../sovereignBoot.md) y [soberanía sistémica](../sysKing.md) identificando sus hipótesis, no suprimiéndolas. Se precisó la relación entre Kconfig y disponibilidad en runtime, el sentido de exclusividad de la interfaz dernelizada y el estado de las fases y artefactos Zalty. Se añadieron puentes de lectura entre los índices, el método, el objeto de estudio y los ensayos. Los textos ya acotados, entre ellos la base de siete asunciones y el README de HostID v0.1, permanecen intactos. Se mantienen los nombres y los cuatro dominios de AX-01 y las condiciones de transparencia de AX-02; no se decide SpinTensor, el ABI de Dernel ni la topología de namespaces.

**Caso de contraste ilustrativo (I/P, no E):** un símbolo de configuración habilitado expresa soporte de construcción, no una concesión semiótica ni una operación autorizada y consumada. Si la función esperada no está disponible, se caracterizan instrumento, configuración, plataforma, estado y credenciales; se compara la referencia con la composición propia. Si Linux cumple su especificación pero no satisface la necesidad nueva, eso delimita una insuficiencia, no necesariamente un defecto. Si los controles no discriminan causas, se declara indeterminación. El paso de semilla a R1 no se deduce de un texto, ni de la mera compilación de un artefacto. No se ejecutó Linux ni se produjo nueva E.

**Regresión editorial:** se comprobaron los 28 documentos de contenido contra el corte, manteniendo sus encabezados, delimitadores y marcadores HTML; se verificaron los nuevos enlaces relativos y sus anclas. No se modifican los siete axiomas, el código, los prototipos, fuentes originales ni los criterios de acreditación. Se realiza una rectificación dirigida sobre el inventario previo, no un nuevo cotejo frase a frase de todos los manuales Linux/GCC. AX-03 rectificado y contrastado documentalmente; AX-04 (delimitar el estado protegido ante una denegación), AX-05, AX-06 y revisión integral de cierre pendientes. T-014 mantiene prioridad máxima. La navegación global no está certificada.

### NA-0080 — AX-04: denegación, estado protegido y testigos

**Fecha:** 26-12-2026. **Procedencia:** autorización del autor para ejecutar AX-04; hallazgo de [NA-0076](#na-0076--auditoría-axiomática-integral-cobertura-de-inventario-contraste-y-rectificaciones), continuación de [NA-0079](#na-0079--ax-03-capacidades-nativas-idoneidad-y-estado-experimental). Corte base: [`f37debbde9d6a`](https://github.com/DeRootty/maGNUx/commit/f37debbde9d6ad150647d6675b81d322ad29e020). El criterio original Z-R102 («un rechazo no cambia el estado») se conserva trazable mediante este corte. Fuentes: [contraste externo](contraste-externo-ia-20261215.md), [idoneidad instrumental](../manifesto/base-axiomatica-idoneidad-instrumental.md), [ficha relacional](../relaciones/ficha.md) y [diferencial Landlock](../kernel/superficies-expuestas/linux-7.3.10/revision-semantica/landlock.md).

**Inferencia (I) aplicada:** una denegación impide el efecto no autorizado en el ámbito protegido, no la actividad legítima de toda la máquina. Un testigo del rechazo, la contabilidad y las medidas expresamente previstas de protección pueden cambiar su estado propio bajo autoridad aplicable. No admiten ampliación de competencias, cambios encubiertos del objetivo o divulgación de datos. El ámbito se delimita antes del ensayo e incluye efectos materiales, indirectos, transitorios y de información; una instantánea final igual a la inicial no demuestra ausencia de efectos intermedios. El resultado de la decisión contractual no se confunde con un retorno del kernel que no fue invocado. La declaración de Reaction y el resultado efectivamente observado siguen diferenciados; no se modifica ID–Action–Reaction ni su formato. Si se perdió una autorización después de iniciar la actuación, o se produjo un error, registrar lo efectivamente observado, los pendientes y cualquier recuperación demostrada, sin fingir rechazo previo ni reversibilidad universal. La insuficiencia de evidencia se declara; no se computa como éxito.

**Contraste dirigido:** se recuperaron los 172 documentos conceptuales, notas e índices del inventario NA-0076 en el corte AX-03, y se cribaron con dos búsquedas de denegación, error, estado, efectos, testigos y Reaction (122 coincidencias en 54 documentos y 225 en 82, solapadas; no son recuentos de contradicciones). Se contrastaron además las fichas [write](../kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/write.md), [close](../kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/close.md) y Landlock de la revisión diferencial, sin modificarlas. Se rectificaron 15 documentos de contenido, entre ellos la [matriz Z-R102](../../zalty/zalackware/acreditacion.md#precisión-de-z-r102--26-12-2026), el primer hito ROOT, la práctica posterior de admisión, el registro de evidencias, las fichas relacionales, la resolución peer, Dernel, Trilobytes, testigos y SEMIX. Se conserva la guía de contraste externo que ya distinguía evidencia y recurso. Los criterios Rn distintos de Z-R102 conservan sus IDs y requisitos; todos siguen pendientes.

**Control lógico ilustrativo (I/P, no E):** se enumeraron tres fases (denegación previa, actuación iniciada, fase incierta) y seis indicadores binarios (cambio final protegido, efecto transitorio indebido, divulgación, testigo autorizado, efecto colateral no autorizado, suficiencia de observación): 192 combinaciones. En el modelo elegido, solo las dos combinaciones de denegación previa comprobada, sin efectos indebidos y con o sin testigo autorizado, permiten declarar conformidad del control negativo. No se hallaron contraejemplos a esa condición en la enumeración; un criterio de inmovilidad global excluiría erróneamente el caso conforme con testigo, mientras que la mera igualdad de estado final admitiría indebidamente casos de efecto transitorio o divulgación. La fase incierta y la observación incompleta no acreditan el rechazo; una actuación iniciada se evalúa por separado. Es un ejercicio de consistencia de las distinciones elegidas, no prueba de ejecución, seguridad, atomicidad, formato contractual o suficiencia del kernel.

**Regresión editorial:** verificación de los cambios y enlaces relativos nuevos; no se alteran los siete axiomas, el código, los prototipos ni las fuentes externas de referencia. Se precisa Z-R102 y la lectura transversal de los controles negativos sin añadir puertas de acreditación ni anticipar exigencias de AX-05. No se ejecutó Linux ni se produjo nueva E; no se efectuó un nuevo cotejo frase a frase de todos los manuales Linux/GCC. AX-04 rectificado y contrastado documentalmente. Siguiente AX-05 (cognoscibilidad/suficiencia documental transversal, no octavo axioma). AX-06 —en coordinación con T-005— y revisión integral de cierre permanecen pendientes. T-014 mantiene prioridad máxima; se conserva Linux vanilla + SysVinit hasta login como prioridad práctica.


### NA-0081 — AX-05: suficiencia documental del contraste

**Fecha:** 26-12-2026. **Procedencia:** instrucción expresa del autor de terminar AX-05 sin pasar a AX-06, hallazgo AX-05 de [NA-0076](#na-0076--auditoría-axiomática-integral-cobertura-de-inventario-contraste-y-rectificaciones) y continuidad de [NA-0080](#na-0080--ax-04-denegación-estado-protegido-y-testigos). Corte base: [`afe208d5e2b1`](https://github.com/DeRootty/maGNUx/commit/afe208d5e2b16cfa8af57fc4e7c31fd7bdc5a883). La condición se deriva de la necesidad metodológica de formular y contrastar la expectativa instrumental, no de una nueva formulación constitutiva del autor.

**Inferencia (I) aplicada:** una garantía instrumental resulta cognoscible para la finalidad del contraste cuando su fuente/revisión, alcance, configuración/dependencias, precondiciones/garantías y límites pueden identificarse y comprobarse para la afirmación concreta. No se requiere perfección, traducción íntegra de todas las fuentes ni conocimiento exhaustivo de todo el instrumento. El [criterio transversal del método](metodologia-investigacion.md#condicion-documental-ax-05) distingue suficiencia para formular una expectativa, insuficiencia identificable e indeterminación ante ambigüedad o conflicto. Se conserva la referencia y la consulta/prueba que permitiría aclararlas; la exploración no se prohíbe. Son estados de la fundamentación documental, no del funcionamiento: una referencia suficiente no equivale a conformidad experimental, y una fuente insuficiente no demuestra defecto técnico. Se preserva la distinción entre D/H/I/P/E y las siete asunciones de la [base instrumental](../manifesto/base-axiomatica-idoneidad-instrumental.md).

**Contraste dirigido del corte:** se recuperaron los 172 documentos conceptuales, notas e índices del inventario de NA-0076 (excluidos los 908 Markdown especializados de kernel/GCC/aula-GCC/notas GCC), sin faltantes. Se cribaron las formulaciones de suficiencia, cobertura, garantías, documentación, manuales y fuentes (37 coincidencias en 22 documentos), y referencias a idoneidad, mecánica/expectativa instrumental y cifras de cobertura (57 en 32 documentos; conjuntos solapados, no recuentos de contradicciones). Se contrastaron además los documentos especializados pertinentes de Linux, GCC y el protocolo de semilla. Los cierres históricos limitados de ramas, traducciones y propuestas se conservan; no constituyen una certificación universal. Se rectificaron 11 documentos de contenido (base, método, tres referencias Linux, portal/protocolo de GCC, evidencia Gentoo, ficha relacional y protocolo/registro de semilla), más esta nota y T-014.

| Plano | Constatación documental en el corte | Lo que no permite concluir |
|---|---|---|
| Linux 6.18.66 / [tablas y repertorio x86](../kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/README.md) | Recuento de filas numéricas de las cuatro tablas base/destino: en la base 419 x86-64/x32 y 459 i386, 878 filas y 470 nombres únicos; índice alfabético 470 filas y 470 nombres únicos, 447 con página asociada y 23 marcados sin página localizada. | Número de operaciones habilitadas; disponibilidad de todas las ABI; semántica y permisos efectivos. |
| [Manual man-pages 6.20](../kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/README.md) y [cotejo](../kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/auditoria-semantica/cotejo-directo.md) | 260 + 241 = 501 filas canónicas y 501 destinos ES distintos, todos presentes con su original en el árbol; 119 filas de lotes de cotejo y suma de 501 páginas. Se verifica el inventario y se conserva la declaración publicada de cotejo directo completo. | Equivalencia de cada frase por nueva revisión humana, cobertura de toda la UAPI, conformidad del kernel o correspondencia uno a uno entre páginas y syscalls. |
| [Diferencial 7.3.10](../kernel/superficies-expuestas/linux-7.3.10/README.md) | 422 + 462 filas, 884 en total, 473 nombres únicos y tres altas literales frente a la base; 64 enlaces temáticos distintos con destino existente en 14 lotes del [índice semántico](../kernel/superficies-expuestas/linux-7.3.10/revision-semantica/README.md). | Equivalencia semántica por coincidencia de nombre/número. El lote 015 y cobertura contractual restante siguen pendientes. No se sustituye la referencia de Zalackware. |
| [GCC 16.1.0](../gcc/README.md) | [Registro](../laboratorios/gentoo/aula-gcc/manual/registro-bloques.md) con 383 IDs consecutivos 0001–0383; [JSON de verificación](../laboratorios/gentoo/aula-gcc/manual/indices-html/verificacion.json) y resumen HTML: 7.269 ocurrencias, 6.677 claves distintas sumadas por categoría, cero filas sin destino ES según el registro. | Cierre lingüístico, fidelidad semántica, certificación GCC-R01, uso efectivo de GCC 16.1.0 en un entorno concreto, traducción 16.2.0 o prueba de la cadena de herramientas. |
| [Semilla Linux vanilla + SysVinit](../../zalty/reingenieria/constitucion-userland/02-protocolo-semilla.md) y [registro de evidencia](../../zalty/reingenieria/constitucion-userland/03-registro-evidencia.md) | SEED-P01–P08 definen controles, referencias y condiciones propuestas; el registro conserva pendiente todos los ensayos. Se explicita dónde depositar la fuente de una expectativa y el dictamen documental separado del resultado. | Que exista kernel construido, imagen arrancada o login de referencia, o que se haya acreditado cualquier Rn. |

**Comprobación de aplicabilidad mediante casos delimitados (D/I, no E nueva):**

- **Catálogo Linux:** `futex_requeue` (456 en las tablas base x86) figura sin página man-pages 6.20 asociada en el [catálogo](../kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/README.md). Es suficiente para afirmar su presencia nominal y número en las filas consultadas; insuficiente para caracterizar por esa sola evidencia precondiciones, implementación y disponibilidad. La falta de la página no es ausencia de la operación. La consulta siguiente es la fuente y el perfil correspondientes.
- **Contrato diferencial:** la [ficha Landlock](../kernel/superficies-expuestas/linux-7.3.10/revision-semantica/landlock.md) registra las mismas tres llamadas y la evolución ABI 7 → 11 (derechos, flags y estructuras) con fuentes fijadas. La numeración es insuficiente para sostener igualdad de contrato; el contraste estático permite delimitar expectativas por revisión, no probar que estén disponibles en un kernel concreto. Configuración efectiva, ABI y pruebas quedan por comprobar.
- **GCC:** [G01](../laboratorios/gentoo/01-traza-gcc.md) identifica la observación histórica en Debian, GCC 14.2.0-19, objetivo x86-64, con dos variantes de FEATURE. Es suficiente para delimitar qué se reportó, no para atribuir al manual 16.1.0 una garantía de código máquina ni al laboratorio Gentoo el resultado de Debian. Si la garantía de una opción en la versión efectiva no se puede asociar a su fuente, la expectativa queda insuficiente o indeterminada hasta resolver revisión y condiciones. El programa GCC-R01 no se modifica.
- **Semilla:** la expectativa de SEED-P06 (login de prueba, sesión, cierre y nuevo login) y su control negativo están descritos. Para afirmar una garantía del instrumento concreto faltan artefactos, identidad efectiva de SysVinit, configuración, dependencias y perfil ejecutado; el dictamen no puede acreditar un resultado. No hay que traducir todos los manuales para ensayar este caso cuando sus condiciones estén fijadas. Si una fuente atribuyera un efecto a otra versión/ABI sin permitir determinar su aplicabilidad, se conserva como indeterminado en lugar de elegir retrospectivamente la interpretación más favorable.

**Regresión editorial y límites:** se conservan la tabla literal de las siete asunciones, la distribución constitutiva de competencias, todos los criterios de acreditación, Z-R102, código, prototipos, traducciones y fuentes externas; el cambio en la base se limita a explicitar el procedimiento de su sección 4. Las precisiones de este corte no constituyen nuevas puertas de paso ni un contrato vivo. Se comprobaron los blobs y tamaños UTF-8 de los 172 documentos recuperados frente al árbol del corte. Los encabezados previos, delimitadores y marcadores de navegación de los 13 documentos permanecen intactos (solo se añade el encabezado de NA-0081 y el ancla explícita del criterio en el método). Se verificaron los 27 enlaces relativos nuevos, incluidos destinos y anclas aplicables, sin errores detectados; no se auditaron aquí los enlaces externos ni la navegación global. No se rehace el cotejo frase a frase de Linux/GCC ni se ejecutan sus instrumentos; no se certifica el grafo, y se conserva la prioridad de Linux vanilla + SysVinit hasta login.

**Estado:** AX-05 rectificado y contrastado documentalmente en este cambio atómico. La publicación debe comprobarse en master; ninguna evidencia experimental se declara por esta rectificación. AX-06/T-005 y la revisión integral final de T-014 se mantienen pendientes, sin iniciarse aquí, por instrucción del autor.

### NA-0082 — AX-06: navegación integral y regresión documental

**Fecha:** 26-12-2026. **Procedencia:** instrucción expresa del autor de terminar AX-06, hallazgo AX-06 de [NA-0076](#na-0076--auditoría-axiomática-integral-cobertura-de-inventario-contraste-y-rectificaciones) y continuación del corte AX-05 [ad1743dc3c80](https://github.com/DeRootty/maGNUx/commit/ad1743dc3c80693dbf9a2004def67038aca17e38). No se crea una nueva condición axiomática: se aplica la política publicada de navegación integral y se distingue el acceso a la fuente documental del contraste de su significado y de la ejecución.

**Contraste reproducible:** sobre el clone completo se ejecutó el generador versionado [document-graph.py](../../scripts/document-graph.py) con `--check`, `--apply` y comprobación posterior; el [auditor Markdown/Git](../../scripts/audit-navigation.py) con `--selftest` e integridad interna, y el [auditor de estructura GCC](../../scripts/audit-gcc-corpus.py). La base tenía 1080 Markdown alcanzables, 739 sin retorno directo obligatorio, 136 sin retorno obligatorio al padre y 125 sin entrada desde el padre, así como 746 archivos con navegación generada desactualizada. Tras la regeneración se conservaron los 1080 alcanzables, cero huérfanos y 1079 retornos (incluida la raíz); las tres clases de carencia son cero. El inventario literal y catálogo clicable de [TREE.md](../../TREE.md) representan las rutas versionadas vigentes. La única excepción protegida del retorno en el original es Funding Free Software, cuyo blob permanece intacto. Los documentos históricos continúan enlazados como tales, no como sustitución de los textos vigentes.

**Regresión:** en el primer corte generado se comprobaron 746 cambios requeridos por el generador y 747 rutas intervenidas (por solapamiento con las dos correcciones externas). Fuera del bloque generado se comparó el texto de cada ruta contra el corte Git original, preservando todos salvo el TREE generado y las dos rectificaciones de referencias identificadas. No se modifica el corpus fuente, las siete asunciones, competencias, código, prototipos, traducciones sustantivas ni acreditación Rn. La auditoría interna posterior a la generación verificó 14126 enlaces de ruta, 4685 anclas y 14440 referencias Git, cero roturas e incertidumbres internas; la auditoría estructural de GCC verificó 383 bloques sin incidencias. Son recuentos antes de añadir la memoria de seguimiento. Véanse recuentos, excepciones, fuentes y límites en [informe de enlaces AX-06](../../LINK_CHECK_REPORT.md#ax-06--rectificación-del-grafo-y-referencias-26-12-2026).

**Disponibilidad externa:** la ejecución base de navegación [51988241567](https://github.com/DeRootty/maGNUx/actions/runs/51988241567) confirmó dos HTTP 404 restantes (referencia GRUB y libcap), frente a cuatro en el corte anterior; se sustituyeron por destinos contrastados de las mismas fuentes y se documentó la URL histórica de libcap. Las 3215 ocurrencias inciertas en HTTP de esa ejecución no equivalen a roturas confirmadas ni a éxitos. Se conserva T-005 para la resolución independiente de incertidumbres externas y su eventual certificación; no se altera el auditor ni se retiran referencias válidas para conseguir una métrica artificial.

**Estado:** AX-06 rectificado documentalmente; los controles locales deben quedar corroborados al publicar el commit. AX-01–AX-06 constituyen los seis frentes de rectificación atendidos; permanece pendiente la revisión integral final de T-014 (coherencia sustantiva y regresión global), así como la disponibilidad externa de T-005. La navegación interna es una condición de acceso al corpus, no prueba de conformidad de fuente, de traducción ni de ejecución. Se conserva la prioridad práctica de Linux vanilla + SysVinit hasta login.

### NA-0083 — T-014: cierre integral de la auditoría axiomática

**Fecha:** 26-12-2026. **Procedencia:** instrucción del autor de terminar T-014, condiciones de cierre de [NA-0076](#na-0076--auditoría-axiomática-integral-cobertura-de-inventario-contraste-y-rectificaciones) y seis rectificaciones posteriores. Corte reexaminado: [a2a8a88d2bf0](https://github.com/DeRootty/maGNUx/commit/a2a8a88d2bf03727ff2107f88ffa0559e658bba6), árbol `167f1ad20e0794fd9092b05ba9cabe4b9b90c20b`. Corte diagnóstico: [79b361e9](https://github.com/DeRootty/maGNUx/commit/79b361e9d7f16c857b240faa9aa215c50231b8bb). Dictamen de coherencia documental (D/I), no ratificación humana de nuevas inferencias, demostración formal ni acreditación experimental.

#### Trazabilidad de las rectificaciones y nuevo contraste

| Frente | Cambio publicado y registro | Comprobación de cierre |
|---|---|---|
| AX-01 | [b645b76](https://github.com/DeRootty/maGNUx/commit/b645b76a008864658047ef3df7f59245d9820f38) · [NA-0077](#na-0077--ax-01-coherencia-constitutiva-de-los-dominios) | El [manifiesto](../manifesto/01-manifiesto.md#constitución-de-la-distribución-y-habilitación-de-dominios) y las identidades distinguen kernel instrumental, xMETUpeD/ROOT, xGNUpeD/COMM, Dernel/ADMIN y Trilobytes/Alfa; cuatro dominios, tres autoridades. Preparar al sucesor y conceder licencias no equivalen a constituirlo. |
| AX-02 | [706f95f](https://github.com/DeRootty/maGNUx/commit/706f95fa4497969dc0f30b0170ff839aa9fb6695) · [NA-0078](#na-0078--ax-02-arranque-sesión-y-transparencia-de-trilobytes) | [Protección y transparencia](../arquitectura/09-transversalidad-semiotica.md#3-la-protección-anterior-a-la-transparencia), identidad Alfa y especificación de mediación: existencia y sesión ordinaria autorizada no dependen de Alfabeth ni de triple concesión; transparencia e intermediación conservan sus condiciones distintas. |
| AX-03 | [f37debb](https://github.com/DeRootty/maGNUx/commit/f37debbde9d6ad150647d6675b81d322ad29e020) · [NA-0079](#na-0079--ax-03-capacidades-nativas-idoneidad-y-estado-experimental) | [Fundamento Linux](kernel-fundamento-magnux.md), [dernelización](../manifesto/horizonte-dernelizacion.md), arranque soberano y semilla: la asunción, especificación nativa, propuesta y evidencia permanecen diferenciadas; no se presume perfección, parche, disponibilidad o frontera protegida ya implementada. |
| AX-04 | [afe208d](https://github.com/DeRootty/maGNUx/commit/afe208d5e2b16cfa8af57fc4e7c31fd7bdc5a883) · [NA-0080](#na-0080--ax-04-denegación-estado-protegido-y-testigos) | [Z-R102](../../zalty/zalackware/acreditacion.md#precisión-de-z-r102--26-12-2026) y [registro de evidencia](../../zalty/reingenieria/constitucion-userland/03-registro-evidencia.md): denegación previa impide efecto indebido, no testigo autorizado; no se confunden igualdad final, ausencia de efectos transitorios y fallo parcial. |
| AX-05 | [ad1743d](https://github.com/DeRootty/maGNUx/commit/ad1743dc3c80693dbf9a2004def67038aca17e38) · [NA-0081](#na-0081--ax-05-suficiencia-documental-del-contraste) | [Método](metodologia-investigacion.md#condicion-documental-ax-05) y bases Linux/GCC: la expectativa necesita fuente y perfil identificables; insuficiencia documental no es defecto, éxito ni octava asunción. |
| AX-06 | [a2a8a88](https://github.com/DeRootty/maGNUx/commit/a2a8a88d2bf03727ff2107f88ffa0559e658bba6) · [NA-0082](#na-0082--ax-06-navegación-integral-y-regresión-documental) | [Grafo publicado](https://github.com/DeRootty/maGNUx/actions/runs/51989372749) sin errores ni cambios requeridos; [auditoría interna](https://github.com/DeRootty/maGNUx/actions/runs/51989372554) sin roturas. La disponibilidad externa no se confunde con coherencia ni se cierra T-005. |

**Nuevo inventario y regresión:** recuperación local de los 1809/1809 archivos versionados con verificación individual del SHA-1 de objeto Git contra el árbol del corte: 172 Markdown conceptuales/notas/índices, 908 Markdown especializados Linux/GCC y 729 no Markdown. Los 154 JSON se interpretaron sintácticamente. El conjunto de rutas es idéntico al de 79b361e9; los 729 blobs no Markdown (fuentes originales, código, prototipos, configuraciones, manifiestos de evidencia y otros) permanecen iguales. Del diagnóstico a AX-06 cambian 819 Markdown: 732 solo en el bloque de navegación generado o su espacio adyacente; 78 conceptuales y 9 especializados con cambios fuera de dicho bloque, incluido TREE y los registros. Se contrastaron los nueve del bloque especializado: precisiones de metodología/alcance e índices, enlaces a fuentes, ancla listns y nota de sustitución del enlace libcap; no nueva traducción sustantiva. La tabla literal de las siete asunciones de la base es idéntica a la del diagnóstico.

**Cribado transversal y contraste contextual:** cinco búsquedas independientes sobre los 1080 Markdown (constitución/autoridad, delegación/sesión, garantías/implementación, denegación/efectos, suficiencia/certificación) localizaron respectivamente 12, 31, 15, 4 y 31 coincidencias de línea, solapables. Se revisó su contexto, particularmente los textos rectores, declaraciones vigentes, antecedentes y registros históricos. No son recuentos de contradicciones. En el último corte se refuerza la delimitación de dos pasajes que podían leerse de forma aislada: [Volumen II, 23.6](../manifesto/volumen-ii-commonwealth-del-silicio.md#236-condiciones-de-continuidad-y-falsación) conserva sus siete condiciones históricas sin reinstaurar la triple delegación para login; [propuesta histórica RGBA, §1](../propuesta-tecnica/04-sesion-rgba-spec.md#1-ámbitos-y-responsabilidades) distingue expresamente ROOT de su instrumento. Son glosas editoriales de AX-02 y AX-01, respectivamente, no corrección retroactiva del texto original ni nueva condición. Las notas históricas NA-0076–NA-0082 conservan sus estados al momento de cada corte; esta acta los sucede.

#### Coherencia conjunta de las asunciones y límites

| Asunción conservada | Control de compatibilidad que se ha contrastado documentalmente |
|---|---|
| Reconocimiento | Identificar un recurso no lo autoriza, ni acredita la constitución de una identidad o su disponibilidad efectiva (AX-01/03/05). |
| Abstracción | Representación nativa, referencia semiótica y recurso físico no se identifican; etiquetar no concede acceso (AX-01/03). |
| Actuación | Se exige efecto conforme bajo condiciones válidas; se distinguen decisión, retorno, efecto parcial, persistencia y testigo, sin prometer reversibilidad (AX-03/04). |
| Separabilidad | Distinguir actuación, mando y condición no implica su separación material ni obliga a trasladar mecanismos; contrastar la semilla primero (AX-01/03). |
| Gobernabilidad | Autoridad, licencia, mandato, mecanismos y transparencia no se conceden unos por otros; ausencia de mediación no prohíbe por sí sola el uso ordinario autorizado (AX-01/02/04). |
| Observabilidad | Una evidencia accesible y autorizada es distinta del efecto observado; un testigo no legitima la acción ni prueba inmovilidad global (AX-02/04/05/06). |
| Reproducibilidad | Fijar expectativa, versión, perfil, controles y tolerancias; distinguir fuentes, resultados e indeterminación, sin exigir identidad bit a bit (AX-03/05/06). |

**Comprobación de magnitudes independientes:** recuento de las dos tablas fuente x86 de cada revisión: 878 filas/470 nombres en Linux 6.18.66 y 884/473 en 7.3.10; [manual](../kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/README.md) con 501 filas indexadas, 501 destinos distintos y 501 originales distintos, todos existentes (260 + 241); [diferencial](../kernel/superficies-expuestas/linux-7.3.10/revision-semantica/README.md) con 64 entradas Markdown temáticas únicas, todas indexadas, y 14 archivos de lote JSON. El cotejo directo previo del manual no se repite aquí; la revisión humana, el límite de otras interfaces y el lote 015 permanecen abiertos. La verificación de estructura GCC 383/383 no sustituye GCC-R01. El [registro de semilla](../../zalty/reingenieria/constitucion-userland/03-registro-evidencia.md) mantiene SEED-P01–P08 pendientes; Z-R102 y los demás ensayos Rn no se marcan ejecutados.

**Controles de publicación:** ejecución local de `document-graph.py --check`, `audit-navigation.py --selftest` y auditoría interna, y `audit-gcc-corpus.py` sobre el árbol de cierre: las tres verificaciones finalizaron con código 0, selftest correcto; 1080/1080 documentos alcanzables, 10011 aristas, cero huérfanos, errores o modificaciones requeridas; 47005 ocurrencias de enlaces (14140 rutas internas, 4701 anclas, 14450 referencias Git, 603 mailto válidos sintácticamente y 13111 HTTP omitidos en este control interno). GCC: 383/383 bloques, cero incidencias estructurales y cero candidatos de discrepancia de marcadores. Las cifras no son una certificación lingüística. El último corte publicado de AX-06 acredita 1080/1080 documentos alcanzables, 10009 aristas, cero errores de grafo y cero modificaciones requeridas; también 14134 enlaces internos, 4690 anclas, 14442 referencias Git propias y 603 mailto sintácticamente válidos. La comprobación HTTP separada registró 9262 ocurrencias válidas, 3847 inciertas y cero roturas confirmadas sobre 13109 ocurrencias. No se declaran resueltas las 3847 ni se computan como enlaces distintos; T-005 continúa para su contraste.

**Dictamen y estado:** se cierra T-014 en su alcance documental: inventario y cribado, contraste de los siete axiomas, rectificación trazable de AX-01–AX-06 y comprobación integral de regresión; no se ha identificado contradicción residual en las formulaciones vigentes contrastadas. La clausura es revisable y no acredita ausencia universal de errores, conformidad lingüística integral, fuente remota permanentemente disponible ni funcionamiento del instrumento. No se introduce una octava asunción, no se modifica el postulado del autor ni se altera código, prototipos o criterios experimentales. Permanecen T-005 externo, T-001/GCC-R01, T-002/diferencial y demás investigaciones. La primera prueba de ingeniería sigue siendo Linux vanilla + SysVinit hasta login. La publicación y sus controles deben verificarse en master; no se inicia por este cierre ninguna tarea posterior.

### NA-0084 — T-005: contraste de incertidumbres externas

**Fecha:** 26-12-2026. **Procedencia:** instrucción del autor de continuar T-005 conforme al orden documental, después del cierre T-014 en [NA-0083](#na-0083--t-014-cierre-integral-de-la-auditoría-axiomática). Base publicada [382c125](https://github.com/DeRootty/maGNUx/commit/382c125dbeef4e9866454e4ada47d56a42724aa9); su grafo e integridad interna en Actions concluyeron con éxito. La ejecución HTTP publicó 10.356 ocurrencias correctas, 2.755 inciertas y cero roturas confirmadas. De las inciertas, 2.714 eran 429. La recuperación de entradas del log coincide con las 2.755 ocurrencias, 2.038 destinos distintos.

**Inferencia (I) y procedimiento aplicado:** separar «una referencia remite a un objeto o publicación identificable», «el objeto es recuperable por una vía independiente» y «la vista HTTP citada responde satisfactoriamente». Un límite HTTP no refuta por sí solo la existencia del objeto, ni la verificación de un objeto concede acceso a una vista web o acredita su contenido semántico. Se evita repetir indiscriminadamente miles de peticiones a servidores limitados. Se verifica la referencia fija por árbol Git o tarball, se reintenta cada destino residual una vez y se conserva la naturaleza de cada corroboración. No es una nueva asunción axiomática ni modificación del auditor.

**Resultado del corte:** 2.755/2.755 ocurrencias clasificadas: 1.690 (1.418 rutas) por objeto Git en las dos revisiones Linux, 976 (557 rutas) mediante tarball man-pages 6.20 de SHA-256 coincidente con el registro, 49 (32 destinos) revalidadas mediante HTTP 200, 21 (17 destinos) por fuentes alternativas o metadatos, y 19 (14 nombres) literales sin intención de enlace. El cribado de autoenlaces del corpus detectó ocho ocurrencias literales adicionales previamente aceptadas como HTTP válidos, también formateadas como código. Se rectificaron además cuatro ocurrencias de enlaces auténticos: una al BIPM, una a la ficha ISO y dos al `inittab` de Slackware64 15.0 en prácticas vigentes. No se altera su contenido semántico, los originales ni las evidencias históricas. Las fuentes alternativas no demuestran disponibilidad de la URL original.

**Evidencia:** [informe T-005](../../LINK_CHECK_REPORT.md#t-005--contraste-de-incertidumbres-externas-26-12-2026), [Linux 6.18.66](t005-linux-6.18.66-20261226.json), [Linux 7.3.10](t005-linux-7.3.10-20261226.json), [man-pages 6.20](t005-man-pages-6.20-20261226.json) y [resto de incidencias](t005-resto-20261226.json). Se documentan ruta, hash, número de ocurrencias y evidencia alternativa en vez de eliminar referencias válidas. Las cuatro evidencias JSON corresponden al corte base, no a futuros resultados dinámicos. Se preserva el alcance documental de T-014; se repiten los controles locales de grafo, integridad interna y estructura GCC antes de publicar este corte.

**Estado:** contraste completo del conjunto de incertidumbres del corte 382c125; T-005 sigue abierto para disponibilidad HTTP externa y nuevas incidencias, que no se declaran resueltas mediante la mera existencia de la fuente. No se inicia T-001/GCC-R01, T-002, ni se declara realizado un ensayo de Linux/SysVinit. La semilla conserva la prioridad práctica. La publicación del registro y sus controles posteriores deberán verificarse en master.

### NA-0085 — T-005: contraste diferencial de nuevas incertidumbres

**Fecha:** 26-12-2026. **Procedencia:** el autor solicita contrastar las nuevas incertidumbres frente al corte anterior y mantenerlo informado de los pasos siguientes. Se continúa [NA-0084](#na-0084--t-005-contraste-de-incertidumbres-externas), sin adelantar prioridades ni declarar un ensayo.

**Contraste por URL exacta:** base [382c125](https://github.com/DeRootty/maGNUx/commit/382c125dbeef4e9866454e4ada47d56a42724aa9), 2038 destinos/2755 ocurrencias inciertas; corte [67718a8](https://github.com/DeRootty/maGNUx/commit/67718a8588086e88e520e34ac2263b29f79d426b), 2063/2925. Los logs completos de ambas ejecuciones coinciden con sus totales. Persisten 1530 destinos (2188 ocurrencias actuales), todos con evidencia anterior por URL exacta; 508 salen del conjunto incierto (492 permanecen y responden correctamente en el último control, 16 ya no están en el inventario por rectificaciones). Se incorporan 533 destinos inciertos (737 ocurrencias), 735 de ellas por 429. Cero roturas confirmadas en ambos cortes.

**Evidencia nueva:** 472 destinos Git (626 ocurrencias) comprobados por SHA, ruta y tipo en los árboles no truncados de la revisión correspondiente; 57 destinos man-pages 6.20 (107 ocurrencias) cotejados con el tarball original y hash por miembro; dos destinos responden 200 en reintento; otros dos quedan corroborados por fuente oficial o metadatos sin resolver la vista HTTP. Se añade al documento Hurd el índice oficial GNU como vía alternativa, sin eliminar su enlace original a Savannah. Se conserva el contraste ISO como metadato editorial, sin afirmar acceso al texto de la norma. El [registro diferencial](t005-diferencial-20261226.json) y el [informe](../../LINK_CHECK_REPORT.md#t-005--contraste-diferencial-de-incertidumbres-26-12-2026) detallan la procedencia, método, límites y resultados.

**Inferencia (I) y estado:** están contrastadas documentalmente las 2925/2925 ocurrencias inciertas del último corte, pero la disponibilidad HTTP es dinámica y no se deriva de la presencia del objeto. La reiteración del control por URL exacta permite separar las incertidumbres nuevas y recurrentes sin ocultar fallos. El siguiente paso propuesto es definir criterio explícito de cierre documental y seguimiento separado de disponibilidad externa (conservación de estados, contrastes diferenciales y tratamiento de roturas confirmadas); después, emitir el acta de cierre. No se altera aquí el auditor, sus workflows ni su semántica, no se declara cerrada T-005, y no se afirma acreditación lingüística o técnica. Se conserva Linux vanilla + SysVinit hasta login como prioridad práctica. La publicación y controles locales deberán verificarse en master.

### NA-0086 — T-005: criterio y seguimiento HTTP independiente

**Fecha:** 26-12-2026. **Procedencia:** instrucción del autor de continuar por criterio y mecanismo de seguimiento HTTP independiente, tras [NA-0085](#na-0085--t-005-contraste-diferencial-de-nuevas-incertidumbres). Se mantiene el orden de pendientes y la separación entre documentación y ensayo.

**Inferencia (I) y decisión de implementación:** una clausura documental debe referenciar un corte contrastado e inmutable; la disponibilidad HTTP constituye una observación dinámica que no puede congelarse por acto editorial. Se formalizan cuatro condiciones en la [política de navegación](../NAVIGATION.md#t-005--criterio-de-cierre-documental-y-seguimiento-http-independiente-26-12-2026): integridad interna, contraste completo del corte, tratamiento de roturas confirmadas y seguimiento externo operacional con cola trazable. Las incertidumbres posteriores no se certifican retroactivamente ni se fuerzan a éxito; deben quedar visibles como mantenimiento. Es una formalización operativa propuesta por el asistente bajo la instrucción del autor, revisable, no un axioma ni requisito técnico de acreditación de Zalty.

**Materialización:** se separa la tarea externa del workflow existente de navegación en [un workflow propio](../../.github/workflows/http-monitor.yml) con ejecución semanal los lunes a las 04:17 UTC, manual sobre master y al cambiar el mecanismo; no se repiten miles de consultas por cada modificación documental. Se conserva el auditor original sin modificaciones ni supresión de sus códigos de salida. El [comparador](../../scripts/monitor-http.py) verifica integridad de informes, recuenta transiciones por URL exacta e identifica incertidumbres con/sin registro previo y roturas observadas aun cuando exista evidencia anterior. Los informes brutos y diferenciales se conservan como artefactos independientes con retención solicitada de 90 días, procedencia de commits/runs y hashes; los registros permanentes de fuente permanecen versionados. El mecanismo no corrige enlaces por sí mismo, no certifica fuentes nuevas ni emite actas. La comparación puede quedar sin base; un artefacto inconsistente se rechaza.

**Última observación previa y cola inicial:** el corte [e3cca3d](https://github.com/DeRootty/maGNUx/commit/e3cca3d5972704a13ed31b97c498e7b03c2f3dbe) pasó grafo e integridad interna. Su control HTTP [51995891527](https://github.com/DeRootty/maGNUx/actions/runs/51995891527) registró 9.215 ocurrencias correctas, 3.879 inciertas (2.962 URLs), cero roturas confirmadas; al cruzar el log y los cinco registros de evidencia de NA-0084/85, 2.519 destinos/3.425 ocurrencias cuentan con evidencia anterior y 443 destinos/454 ocurrencias están pendientes de contraste. No se declara descargado el ZIP ni se confunde la cola posterior con las 2.925 ocurrencias contrastadas del corte 67718a8. Véase [informe](../../LINK_CHECK_REPORT.md#t-005--criterio-y-seguimiento-http-independiente-26-12-2026).

**Estado:** criterio definido y mecanismo implementado en el árbol de este cambio; queda verificar su ejecución en master, conservar el resultado diferencial, tratar la cola posterior y emitir el acta de cierre documental separada. No se modifica la base axiomática, no se inicia T-001/GCC-R01, T-002 ni se acredita Linux/SysVinit. Se conserva la prioridad práctica. La publicación y los controles deberán verificarse en master.

### NA-0087 — T-005: validación del seguimiento y contraste de su cola inicial

**Fecha:** 26-12-2026. **Procedencia:** el autor solicita validar la primera ejecución del mecanismo y gestionar las nuevas incertidumbres, después de [NA-0086](#na-0086--t-005-criterio-y-seguimiento-http-independiente). Se conserva la separación entre disponibilidad externa y cierre sobre corte documental identificado.

**Validación de extremo a extremo:** [ejecución independiente 51997126323](https://github.com/DeRootty/maGNUx/actions/runs/51997126323) del corte [a7da362](https://github.com/DeRootty/maGNUx/commit/a7da362e5cf44ed40847a7f407c7d1ef820f3a8b). El auditor original finalizó con código 2; no se ocultó la incertidumbre. Comparación automática con e3cca3d y conservación de los dos artefactos finalizaron con éxito. Grafo e integridad interna pasaron de forma separada. Se verifica la traza de los logs y los metadatos de Actions, no una descarga local de los ZIP. El mecanismo de seguimiento queda validado.

**Contraste de la cola:** 3543 ocurrencias inciertas (2897 URLs distintas), cero roturas confirmadas. 1970 URLs/2556 ocurrencias tenían evidencia anterior; se verificaron las 927/987 restantes: 852 referencias Linux (504 rangos), 27 GCC (26 rangos), cinco miembros man-pages 6.20, once ejecuciones históricas por API y 32 reintentos HTTP 200. Para archivos con anclas de línea se verificaron los bytes de 36 fuentes distintas contra los objetos Git exactos y los límites de los 530 rangos citados; no se detectó rango inválido. Para las dos anclas wiki se confirmó su presencia en el HTML. Los cuatro registros nuevos conservan los hashes, rutas, tipos, rangos, respuestas observadas y metadatos de procedencia. Véase [informe y evidencias](../../LINK_CHECK_REPORT.md#t-005--validación-del-seguimiento-y-contraste-de-su-cola-inicial-26-12-2026).

**Estado:** 2897/2897 destinos y 3543/3543 ocurrencias inciertas contrastadas en a7da362; la relectura por el comparador incorpora 3484 URLs históricas en nueve archivos y no deja ninguna de esas 2897 sin evidencia. No equivale a HTTP universal correcto, certificación lingüística o prueba de ejecución. No hubo enlaces que justificasen rectificación; se mantienen fuentes originales, auditor y workflows. La próxima actuación es el acta de cierre documental de T-005, separada del seguimiento periódico de nuevas incidencias. No se adelantan otras prioridades ni se declara realizado un ensayo Linux/SysVinit. La publicación y sus controles deberán verificarse en master.

### NA-0088 — T-005: acta de cierre documental

**Fecha:** 26-12-2026. **Procedencia:** el autor solicita formalizar el acta tras finalizar el contraste de la cola y validar el mecanismo de seguimiento en [NA-0087](#na-0087--t-005-validación-del-seguimiento-y-contraste-de-su-cola-inicial). Se verifica el último corte publicado antes de cerrar.

**Verificación adicional:** se descargaron los artefactos ZIP 17931347050 y 17930509948 de la ejecución [51997126323](https://github.com/DeRootty/maGNUx/actions/runs/51997126323); ambos SHA-256 coinciden con los digests comunicados por Actions. El JSON bruto íntegro coincide por hash y totales con el diferencial; las 927 URLs/987 ocurrencias de la cola coinciden exactamente con los cuatro registros añadidos. El comparador reconoce los nueve archivos de evidencia (3484 URLs históricas) y cubre las 2897 URLs/3543 ocurrencias inciertas del corte [a7da362](https://github.com/DeRootty/maGNUx/commit/a7da362e5cf44ed40847a7f407c7d1ef820f3a8b), cero roturas registradas y cero incertidumbres sin evidencia. No se cambia el estado HTTP original. La regresión publicada de [e17f662](https://github.com/DeRootty/maGNUx/commit/e17f6620fa59c2cecdacea2fa298766ded7ed1c9) pasó grafo e integridad interna, 1080/1080 documentos, cero errores/huérfanos/regeneraciones pendientes. El [acta](../../LINK_CHECK_REPORT.md#t-005--acta-de-cierre-documental-26-12-2026) registra los cuatro criterios satisfechos, hashes, alcance y límites.

**Dictamen:** se cierra T-005 documentalmente sobre el corte identificado; las futuras incertidumbres o roturas se gestionan mediante el seguimiento operativo, sin convertir corroboración de fuente en éxito HTTP ni certificar disponibilidad permanente. Si se refuta evidencia del corte, se registra rectificación o reapertura motivada. Se actualiza el registro de prioridades, conservando el ID y la trazabilidad; T-014 permanece cerrada documentalmente, T-001/GCC-R01, T-002 y restantes investigaciones conservan sus estados. No se inicia otra prioridad, no se modifica código, auditores, fuentes ni workflows, ni se afirma acreditación lingüística, técnica o un ensayo Linux/SysVinit. La semilla conserva la prioridad práctica. El commit que integra el acta será la referencia de cierre; su publicación y controles deberán verificarse en master.

### NA-0089 — Prioridad documental: superficie del kernel frente a GCC-R01.04

**Fecha:** 26-12-2026. **Procedencia:** evaluación comparativa solicitada por el autor, tras el cierre documental de T-014 y T-005. Base de contraste: [acta T-005, NA-0088](#na-0088--t-005-acta-de-cierre-documental), [pendientes T-001/T-002](PENDIENTES.md), [programa GCC-R01](../laboratorios/gentoo/aula-gcc/rectificaciones-r01.md), [índice de revisión semántica 7.3.10](../kernel/superficies-expuestas/linux-7.3.10/revision-semantica/README.md) y [protocolo semilla](../../zalty/reingenieria/constitucion-userland/02-protocolo-semilla.md).

**Inferencia (I), propuesta de orden:** rectificar la recomendación de seguir solamente el orden de las filas del registro. Para la prioridad documental orientada a la dernelización, recomendar T-002, comenzando por el lote 015 (MM/VFS, MADVISE, process_madvise, FADVISE y dependencias de mapeos), antes del cotejo bilingüe integral GCC-R01.04 en T-001. GCC dispone de 383/383 bloques atendidos y control estructural, pero mantiene pendiente la fidelidad bilingüe integral; su certificación tampoco está concluida. La revisión de la superficie expuesta documenta contratos y cambios de comportamiento directamente pertinentes al diseño y no depende de la certificación editorial de todo GCC. La verificación puntual de la versión y opciones efectivamente usadas del compilador deberá preceder cualquier ensayo que dependa de ellas.

**Límites y estado:** propuesta pendiente de aceptación por el autor, no modificación del registro de prioridades ni de postulados. La referencia de Zalackware sigue siendo 6.18.66; 7.3.10 es la rama comparada, no una sustitución automática. Los 14 lotes documentados no prueban cobertura semántica completa ni ejecución. El arranque Linux vanilla 6.18.66 con SysVinit hasta login mantiene su prioridad práctica; no se deduce que dependa del cierre diferencial de 7.3.10 ni de una certificación integral de GCC. Se preserva T-001 íntegra y se revisará el orden si aparece una dependencia instrumental bloqueante demostrada. No se inicia ninguna de las dos tareas ni se ejecutan ensayos.

### NA-0090 — T-002: lote 015 MM/VFS y consejos

**Fecha:** 26-12-2026. **Procedencia:** el autor acepta continuar T-002 por el lote 015, conforme a [NA-0089](#na-0089--prioridad-documental-superficie-del-kernel-frente-a-gcc-r0104). Se actualiza el orden operativo documental sin cambiar la prioridad práctica de Linux vanilla 6.18.66 con SysVinit hasta login.

**Evidencia:** [manifiesto lote 015](../kernel/superficies-expuestas/linux-7.3.10/revision-semantica/lote-015.json): 26 rutas, 51 blobs recuperados, cotejados con SHA Git de los árboles de ambos commits; 5 rutas idénticas, 20 modificadas y 1 incorporada. Catorce registros L015-A–N distribuidos en cuatro adendas temáticas y un [cruce man-pages](../kernel/superficies-expuestas/linux-7.3.10/revision-semantica/man-pages-lote-015.md) de 17 originales (6 idénticos, 7 normalizados idénticos, 4 residuos por revisar). No son nuevas syscalls, traducciones ni porcentaje de cierre.

**Inferencia (I):** el cambio de la validación del vector en process_madvise y de DOFORK/FADVISE, las reservas de VMA en mremap, y la política de mincore/RWP demuestran por contraste localizado que identidad numérica, disponibilidad, autoridad, retorno y efectos se deben tratar separadamente. Un consejo puede devolver éxito sin garantizar el estado físico de la memoria; un retorno de error no acredita ausencia de efectos (huecos y prefijos). DONTNEED conserva una convención de COW y FADV_DONTNEED la política WB_SYNC_NONE aunque cambien helpers. No asignar competencias ni postular mediación automática; el contrato dernelizado requerirá evidencia adecuada al perfil.

**Estado:** lote 015 documentado en alcance estático focalizado con matrices de ensayo pendientes; no se declaran ejecución, certificación lingüística, cobertura exhaustiva, ni validación de firma de los kernels. Siguiente lote 016: ioctl/epoll y dependencias. Se conservan las incertidumbres de URING_CMD, MM/VFS y el programa T-001. El registro de prioridad no cambia la referencia 6.18.66 de Zalackware.


### NA-0091 — T-002: lote 016 ioctl y epoll

**Fecha:** 27-12-2026. **Procedencia:** continuación solicitada por el autor del orden documental de [NA-0089](#na-0089--prioridad-documental-superficie-del-kernel-frente-a-gcc-r0104) tras [NA-0090](#na-0090--t-002-lote-015-mmvfs-y-consejos).

**Evidencia:** [manifiesto lote 016](../kernel/superficies-expuestas/linux-7.3.10/revision-semantica/lote-016.json), 35 rutas, 70 blobs recuperados, SHA Git recalculado y coincidente con SHA de consulta por ruta en ambas revisiones (10 rutas idénticas, 25 modificadas); 13 registros L016-A–M y 5 adendas temáticas. [Cruce man-pages](../kernel/superficies-expuestas/linux-7.3.10/revision-semantica/man-pages-lote-016.md): 17 originales, 5 idénticos, 8 normalizados idénticos y 4 por revisar textualmente.

**Inferencia (I):** el despachador ioctl y la cabecera eventpoll idénticos no acreditan una identidad de autoridad ni de efectos en callbacks, dependencias o consumidores. La clave archivo+fd, el retorno parcial de epoll y la transición de referencias concurrentes hacen necesario distinguir identidad de descriptor, identidad de objeto, autorización por operación y evidencia de efecto. El rechazo nuevo de timeval negativo nativo y el manejo de vencimiento/rearme de timerfd son cambios localizados que pueden ser visibles al usuario sin un número ABI nuevo. El formato fdinfo también forma parte de la observabilidad. No asignar estas capacidades a un actor de maGNUx ni inferir la suficiencia de una mediación por número de syscall.

**Estado:** lote estático focalizado documentado; faltan ejecución, validación humana, firma de kernels, revisión textual, cotas temporales y cobertura de comandos/consumidores. Siguiente 017: dispositivos/FS, TTY/terminales y comandos ioctl restantes en alcance focalizado. T-001/GCC-R01 se conserva pendiente y no se cambia la prioridad práctica de la semilla Linux vanilla 6.18.66 con SysVinit hasta login. Las incertidumbres de lotes anteriores siguen abiertas.


### NA-0092 — T-002: lote 017 dispositivos TTY y FS

**Fecha:** 27-12-2026. **Procedencia:** continuación documental solicitada por el autor después del [lote 016](#na-0091--t-002-lote-016-ioctl-y-epoll), bajo la prioridad T-002 de [NA-0089](#na-0089--prioridad-documental-superficie-del-kernel-frente-a-gcc-r0104).

**Evidencia:** [manifiesto lote 017](../kernel/superficies-expuestas/linux-7.3.10/revision-semantica/lote-017.json): 60 rutas, 58 pares (12 idénticas, 46 modificadas), dos rutas unilaterales de fscrypt, 118 blobs recuperados con SHA Git recalculado y cotejado por ruta/revisión; 18 registros L017-A–R en seis adendas. Una consulta de inline_crypt.c en destino devolvió 404 y la ruta block.c se consultó solo en destino, conectadas por los Makefiles; no se ha verificado ausencia por árbol completo. [Cruce man-pages](../kernel/superficies-expuestas/linux-7.3.10/revision-semantica/man-pages-lote-017.md): 19 originales, 10 idénticos, 6 normalizados idénticos, 3 pendientes de revisión textual.

**Inferencia (I):** el código completo y layout de ioctl (Btrfs compat, ext4 GROUP_ADD) y los estados de objeto (puerto/configuración/interfaz, política fscrypt, inode verity) son dimensiones independientes de la autorización a usar el descriptor. Igualdad de la cabecera UAPI no asegura igualdad en validación, precedencia de errores, mecanismos criptográficos ni canal de notificación (cuota TTY/netlink). El control de compatibilidad requiere conocer tamaños/ABI efectivos y no solo ordinal; el de autoridad requiere discriminar sesión, capacidades, tipo de objeto y estado operativo; el de continuidad requiere diferenciar resultado, efecto y emisión de evidencia. No se asigna por ello competencia a actores maGNUx, ni se afirma certificación criptográfica, ni se materializan hipótesis pendientes sobre aislamiento kernel/Dernel. La prueba semilla y el cotejo diferencial conservan independencia.

**Estado:** estático focalizado documentado; no ejecución, firma, revisión humana/textual, pruebas binarias de tamaños ni cobertura exhaustiva de drivers/FS. Siguiente 018: red, sockets/familias/opciones y dependencias. Se conservan las incertidumbres anteriores, T-001/GCC-R01 pendiente y la prioridad práctica de Linux vanilla 6.18.66 con SysVinit hasta login. La base Zalackware no se sustituye.

### NA-0093 — T-002: prioridad del cotejo textual diferencial

**Fecha:** 27-12-2026. **Procedencia:** evaluación previa al lote 018 solicitada por el autor, tras [NA-0092](#na-0092--t-002-lote-017-dispositivos-tty-y-fs). Fuentes: [cruce lote 017](../kernel/superficies-expuestas/linux-7.3.10/revision-semantica/man-pages-lote-017.md), [registro semántico preliminar 6.20 → 6.21](../kernel/superficies-expuestas/linux-7.3.10/man-pages.md), [manifiesto de selección](../kernel/superficies-expuestas/linux-7.3.10/man-pages.json), [cruce lote 015](../kernel/superficies-expuestas/linux-7.3.10/revision-semantica/man-pages-lote-015.md) y [cruce lote 016](../kernel/superficies-expuestas/linux-7.3.10/revision-semantica/man-pages-lote-016.md).

**Evidencia:** las tres páginas de revisión textual del lote 017 son fcntl.2 (referencias a F_DUPFD_QUERY y F_CREATED_QUERY, ya implementadas en 6.18.66 y con [fichas](../kernel/superficies-expuestas/linux-7.3.10/manual-es/F_DUPFD_QUERY.md) [específicas](../kernel/superficies-expuestas/linux-7.3.10/manual-es/F_CREATED_QUERY.md) de 6.21), fcntl_locking.2 (referencias y explicación histórica), mmap.2 (referencias al árbol fuente Linux). Consta clasificación preliminar, no certificación frase a frase. Son originales únicos ya presentes en lotes anteriores; no sumarlos de nuevo. El manifiesto de 501 originales conserva 364 idénticos, 83 normalizados idénticos y 54 residuos de contenido (137 originales modificados en total); los 83 exigen revisión editorial de avisos y normalización antes de cerrar. Los 364 no necesitan retraducción por delta de origen, pero igualdad de original no acredita equivalencia de traducción ni de código.

**Inferencia (I), recomendación pendiente de aceptación:** mantener la secuencia de T-002 por contratos reales de kernel (lote 018 a continuación) y resolver en una fase sistemática de cierre textual todos los deltas únicos antes de declarar actualizado/cerrado el manual 6.21. En cada lote, adelantar únicamente el cotejo localizado si una discrepancia o incertidumbre del manual afecta un parámetro, permiso/capacidad, resultado/error, comportamiento, precondición o interpretación que condicione el contrato presente o siguiente; dejar explícita la evidencia y, si impide una conclusión, no declarar ese contrato cerrado. Ejemplo para red: el registro preliminar de bind.2 añade precisión sobre EACCES por permiso de escritura en el directorio de un socket; contrastarlo con el código pertinente en 018, sin postular modificación de ABI ni necesidad de resolver toda la traducción antes. Revisar también los avisos de licencia/atribución antes de incorporar texto de 6.21. La lectura focalizada de código bajo revisiones fijadas no depende del cierre editorial global. Las tres páginas mencionadas no bloquean, según el cribado existente. Fcntl merece atención preferente al realizar la fase textual por su relación con identidad y descriptores.

**Límites y estado:** propuesta de orden, no ejecución de lote 018, no modificación de PENDIENTES, ni traducción o certificación de las tres páginas; las fuentes de man-pages 6.21 completas no se han vuelto a descargar en esta evaluación. El criterio no aplaza indefinidamente la fidelidad bilingüe ni elimina pruebas de ejecución, revisión humana o verificación de firma. La prioridad vigente de T-002 y la semilla Linux 6.18.66 vanilla + SysVinit se mantienen. No se convierte la propuesta en postulado de maGNUx.


### NA-0094 — T-002: lote 018 red y sockets

**Fecha:** 27-12-2026. **Procedencia:** continuación documental condicional autorizada por el autor, tras [NA-0093](#na-0093--t-002-prioridad-del-cotejo-textual-diferencial). Comprobación inicial del HEAD 3cf5c98 (árbol bb0c2ce4cee086725619f2feb4035b122114d8e2) y del índice: no existía lote 018 semántico publicado; el lote 018 histórico de man-pages 6.20 no es esta tarea. Se aplica el criterio de adelantar solo el cotejo textual necesario para el contrato.

**Evidencia:** [manifiesto lote 018](../kernel/superficies-expuestas/linux-7.3.10/revision-semantica/lote-018.json), 70 rutas recuperadas, 67 pares (15 idénticos, 52 modificados), 3 unilaterales, 137 blobs verificados por hash Git; 20 contratos en seis fichas. Árboles net, ipv4 e ipv6 no truncados corroboran retirada de fuentes UDP-Lite y cinco subárboles de familias. El sondeo local de TCP_INFO x86-64 evidencia mismo tamaño 280 y distinta representación a partir del offset 276, sin arrancar kernel. [Cruce man-pages](../kernel/superficies-expuestas/linux-7.3.10/revision-semantica/man-pages-lote-018.md): tarballs verificados nuevamente, 34 páginas de la selección por SHA-256 (23 idénticas, 10 normalizadas idénticas según cribado y 1 residuos de contenido), ocho páginas complementarias fuera de selección. Cotejo localizado bind.2 y discrepancias de IPV6_ADDRFORM.2const (conserva bytes aunque desaparecen los casos de implementación) y udplite.7 (fuera de selección, diff de fecha/referencia mientras conserva el contrato de creación y opciones retiradas del proveedor estándar); no modificar traducciones históricas ni avisos.

**Inferencia (I):** el ordinal conservado no acredita ni la existencia de proveedor de una familia ni la posibilidad de operar sobre el socket (UDP-Lite/IPV6_ADDRFORM); la longitud de una estructura tampoco acredita interpretación de sus bits (TCP_INFO). SO_PEERPIDFD distingue éxito/copia/identificación y publicación del recurso; NETLINK distingue admisión de grupo y efecto parcial de máscara; AF_UNIX separa la identidad del fd de autorización por ruta/peer, y los cambios de espera/contabilidad distinguen efecto y evidencia. Son dimensiones independientes que deberían contrastarse antes de diseñar el contrato de mediación, sin asignar competencias a actores maGNUx ni convertir la inferencia en axioma. No se materializan hipótesis pendientes sobre aislamiento kernel/Dernel.

**Estado:** estático focalizado documentado; faltan ejecución en ambos kernels, firma, revisión humana/textual integral, comprobación compat/x32 y otros perfiles, familias y drivers no examinados, concurrencia, disponibilidad y latencias. Siguiente 019: namespaces, familias e interfaces pendientes, sin declaración de cierre de T-002. Se mantiene T-001/GCC-R01 pendiente y la prioridad práctica de semilla Linux vanilla 6.18.66 + SysVinit hasta login. La base Zalackware no se sustituye.


### NA-0095 — T-002: lote 019 red, namespaces y dispositivos

**Fecha:** 27-12-2026. **Procedencia:** continuación documental autorizada tras [NA-0094](#na-0094--t-002-lote-018-red-y-sockets), sobre el corte publicado e2af80ce89af07a517d2bbba57c5e6a580e5a989; aplicar el criterio de [NA-0093](#na-0093--t-002-prioridad-del-cotejo-textual-diferencial). La revisión no repite los contratos de montajes, setns/nsfs y sockets de los lotes 003, 009 y 018.

**Evidencia:** [manifiesto lote 019](../kernel/superficies-expuestas/linux-7.3.10/revision-semantica/lote-019.json), 61 rutas recuperadas, 60 pares (8 idénticos, 52 modificados), 1 unilateral, 121 blobs verificados por hash Git, 20 contratos en cinco fichas. Ausencia de ndisc_snoop.c en listado base y fuente incorporada en destino comprobadas. [Cruce man-pages](../kernel/superficies-expuestas/linux-7.3.10/revision-semantica/man-pages-lote-019.md): 19 páginas de selección por SHA-256 (6 idénticas, 12 normalizadas idénticas, 1 residuo según cribado), 8 complementarias. Delta unshare localizado no cambia condición CLONE_NEWNET; rtnetlink.7 idéntica por hash, omisión de atributos nuevos. No duplicar cobertura de originales ni sustituir traducciones.

**Inferencia (I):** NSID constata una identidad relativa, no autoridad sobre el namespace; la respuesta reducida y la lista VF acotada muestran que consulta exitosa no significa inventario completo. RTA_DEL_REASON permite separar evidencia de que una ruta desapareció de evidencia causal (opcional, no aplicable como solicitud). KOBJ_ADD, publicación de enlace por RTNL y disponibilidad de proveedor son hechos que no conviene amalgamar. STP USER no acredita daemon, TUN backpressure no acredita entrega. Son distinciones útiles para un futuro contrato de mediación, no postulados nuevos ni reparto de competencias entre actores. No materializar hipótesis de aislamiento kernel/Dernel pendientes.

**Estado:** estático focalizado documentado; pruebas de ejecución, compat/x32, configuración, hardware, concurrencia y entrega, firma y revisión humana/textual integral pendientes. Siguiente 020: familias Netlink especializadas de administración y diagnóstico; subdividir según evidencia. T-001/GCC-R01 mantiene pendiente el cotejo bilingüe; la prioridad práctica de semilla Linux 6.18.66 vanilla + SysVinit hasta login permanece sin cambios. No se sustituye la base Zalackware ni se declara cerrado T-002.


### NA-0096 — T-002: lote 020 administración y diagnóstico de red

**Fecha:** 27-12-2026. **Procedencia:** continuación documental autorizada tras [NA-0095](#na-0095--t-002-lote-019-red-namespaces-y-dispositivos), corte publicado be2077a29e280cb950acd45bdf5b0a06c39a1e84; aplicar criterio de [NA-0093](#na-0093--t-002-prioridad-del-cotejo-textual-diferencial). No repetir los contratos NSID, RTNL y sockets de lotes 018–019.

**Evidencia:** [manifiesto lote 020](../kernel/superficies-expuestas/linux-7.3.10/revision-semantica/lote-020.json), 74 rutas recuperadas, 72 pares (9 idénticos, 63 modificados), 2 unilaterales, 146 blobs verificados por hash Git, 24 contratos en cinco fichas. Ausencia de mse.c y netdev_config.c en base contrastada por listado y Makefile. [Cruce man-pages](../kernel/superficies-expuestas/linux-7.3.10/revision-semantica/man-pages-lote-020.md): 12 páginas de selección por SHA-256 (4 idénticas, 8 normalizadas idénticas, 0 residuo según cribado), 8 complementarias. sock_diag.7 corrige orden de UNIX_DIAG_VFS y omite DELACK=5; no duplicar ni sustituir fichas.

**Incertidumbre técnica:** L020-H: política/lector NLA_UINT vs lector u32 al resolver índice Devlink; la representación de ocho bytes puede producir discrepancia en big-endian. Ensayar la admisión y selección reales con ambas longitudes y arquitecturas antes de afirmar fallo de ejecución, impacto o reclamar corrección upstream. No bloquea los otros contratos del lote ni modifica la semilla.

**Inferencia (I):** Devlink muestra que representación, identidad y autoridad no son intercambiables; la cesión de cola distingue recursos físicos, referencias virtuales y permiso de configuración. Restaurar un parámetro no implica restaurar todo un dispositivo. XFRM muestra que éxito de mutación, existencia del objeto, continuidad del servicio y evidencia recibida son hechos distintos; una notificación tampoco es una solicitud reutilizable. Son criterios útiles para contratos de mediación, no postulados nuevos ni reparto de competencias. No materializar hipótesis de aislamiento kernel/Dernel pendientes.

**Estado:** estático focalizado documentado; ejecución, compat/x32 y otras arquitecturas, configuración, hardware, concurrencia y entrega, firma y revisión humana/textual integral pendientes. Siguiente 021: Netfilter/nftables/conntrack; conservar BPF/XDP, qdisc y otras familias/drivers. T-001/GCC-R01 mantiene pendiente el cotejo bilingüe; la prioridad práctica de semilla Linux 6.18.66 vanilla + SysVinit hasta login permanece sin cambios. No se sustituye la base Zalackware ni se declara cerrado T-002.


### NA-0097 — T-002: lote 021 Netfilter, nftables y conntrack

**Fecha:** 27-12-2026. **Procedencia:** continuación documental autorizada tras [NA-0096](#na-0096--t-002-lote-020-administración-y-diagnóstico-de-red), corte publicado e3fe15e37782403d0d6b70883c6691f6aa603b05. Mantener criterio de [NA-0093](#na-0093--t-002-prioridad-del-cotejo-textual-diferencial). La retirada de proveedor UDP-Lite se contrasta en conntrack sin duplicar la de sockets y diagnóstico.

**Evidencia:** [manifiesto lote 021](../kernel/superficies-expuestas/linux-7.3.10/revision-semantica/lote-021.json), 73 rutas pareadas (10 idénticas, 63 modificadas), 146 blobs comprobados por hash Git, 24 contratos en cinco fichas. Cribado de dos directorios y contraste de cabeceras públicas; no cierre de todos los proveedores. [Cruce man-pages](../kernel/superficies-expuestas/linux-7.3.10/revision-semantica/man-pages-lote-021.md): 11 páginas seleccionadas (4 idénticas, 6 normalizadas idénticas, 1 residuo según cribado), 8 complementarias. netlink.7 conserva indicación de detalle faltante para NETLINK_NETFILTER; no duplicar discrepancia UDP-Lite. Los textos de origen y traducciones permanecen inalterados.

**Inferencia (I):** Una política aceptada por parser no demuestra que la regla pueda habilitar su proveedor; una transacción tiene generación, orden de efectos, publicación y evidencia de observador distintos. Un cero de configuración no es necesariamente ausencia de límite: nf_conntrack_max y max_expected muestran cambios de semántica distintos. En conntrack, identidad del helper, callback activo y referencia viva se separan; al asociar evidencia de credenciales deben conservarse el dominio de traducción (init_user_ns, user_ns del socket o del peer) y presencia de dato. Son criterios útiles para mediación futura, no postulados nuevos ni reparto de competencias. No resolver hipótesis abiertas de aislamiento kernel/Dernel. Se conserva L020-H sin probar ni reinterpretar.

**Estado:** estático focalizado documentado; pruebas de ejecución, compat/x32, configuración, hardware, concurrencia, entrega, firma y revisión humana/textual integral pendientes. Siguiente 022: BPF/XDP y superficies programa/map/link; acotar según evidencia; conservar control de tráfico/qdisc, extensiones Netfilter e ipset/IPVS, otras familias/drivers y cotejo textual. T-001/GCC-R01 mantiene pendiente el cotejo bilingüe integral y no se cambia la prioridad práctica de semilla Linux 6.18.66 vanilla + SysVinit hasta login. No sustituir base Zalackware ni declarar cerrado T-002.


### NA-0098 — T-002: lote 022 BPF y AF_XDP

**Fecha:** 27-12-2026. **Procedencia:** continuación documental autorizada tras [NA-0097](#na-0097--t-002-lote-021-netfilter-nftables-y-conntrack), corte publicado 3e2df0e643d341dde923ec5c09307406b4b561e6. Mantener criterio de [NA-0093](#na-0093--t-002-prioridad-del-cotejo-textual-diferencial). No duplicar contratos de BPF de los lotes 007/008 ni de administración de colas del 020.

**Evidencia:** [manifiesto lote 022](../kernel/superficies-expuestas/linux-7.3.10/revision-semantica/lote-022.json), 63 rutas recuperadas, 61 pares (7 idénticos, 54 modificados), 2 unilaterales de recuperación, 124 blobs recomprobados por hash Git, 20 contratos en cinco fichas. Cuatro consultas HTTP 404 (sin acreditar ausencia por listado); no se usan como prueba de retirada o incorporación. Selección focalizada, no inventario exhaustivo de verificador ni de drivers. [Cruce man-pages](../kernel/superficies-expuestas/linux-7.3.10/revision-semantica/man-pages-lote-022.md): 18 páginas seleccionadas (5 idénticas, 9 normalizadas idénticas, 4 residuos según cribado), 4 complementarias. bpf.2 conserva forma de tres argumentos y omite identificadores nuevos; sin reclasificación de residuo ni cambio de traducción.

**Inferencia (I):** BTF_VERSION constante no basta para decidir qué representación admite un extremo; hay que conservar tamaño efectivo de cabecera, secciones, máscaras y revisión de origen. La visibilidad de instrucciones de programa depende de la autoridad del descriptor y del lector, y ni siquiera el volcado autorizado equivale al binario original. Un mismo recurso puede tener identidad lógica de cola y correspondencia física temporal; UMEM compartida no implica pool/colas compartidas. Un retorno de reserva o de liberación arena no demuestra materialización o desaparición efectiva, y una completion de TX no prueba entrega. Son distinciones útiles para contratos de mediación, no postulados nuevos ni reparto de competencias. No resolver hipótesis abiertas de aislamiento kernel/Dernel. Se conserva L020-H.

**Estado:** estático focalizado documentado; pruebas de ejecución, compat/x32, configuración, hardware, concurrencia, entrega, firma y revisión humana/textual integral pendientes. Siguiente 023: control de tráfico/qdisc; quedan también verificador/JIT, kfuncs, almacenamiento local, struct_ops, otros proveedores BPF, extensiones Netfilter/ipset/IPVS, otras familias/drivers y cotejo textual. T-001/GCC-R01 mantiene pendiente el cotejo bilingüe integral. No se cambia la prioridad práctica de semilla Linux 6.18.66 vanilla + SysVinit hasta login, ni se sustituye base Zalackware, ni se cierra T-002.


### NA-0099 — T-002: lote 023 control de tráfico y qdisc

**Fecha:** 27-12-2026. **Procedencia:** continuación documental autorizada tras [NA-0098](#na-0098--t-002-lote-022-bpf-y-af_xdp), corte publicado dc914366e76729bca192a277225388c53214f453. Mantener criterio de [NA-0093](#na-0093--t-002-prioridad-del-cotejo-textual-diferencial). Conexión con los lotes 019–022, sin duplicar contratos de enlace, gestión de colas, CT ni XDP.

**Evidencia:** [manifiesto lote 023](../kernel/superficies-expuestas/linux-7.3.10/revision-semantica/lote-023.json), 73 rutas recuperadas, 71 pares (8 idénticos, 63 modificados), 2 unilaterales de recuperación, 144 blobs recomprobados por hash Git, 22 contratos en cinco fichas. Dos consultas HTTP 404 (sin acreditar ausencia por listado); no se usan como prueba de retirada o incorporación. [Cruce man-pages](../kernel/superficies-expuestas/linux-7.3.10/revision-semantica/man-pages-lote-023.md): 11 páginas seleccionadas (3 idénticas, 6 normalizadas idénticas, 2 residuos según cribado), 5 complementarias. rtnetlink.7 idéntica y de cobertura parcial; sin reclasificación de residuo ni cambio de traducción.

**Inferencia (I):** el handle/ifindex contextual de una consulta, la causa de descarte, el evento emitido por la raíz y el instante de liberación no son necesariamente la misma identidad ni ocurren a la vez. Aceptación de enqueue diferido, contabilización de emulación y observación de TX no acreditan entrega. CAKE multicolas ejemplifica que una configuración compartida no convierte las muestras locales en estado global atómico. La mediación contractual debe distinguir reloj, unidad de medida, ámbito de identidad, decisión, efecto y evidencia; no se atribuye al autor una nueva regla, no se asignan anillos/competencias ni se cierran cuestiones de aislamiento kernel/Dernel.

**Estado:** estático focalizado documentado; pruebas de ejecución, compat/x32, configuración, hardware, concurrencia, entrega, firma y revisión humana/textual integral pendientes. Siguiente 024: recuperar extensiones Netfilter/ipset/IPVS aplazadas en 021; acotar según evidencia. Permanecen restantes contratos TC/offload y drivers, BPF/verificador/JIT, kfuncs, almacenamiento local, struct_ops, otras familias y pendientes de lotes anteriores (L020-H, TCP_INFO compat y demás). T-001/GCC-R01 mantiene pendiente el cotejo bilingüe integral. No se cambia la prioridad práctica de semilla Linux 6.18.66 vanilla + SysVinit hasta login, ni se sustituye base Zalackware, ni se cierra T-002.


### NA-0100 — T-002: lote 024 ipset, IPVS y extensiones Netfilter

**Fecha:** 27-12-2026. **Procedencia:** recuperación autorizada de superficies aplazadas en [NA-0097](#na-0097--t-002-lote-021-netfilter-nftables-y-conntrack), tras [NA-0099](#na-0099--t-002-lote-023-control-de-tráfico-y-qdisc), corte publicado 5eb489c1dee9187ee681221bc842d2556b13b91d. Mantener criterio de [NA-0093](#na-0093--t-002-prioridad-del-cotejo-textual-diferencial). Conexión con L021-F y L018-I/L021-L sin duplicarlos.

**Evidencia:** [manifiesto lote 024](../kernel/superficies-expuestas/linux-7.3.10/revision-semantica/lote-024.json), 117 rutas pareadas (37 idénticas, 80 modificadas), 234 blobs recomprobados por hash Git, 26 contratos en cinco fichas. Sin fallo de blob de la selección. Listados ipset 23/23, IPVS 33/33; todas sus entradas directas recuperadas, sin afirmar cierre semántico de todos los proveedores. [Cruce man-pages](../kernel/superficies-expuestas/linux-7.3.10/revision-semantica/man-pages-lote-024.md): 13 páginas seleccionadas (3 idénticas, 9 normalizadas idénticas, 1 residuo según cribado), 6 complementarias. Discrepancia localizada en documento del kernel ipvs-sysctl.rst fuera de selección: L024-H, defaults diferenciados por netns; no modificar originales/traducciones.

**Inferencia (I):** el tamaño lógico de una tabla, su cuota administrativa, número de objetos, número de nodos hash y distribución observada no son la misma medida. Capacidad de administración de red, capacidad global y capacidad de escritura tampoco son equivalentes. En ipset retirada de identidad y liberación de recursos son distintos efectos; el código de L024-E devuelve fallos de actualización de prefijos sin comprobación por el llamador, debe mantenerse como incertidumbre sin dar por probado su efecto externo. Estas distinciones justifican trazabilidad de identidad, autoridad, representación y evidencia, no asignación de competencias a anillos ni postulado del autor.

**Estado:** estático focalizado documentado; pendientes L024-E/H, compat Q/R, otras extensiones y proveedores, pruebas de ejecución y revisión humana/textual integral. Siguiente 025: otras familias de sockets, inicialmente AF_VSOCK/TIPC, acotar según evidencia. Conservar anteriores BPF/verificador/JIT, TC/offload, L020-H y TCP_INFO compat, dispositivos/FS, URING_CMD, MM/VFS, epoll y demás. T-001/GCC-R01 mantiene pendiente el cotejo bilingüe integral. No se cambia la prioridad práctica de semilla Linux 6.18.66 vanilla + SysVinit hasta login, ni se sustituye base Zalackware, ni se cierra T-002.


### NA-0101 — T-002: lote 025 AF_VSOCK y TIPC, recuperación

**Fecha:** 27-12-2026. **Procedencia:** continuación autorizada de [NA-0100](#na-0100--t-002-lote-024-ipset-ipvs-y-extensiones-netfilter), corte bf2848a711223da9adf890516ac3af036ef94ed1. Aplicación de [NA-0093](#na-0093--t-002-prioridad-del-cotejo-textual-diferencial). La interrupción de cuota dejó fuentes y cuatro fichas conservadas; el autor indicó reusar lo verificable y guardar puntos intermedios sin contabilizarlos como lotes terminados.

**Evidencia:** [manifiesto lote 025](../kernel/superficies-expuestas/linux-7.3.10/revision-semantica/lote-025.json), 103 rutas (102 pareadas, 64 idénticas, 38 modificadas, una incorporación constatada por inventario), 205 blobs recomprobados por Git SHA-1, 19 contratos en cuatro fichas. Directorios af_vsock 16/16, TIPC 47/47 y selftests 17/17; recuperadas entradas directas, no equivalencia total. Los 19 contratos recuperados se conservan, con precisión en longitud mínima de getsockopt. [Cruce man-pages](../kernel/superficies-expuestas/linux-7.3.10/revision-semantica/man-pages-lote-025.md): 19 originales base revalidados, 7 idénticos, 11 normalizados idénticos y 1 residuo según manifiesto previo; sin tarballs accesibles tras recuperación, no se repite acreditación histórica de destino. L025-T pendiente. Checkpoint independiente verificado durante el trabajo (identificador histórico 2eaa7dc23f1bf3bafe78b8c1c998ef79f6220c38, rama provisional recuperacion/T-002-lote-025), no contabilizable; [protocolo](../kernel/superficies-expuestas/linux-7.3.10/revision-semantica/recuperacion-lotes.md) adoptado para los siguientes lotes.

**Inferencia (I):** el alcance de identidad CID y de conectividad de un socket no es necesariamente el del diagnóstico, ni el de escritura de la política, ni una garantía de entrega. Una elección automática de transporte puede modificar alcance de comunicación esperado, de modo que conviene separar modo del namespace, autoridad, proveedor registrado, ruta reportada y efecto observado. La restauración del estado de grupo TIPC y la notificación de escritura no equivalen a resultado de aplicación ni a entrega. Estas distinciones justifican evidencia separada del contrato, sin postulado ni atribución de competencias a anillos; no resolver las cuestiones abiertas de intermediación/tiempo real.

**Estado:** estático focalizado documentado; pendientes L025-D/E/T y compat I/O, ejecución de selftests/pruebas de transporte, TIPC y revisión humana/textual integral. Siguiente 026: otras familias de sockets, inicialmente AF_ALG/RDS; acotar según evidencia; guardar checkpoints verificables sin adelantar la numeración. Conservar anteriores L024-E/H y compat Q/R, resto de extensiones, BPF/verificador/JIT, TC/offload, L020-H y TCP_INFO compat, dispositivos/FS, URING_CMD, MM/VFS, epoll y otros. T-001/GCC-R01 mantiene pendiente el cotejo bilingüe integral. No se cambia la prioridad práctica de semilla Linux 6.18.66 vanilla + SysVinit hasta login, ni se sustituye base Zalackware, ni se cierra T-002.


### NA-0102 — T-002: retirada de checkpoints tras cierre verificado

**Fecha:** 27-12-2026. **Procedencia:** precisión del autor: una vez terminado el lote, no conservar restos intermedios que ya no sean necesarios. [NA-0101](#na-0101--t-002-lote-025-af_vsock-y-tipc-recuperación) conserva la evidencia definitiva. Se verifica que el árbol candidato del checkpoint auditado 8bd6e1cfcfb93ff099e6e8c5d5bb50e81cbe77d7 coincide con el integrado en a089971b36c0a769abd4c60733245d9e05a31062. No se identifica evidencia de trabajo exclusiva de la rama salvo su propio manifiesto provisional. [Protocolo precisado](../kernel/superficies-expuestas/linux-7.3.10/revision-semantica/recuperacion-lotes.md): retirar rama y borradores exclusivos al verificar publicación y autonomía de evidencia definitiva. Eliminar referencias navegables a checkpoints en documentos vigentes; no reescribir historia Git ni borrar pendientes técnicos, originales necesarios o evidencias definitivas. La retirada de la rama concreta requiere verificar su ausencia remota; al redactar esta nota sigue presente y la herramienta conectada no ofrece eliminación de ramas. No se declara eliminada. No cambia T-002 ni la numeración de lotes.

### NA-0103 — T-002: lote 026 AF_ALG y RDS

**Fecha:** 28-12-2026. **Procedencia:** continuación autorizada de [NA-0101](#na-0101--t-002-lote-025-af_vsock-y-tipc-recuperación), corte bc00e8c1d1d6228ca9adb7b5b757026c959b638b. Aplicar [NA-0093](#na-0093--t-002-prioridad-del-cotejo-textual-diferencial) y [protocolo de recuperación](../kernel/superficies-expuestas/linux-7.3.10/revision-semantica/recuperacion-lotes.md); puntos intermedios en rama separada, no contabilizables. La rama del lote 025 quedó eliminada por el propietario; se comprobó su ausencia remota antes de iniciar este lote.

**Evidencia:** [manifiesto lote 026](../kernel/superficies-expuestas/linux-7.3.10/revision-semantica/lote-026.json), 128 blobs comprobados por hash Git, 67 rutas (61 pareadas: 18 idénticas y 43 modificadas; seis unilaterales corroboradas por inventarios); 19 contratos en cinco fichas. Sin fallo de blob seleccionado. [Cruce man-pages](../kernel/superficies-expuestas/linux-7.3.10/revision-semantica/man-pages-lote-026.md): 17 originales base revalidados, seis idénticos, diez normalizados idénticos y un residuo según cribado previo; destino y complementarias pendientes L026-T. Las pruebas nuevas de RDS no se ejecutaron.

**Inferencia (I):** el permiso de creación/admisión de un descriptor no demuestra revocación de relaciones ya establecidas cuando cambia la política; tampoco un nombre admitido implica una implementación concreta. En RDS, el ACK del transporte, la información de snapshot, la presentación de una extensión de protocolo y el consumo de aplicación son evidencias distintas. El cambio de predeterminado AF_ALG visible a usuario con cabecera casi inalterada refuerza el criterio de analizar contrato y proveedor, no un listado únicamente. Estas inferencias justifican separar identidad, autoridad, selección y observación; no son postulados del autor, ni asignan responsabilidades a anillos, ni resuelven intermediación o tiempo real.

**Estado:** estático focalizado; pendientes L026-C/D, H/I, R/T y demás ensayos, configuración, compatibilidad y revisión humana/textual integral. Siguiente 027: otras superficies de transporte, SCTP/MPTCP como candidatos iniciales; acotar según evidencia. Conservar anteriores L025-D/E/T e I/O, L024-E/H y compat Q/R, resto de extensiones, BPF/verificador/JIT, TC/offload, L020-H y TCP_INFO compat, dispositivos/FS, URING_CMD, MM/VFS, epoll y otros. T-001/GCC-R01 mantiene pendiente el cotejo bilingüe integral. No se cambia la prioridad práctica de semilla Linux 6.18.66 vanilla + SysVinit hasta login, ni se cierra T-002.

### NA-0104 — T-002: lote 027 SCTP y MPTCP

**Fecha:** 28-12-2026. **Procedencia:** continuación autorizada de [NA-0103](#na-0103--t-002-lote-026-af_alg-y-rds), corte ef06b23b9c06262546d0522ad4303ce34b3bb5c3. Aplicar [NA-0093](#na-0093--t-002-prioridad-del-cotejo-textual-diferencial) y [protocolo de recuperación](../kernel/superficies-expuestas/linux-7.3.10/revision-semantica/recuperacion-lotes.md); puntos intermedios en rama separada, no contabilizables. La rama del lote 026 quedó ausente en la comprobación remota anterior al inicio.

**Evidencia:** [manifiesto lote 027](../kernel/superficies-expuestas/linux-7.3.10/revision-semantica/lote-027.json), 127 blobs comprobados por hash Git, 64 rutas (63 pareadas: 13 idénticas y 50 modificadas; una unilateral corroborada por inventario), 19 contratos en cinco fichas. Sin fallo de blob seleccionado. [Cruce man-pages](../kernel/superficies-expuestas/linux-7.3.10/revision-semantica/man-pages-lote-027.md): 19 originales base revalidados, ocho idénticos, diez normalizados idénticos y un residuo según cribado previo; destino y complementarias pendientes L027-T. No se ejecutaron los autoensayos.

**Inferencia (I):** conservar identidad de UAPI no equivale a conservar validación de material de autenticación, condiciones de error, asociación ni herencia de autoridad durante la migración de un descriptor. En MPTCP, una capacidad configurada de endpoints no equivale a subflujos activos, un ACK de anuncio no prueba entrega de datos, ni el diagnóstico viene necesariamente autorizado por la posesión de un descriptor. Es útil separar límite de política, observación y evidencia de ejecución. No son postulados del autor, ni asignan responsabilidades a anillos, ni resuelven intermediación o tiempo real.

**Estado:** estático focalizado; pendientes L027-A–T, SCTP restante, configuración, compatibilidad, pruebas y revisión humana/textual integral. Siguiente 028: otras familias de sockets, inicialmente AF_RXRPC y LLC/IEEE 802.15.4; acotar según evidencia. Conservar anteriores L026-C/D, H/I, R/T, L025-D/E/T e I/O, L024-E/H y compat Q/R, resto de extensiones, BPF/verificador/JIT, TC/offload, L020-H y TCP_INFO compat, dispositivos/FS, URING_CMD, MM/VFS, epoll y otros. T-001/GCC-R01 mantiene pendiente el cotejo bilingüe integral. No se cambia la prioridad práctica de semilla Linux 6.18.66 vanilla + SysVinit hasta login, ni se cierra T-002.


### NA-0105 — T-002: lote 028 AF_RXRPC, LLC e IEEE 802.15.4

**Fecha:** 28-12-2026. **Procedencia:** continuación autorizada de [NA-0104](#na-0104--t-002-lote-027-sctp-y-mptcp), corte bd585bd326acca32ce8040d9156b821de2cbca9a. Aplicar [NA-0093](#na-0093--t-002-prioridad-del-cotejo-textual-diferencial) y [protocolo de recuperación](../kernel/superficies-expuestas/linux-7.3.10/revision-semantica/recuperacion-lotes.md); antes del inicio la consulta remota de ramas no mostró recuperación de 027 ni 028. Checkpoints 028 separados, no contabilizables.

**Evidencia:** [manifiesto lote 028](../kernel/superficies-expuestas/linux-7.3.10/revision-semantica/lote-028.json), 136 blobs comprobados por Git SHA-1 y SHA-256, 70 rutas (66 pareadas: 15 idénticas y 51 modificadas; cuatro unilaterales corroboradas por inventarios), 18 contratos en tres fichas. Dos consultas 404 registradas sin inferir incorporación/retirada. [Cruce man-pages](../kernel/superficies-expuestas/linux-7.3.10/revision-semantica/man-pages-lote-028.md): tres originales de claves 6.20 revalidados y nueve páginas comunes reutilizadas de lote 018 con hashes coincidentes con manifiesto; tres idénticas, cinco normalizadas idénticas y cuatro residuos según cribado previo, no nuevos hallazgos textuales. Tarballs, firma y complementarias pendientes L028-T; KUnit no ejecutado.

**Inferencia (I):** un criterio de autoridad de una operación no puede sustituirse por posesión del descriptor ni por identidad numérica de interfaz sin su ámbito. Tampoco el éxito de un rollback parcial equivale al éxito de la operación original: preservar error, identidad y evidencia posterior facilita la distinción. El proveedor criptográfico y el perfil de inicialización pueden condicionar disponibilidad de una familia aun cuando su UAPI no varíe. Son inferencias de los contratos observados, no postulados del autor, ni asignación de responsabilidades a anillos, ni solución de intermediación o tiempo real.

**Estado:** estático focalizado; L028-A–R/T, compat, control de perfil FIPS/Kconfig, proveedores restantes, 6LoWPAN, KUnit, hardware, concurrencia, pruebas y revisión humana/textual pendientes. Siguiente 029: otras familias de sockets, AF_BLUETOOTH/NFC como candidatos, acotar según evidencia. Conservar L027-A–T, SCTP restante, L026-C/D, H/I, R/T, L025-D/E/T e I/O, L024-E/H y compat Q/R, resto de extensiones, BPF/verificador/JIT, TC/offload, L020-H y TCP_INFO compat, dispositivos/FS, URING_CMD, MM/VFS, epoll y otros. T-001/GCC-R01 mantiene pendiente el cotejo bilingüe integral. No se cambia la prioridad práctica de semilla Linux 6.18.66 vanilla + SysVinit hasta login, ni se sustituye base Zalackware, ni se cierra T-002.


### NA-0106 — T-002: lote 029 Bluetooth y NFC

**Fecha:** 28-12-2026. **Procedencia:** continuación autorizada de [NA-0105](#na-0105--t-002-lote-028-af_rxrpc-llc-e-ieee-802154), corte 5fbab76348a367b0fb3ecef652961afb37b5cad7. Aplicar [NA-0093](#na-0093--t-002-prioridad-del-cotejo-textual-diferencial) y [protocolo de recuperación](../kernel/superficies-expuestas/linux-7.3.10/revision-semantica/recuperacion-lotes.md). La rama 028 ya no existía al iniciar; se reanudó desde la rama 029 con el análisis A–H, cotejando huellas de los blobs recuperados, sin redescargar fuentes ni repetir fichas acreditadas. Los checkpoints no se contabilizan.

**Evidencia:** [manifiesto lote 029](../kernel/superficies-expuestas/linux-7.3.10/revision-semantica/lote-029.json), 126 blobs comprobados por Git SHA-1 y SHA-256, 66 rutas seleccionadas (60 pareadas: 12 idénticas y 48 modificadas; seis retiradas del directorio CMTP, corroboradas por inventario), 18 contratos en cuatro fichas. Sin fallo de blob seleccionado; reutilización de tres fuentes comunes de lote 028. [Cruce man-pages](../kernel/superficies-expuestas/linux-7.3.10/revision-semantica/man-pages-lote-029.md): 14 originales de lote 018 con hashes y estados coincidentes con manifiesto general, siete idénticos, seis normalizados idénticos, un residuo, más dos complementarias fuera de 501 previamente identificadas. No se repite acreditación ni se acredita nuevo cotejo textual, tarballs o firma.

**Inferencia (I):** conservar un identificador de protocolo no demuestra una capacidad ejecutable: CMTP conserva número, pero desaparece el proveedor integrado. Separar identidad nominal, disponibilidad del proveedor, configuración, autorización y evidencia de ejecución. La admisión de una solicitud de PHY o de transferencia de sincronización no prueba la negociación efectiva con el controlador o el par; la resolución de una dirección no equivale por sí sola a autorización. A su vez, una UAPI estable no garantiza que la propiedad de buffers o la atomicidad de una copia se conserven. Son inferencias de los contratos observados, no postulados del autor, ni asignación de responsabilidades a anillos, ni solución de intermediación o tiempo real.

**Estado:** estático focalizado; L029-A–R/T y demás proveedores HCI/Management, SMP/BNEP/HIDP/6LoWPAN, NFC restante, compat, hardware y pruebas, revisión humana/textual pendientes. Siguiente 030: continuar contratos HCI/Management y proveedores restantes, acotar por evidencia. Conservar L028-A–R/T, FIPS/Kconfig, KUnit, otros proveedores RXRPC/LLC/IEEE 802.15.4, L027-A–T, SCTP restante, L026-C/D, H/I, R/T, L025-D/E/T e I/O, L024-E/H y compat Q/R, resto de extensiones, BPF/verificador/JIT, TC/offload, L020-H y TCP_INFO compat, dispositivos/FS, URING_CMD, MM/VFS, epoll y otros. T-001/GCC-R01 mantiene pendiente el cotejo bilingüe integral. No se cambia la prioridad práctica de semilla Linux 6.18.66 vanilla + SysVinit hasta login, ni se cierra T-002.


### NA-0107 — T-002: lote 030 HCI Management y SMP

**Fecha:** 28-12-2026. **Procedencia:** continuación autorizada de [NA-0106](#na-0106--t-002-lote-029-bluetooth-y-nfc), corte 5ded22cbb0e2146ee6ada950d9db11ccaf00e8a0. Aplicar [NA-0093](#na-0093--t-002-prioridad-del-cotejo-textual-diferencial) y [protocolo de recuperación](../kernel/superficies-expuestas/linux-7.3.10/revision-semantica/recuperacion-lotes.md); verificada ausencia de rama 029 antes del inicio, checkpoints separados 030 no contabilizables.

**Evidencia:** [manifiesto lote 030](../kernel/superficies-expuestas/linux-7.3.10/revision-semantica/lote-030.json), 32 blobs nuevos por Git SHA-1/SHA-256 (16 rutas pareadas, una idéntica y 15 modificadas), 20 blobs comunes de 10 rutas del 029 revalidados sin descarga ni nueva acreditación. 19 contratos en cuatro fichas, sin fallos de blob. [Cruce man-pages](../kernel/superficies-expuestas/linux-7.3.10/revision-semantica/man-pages-lote-030.md): diez originales previamente acreditados, cuatro idénticos, cinco normalizados idénticos, un residuo, dos complementarias fuera de 501 reutilizadas. Sin nuevo contraste textual, revalidación de tarballs o firma.

**Rectificación:** L029-B no escribía un int completo en la ruta antigua HCI_DATA_DIR/HCI_TIME_STAMP x86: en put_user(opt,optval), el puntero es char __user * y la macro usa sizeof(*ptr), por lo que la escritura es de un byte. En destino cuatro bytes exigidos por iterador. [Rectificación documentada](../kernel/superficies-expuestas/linux-7.3.10/revision-semantica/bluetooth-hci-operaciones.md#rectificación-no-contabilizable-de-l029-b); el ID y acreditación previa se mantienen; no se cuenta como nuevo contrato. Pendiente ejecución/compat.

**Inferencia (I):** el descubrimiento anunciado por una tabla de comandos no equivale a las operaciones instaladas; tampoco un éxito global de carga equivale a aceptación de todos los elementos o a su materialización en el controlador. Un evento de seguridad representa el estado observado según reglas de emisión, no una atestación de autenticidad ni de entrega. Diferenciar identificación, disponibilidad, permiso, aceptación, evidencia de efecto y observabilidad; no son postulados del autor ni asignación de anillos, ni solución de intermediación o tiempo real.

**Estado:** estático focalizado; conservar L030-A–T, HCI/Management/SMP restantes, biblioteca/proveedores criptográficos, BNEP/HIDP/6LoWPAN/NFC restantes, compat, hardware, ensayos y revisión humana/textual integral. Siguiente 031: otros proveedores Bluetooth y NFC, acotar por evidencia. Conservar L029-A–R/T, L028-A–R/T, FIPS/Kconfig/KUnit, otros proveedores, L027-A–T, SCTP restante, L026-C/D, H/I, R/T, L025-D/E/T e I/O, L024-E/H y compat Q/R, resto de extensiones, BPF/verificador/JIT, TC/offload, L020-H, TCP_INFO compat, dispositivos/FS, URING_CMD, MM/VFS, epoll y otros. T-001/GCC-R01 mantiene pendiente el cotejo bilingüe integral. No se cambia prioridad práctica de semilla Linux 6.18.66 vanilla + SysVinit hasta login, ni se cierra T-002.


### NA-0108 — T-002: lote 031 BNEP HIDP 6LoWPAN y NFC

**Fecha:** 28-12-2026. **Procedencia:** continuación autorizada de [NA-0107](#na-0107--t-002-lote-030-hci-management-y-smp), corte 1bd48c473839667075abb5802fe8039d2f5680f0. Aplicar [NA-0093](#na-0093--t-002-prioridad-del-cotejo-textual-diferencial) y [protocolo de recuperación](../kernel/superficies-expuestas/linux-7.3.10/revision-semantica/recuperacion-lotes.md); verificada ausencia de rama 030 antes del inicio, checkpoints 031 separados, no contabilizables.

**Evidencia:** [manifiesto lote 031](../kernel/superficies-expuestas/linux-7.3.10/revision-semantica/lote-031.json), 24 blobs nuevos (12 rutas pareadas: seis idénticas y seis modificadas), 90 blobs comunes de 45 rutas revalidados localmente, seis blobs de tres rutas UDP recuperados por ausencia local con SHA Git previamente acreditados coincidentes. 18 contratos en cuatro fichas; no se repite acreditación anterior. [Cruce man-pages](../kernel/superficies-expuestas/linux-7.3.10/revision-semantica/man-pages-lote-031.md): 13 originales de 018/019 previamente acreditados, cinco idénticos, siete normalizados idénticos, un residuo, dos complementarias fuera de 501 reutilizadas. Sin nuevo contraste textual, revalidación de tarballs ni firma.

**Inferencia (I):** el retorno cero de un callback que consume buffers no demuestra entrega al espacio usuario; incluso un descarte puede requerir éxito de ese contrato de propiedad para evitar una segunda liberación. Distinguir retirada lógica de referencia, finalización por el par y observación posterior; el identificador de dispositivo no es suficiente para validar un proveedor si el estado privado depende de su registro real. La clasificación de equivalencias de asignación es localizada y no acredita firmware, ABI ni seguridad integral. No son postulados del autor, ni asignación de anillos, ni solución de intermediación o tiempo real.

**Estado:** estático focalizado; conservar L031-A–R/T, BNEP/HIDP/6LoWPAN/NFC restantes, compat, concurrencia, autoridad, firmware/hardware, ensayos y revisión humana/textual. Siguiente 032: otras familias de sockets, AF_SMC y AF_MCTP candidatos, acotar por evidencia. Conservar L030-A–T, HCI/Management/SMP y criptografía restantes, L029-A–R/T y rectificación L029-B, L028-A–R/T, FIPS/Kconfig/KUnit, otros proveedores, L027-A–T, SCTP restante, L026-C/D, H/I, R/T, L025-D/E/T e I/O, L024-E/H y compat Q/R, resto de extensiones, BPF/verificador/JIT, TC/offload, L020-H, TCP_INFO compat, dispositivos/FS, URING_CMD, MM/VFS, epoll y otros. T-001/GCC-R01 mantiene pendiente el cotejo bilingüe integral. No se cambia prioridad práctica de semilla Linux 6.18.66 vanilla + SysVinit hasta login, ni se cierra T-002.


### NA-0109 — T-002: lote 032 SMC y MCTP

**Fecha:** 28-12-2026. **Procedencia:** continuación autorizada de [NA-0108](#na-0108--t-002-lote-031-bnep-hidp-6lowpan-y-nfc), corte 88b544a48daee38f606c6a41a1f72dbd36dd5cc7. Aplicar [NA-0093](#na-0093--t-002-prioridad-del-cotejo-textual-diferencial) y [protocolo de recuperación](../kernel/superficies-expuestas/linux-7.3.10/revision-semantica/recuperacion-lotes.md); verificada ausencia de rama 031 antes del inicio, checkpoints 032 separados, no contabilizables.

**Evidencia:** [manifiesto lote 032](../kernel/superficies-expuestas/linux-7.3.10/revision-semantica/lote-032.json), 92 blobs nuevos (47 rutas: 15 idénticas, 30 modificadas, dos añadidas), seis blobs comunes revalidados y dos de TCP recuperados por ausencia local con SHA acreditado coincidente. 19 contratos en cuatro fichas; no se repite acreditación anterior. [Cruce man-pages](../kernel/superficies-expuestas/linux-7.3.10/revision-semantica/man-pages-lote-032.md): 13 originales previamente acreditados, cinco idénticos, siete normalizados idénticos, un residuo, dos complementarias fuera de 501 reutilizadas. Sin nuevo contraste textual, revalidación de tarballs ni firma.

**Inferencia (I):** distinguir el permiso de anuncio de una opción SMC de la negociación lograda, los recursos de QP solicitados y asignados de los buffers locales configurados, y la identidad origen capturada de su vigencia posterior. Una longitud puede ser objeto de writeback aun con error del proveedor; el estado observable no se deduce únicamente del retorno. Estas diferencias justifican conservar por separado los contratos de admisión, decisión, asignación, efectos y evidencia; no se fija arquitectura, asignación de anillos ni mecanismo de tiempo real.

**Estado:** estático focalizado; conservar L032-A–S/T, SMC/MCTP restantes, BPF, RDMA/PNET/ISM, compat, concurrencia, autoridad, hardware, ensayos y revisión humana/textual. Siguiente 033: AF_KCM y AF_X25/AX25/ROSE candidatos, acotar por evidencia. Conservar íntegramente los pendientes de NA-0108 y de los lotes 001–031. T-001/GCC-R01 mantiene pendiente el cotejo bilingüe integral. No se cambia prioridad práctica de semilla Linux 6.18.66 vanilla + SysVinit hasta login, ni se cierra T-002.


### NA-0110 — T-002: lote 033 KCM X25 y retirada radio

**Fecha:** 28-12-2026. **Procedencia:** continuación autorizada de [NA-0109](#na-0109--t-002-lote-032-smc-y-mctp), corte a44705c0725bcf7d6be654ae3f6e559f937f820d. Aplicar [NA-0093](#na-0093--t-002-prioridad-del-cotejo-textual-diferencial) y [protocolo de recuperación](../kernel/superficies-expuestas/linux-7.3.10/revision-semantica/recuperacion-lotes.md); verificada ausencia de rama 032 antes del inicio, checkpoints 033 separados, no contabilizables.

**Evidencia:** [manifiesto lote 033](../kernel/superficies-expuestas/linux-7.3.10/revision-semantica/lote-033.json), 99 blobs nuevos (64 rutas: 20 idénticas, 15 modificadas, 29 retiradas de destino), 32 blobs comunes de 16 rutas (4 revalidados localmente, 26 recuperados y 2 slab reconsultados aunque había caché; sin doble acreditación). 19 contratos en cuatro fichas; inventario corrobora ausencia de cuatro directorios de radio con 54 entradas base, no equivale a 54 blobs descargados. [Cruce man-pages](../kernel/superficies-expuestas/linux-7.3.10/revision-semantica/man-pages-lote-033.md): 13 originales previos, cinco idénticos, siete normalizados idénticos, un residuo, dos complementarias fuera de 501 reutilizadas. Sin nuevo contraste textual, revalidación de tarballs ni firma.

**Inferencia (I):** un identificador de familia, disciplina TTY o estructura pública puede sobrevivir a la retirada del proveedor que materializaba su operación; no confundir nomenclatura, compilabilidad, registro, disponibilidad y autoridad efectiva. Separar también admisión mutua de KCM/TLS, devolución EINPROGRESS y balance de referencias, e invocación de hook de seguridad y política materializada. Estas distinciones sirven para preparar futura revisión humana y asignación contractual, no fijan anillos, postulados del autor ni mecanismo de tiempo real.

**Estado:** estático focalizado; conservar L033-A–S/T, KCM/TLS/ULP, X25/LAPB y retirada radio, compat, concurrencia, autoridad, hardware, módulos externos, ensayos y revisión humana/textual. Siguiente 034: AF_APPLETALK, AF_CAIF y drivers HIPPI candidatos (otros cambios de construcción detectados, no acreditados), acotar por evidencia. Conservar íntegramente los pendientes de NA-0109 y lotes 001–032. T-001/GCC-R01 mantiene pendiente el cotejo bilingüe integral. No se cambia prioridad práctica de semilla Linux 6.18.66 vanilla + SysVinit hasta login, ni se cierra T-002.


### NA-0111 — T-002: lote 034 AppleTalk CAIF e HIPPI

**Fecha:** 28-12-2026. **Procedencia:** continuación autorizada de [NA-0110](#na-0110--t-002-lote-033-kcm-x25-y-retirada-radio), corte 705eea97529b51fa29efd5b38b146345c23351e4. Aplicar [NA-0093](#na-0093--t-002-prioridad-del-cotejo-textual-diferencial) y [protocolo de recuperación](../kernel/superficies-expuestas/linux-7.3.10/revision-semantica/recuperacion-lotes.md); verificada ausencia de rama 033 y recuperado checkpoint 034 A–G con 107 blobs de fuentes comprobados por SHA Git y SHA-256, ficha A–G coincidente, sin repetir análisis acreditado.

**Evidencia:** [manifiesto lote 034](../kernel/superficies-expuestas/linux-7.3.10/revision-semantica/lote-034.json), 71 blobs nuevos (61 rutas: siete idénticas, tres modificadas, 51 retiradas), 36 blobs comunes de 18 rutas (24 revalidados localmente, 12 recuperados por ausencia local, sin doble acreditación). 19 contratos en cuatro fichas; siete directorios retirados con 48 archivos base y tres rutas individuales adicionales acreditadas. [Cruce man-pages](../kernel/superficies-expuestas/linux-7.3.10/revision-semantica/man-pages-lote-034.md): 13 originales previos, cinco idénticos, siete normalizados idénticos, un residuo, dos complementarias fuera de 501 reutilizadas. Sin nuevo contraste textual, revalidación de tarballs ni firma.

**Inferencia (I):** distinguir identificador de socket/TTY/virtio, cabecera pública, registro del proveedor, transporte y hardware, y operación privada de un dispositivo. Puede desaparecer la materialización interna mientras permanece la nomenclatura expuesta; la retirada de un proveedor no permite certificar el estado de módulos externos, ejecución ni el error universal. HIPPI es tipo de enlace/dispositivo, no familia de sockets. Las diferencias de comprobación de autoridad nativa/compat en el corte base son pendientes de verificación, no vulnerabilidad demostrada. Aplicar estas distinciones a revisión humana y futura asignación contractual, sin fijar anillos ni postulados del autor.

**Estado:** estático focalizado; conservar L034-A–S/T, AppleTalk/CAIF/HIPPI, autoridad, compat, identificadores, hardware, módulos externos, ensayos y revisión humana/textual. Siguiente 035: AF_IUCV, AF_PHONET y proveedores L2TP/PPPoX candidatos; acotar por evidencia. Conservar íntegramente los pendientes de NA-0110 y lotes 001–033. T-001/GCC-R01 mantiene pendiente el cotejo bilingüe integral. No se cambia prioridad práctica de semilla Linux 6.18.66 vanilla + SysVinit hasta login, ni se cierra T-002.


### NA-0112 — T-002: lote 035 IUCV Phonet L2TP y PPPoX

**Fecha:** 28-12-2026. **Procedencia:** continuación autorizada de [NA-0111](#na-0111--t-002-lote-034-appletalk-caif-e-hippi), corte b9aeb54f53c1f626be58266cd465d724fa62c59f. Aplicar [NA-0093](#na-0093--t-002-prioridad-del-cotejo-textual-diferencial) y [protocolo de recuperación](../kernel/superficies-expuestas/linux-7.3.10/revision-semantica/recuperacion-lotes.md): verificada ausencia de rama 034, recuperado checkpoint 035 en inventario (55 rutas); 62 instancias recuperadas de caché y revalidadas, 48 restantes recuperadas por 37 consultas deduplicadas y 22 complementarias, verificadas por SHA Git y SHA-256.

**Evidencia:** [manifiesto lote 035](../kernel/superficies-expuestas/linux-7.3.10/revision-semantica/lote-035.json), 132 instancias de blob (105 objetos distintos) de 66 rutas pareadas: 54 nuevas (25 idénticas, 29 modificadas), 12 comunes sin doble acreditación; 19 contratos en seis fichas. [Cruce man-pages](../kernel/superficies-expuestas/linux-7.3.10/revision-semantica/man-pages-lote-035.md): 13 originales previos, cinco idénticos, siete normalizados idénticos, un residuo, dos complementarias fuera de 501 reutilizadas. Sin nuevo contraste textual, revalidación de tarballs ni firma.

**Inferencia (I):** el límite de un contrato dernelizable no es únicamente número/tipo de operación. La transición de copy-out de opción y escritura de longitud cambia efectos parciales y errores, incluso con UAPI idéntica (IUCV, PEP, PPPoL2TP). Un evento Genetlink pasa de todos los namespaces a uno, lo que modifica destinatarios observables; la aceptación de longitudes IPv6 pasa de máximo a exacto. PPPoE elimina la opción de relay aun conservando el proveedor y añade offload condicionado, que cambia la representación de datos en tránsito. La reserva anticipada de cabecera PPPoL2TP y vida de canal PPP constituyen dependencias de proveedor, no llamadas públicas nuevas. Separar registro, autoridad efectiva, ámbito, estado, efectos y dependencias; no fijar anillos ni postulados del autor, vulnerabilidades ni prueba de ejecución.

**Estado:** estático focalizado; conservar L035-A–S/T, IUCV/Phonet/L2TP/PPPoX/PPTP/PPP restantes, autoridad, compat, perfiles, hardware, módulos externos, concurrencia, ensayos y revisión humana/textual. Siguiente 036: familias AF_ATMPVC/AF_ATMSVC, ATM y PPPoATM candidatos; acotar por evidencia. Conservar íntegramente los pendientes de NA-0111 y lotes 001–034. T-001/GCC-R01 mantiene pendiente el cotejo bilingüe integral. No se cambia prioridad práctica de semilla Linux 6.18.66 vanilla + SysVinit hasta login, ni se cierra T-002.

### NA-0113 — T-002: lote 036 ATM PVC SVC y proveedores

**Fecha:** 28-12-2026. **Procedencia:** continuación autorizada de [NA-0112](#na-0112--t-002-lote-035-iucv-phonet-l2tp-y-pppox), corte d92237cb550d44fcbd8627cd77becad8eafc352f. Aplicar [NA-0093](#na-0093--t-002-prioridad-del-cotejo-textual-diferencial) y [protocolo de recuperación](../kernel/superficies-expuestas/linux-7.3.10/revision-semantica/recuperacion-lotes.md); verificada ausencia de rama 035, checkpoints 036 separados, no contabilizables.

**Evidencia:** [manifiesto lote 036](../kernel/superficies-expuestas/linux-7.3.10/revision-semantica/lote-036.json): 69 rutas y 110 instancias verificadas por SHA Git/SHA-256 (98 objetos distintos), 59 rutas nuevas (12 idénticas, 19 modificadas y 28 retiradas), 10 comunes sin doble acreditación; 19 contratos en cinco fichas. Inventario net/atm 29→15, drivers/atm 30→4; no equivale a acreditación de todos los cuerpos retirados. [Cruce man-pages](../kernel/superficies-expuestas/linux-7.3.10/revision-semantica/man-pages-lote-036.md): 17 originales previos, ocho idénticos, ocho normalizados idénticos, un residuo, dos complementarias fuera de 501 reutilizadas. Sin nueva verificación de tarballs ni firma.

**Inferencia (I):** los identificadores públicos AF_ATMSVC/AAL34 pueden permanecer mientras se retira la materialización; un contrato aún servido por PVC puede cambiar en renegociación QoS, anchura de salida SO_SETCLP y precedencia de copyout ioctl. Distinguir existencia del identificador, disponibilidad del proveedor, estado, efectos y autoridad efectiva; no concluir equivalencia por cabeceras idénticas ni vulnerabilidad por una diferencia localizada. No fijar competencias, anillos ni postulados del autor.

**Estado:** estático focalizado; conservar L036-A–S/T, ATM/PPP restantes y cuerpos de drivers retirados no seleccionados, autoridad, compat, perfiles, hardware, concurrencia, módulos externos, ensayos y revisión humana/textual. Siguiente 037: ATM USB, sch_atm y PPP sobre TTY candidatos; acotar por evidencia sin duplicar PPP/ATM previos. Conservar íntegramente los pendientes de NA-0112 y lotes 001–035. T-001/GCC-R01 mantiene pendiente el cotejo bilingüe integral. No se cambia prioridad práctica de semilla Linux 6.18.66 vanilla + SysVinit hasta login, ni se cierra T-002.

### NA-0114 — T-002: lote 037 ATM USB y PPP TTY compresores

**Fecha:** 28-12-2026. **Procedencia:** continuación autorizada de [NA-0113](#na-0113--t-002-lote-036-atm-pvc-svc-y-proveedores), corte 6cc94c308de87f36e645702d758c962772d3052b. Aplicar [NA-0093](#na-0093--t-002-prioridad-del-cotejo-textual-diferencial) y [protocolo de recuperación](../kernel/superficies-expuestas/linux-7.3.10/revision-semantica/recuperacion-lotes.md); verificada ausencia de rama 036, checkpoints 037 separados, no contabilizables.

**Evidencia:** [manifiesto lote 037](../kernel/superficies-expuestas/linux-7.3.10/revision-semantica/lote-037.json): 54 rutas, 106 instancias verificadas por SHA Git/SHA-256 (85 objetos distintos), 26 rutas nuevas (11 idénticas, 13 modificadas y dos retiradas documentales), 28 comunes sin doble acreditación; 19 contratos en cinco fichas. Inventario USB ATM 8→8, docs ATM 5→3; sch_atm.c ausente en ambos cortes, no retirada diferencial. [Cruce man-pages](../kernel/superficies-expuestas/linux-7.3.10/revision-semantica/man-pages-lote-037.md): diez originales previos, tres idénticos, seis normalizados idénticos, un residuo, una complementaria fuera de 501 reutilizada. Sin nueva verificación de tarballs ni firma.

**Inferencia (I):** el estado lógico de proveedor (STOPPED) no equivale por sí solo a extinción del trabajo pendiente; la obligación de sincronización de CXACRU al liberar recursos cambia aunque los controles públicos no cambien. Un límite del índice de parámetro del UEagle altera la política de espera de inicialización sin modificar la nomenclatura expuesta. Distinguir admisión de disciplina PPP, fd de datos, error de canal y estado del compresor; el rechazo del proveedor MPPE bajo FIPS permanece, sin inferir seguridad criptográfica. No confundir ausencia bilateral de sch_atm con retirada diferencial, ni identidad de UAPI con disponibilidad. No fijar competencias, anillos ni postulados del autor.

**Estado:** estático focalizado; conservar L037-A–S/T, ATM USB y PPP restantes, autoridad, compat, perfiles, hardware/firmware, concurrencia, módulos externos, ensayos y revisión humana/textual. Siguiente 038: WireGuard y túneles IPIP/SIT/GRE candidatos; acotar por evidencia sin duplicar proveedores virtuales/TC/XFRM previos. Conservar íntegramente los pendientes de NA-0113 y lotes 001–036. T-001/GCC-R01 mantiene pendiente el cotejo bilingüe integral. No se cambia prioridad práctica de semilla Linux 6.18.66 vanilla + SysVinit hasta login, ni se cierra T-002.

### NA-0115 — T-002: lote 038 WireGuard, IPIP/SIT/GRE y FOU

**Fecha:** 28-12-2026. **Procedencia:** continuación autorizada de [NA-0114](#na-0114--t-002-lote-037-atm-usb-y-ppp-tty-compresores), corte 65f4a3541eb3cbdd7d06615bea90ab148ba53a48; [protocolo](../kernel/superficies-expuestas/linux-7.3.10/revision-semantica/recuperacion-lotes.md), rama 037 ausente, checkpoints 038 no contabilizables.

**Evidencia:** [manifiesto lote 038](../kernel/superficies-expuestas/linux-7.3.10/revision-semantica/lote-038.json): 106 rutas, 206 instancias SHA Git/SHA-256 (168 objetos distintos), 83 rutas nuevas y 23 comunes sin doble acreditación, cinco incorporaciones de archivos, una retirada de proveedor, 19 contratos en cinco fichas. Se corrigen enlaces con SHA upstream erróneo de diez fichas 036/037 conforme a sus manifiestos, exclusivamente URLs de fuente, sin nuevo mérito y conservando todo el contenido semántico. [Cruce man-pages](../kernel/superficies-expuestas/linux-7.3.10/revision-semantica/man-pages-lote-038.md): 15 originales previos, siete idénticos, siete normalizados idénticos, un residuo, dos complementarias fuera de 501. No nueva lectura de tarballs/firma.

**Inferencia (I):** el cambio de política Netlink desde validación por elemento en el callback hasta validación previa recursiva afecta el momento en que puede fallar un control sin identificar una transacción global. La conservación de un número UAPI no asegura que su proveedor siga admitido: GRE legado OVS cambia el camino de creación; distinguir migración y existencia del protocolo. El tamaño de cabecera y la familia usada para consultar PMTU son contratos observables indirectamente, aunque no cambie una syscall. No atribuir a los postulados del autor ni fijar competencias/anillos.

**Estado:** estático focalizado; conservar L038-A–S/T y todos los pendientes anteriores; no prueba de ejecución, rendimiento, seguridad, revisión humana/bilingüe ni cierre T-002. Siguiente 039 candidato VXLAN, vports legacy OVS VXLAN/Geneve y túneles UDP GTP/BareUDP; delimitar por evidencia sin duplicar 019/038. T-001/GCC-R01 y semilla Linux 6.18.66 vanilla + SysVinit hasta login sin cambios.

### NA-0116 — T-002: lote 039 VXLAN, BareUDP, GTP y OVS

**Fecha:** 29-12-2026. **Procedencia:** continuación autorizada de [NA-0115](#na-0115--t-002-lote-038-wireguard-ipipsitgre-y-fou), corte d6b542993dc81e265f87fe23a275c916bebe13c7; [protocolo](../kernel/superficies-expuestas/linux-7.3.10/revision-semantica/recuperacion-lotes.md), rama 038 ausente, checkpoints 039 no contabilizables.

**Evidencia:** [manifiesto lote 039](../kernel/superficies-expuestas/linux-7.3.10/revision-semantica/lote-039.json): 88 rutas, 171 instancias SHA Git/SHA-256 (141 objetos distintos), 45 rutas nuevas y 43 comunes sin doble acreditación, dos incorporaciones de archivos, dos nuevas retiradas de proveedor (GRE previa), 19 contratos en seis fichas. [Cruce man-pages](../kernel/superficies-expuestas/linux-7.3.10/revision-semantica/man-pages-lote-039.md): 15 originales previos, siete idénticos, siete normalizados idénticos, un residuo, dos complementarias fuera de 501. No nueva lectura de tarballs/firma.

**Inferencia (I):** conservar identificadores UAPI o esquema Netlink no certifica que el proveedor conserve las operaciones: VXLAN/Geneve legacy OVS desaparecen y la migración requiere observar despacho efectivo, no solo nombres. El protocolo real de un paquete en BareUDP distingue configuración del dispositivo y metadatos efectivos; el paso a RCU y cambios de sincronización exigen revisar vida de recursos y concurrencia. No atribuir a los postulados del autor ni fijar competencias/anillos.

**Estado:** estático focalizado; conservar L039-A–S/T y 51 bloques anteriores (57 en total); no prueba de ejecución, rendimiento, seguridad, revisión humana/bilingüe ni cierre T-002. Siguiente 040 candidato datapath OVS, claves/flows, acciones, upcalls y psample restantes; delimitar por evidencia sin duplicar 038/039. T-001/GCC-R01 y semilla Linux 6.18.66 vanilla + SysVinit hasta login sin cambios.

### NA-0117 — T-002: lote 040 OVS datapath, flows y psample

**Fecha:** 29-12-2026. **Procedencia:** continuación autorizada de [NA-0116](#na-0116--t-002-lote-039-vxlan-bareudp-gtp-y-ovs), corte 533bfd5928b464cb475695384216568aa4da1270; [protocolo](../kernel/superficies-expuestas/linux-7.3.10/revision-semantica/recuperacion-lotes.md), rama 039 ausente, checkpoints 040 no contabilizables.

**Evidencia:** [manifiesto lote 040](../kernel/superficies-expuestas/linux-7.3.10/revision-semantica/lote-040.json): 56 rutas, 110 instancias SHA Git/SHA-256 (86 objetos distintos), 23 rutas nuevas y 33 comunes sin doble acreditación, una retirada de encabezado interno complementaria, una incorporación previa 039; 14 contratos en cinco fichas. El encabezado openvswitch.h conserva la secuencia de caracteres tras retirar comentarios y espacios, sin certificación ABI. [Cruce man-pages](../kernel/superficies-expuestas/linux-7.3.10/revision-semantica/man-pages-lote-040.md): 15 originales previos, siete idénticos, siete normalizados idénticos, un residuo, dos complementarias fuera de 501. No nueva lectura de tarballs/firma.

**Inferencia (I):** una clave puede quedar limitada por el manejo de un error interno (-EPROTO en extracción IPv6) sin que exista un errno equivalente para el usuario; la mutación de cabeceras puede modificar un recurso skb incluso sin delta UAPI. Distinguir admisión, modificación, observación y vida de punteros, y no confundir ampliación de tests con capacidad nueva. No atribuir a los postulados del autor ni fijar competencias/anillos.

**Estado:** estático focalizado; conservar L040-A–N/T y 57 bloques anteriores (63 en total); no prueba de ejecución, rendimiento, seguridad, revisión humana/bilingüe ni cierre T-002. Siguiente 041 candidato dispositivos virtuales MACVLAN/MACVTAP, IPVLAN/IPVTAP, bonding/team y VRF, delimitar por evidencia sin repetir 019/020/039. No cerrar por alcanzarse una estimación previa de lotes. T-001/GCC-R01 y semilla Linux 6.18.66 vanilla + SysVinit hasta login sin cambios.

### NA-0118 — T-002: lote 041 dispositivos virtuales y agregación

**Fecha:** 29-12-2026. **Procedencia:** continuación autorizada de [NA-0117](#na-0117--t-002-lote-040-ovs-datapath-flows-y-psample), corte 6e100c105039246133c89078e7c63fd1d8ec110b; [protocolo](../kernel/superficies-expuestas/linux-7.3.10/revision-semantica/recuperacion-lotes.md), rama 040 ausente, checkpoint 041 de inventario recuperado y fuentes comprobadas, checkpoints posteriores no contabilizables.

**Evidencia:** [manifiesto lote 041](../kernel/superficies-expuestas/linux-7.3.10/revision-semantica/lote-041.json): 99 rutas, 185 instancias SHA Git/SHA-256 (142 objetos), 89 rutas nuevas y 10 comunes sin doble mérito, 12 incorporaciones de archivos y una retirada de encabezado interno. 17 contratos en siete fichas. El encabezado UAPI if_team conserva secuencia tras retirar comentarios y espacios, pero aparecen opciones nominales de RX/TX independientes. [Cruce man-pages](../kernel/superficies-expuestas/linux-7.3.10/revision-semantica/man-pages-lote-041.md): 15 originales previos, siete idénticos, siete normalizados idénticos, un residuo y dos complementarias fuera de 501. No nueva lectura de tarballs/firma.

**Inferencia (I):** la administración de una instancia de enlace no implica competencia sobre el puerto real compartido; se observa exigencia explícita de autoridad en namespace del dispositivo inferior, distinta de identidad del enlace visible. Team muestra cambio de semántica nominal (RX/TX separados) sin cambio de enumeraciones UAPI. Distinguir representación, autoridad efectiva, estado de dirección, efectos, observación y continuidad del recurso. No fijar competencias, anillos ni postulados del autor; no confundir READ_ONCE/WRITE_ONCE con una transacción global.

**Estado:** estático focalizado; conservar L041-A–Q/T y 63 bloques anteriores (70 en total); no prueba de ejecución, rendimiento, seguridad, compat ni revisión humana/bilingüe. Siguiente 042 candidato VLAN 802.1Q, MACsec, HSR/PRP; acotar por evidencia sin duplicar 019/020/038–041. No cerrar T-002 por estimación anterior; T-001/GCC-R01 y semilla Linux 6.18.66 vanilla + SysVinit hasta login sin cambios.

### NA-0119 — T-002: lote 042 VLAN, MACsec y HSR/PRP

**Fecha:** 29-12-2026. **Procedencia:** continuación autorizada de [NA-0118](#na-0118--t-002-lote-041-dispositivos-virtuales-y-agregación), corte 7c3ec2884eb9ed099a8ea64d4903a94a00dd341b; [protocolo](../kernel/superficies-expuestas/linux-7.3.10/revision-semantica/recuperacion-lotes.md), rama 041 ausente; inventario, fuentes y grupos contrastados con checkpoints independientes no contabilizables.

**Evidencia:** [manifiesto lote 042](../kernel/superficies-expuestas/linux-7.3.10/revision-semantica/lote-042.json): 65 rutas, 125 instancias SHA Git/SHA-256 (99 objetos), 47 rutas nuevas y 18 comunes sin doble mérito, cinco incorporaciones de archivos (una ya acreditada en 041). 14 contratos en seis fichas. Tres encabezados UAPI idénticos mientras se amplía admisión PRP interlink, cambia observación y descarte de duplicados. [Cruce man-pages](../kernel/superficies-expuestas/linux-7.3.10/revision-semantica/man-pages-lote-042.md): 15 originales previos, siete idénticos, siete normalizados idénticos, un residuo y dos complementarias fuera de 501. No nueva lectura de tarballs/firma.

**Inferencia (I):** un atributo expuesto no basta para reconstruir el contrato de admisión y la semántica de la reacción: PRP permite una combinación antes rechazada; en VLAN la ordenación de la propagación cambia de síncrona a diferida; en MACsec el instante de validación de una ventana y la liberación de SA se separan de otros efectos. Distinguir identidad nominal, autoridad, efecto, observación, continuidad y temporalidad; no atribuir competencias, garantías o postulados al autor.

**Estado:** estático focalizado; conservar L042-A–N/T y 70 bloques anteriores (77 en total); no prueba de ejecución, rendimiento, seguridad, compat ni revisión humana/bilingüe. Siguiente 043 candidato netdevsim, virtio-net, vDPA/failover, acotar por evidencia sin duplicar mérito. No cerrar T-002 por estimación anterior; T-001/GCC-R01 y semilla Linux 6.18.66 vanilla + SysVinit hasta login sin cambios.

### NA-0120 — T-015: cribado integral previo a la revisión humana

**Fecha:** 29-12-2026. **Procedencia:** mandato expreso del autor de maGNUx, autorizado en este corte; distingue el registro de inferencias constitutivas del cribado de sensibilidades instrumentales para el aterrizaje práctico de una tecnología. No constituye una inferencia nueva del asistente ni una aceptación de factores individuales.

**Orden vinculante:** completar T-002 y verificar su cierre documental, con sus incertidumbres, alcance y referencias conservados; ejecutar T-015 antes de la revisión humana del corpus. La captura colateral durante nuevos lotes sigue permitida, sin adelantar el barrido retrospectivo. El último lote publicado al programar el encargo es 042.

**Alcance:** todo el inventario original y diferencial de la superficie dernelizable de Linux 6.18.66 y 7.3.10, no solamente novedades o puntos llamativos. Revisar cada syscall, sus alias, ABI y variantes, páginas documentales vinculadas, superficies indirectas y contratos tratados por los lotes, incluidos los no modificados y los casos pendientes. Distinguir cobertura de nombres, páginas, interfaces y contratos; reconciliar discrepancias, documentar exclusiones con motivo y no sumar dos veces un caso acreditado. La revisión de sensibilidades no selecciona qué se derneliza: toda la superficie de syscalls expuesta al espacio de usuario sigue dentro del encargo.

**Entregables y aceptación documental:** fijar cortes de evidencia y matriz de unidades; para cada unidad dejar estado, fuentes y localizador, sensibilidades instrumentalmente relevantes (o razón explícita de ausencia de novedad), vínculos a los FIE/PLE/CIE existentes o nuevos y las dudas no resueltas. Definir preguntas y operaciones de laboratorio, precondiciones, elementos observables, éxito/fallo/inconclusión, dependencias, perfiles y límites. No promover candidatos a primos, ingeniería acreditada o decisiones constitutivas sin evidencia y autorización. Separar examen completo de certificación textual o ejecución. Conservar checkpoints y reanudar por unidad no acreditada. El informe de cierre debe reconciliar denominadores, pendientes y trazabilidad, habilitando un itinerario para revisión humana y una entrada a las aulas; no afirmar exhaustividad si quedan unidades sin evaluar.

**Finalidad docente del autor:** las [aulas de estudios](../laboratorios/aula-estudios/README.md) deben permitir progresión asequible desde fundamentos hasta lectura técnica, contraste y práctica verificable, tanto a quien estudia por su cuenta como a quien conecta una IA al corpus. Cada itinerario separa conceptos, requisitos, fuentes, experimentos, resultados y cuestiones abiertas. La IA no sustituye la evidencia ni la revisión humana.

**Destino:** [T-015](PENDIENTES.md), rama de investigación permanente `investigacion/ingenieria-emergente` y aulas existentes. Estado: programado, pendiente del cierre T-002; no ejecutado.

### NA-0121 — T-002: lote 043 netdevsim, virtio-net, failover y vDPA/vhost

**Fecha:** 29-12-2026. **Procedencia:** continuación autorizada de [NA-0119](#na-0119--t-002-lote-042-vlan-macsec-y-hsrprp), corte ba42733c59917ede357c632225fb5bd25cf6d10c; T-015 programado en [NA-0120](#na-0120--t-015-cribado-integral-previo-a-la-revisión-humana). [Protocolo](../kernel/superficies-expuestas/linux-7.3.10/revision-semantica/recuperacion-lotes.md): 042 confirmado, rama 042 sin evidencia de candidato exclusiva, checkpoints independientes 043 de selección, fuentes y tres grupos.

**Evidencia:** [manifiesto lote 043](../kernel/superficies-expuestas/linux-7.3.10/revision-semantica/lote-043.json): 82 rutas, 161 instancias SHA Git/SHA-256 (117 objetos), 73 rutas nuevas y nueve comunes sin doble mérito, 44 idénticas, 35 modificadas, dos retiradas locales y una incorporación. 18 contratos en seis fichas. Cinco encabezados UAPI idénticos mientras se restringe ioctl de ASID según estado, se cambia mensajería de IOTLB y gestión de buffers/colas. [Cruce man-pages](../kernel/superficies-expuestas/linux-7.3.10/revision-semantica/man-pages-lote-043.md): 15 originales previos, siete idénticos, siete normalizados idénticos, un residuo y dos complementarias fuera de 501. No nueva lectura de tarballs/firma.

**Inferencia (I):** el estado habilitante puede ser parte de la competencia instrumental aunque una llamada mantenga su número; asociar ASID tras DRIVER_OK es rechazado. Un evento pendiente deduplicado no es una reacción confirmada y un éxito del simulador no acredita efecto material. El contrato de transferencia de atención/propiedad (wakeups, page pool, DMA y revocación) exige evidencia diferenciada. Estas sensibilidades se registran como propuestas de investigación, no postulados ni atribuciones al autor.

**Estado:** estático focalizado; conservar L043-A–R/T y 77 bloques anteriores (85 en total); no prueba de ejecución, rendimiento, seguridad, compat ni revisión humana/bilingüe. Siguiente 044 candidato vDPA físicos/VDUSE/virtio-pci y restantes transportes/backends, delimitar sin doble mérito. T-015 tras cierre T-002 y antes de revisión humana; T-001/GCC-R01 y semilla Linux 6.18.66 vanilla + SysVinit hasta login sin cambios.

### NA-0122 — T-002: lote 044 VDUSE, vDPA y transportes virtio

**Fecha:** 29-12-2026. **Procedencia:** continuación autorizada de T-002, corte f0cbc8376c750bc7357d2a8bb83772113e803102. [Protocolo](../kernel/superficies-expuestas/linux-7.3.10/revision-semantica/recuperacion-lotes.md): 043 confirmado, ramas 042/043 retiradas; checkpoints 044 de selección, fuentes y tres grupos.

**Evidencia:** [manifiesto lote 044](../kernel/superficies-expuestas/linux-7.3.10/revision-semantica/lote-044.json): 78 rutas, 155 instancias SHA Git/SHA-256 (113 objetos), 63 rutas nuevas y 15 comunes sin doble mérito, 42 idénticas, 35 modificadas y una incorporación. 19 contratos en ocho fichas. VDUSE API 1, negociación con efecto constitutivo (GET), capacidades optativas, grupos/ASID, IOTLB FD2, compat, ready/suspend; proveedores físicos y transporte virtio IN_ORDER, DMA, reset MMIO v3. Discrepancias entre documentación y estructuras VDUSE registradas; incertidumbre de límites IRQ OCTEP sin atribuir resultado de ejecución. [Cruce man-pages](../kernel/superficies-expuestas/linux-7.3.10/revision-semantica/man-pages-lote-044.md): 16 originales previos, siete idénticos, siete normalizados idénticos, dos residuos y dos complementarias fuera de 501. No nueva lectura de tarballs/firma.

**Inferencia (I):** una consulta de versión puede constituir el estado que determina la interpretación ulterior; soporte, selección y habilitación efectiva requieren distinción. La identificación de grupo/ASID no equivale por sí sola a aislamiento efectivo; ACK de evento puede reconocer una operación omitida. Registrar sensibilidades como propuestas de investigación, no postulados.

**Estado:** estático focalizado; conservar L044-A–S/T y 85 bloques anteriores (93 en total); no prueba de ejecución, rendimiento, seguridad, compat ni revisión humana/bilingüe. Siguiente 045 candidatos restantes dispositivos virtio y backends vhost, delimitar sin doble mérito. T-015 tras cierre T-002 y antes de revisión humana; T-001/GCC-R01 y semilla Linux 6.18.66 vanilla + SysVinit hasta login sin cambios.

### NA-0123 — T-002: lote 045 balloon, memoria, RTC, pmem y vhost

**Fecha y procedencia:** 31-12-2026; cotejo directo estático solicitado por el autor, continuación T-002. Premisa del autor: contrastar la superficie dernelizable sin duplicar mérito y conservar incertidumbres y puntos de recuperación.

**Evidencia:** [manifiesto lote 045](../kernel/superficies-expuestas/linux-7.3.10/revision-semantica/lote-045.json), 32 rutas pareadas, 64 instancias Git/SHA-256 comprobadas, 9 rutas comunes, 15 contratos focalizados. [Fichas balloon](../kernel/superficies-expuestas/linux-7.3.10/revision-semantica/virt-balloon-reporting.md) y [pmem](../kernel/superficies-expuestas/linux-7.3.10/revision-semantica/virt-pmem-flush.md): capacidad por proveedor, política de retraso, admisión broken, ACK/retorno y drenaje; [mem, input y RTC](../kernel/superficies-expuestas/linux-7.3.10/revision-semantica/virt-mem-input-rtc.md) y [SCSI/test](../kernel/superficies-expuestas/linux-7.3.10/revision-semantica/virt-vhost-scsi-test.md). Sin duplicar L025-A–I, L043-R, L044-O–S; media ID ya tratado en 044, implementación pendiente. [Cruce man-pages](../kernel/superficies-expuestas/linux-7.3.10/revision-semantica/man-pages-lote-045.md): nueve originales del manifiesto general, sin nueva lectura de tarballs.

**Inferencia (I):** el estado roto de un proveedor no equivale por sí mismo a una finalización durable de todas las solicitudes: la admisión, despertar, confirmación y liberación exigen testigos separados. Relacionar NA-0114 (estado lógico y extinción efectiva de operaciones pendientes) y NA-0122 (negociación y habilitación); propuesta metodológica para cribado T-015, no postulado ni prueba de ejecución. La capacidad de un proveedor y el lote efectivo de recursos también requieren distinción.

**Estado:** publicado en alcance estático focalizado al integrar este corte; validación del autor y experimental pendientes. 98 bloques de incertidumbre (93 previos y cinco nuevos), revisión humana/textual conservada. Siguiente 046, dispositivos y backends restantes. T-001/GCC-R01, T-015 posterior a T-002 y anterior a revisión humana, PD-001 diferido y prioridad de semilla sin cambios.

### NA-0124 — T-002: lote 046 virtio-fs y virtio-GPU

**Fecha y procedencia:** 31-12-2026; cotejo directo estático solicitado por el autor, continuación T-002. Premisa del autor: contrastar superficie dernelizable sin repetir mérito, conservar pendientes y checkpoints.

**Evidencia:** [manifiesto lote 046](../kernel/superficies-expuestas/linux-7.3.10/revision-semantica/lote-046.json): 29 rutas pareadas, 58 instancias Git/SHA-256 y una fuente unilateral comprobada; cinco rutas con mérito anterior, 14 contratos focalizados. [Virtio-fs](../kernel/superficies-expuestas/linux-7.3.10/revision-semantica/virt-fs-colas-vida.md): inserción bajo lock, región de respuesta inicializada y vida del tag/canal; [blobs GPU](../kernel/superficies-expuestas/linux-7.3.10/revision-semantica/virt-gpu-blob.md): feature, crecimiento ioctl, mapeo deferido; [restauración](../kernel/superficies-expuestas/linux-7.3.10/revision-semantica/virt-gpu-restauracion.md) y [observación](../kernel/superficies-expuestas/linux-7.3.10/revision-semantica/virt-gpu-observacion.md): hibernación, recreación de objetos y vblank lógico. No duplicar FUSE 005/006 ni MEDIA 044-S; implementación MEDIA no concluida. Cruce con diez originales del manifiesto man-pages sin nueva lectura de tarballs.

**Inferencia (I):** el tamaño de respuesta comunicado no prueba escritura material del contenido; un handle creado con mapeo diferido no acredita disponibilidad de recurso, y una señal de evento de pantalla no prueba efecto físico. Relacionar NA-0114, NA-0122 y NA-0123: separar identificación, aceptación, reacción observable y confirmación de efecto; el error de restitución parcial requiere testigo independiente. Sensibilidades candidatas, no postulado ni acreditación experimental.

**Estado:** estático focalizado; validación del autor y experimental pendientes. 103 bloques de incertidumbre (98 previos y cinco nuevos), revisión humana/textual conservada. Siguiente 047; T-015 después del cierre explícito de T-002 y antes de revisión humana; T-001/GCC-R01, PD-001 diferido y prioridad de semilla sin cambios.

### NA-0125 — T-002: lote 047 consola, crypto, entropía y sonido virtio

**Fecha y procedencia:** 31-12-2026, continuación solicitada por el autor. [Manifiesto 047](../kernel/superficies-expuestas/linux-7.3.10/revision-semantica/lote-047.json): 27 pares, 54 instancias verificadas, 11 contratos focalizados, 108 bloques de incertidumbre conservados.

**Inferencia (I):** aceptar una salida y devolver longitud no demuestra su entrega; la consola puede descartarla expresamente bajo freeze. La identidad topológica de paquete no equivale a nodo NUMA; finalización del backend no equivale a garantía de contexto y vida. Pausar un alimentador de entropía no demuestra ausencia de lectura directa ni calidad del dato. Referir NA-0124 y factores existentes; no constituir axioma.

**Estado:** estático focalizado, sin ensayo ni revisión humana/textual. Siguiente 048; T-015 condicionado al cierre T-002, PD-001 tras revisión humana, GCC y prioridad semilla intactos.

### NA-0126 — T-002: lote 048 retiradas char y proveedores físicos de entropía

**Fecha y procedencia:** 31-12-2026; continuación solicitada por el autor. [Manifiesto 048](../kernel/superficies-expuestas/linux-7.3.10/revision-semantica/lote-048.json): 19 pares por ruta, 14 consultas unilaterales, 52 instancias verificadas; 14 contratos, entre ellos dos de contexto conservado. 114 bloques de incertidumbre preservados. La rama 047 sigue disponible pero no queda evidencia exclusiva necesaria. No se repite mérito de 026/047 ni se transforma cribado literal en porcentaje de cobertura.

**Inferencia (I):** una reserva nominal puede sobrevivir a la retirada del proveedor (AC_MINOR), el traslado de una implementación no acredita aparición de capacidad nueva y un bind correcto puede no materializar servicio alguno (Qualcomm sin TRNG). La calidad declarada de un generador no es medición de la calidad del dato; la longitud devuelta debe corresponder al material efectivamente acreditado (Xilinx). Relacionar NA-0124 y NA-0125, y distinguir selección, disponibilidad, acción, reacción, efecto y testigo. No postulado ni certificación criptográfica.

**Estado:** estático focalizado; ensayos y revisión humana/textual pendientes. Siguiente 049, GPIB y otras superficies según inventario; T-015 después del cierre explícito de T-002 y antes de revisión humana; PD-001 tras revisión humana, T-001/GCC-R01 y semilla intactos.

### NA-0127 — T-002: lote 049, GPIB y promoción de interfaz

**Fecha y procedencia:** 31-12-2026; continuación solicitada por el autor. [Manifiesto 049](../kernel/superficies-expuestas/linux-7.3.10/revision-semantica/lote-049.json): 50 pares de comparación (46 cruzados), 100 instancias verificadas; 15 contratos focalizados, cuatro de contexto conservado; 120 bloques de incertidumbre preservados. Ramas de recuperación 047/048 ya ausentes.

**Inferencia (I):** la publicación formal de una cabecera no acredita creación de una capacidad; abrir un nodo no demuestra proveedor disponible ni que esté online. Longitud y estado lógicos no acreditan el efecto físico. En Ines, el aparente desequilibrio de restitución exige contrastar los registros realmente adquiridos y liberados ante error. Relacionar NA-0124–0126 y factores existentes; separar identidad, admisión, acción, reacción, continuidad y testigo. No postulado, ni diagnóstico de defecto confirmado.

**Estado:** estático focalizado; ensayos y revisión humana/textual pendientes. Siguiente 050, IIO/GPIO y otros contratos según fuentes. T-015 después del cierre explícito de T-002 y antes de revisión humana; PD-001 tras revisión humana, GCC y semilla intactos.

### NA-0128 — T-002: lote 050, IIO y GPIO, presentación frente a efecto

**Fecha y procedencia:** 31-12-2026; continuación solicitada por el autor. [Manifiesto 050](../kernel/superficies-expuestas/linux-7.3.10/revision-semantica/lote-050.json): 38 pares, nueve consultas unilaterales, 85 instancias verificadas; 19 contratos focalizados (Comedi solo cribado contextual), 126 bloques de incertidumbre preservados. La rama 049 conserva 12/12 blobs de master, solo checkpoint exclusivo y retirada manual pendiente.

**Inferencia (I):** el tamaño/posición de un testigo temporal deben corresponder al esquema material de la muestra; un medio de calibración cacheado no prueba materia física ni recuperación del servicio. Una espera que despierta por retirada no representa un evento del sensor; un proxy virtual, voto, contador de usuarios o lectura lógica no equivale a soberanía independiente sobre la línea real. Separar configuración solicitada, admisión, reacción, arbitraje, efecto y recuperación; las hipótesis de restitución de alta auxiliar y del último voto requieren pruebas. Relacionar NA-0124–0127 y factores ya registrados; no postulado ni diagnóstico confirmado.

**Estado:** estático focalizado; ensayos y revisión humana/textual pendientes. Siguiente 051, alloc_tag/liveupdate según inventario, conservar demás pendientes. T-015 después del cierre explícito de T-002 y antes de revisión humana; PD-001 tras revisión humana, GCC y semilla intactos.

### NA-0129 — T-002: lote 051, observación y continuidad selectiva de recursos

**Fecha y procedencia:** 31-12-2026; continuación solicitada por el autor con recuperación optimizada del lote. [Manifiesto 051](../kernel/superficies-expuestas/linux-7.3.10/revision-semantica/lote-051.json): 44 rutas con contenido (27 pares, 17 consultas unilaterales), 71 instancias (62 del checkpoint anterior y nueve nuevas), 17 contratos focalizados; 126 bloques de incertidumbre previos íntegros, seis nuevos. [Allocinfo](../kernel/superficies-expuestas/linux-7.3.10/revision-semantica/mm-allocinfo-ioctl.md), [LUO](../kernel/superficies-expuestas/linux-7.3.10/revision-semantica/liveupdate-sesiones-ioctl.md), [KHO](../kernel/superficies-expuestas/linux-7.3.10/revision-semantica/kho-liveupdate-transicion.md) y [memfd](../kernel/superficies-expuestas/linux-7.3.10/revision-semantica/memfd-liveupdate-preservacion.md). No se repite mérito de rutas ya referenciadas; Synclink reservado 052.

**Inferencia (I):** un identificador de composición no autentica identidad ni estado instantáneo; un nombre de sesión, token o compatibilidad de estructura no prueba continuidad del recurso, del agente ni de la autoridad. El testigo de reacción de un ioctl puede fallar después de haber ocurrido la acción material; restitución parcial y salida de usuario requieren testigos separados. KHO/LUO conservan propiedades selectivas mediante contrato entre versiones; distinguir transferencia de dato, reconstrucción de identidad, disponibilidad, autoridad, cierre y recuperación. El caso de memfd obliga a comprobar sellos y estado previo/final, sin elevar la hipótesis de cambio posterior de sellos a defecto probado. Relacionar NA-0124–0128, la idoneidad instrumental y el cribado T-015 como sensibilidad candidata, no axioma, adjudicación competencial ni certificación.

**Estado:** estático focalizado; pruebas y revisión humana/textual pendientes; siguiente 052. T-015 después del cierre explícito de T-002 y antes de revisión humana; PD-001 tras revisión humana, T-001/GCC-R01 y semilla Linux vanilla + SysVinit intactos.

### NA-0130 — Mandato de previsión móvil de finalización T-002

**Fecha y procedencia:** 31-12-2026, instrucción directa del autor: emitir previsión promedio de finalización e incluirla en cada cierre de lote. [Método y primer informe, corte 051](../kernel/superficies-expuestas/linux-7.3.10/revision-semantica/recuperacion-lotes.md#previsión-móvil-de-finalización-tras-cada-lote--31-12-2026). Evidencia: [manifiesto 051](../kernel/superficies-expuestas/linux-7.3.10/revision-semantica/lote-051.json), inventario de 514 rutas y cruce de los 51 manifiestos. Últimos diez lotes: 22 primeras referencias a rutas del inventario, 156 contratos focalizados; residual literal 411.

**Inferencia (I), metodológica:** proyección lineal móvil 187 lotes adicionales (horizonte ordinal literal 238), con sensibilidad 137–238 adicionales para ventanas 5/15. La estimación no prueba cierre semántico, ni establece total de contratos restantes, ni garantiza calendario. Las rutas pueden agruparse o ser de contexto y los contratos pueden requerir fuentes externas al inventario. Mantener independientes cobertura literal, documental/contractual, humana/textual y pruebas.

**Estado:** mandato incorporado al protocolo; primer cierre futuro en 052. Este registro no avanza el contador, no altera prioridades ni es acreditación de ingeniería. Recalcular y conservar cortes sucesivos antes de informar cada cierre.

### NA-0131 — T-002: lote 052, retirada de proveedor frente a contrato público

**Fecha y procedencia:** 31-12-2026; continuación solicitada por el autor con checkpoints frecuentes ante posible límite de cuota. [Manifiesto 052](../kernel/superficies-expuestas/linux-7.3.10/revision-semantica/lote-052.json): 15 rutas con contenido, 24 instancias fijadas, nueve pares, seis unilaterales y cinco inventarios de directorio. Siete contratos/cambios declarativos; 132 bloques previos de incertidumbre conservados, ocho nuevos. SCC amplía L033-R sin repetir su mérito; serial.h ya referida en 017.

**Inferencia (I):** la presencia de una numeración UAPI, de una constante o de un ioctl registrado no demuestra que exista un proveedor disponible ni que su acción esté permitida. La desaparición de un proveedor no demuestra desaparición del contrato genérico ni un errno uniforme. La reacción y la autoridad dependen de la fase de vida del dispositivo, de la vía de acceso (TTY/red), del formato/ABI y del proveedor material; separar por testigos e identidad. Una regla de capacidad en un setter no certifica el resto de rutas. Relacionar con base axiomática y cribado T-015 como sensibilidad candidata, no como reparto competente ni garantía de ejecución. Los cambios declarativos PORT_MUEX50 y SERIAL_IO_BUS necesitan identificación de consumidores.

**Previsión de planificación:** 106/514 rutas con referencia literal, residual 408; últimas diez publicaciones 25 primeras referencias y 149 contratos/cambios declarativos, medias 2,5 y 14,9 por lote. Proyección literal 164 adicionales, horizonte 216; sensibilidad 120–212 adicionales para ventanas 5/15. Sin denominador contractual fiable, ni fecha, ni cierre semántico. Frente a 051, -23 lotes proyectados; no es certificación.

**Estado:** estático focalizado; siguiente 053. T-015 sigue bloqueada hasta cierre explícito de T-002 y antes de revisión humana; PD-001 tras revisión humana, T-001/GCC-R01 y semilla intactos.

### NA-0132 — T-002: lote 053, identidad del proveedor, registro parcial y recuperación

**Fecha y procedencia:** 31-12-2026; continuación solicitada por el autor con checkpoints frecuentes ante posible límite de cuota. [Manifiesto 053](../kernel/superficies-expuestas/linux-7.3.10/revision-semantica/lote-053.json): 29 rutas con contenido, 57 instancias fijadas, 28 pares, una unilateral corroborada por listado y dos inventarios de directorio. Once entradas focalizadas; 140 incertidumbres previas conservadas, doce nuevas. El rastreo Moxa MUEx50 y UART sobre bus complementa L017-F y L052-G sin duplicar mérito literal; I2C es transporte adyacente, no equivalente al puerto UART.

**Inferencia (I):** el éxito del registro del proveedor Moxa puede coexistir con registro parcial de sus puertos. Identidad de recurso material, ordinal físico, port_id asignado y línea de usuario requieren testigos separados. En I2C, reserva de ID, publicación en el registro, creación de dispositivo, admisión de un cliente y recuperación del bus son fases distintas; una referencia nominal ni garantiza vida del recurso ni autoridad. La copia de salida de RS485 puede fallar después de actualizar estado: separar reacción material de evidencia devuelta al usuario. El cambio de inicialización de SMBus y la regla de GPIO no acreditan una vulnerabilidad, defecto o recuperación efectiva. Relacionar NA-0129/0131 y base axiomática con cribado T-015 como sensibilidad candidata, no como reparto de competencias ni garantía.

**Previsión de planificación:** 107/514 rutas con referencia literal, residual 407; últimas diez publicaciones 25 primeras referencias y 142 entradas focalizadas, medias 2,5 y 14,2 por lote. Proyección literal 163 adicionales, horizonte 216; sensibilidad 120–227 adicionales para ventanas 5/15 (horizontes 173–280). Sin denominador contractual fiable, ni fecha, ni cierre semántico. Frente a 052, un lote adicional menos; mismo horizonte central. Una ruta nueva es editorial; el trabajo en proveedores de rutas ya referenciadas no se mide por ese contador.

**Estado:** estático focalizado; siguiente 054. T-015 sigue bloqueada hasta cierre explícito de T-002 y antes de revisión humana; PD-001 tras revisión humana, T-001/GCC-R01 y semilla intactos.

### NA-0133 — T-002: lote 054, registro persistente frente a proveedor efectivo

**Fecha:** 31-12-2026. **Origen:** contraste del [lote 054](../kernel/superficies-expuestas/linux-7.3.10/revision-semantica/lote-054.json), con protocolo de recuperación. Catorce entradas focalizadas, 56 instancias de fuentes, 152 incertidumbres previas conservadas y quince nuevas. El contraste Baycom, CAPI y mISDN amplía L033-R, L029-A y L052 sin repetir mérito acreditado. Cuatro rutas UAPI retiradas de primera referencia.

**Inferencia (I):** un registro persistente de dispositivos, numeración ioctl o familia AF_ISDN no implica que exista el proveedor que materializa el contrato. En CAPI deben distinguirse descriptor abierto, identidad de aplicación registrada y controlador operativo; la publicación de uno no prueba la disponibilidad de los otros. Admisión, instancia, operación, autoridad y reacción material requieren testigos diferenciados. Algunos efectos previos a la copia de retorno (estado, NCCI, temporizador) impiden equiparar un error de copia con reversión acreditada. El código de los proveedores retirados no demuestra que todos los medios de radio o telecomunicación hayan desaparecido ni adjudica competencias. Relacionar NA-0131/0132 y base axiomática con cribado T-015 como sensibilidad candidata, no como reparto de competencias ni garantía.

**Previsión de planificación:** 111/514 rutas con referencia literal, residual 403; últimas diez publicaciones 26 primeras referencias y 137 entradas focalizadas, medias 2,6 y 13,7 por lote. Proyección literal 155 adicionales, horizonte 209; sensibilidad 107–195 adicionales para ventanas 5/15 (horizontes 161–249). Frente a 053, ocho lotes adicionales menos; sin denominador de contratos residuales, fecha ni cierre semántico.

**Estado:** estático focalizado; siguiente 055. T-015 sigue bloqueada hasta cierre explícito de T-002 y antes de revisión humana; PD-001 tras revisión humana, T-001/GCC-R01 y semilla intactos.

### NA-0134 — T-002: lote 055, responsabilidad de abastecimiento, identidad y formato

**Fecha:** 31-12-2026. **Origen:** contraste del [lote 055](../kernel/superficies-expuestas/linux-7.3.10/revision-semantica/lote-055.json), con protocolo de recuperación. Catorce entradas focalizadas, 79 instancias de fuentes, 167 incertidumbres previas conservadas y quince nuevas. Dos retiradas de UAPI y una modificación declarativa de primera referencia.

**Inferencia (I):** se debe distinguir el descriptor de control CacheFiles, el estado del servicio, la solicitud y el objeto material; una respuesta positiva a OPEN o READ no acredita por sí sola el volumen de datos abastecido. El protocolo on-demand puede desaparecer mientras la caché ordinaria permanece. En el control ordinario, la observabilidad puede consumirse antes de que la copia de retorno se materialice; no equiparar error de copia con reversión. En EFS, el magic del medio, f_type/magic público, registro de tipo, contexto de montaje y recurso montado son testigos diferentes; la existencia de un valor constante no acredita el proveedor, la integridad del formato ni autoridad. La lectura de un inode especial no equivale a autorización de operación sobre su dispositivo. Relacionar NA-0131–0133 y base axiomática con cribado T-015 como sensibilidad candidata, no como reparto de competencias ni garantía. Los cambios generales de VFS y netfs y los cuatro proveedores nuevos de magic.h quedan pendientes.

**Previsión de planificación:** 114/514 rutas con referencia literal, residual 400; últimas diez publicaciones 29 primeras referencias y 136 entradas focalizadas, medias 2,9 y 13,6 por lote. Proyección literal 138 adicionales, horizonte 193; ventanas 5/15: 143 y 177 adicionales (horizontes 198 y 232). Frente a 054, diecisiete lotes adicionales menos; sin denominador de contratos residuales, fecha ni cierre semántico. La referencia de magic.h no acredita revisión de sus cuatro nuevos proveedores.

**Estado:** estático focalizado; siguiente 056. T-015 sigue bloqueada hasta cierre explícito de T-002 y antes de revisión humana; PD-001 tras revisión humana, T-001/GCC-R01 y semilla intactos.

### NA-0135 — T-002: lote 056, identidad, vista y capacidad operativa

**Fecha:** 31-12-2026. **Origen:** contraste del [lote 056](../kernel/superficies-expuestas/linux-7.3.10/revision-semantica/lote-056.json), recuperación de apertura sin fuentes persistidas y reanudación con checkpoints por grupo. Doce entradas focalizadas y dos contextuales L003; 84 instancias, 182 incertidumbres previas conservadas y quince nuevas de seguimiento. Una primera referencia literal a kvm.h.

**Inferencia I (no mandato del autor):** un f_type y su constante no acreditan por sí mismos existencia de un proveedor alcanzable, autorización ni resultado de operación. Configfs declara identidad antes privada y conserva operaciones sujetas a subsistema; el callback binario de cierre no transmite necesariamente el resultado que anticipa la guía. guest_memfd separa memoria (inode) de vista (archivo/VM), y mmap es condicionado, no permiso general. Nullfs y failfs confirman la diferencia entre vacío y denegación: el segundo tiene magic pero su statfs devuelve error. Conservar L003 sin duplicar métricas; conectar como criterio de cribado T-015 con NA-0134, no adjudicar competencias ni convertir observación estática en garantía. Verificar las discrepancias documentales, NUMA, permisos, compat, referencias y concurrencia antes de derivar conclusiones normativas.

**Previsión de planificación:** 115/514 rutas de referencia literal, residual 399; últimas diez publicaciones 27 primeras referencias y 136 entradas documentales, medias 2,7 y 13,6 por lote. Proyección literal 148 adicionales, horizonte 204; ventanas 5/15: 167 y 177 adicionales (horizontes 223 y 233). Frente a 055, diez lotes adicionales más. No existe denominador de contratos residuales, fecha ni cierre semántico.

**Estado:** estático focalizado; siguiente 057. T-015 sigue bloqueada hasta cierre explícito de T-002 y antes de revisión humana; PD-001 tras revisión humana, T-001/GCC-R01 y semilla intactos.

### NA-0136 — T-002: lote 057, observabilidad, autoridad y persistencia de recursos DMA-BUF

**Fecha:** 31-12-2026. **Origen:** contraste del [lote 057](../kernel/superficies-expuestas/linux-7.3.10/revision-semantica/lote-057.json), checkpoints por adquisición y grupo. Diecisiete entradas focalizadas, 59 instancias, 197 incertidumbres previas conservadas y dieciocho adiciones. Dos primeras referencias literales.

**Inferencia I (no mandato del autor):** una interfaz estadística puede retirarse aun permaneciendo objeto, UAPI y proveedores. El alcance del testigo difiere entre sysfs global, fdinfo sujeto a fd y permisos, debugfs y eventos de traza; una traza de intento no certifica el estado final ni sustituye un inventario. La operación sync de caché, la señal de fence, el aviso de invalidación y la cesación efectiva de acceso de dispositivo son testigos diferentes; no confundir retorno del callback con revocación concluida. La identidad mutable por nombre y la selección por nombre de heap no constituyen autoridad. El proveedor system_cc_shared y su manejo de recifrado ilustran que una propiedad nominal depende de plataforma, política y resultado material. Relacionar NA-0134/0135 y L020/L046/L050 como candidatos para cribado T-015, sin reparto de competencias ni garantías y preservando discrepancias de comentarios/manual, ensayos de hardware y permisos.

**Previsión de planificación:** 117/514 rutas con referencia literal, residual 397; últimas diez publicaciones 28 primeras referencias y 142 entradas documentales, medias 2,8 y 14,2 por lote. Proyección literal 142 adicionales, horizonte 199; ventanas 5/15: 181 y 166 adicionales (horizontes 238 y 223). Frente a 056, seis lotes adicionales menos. No existe denominador de contratos residuales, fecha ni cierre semántico.

**Estado:** estático focalizado; siguiente 058. T-015 sigue bloqueada hasta cierre explícito de T-002 y antes de revisión humana; PD-001 tras revisión humana, T-001/GCC-R01 y semilla intactos.

### NA-0137 — T-002: lote 058, declaración pública, identidad y proveedor efectivo de topología audio

**Fecha:** 31-12-2026. **Origen:** contraste del [lote 058](../kernel/superficies-expuestas/linux-7.3.10/revision-semantica/lote-058.json), checkpoints por adquisición y grupo. Trece entradas focalizadas, 78 instancias de extremos y cuatro antecedentes históricos separados, 215 incertidumbres previas conservadas y catorce adiciones. Tres primeras referencias literales.

**Inferencia I (no mandato del autor):** distinguir el tiempo de retirada de un proveedor y el de su declaración pública; desaparición de una cabecera no basta para anunciar pérdida de función ni continuidad garantizada para compilaciones externas. Igual número de token no identifica contrato semántico si cambia el espacio de nombres. Incluso si el formato envolvente es compartido, el parser, selección del proveedor, firmware, permisos y el resultado material de la operación deben ser atestiguados por separado. La discrepancia 211/212 SOF es testigo documental de que declaración y despacho pueden divergir: conservarla como pregunta de prueba L058-K, no afirmar defecto ni corregir código upstream. No se asignan competencias ni se presupone disponibilidad o equivalencia.

**Previsión de planificación:** 120/514 rutas con referencia literal, residual 394; últimas diez publicaciones 30 primeras referencias y 141 entradas documentales, medias 3,0 y 14,1 por lote. Proyección literal 132 adicionales, horizonte 190; ventanas 5/15: 152 y 156 adicionales (horizontes 210 y 214). Frente a 057, diez lotes adicionales menos. Sin denominador contractual residual, fecha ni cierre semántico.

**Estado:** estático focalizado; siguiente 059. T-015 sigue bloqueada hasta cierre explícito de T-002 y antes de revisión humana; PD-001 tras revisión humana, T-001/GCC-R01 y semilla intactos.

### NA-0138 — T-002: lote 059, materialización DSP, testigo de retorno e histórico de referencias

**Fecha:** 31-12-2026. **Origen:** contraste del [lote 059](../kernel/superficies-expuestas/linux-7.3.10/revision-semantica/lote-059.json), checkpoints por adquisición y grupo. Catorce entradas focalizadas, 50 instancias de extremos, 229 incertidumbres previas conservadas y quince adiciones. Cuatro primeras referencias literales.

**Inferencia I (no mandato del autor):** el ancho de un valor de topología y su pertenencia a dominio semántico son condiciones distintas; el proveedor puede superponer configuración de DAI a declaración previa y una solicitud IPC no acredita estado físico. Separar registro de error, retorno visible, estado de handles y materialización: L059-H observa ret potencialmente sobrescrito entre dos mapeos, sin afirmar defecto reproducido; contrastar L058-K. Una consulta nominal de tamaño/identidad (CARD_BYTES) no es instantánea garantizada entre peticiones ni acredita autoridad sobre una tarjeta; conservar truncamiento de testigo legado. Una estructura de compilación retirada y un evento que persiste son fronteras distintas. No asignar competencias ni inferir garantías operacionales.

**Rectificación de planificación (no nuevo mérito):** reconstrucción de los manifiestos 001–058 por contenido y SHA Git. Los tres primeros usan evidencia[].ruta, los 004–006 fuentes_consultadas[].path y los siguientes fuentes[].path. La serie previa omitía 001–003. Cinco rutas únicas antiguas se recuperan (landlock.rst, asm-generic/fcntl.h, mount.h, prctl.h, sched.h); siete rutas cambian su primera referencia, incluida magic.h de 055 a 003. El corte 058 pasa de 120 a 125 referencias literales (389 residuales, ritmo móvil 2,9, 135 adicionales, horizonte 193) sin modificar las publicaciones anteriores. Con cuatro nuevas del 059: 129/514, residual 385; últimas diez publicaciones 31 primeras referencias y 140 entradas, medias 3,1 y 14,0. Proyección literal 125 adicionales, horizonte 184; ventanas 5/15: 161 y 152 adicionales (horizontes 220 y 211). Comparable corregido: diez lotes adicionales menos que 058 recalculado; frente a la publicación 058, siete menos. Serie anterior sin rectificar habría dado 124/514, 390 residuales, media 3,2 y 122 adicionales. No denominador contractual residual, fecha ni cierre semántico.

**Estado:** estático focalizado; siguiente 060. T-015 sigue bloqueada hasta cierre explícito de T-002 y antes de revisión humana; PD-001 tras revisión humana, T-001/GCC-R01 y semilla intactos.

### NA-0139 — T-002: auditoría transversal de integridad referencial 001–059 y regresión

**Fecha:** 01-01-2027. **Origen:** encargo del autor de auditar transversalmente antes de continuar el lote 060; corte a869dfec28eeab6c50f8003c591a46ce9db42416, [acta y registro](../kernel/superficies-expuestas/linux-7.3.10/revision-semantica/auditoria-referencial-001-059.md). Se contrastaron 59 manifiestos, 311 fichas, 6.010 enlaces de fuente, el inventario de 514 rutas, 3.578 referencias de contratos y 941 entradas de man-pages. Regresión estructural antes 80 incidencias, después cero; límite de línea L054 detectado por lectura de fuente, rectificado con etiqueta.

**Inferencia instrumental del asistente, no postulado del autor:** una evidencia identificada debe distinguir testigo documental, identidad de objeto, disponibilidad, alcance y suficiencia semántica. Una ruta puede estar citada pero no contabilizada, un extremo puede tener SHA nulo y URL improcedente, un enlace puede resolver objeto correcto y terminar en rango equivocado, y un árbol contextual no equivale a blob. Por ello se añade control automatizado separado del recuento, con fallo explícito ante esquemas desconocidos. No se deduce cobertura ni autoridad por número de enlaces.

**Estado:** cierre referencial acotado 001–059, no cierre semántico. No se abre 060 ni se atribuye mérito nuevo: 129/514, residual 385, horizonte literal 184; mantener pruebas, revisión humana/textual, tarballs y firmas pendientes. T-015 y demás dependencias intactas. La rama de recuperación 059 es retirable tras comprobar que solo el checkpoint es exclusivo; no borrada.

### NA-0140 — T-002: lote 060, serialización, aceptación y materialización ISP

**Fecha:** 01-01-2027. **Origen:** contraste del [lote 060](../kernel/superficies-expuestas/linux-7.3.10/revision-semantica/lote-060.json), con adquisición y persistencia incremental. Catorce entradas focalizadas, 45 fuentes, 55 instancias de extremos, 35 ausencias y 20 inventarios de directorios comprobados; 244 incertidumbres anteriores conservadas, quince nuevas. El grafo del corte anterior detectó dos formatos de navegación generada de 052; rectificación editorial no contabilizable.

**Inferencia I (no mandato del autor):** un formato común de transporte no implica que todos sus productores/consumidores publiquen datos equivalentes, que una etiqueta de tipo corresponda a un bloque ejecutado, o que la devolución del búfer a user space acredite la reacción física. Diferenciar capacidad, longitud efectiva, validación, admisión y efecto observado. Mali-C55 usa parámetros extensibles y estadísticas de estructura fija; RPPX1 distingue tipos declarados y despachados, y el consumidor R-Car materializa una representación auxiliar de configuración. Véanse L060-A–N: quedan contrastes de tiempo, callbacks, declaración/aplicación, límites y ejemplos, no defectos reproducidos ni postulado del autor. No anticipar competencias de dominios.

**Previsión de planificación:** 138/514 rutas literales, residual 376; diez publicaciones, 32 primeras referencias, 135 entradas (3,2/13,5 por lote). 118 adicionales, horizonte literal 178; ventanas 5/15 99 y 120 adicionales (159 y 180), no intervalo estadístico ni fecha.

**Estado:** estático focalizado; siguiente 061. T-015 sigue bloqueada hasta cierre explícito de T-002 y antes de revisión humana; PD-001 tras revisión humana, T-001/GCC-R01 y semilla intactos.

### NA-0141 — T-002: lote 061, control declarado y reacción dependiente del proveedor

**Fecha:** 01-01-2027. **Origen:** contraste del [lote 061](../kernel/superficies-expuestas/linux-7.3.10/revision-semantica/lote-061.json), con adquisición y persistencia incremental. Trece entradas focalizadas; 37 fuentes, 64 instancias de extremos, diez ausencias y 12 inventarios de directorios comprobados; 259 incertidumbres anteriores conservadas, catorce nuevas. CI del corte anterior exitosas.

**Inferencia I (no mandato del autor):** un CID compuesto genérico no garantiza su registro en todos los proveedores, coherencia con otro control, materialización de su estado ni reacción igual. VDPU381 avisa y continúa cuando faltan RPS; VDPU383 rechaza con EINVAL. Distinción entre comentario de capacidad (65), cuentas SPS y dimensiones 64/32; revisar caché ST, longitud y reserva antes de decidir si existe un defecto reproducible. Separar fourcc AV01 de AV1F, capacidad Iris de firmware y declaración de codificador de implementación efectiva. Véanse L061-A–M/T. No anticipar competencias.

**Previsión de planificación:** 144/514 rutas literales, residual 370; diez publicaciones, 35 primeras referencias, 131 entradas (3,5/13,1 por lote). 106 adicionales, horizonte literal 167; ventanas 5/15 78 y 111 adicionales (139 y 172), no intervalo estadístico ni fecha.

**Estado:** estático focalizado; siguiente 062. T-015 sigue bloqueada hasta cierre explícito de T-002 y antes de revisión humana; PD-001 tras revisión humana, T-001/GCC-R01 y semilla intactos.

### NA-0142 — T-002: lote 062, capacidad declarada, reacción y propagación del estado

**Fecha:** 01-01-2027. **Origen:** contraste del [lote 062](../kernel/superficies-expuestas/linux-7.3.10/revision-semantica/lote-062.json), reanudación del checkpoint remoto de adquisición, revalidación y persistencia incremental. Doce entradas focalizadas; 22 fuentes, 38 instancias de extremos, seis ausencias y 21 inventarios de directorios comprobados; 273 incertidumbres anteriores conservadas, trece nuevas. CI del corte anterior exitosas.

**Inferencia I (no mandato del autor):** un valor booleano registrado puede materializarse en otro corte de ejecución (Wave5) y un entero en microsegundos no implica granularidad física de un microsegundo (OV9282). Separar valor de control, cuantización, estado activo y reacción observada. La máscara Mali-C55 declara bloques físicos, no autoridad ni funcionamiento; distinguir discrepancia entre macros documentales y UAPI, valores reservados e inicialización concurrente aún no ensayada. El estado de error persistente del handler no equivale por sí solo a cobertura de todos sus consumidores. Véanse L062-A–L/T. No anticipar competencias.

**Previsión de planificación:** 146/514 rutas literales, residual 368; diez publicaciones, 34 primeras referencias, 136 entradas (3,4/13,6 por lote). 109 adicionales, horizonte literal 171; ventanas 5/15 77 y 109 adicionales (139 y 171), no intervalo estadístico ni fecha.

**Estado:** estático focalizado; siguiente 063. T-015 sigue bloqueada hasta cierre explícito de T-002 y antes de revisión humana; PD-001 tras revisión humana, T-001/GCC-R01 y semilla intactos.

### NA-0143 — T-002: lote 063, tránsito de recursos y observación de estado

**Fecha:** 01-01-2027. **Origen:** contraste del [lote 063](../kernel/superficies-expuestas/linux-7.3.10/revision-semantica/lote-063.json), con adquisición y persistencia incremental. Quince entradas focalizadas; 19 rutas, 38 instancias, cuatro inventarios de directorios comprobados; 286 incertidumbres anteriores conservadas, dieciséis nuevas. CI del corte anterior exitosas.

**Inferencia I (no mandato del autor):** un recurso puede pertenecer simultáneamente a dos estructuras de seguimiento de distinto propósito: extraerlo de una lista de alimentación no equivale a entregarlo al consumidor ni a devolverlo al espacio de usuario. Un contador de colas no es prueba de incorporación al hardware; un evento EOS encolado no garantiza su recepción por el usuario. Separar destrucción de instancia, liberación del recurso, resultado del comando y testigo de reacción. Las hipótesis de reintento, concurrencia o vida de recursos exigen ensayos; no atribuir un defecto reproducido ni adjudicar competencias.

**Previsión de planificación:** 151/514 rutas literales, residual 363; diez publicaciones, 38 primeras referencias, 140 entradas (3,8/14 por lote). 96 adicionales, horizonte literal 159; ventanas 5/15 70 y 99 adicionales (133 y 162), no intervalo estadístico ni fecha.

**Estado:** estático focalizado; siguiente 064. T-015 sigue bloqueada hasta cierre explícito de T-002 y antes de revisión humana; PD-001 tras revisión humana, T-001/GCC-R01 y semilla intactos.

### NA-0144 — T-002: lote 064, publicación de recursos, validación y alcance de reacción

**Fecha:** 01-01-2027. **Origen:** contraste del [lote 064](../kernel/superficies-expuestas/linux-7.3.10/revision-semantica/lote-064.json), con adquisición y persistencia incremental. Quince entradas focalizadas; 24 rutas, 48 instancias, diez inventarios de directorios comprobados; 302 incertidumbres anteriores conservadas, dieciséis nuevas. CI del corte anterior exitosas.

**Inferencia I (no mandato del autor):** existencia del almacenamiento, inicialización, publicación, localización y duración de una referencia son estados distintos; retirar un índice no equivale por sí solo a cerrar todas sus asociaciones. La validación TRY por clúster no implica compromiso atómico de la totalidad de la llamada SET: el recorrido común permite comprobar payload después de un clúster previo y carece de rollback global visible. Distinguir declaración documental y comportamiento acreditado; registrar discrepancia de alcance (L064-I), no declarar un fallo reproducido. Routing requiere capacidad declarada por el cliente además del soporte de la API; el total declarado puede superar capacidad copiada y el éxito no prueba adopción o reacción física. L064-A–O/T conservan pruebas y límites; no adjudicar competencias.

**Previsión de planificación:** 159/514 rutas literales, residual 355; diez publicaciones, 42 primeras referencias, 141 entradas (4,2/14,1 por lote). 85 adicionales, horizonte literal 149; ventanas 5/15 60 y 88 adicionales (124 y 152), no intervalo estadístico ni fecha.

**Estado:** estático focalizado; siguiente 065. T-015 sigue bloqueada hasta cierre explícito de T-002 y antes de revisión humana; PD-001 tras revisión humana, T-001/GCC-R01 y semilla intactos.

### NA-0145 — T-002: lote 065, identidad de catálogo y alcance de formatos

**Fecha:** 01-01-2027. **Origen:** contraste del [lote 065](../kernel/superficies-expuestas/linux-7.3.10/revision-semantica/lote-065.json), con adquisición y persistencia incremental. Catorce entradas focalizadas; 41 rutas, 82 instancias, ocho inventarios de directorios comprobados; 318 incertidumbres anteriores conservadas, quince nuevas. CI del corte anterior exitosas.

**Inferencia I (no mandato del autor):** el identificador textual, cifra documental, valor de cabecera y capacidad efectiva del proveedor son testigos diferentes. La tabla de RGB202020 declara 0x1026 donde la cabecera fija 0x1028; el primer valor pertenece a RGB101010_1X7X5_SPWG. No hay colisión acreditada de esas constantes en el header. Se conservan las dos discrepancias documentales heredadas, sin confundirlas con nuevas regresiones. Un fourcc ya existente puede añadir soporte en un catálogo interno sin modificar el identificador UAPI. Con alineación unitaria, el redondeo del ancho de YUV420 cambia el stride calculado; un helper no acredita aceptación efectiva de una dimensión por cada proveedor. L065-A–N/T conservan pruebas y límites; no adjudicar competencias.

**Previsión de planificación:** 188/514 rutas literales, residual 326; diez publicaciones, 69 primeras referencias, 141 entradas (6,9/14,1 por lote). 48 adicionales, horizonte literal 113; ventanas 5/15 33 y 60 adicionales (98 y 125), no intervalo estadístico ni fecha. 27 primeras referencias sólo editoriales explican gran parte del cambio de ritmo.

**Estado:** estático focalizado; siguiente 066. T-015 sigue bloqueada hasta cierre explícito de T-002 y antes de revisión humana; PD-001 tras revisión humana, T-001/GCC-R01 y semilla intactos.

### NA-0146 — T-002: lote 066, compatibilidad de layout, precondiciones y reserva

**Fecha:** 01-01-2027. **Origen:** contraste del [lote 066](../kernel/superficies-expuestas/linux-7.3.10/revision-semantica/lote-066.json), con adquisición y persistencia incremental. Dieciséis entradas focalizadas; 77 rutas, 151 instancias, 22 inventarios; 333 incertidumbres anteriores conservadas, diecisiete nuevas. CI del corte anterior exitosas.

**Inferencia I (no mandato del autor):** conservar valores y tamaños no demuestra equivalencia de alineación; un microensayo C de espacio de usuario x86-64 acredita dos alineaciones 4→8 en UAPI C3, no una ruptura ABI universal ni ejecución del kernel. Delegar validación no garantiza preservar el dominio de admisión original: C3 pasa del chequeo propio de versión V0 al helper que admite V0/V1; el contrato documental aún declara V0. El permiso de un bloque mínimo y la precondición del callback específico requieren coherencia; registrar incertidumbre L066-H sin concluir vulnerabilidad reproducida. En UVC, solicitud, formato ajustado, tamaño reservado y bytes entregados son estados diferentes; P010 conserva identificador y cambia el stride anunciado por el proveedor. En vivid el rechazo local retirado no equivale a habilitación universal de nodo; la existencia de fourcc tampoco acredita capacidad del dispositivo. L066-A–P/T conservan pruebas y límites; no adjudicar competencias.

**Previsión de planificación:** 243/514 rutas literales, residual 271; diez publicaciones, 123 primeras referencias, 143 entradas (12,3/14,3 por lote). 23 adicionales, horizonte literal 89; ventanas 5/15 14 y 31 adicionales (80 y 97), no intervalo estadístico ni fecha. 54 primeras referencias sólo editoriales explican gran parte del cambio de ritmo.

**Estado:** estático focalizado más microensayo UAPI; siguiente 067. T-015 sigue bloqueada hasta cierre explícito de T-002 y antes de revisión humana; PD-001 tras revisión humana, T-001/GCC-R01 y semilla intactos.

### NA-0147 — T-002: lote 067, cualificación referencial y semántica de controles

**Fecha:** 01-01-2027. **Origen:** contraste del [lote 067](../kernel/superficies-expuestas/linux-7.3.10/revision-semantica/lote-067.json), con adquisición y persistencia incremental. Quince entradas focalizadas; 47 rutas, 94 instancias, 16 inventarios; 350 incertidumbres anteriores conservadas, dieciséis nuevas. CI del corte anterior exitosas.

**Inferencia I (no mandato del autor):** cualificar referencias en el texto y conservar el multiconjunto de reglas no garantiza que Sphinx las resuelva; la auditoría de enlaces maGNUx tampoco sustituye un build upstream. Se distingue agotamiento literal de rutas del inventario V4L de cobertura contractual. El valor read-only de un menú de frecuencia y el helper de cálculo no son mediciones físicas. Un aviso explícito de deprecación no prueba retirada del ioctl: ID, despacho y política deben cotejarse separadamente; una lista restrictiva focal no certifica privacidad. En UVC la simetría nueva de mínimo/máximo se trata conjuntamente en consulta y ajuste, sin extrapolar a todos los controles PTZ. En IMX219 conservar el ID del patrón no fija el dominio de valores; un cambio de valor de HBLANK al seleccionar formato no acredita respuesta física. Mantener L067-A–O/T; no adjudicar competencias.

**Previsión de planificación:** 276/514 rutas literales, residual 238; diez publicaciones, 154 primeras referencias, 141 entradas (15,4/14,1 por lote). 16 adicionales, horizonte literal 83; ventanas 5/15 10 y 22 adicionales (77 y 89), no intervalo estadístico ni fecha. 26 primeras referencias exclusivamente namespace contribuyen a acelerar el ritmo.

**Estado:** estático focalizado; siguiente 068. T-015 sigue bloqueada hasta cierre explícito de T-002 y antes de revisión humana; PD-001 tras revisión humana, T-001/GCC-R01 y semilla intactos.

### NA-0148 — T-002: lote 068, estado explícito, semántica C y finalización diferida

**Fecha:** 01-01-2027. **Origen:** contraste del [lote 068](../kernel/superficies-expuestas/linux-7.3.10/revision-semantica/lote-068.json), adquisición y persistencia incremental. Diecisiete entradas focalizadas; 48 rutas, 96 instancias, 24 inventarios; 366 incertidumbres anteriores conservadas, dieciocho nuevas. CI del corte anterior exitosas.

**Inferencia I (no mandato del autor):** un flag de fallo puede ser salida controlada por kernel y no permiso de entrada; el documento que excluye fallo con fallback requiere contraste con retornos negativos previos, no afirmar contradicción reproducida. En CEC la muestra de layout e ioctl conserva valores en x86-64, pero dos helpers de decodificación SQID reportan desplazamientos de int no representables bajo UBSan aunque las aserciones pasan: el valor observado no acredita semántica definida. No se ejecutó el kernel. En MC la finalización de todos los objetos no equivale necesariamente a solicitud COMPLETE ni despertar de poll; el nuevo estado de finalización manual necesita contrato de proveedor. Contadores diagnósticos no son garantía de balance. En DVB migrar el lock a VB2 no libera por sí mismo el segundo mutex; la limitación queda explícita, no se ha reproducido bloqueo. En RC transferir inicialización raw a allocation exige probar precondiciones y lifetime en llamantes; en LIRC la ampliación del límite acumulado de write no garantiza emisión real. Agotamiento literal de rutas de documentación media no equivale a cobertura semántica de proveedores. Mantener L068-A–Q/T, sin adjudicación de competencias.

**Previsión de planificación:** 290/514 rutas literales, residual 224; diez publicaciones, 165 primeras referencias, 145 entradas (16,5/14,5 por lote). 14 adicionales, horizonte literal 82; ventanas 5/15 9 y 19 adicionales (77 y 87), no intervalo estadístico ni fecha.

**Estado:** estático focalizado y microensayos CEC; siguiente 069. T-015 sigue bloqueada hasta cierre explícito de T-002 y antes de revisión humana; PD-001 tras revisión humana, T-001/GCC-R01 y semilla intactos.

### NA-0149 — T-002: lote 069, descubrimiento, autoridad y respuesta del firmware

**Fecha:** 01-01-2027. **Origen:** contraste del [lote 069](../kernel/superficies-expuestas/linux-7.3.10/revision-semantica/lote-069.json) y persistencia incremental. Trece entradas focalizadas; 29 rutas, 53 instancias, 23 inventarios; 384 incertidumbres anteriores conservadas, catorce nuevas. CI del corte anterior exitosas.

**Inferencia I (no mandato del autor):** el descubrimiento de capacidades no equivale a autorización por scope, que tampoco equivale a permiso específico de operación. La mediación DMA obliga a distinguir buffers de usuario, kernel y dispositivo y a verificar copyout en fallo parcial o error de firmware; no hay incidencia reproducida ni conclusión de aislamiento. La respuesta semántica del firmware debe distinguirse del éxito de ioctl. La conservación de layout y core genérico no demuestra equivalencia de runtime. La nueva abstracción Rust explicita obligaciones de vida y FFI; no acredita seguridad ni cambia por sí misma la ABI externa; no iniciar debate C/Rust de arranque diferido. Mantener L069-A–M/T y HSI/llamantes pendientes, sin adjudicación de competencias.

**Previsión de planificación:** 296/514 rutas literales, residual 218; diez publicaciones, 167 primeras referencias, 144 entradas (16,7/14,4 por lote). 14 adicionales, horizonte literal 83; ventanas 5/15 8 y 19 adicionales (77 y 88), no intervalo estadístico ni fecha.

**Estado:** estático focalizado y microensayo de layout FWCTL; siguiente 070. T-015 sigue bloqueada hasta cierre explícito de T-002 y antes de revisión humana; PD-001 tras revisión humana, T-001/GCC-R01 y semilla intactos.

### NA-0150 — T-002: lote 070, contrato publicado, implementación y semántica observada

**Fecha:** 01-01-2027. **Origen:** contraste del [lote 070](../kernel/superficies-expuestas/linux-7.3.10/revision-semantica/lote-070.json) y persistencia incremental. Doce entradas focalizadas; 14 rutas, 26 instancias y 14 directorios; 398 incertidumbres anteriores conservadas, trece nuevas. CI del corte anterior exitosas.

**Inferencia I (no mandato del autor):** el tamaño y alineación de un tipo C no agotan los requisitos de registro ABI; RSEQ exige diferenciar tamaño activo, alineación de asignación, inscripción, activación y concesión de turno. El documento NTSYNC corregido muestra que una modificación del manual puede restituir concordancia con una UAPI que nunca cambió entre extremos. La polaridad de PR_SPEC_ENABLE depende del selector; un estado de bandera o un retorno de éxito no demuestra mitigación física. Las discrepancias de texto y los recorridos no contrastados quedan pendientes, no se imputan capacidades ni competencias, ni se afirma fallo reproducido.

**Previsión de planificación:** 299/514 rutas literales, residual 215; diez publicaciones, 161 primeras referencias, 142 entradas (16,1/14,2 por lote). 14 adicionales, horizonte literal 84; ventanas 5/15 10 y 18 adicionales (80 y 88), no intervalo estadístico ni fecha.

**Estado:** estático focalizado y microensayo de layout RSEQ/NTSYNC; siguiente 071. T-015 sigue bloqueada hasta cierre explícito de T-002 y antes de revisión humana; PD-001 tras revisión humana, T-001/GCC-R01 y semilla intactos.

### NA-0151 — T-002: lote 071, recepción, autoridad y alcance material

**Fecha:** 01-01-2027. **Origen:** contraste del [lote 071](../kernel/superficies-expuestas/linux-7.3.10/revision-semantica/lote-071.json) y persistencia incremental. Catorce entradas focalizadas; 23 rutas, 42 instancias y 20 directorios; 411 incertidumbres anteriores conservadas, quince nuevas. CI del corte anterior exitosas.

**Inferencia I (no mandato del autor):** el tamaño recomendado para recibir mensajes no es un límite absoluto de asignación ni garantía de entrega; distinguir declaración, asignación, truncamiento y efecto. Netlink administrativo exige separar autoridad admitida por el despachador, namespace de encaminamiento y alcance material de operación; un error tardío puede no revertir efectos previos. Una nueva documentación de ABI (DRC) no implica nueva interfaz. Las incertidumbres quedan pendientes sin atribuir competencias ni afirmar fallos reproducidos.

**Previsión de planificación:** 304/514 rutas literales, residual 210; diez publicaciones, 160 primeras referencias, 143 entradas (16/14,3 por lote). 14 adicionales, horizonte literal 85; ventanas 5/15 18 adicionales (89), no intervalo estadístico ni fecha.

**Estado:** estático focalizado; siguiente 072. T-015 sigue bloqueada hasta cierre explícito de T-002 y antes de revisión humana; PD-001 tras revisión humana, T-001/GCC-R01 y semilla intactos.

### NA-0152 — T-002: lote 072, exposición, formato y autoridad de una interfaz

**Fecha:** 01-01-2027. **Origen:** contraste del [lote 072](../kernel/superficies-expuestas/linux-7.3.10/revision-semantica/lote-072.json) y persistencia incremental. Catorce entradas focalizadas; 25 pares, 50 instancias y 20 directorios; 426 incertidumbres anteriores conservadas, quince nuevas. CI del corte anterior exitosas.

**Inferencia I (no mandato del autor):** un valor de protocolo conservado bajo declaración interna no conserva necesariamente su macro pública de C; layout idéntico no acredita identidad de implementación. La etiqueta de integridad de filehandle no autentica por sí sola el sujeto ni constituye cifrado. Los atributos sysfs deben separar detección de capacidad, configuración, medida y efecto, y la declaración textual de un atributo no sustituye su registro efectivo, como muestra inject_timeout_type/inject_lock_timeout. Los mecanismos de prioridad y diagnóstico no son garantías de plazo ni concesiones generales de competencias. Conservar incertidumbres sin afirmar fallos reproducidos.

**Previsión de planificación:** 310/514 rutas literales, residual 204; diez publicaciones, 164 primeras referencias, 145 entradas (16,4/14,5 por lote). 13 adicionales, horizonte literal 85; ventanas 5/15 30 y 17 adicionales (102 y 89), no intervalo estadístico ni fecha.

**Estado:** estático focalizado y microensayo de layout; siguiente 073. T-015 sigue bloqueada hasta cierre explícito de T-002 y antes de revisión humana; PD-001 tras revisión humana, T-001/GCC-R01 y semilla intactos.

### NA-0153 — T-002: lote 073, evidencia de exposición y control de dispositivos

**Fecha:** 01-01-2027. **Origen:** contraste del [lote 073](../kernel/superficies-expuestas/linux-7.3.10/revision-semantica/lote-073.json) y persistencia incremental. Dieciséis entradas focalizadas; 31 pares y dos incorporaciones, 64 instancias y 24 directorios; 441 incertidumbres anteriores conservadas, diecisiete nuevas. CI del corte anterior exitosas.

**Inferencia I (no mandato del autor):** un atributo administrativo publicado no acredita una garantía física; una cabecera que declara vectores no acredita aceptación por el proveedor (BSG); una consulta de soporte ausente no demuestra ausencia de operación (CCISS). Una dirección de ioctl declarada no agota el contrato de transferencia (OPAL SUM), y una cifra de diagnóstico escribible no es evidencia inmutable (NVMe). Un campo de generación de reserva puede diferir en ausencia de reserva según proveedor. Mantener separación entre contrato genérico, implementación, autoridad, efecto, resultado y evidencia. Conservar discrepancias de comentario UFS y pendientes, sin afirmar fallos reproducidos.

**Previsión de planificación:** 320/514 rutas literales, residual 194; diez publicaciones, 169 primeras referencias y 146 entradas (16,9/14,6 por lote). 12 adicionales, horizonte literal 85; ventanas 5/15 33 y 15 adicionales (106 y 88), no intervalo estadístico ni fecha.

**Estado:** estático focalizado y microensayo de layout; siguiente 074. T-015 sigue bloqueada hasta cierre explícito de T-002 y antes de revisión humana; PD-001 tras revisión humana, T-001/GCC-R01 y semilla intactos.

### NA-0154 — T-002: lote 074, estabilidad de identificador frente a estabilidad de contrato

**Fecha:** 02-01-2027. **Origen:** contraste del [lote 074](../kernel/superficies-expuestas/linux-7.3.10/revision-semantica/lote-074.json) y persistencia incremental. Catorce entradas focalizadas; 27 pares y 11 rutas unilaterales (reubicaciones incluidas), 65 instancias y 30 directorios; 458 incertidumbres anteriores conservadas, quince nuevas. CI del corte anterior exitosas.

**Inferencia I (no mandato del autor):** un cambio de ubicación a UAPI hace explícita la superficie sin demostrar creación de contrato nuevo; conservar números no equivale a conservar flags/política. El padding constituye reserva contractual, no espacio libre sin consecuencias: MD usa bytes reservados para LBS y un lector antiguo rechaza padding no cero; UBI interpreta el antiguo padding al adjuntar dispositivo. Preservar compatibilidad de tamaño no es garantizar compatibilidad de contenido/efecto. Notificación sustituible no es histórico confiable; DAX prueba que el estado de grupo no prueba cada miembro ni el éxito de rollback; CXL obliga a distinguir retirada de objeto software de reset físico y a cotejar las precondiciones de locked. Registrar discrepancias sin afirmar fallos reproducidos.

**Previsión de planificación:** 328/514 rutas literales, residual 186; diez publicaciones, 169 primeras referencias y 145 entradas (16,9/14,5 por lote). 12 adicionales, horizonte literal 86; ventanas 5/15 30 y 15 adicionales (104 y 89), no intervalo estadístico ni fecha.

**Estado:** estático focalizado, comparación de identificadores y microensayo de layout; siguiente 075. T-015 sigue bloqueada hasta cierre explícito de T-002 y antes de revisión humana; PD-001 tras revisión humana, T-001/GCC-R01 y semilla intactos.

### NA-0155 — T-002: lote 075, capacidad declarada frente a evidencia física

**Fecha:** 02-01-2027. **Origen:** contraste del [lote 075](../kernel/superficies-expuestas/linux-7.3.10/revision-semantica/lote-075.json) y persistencia incremental. Quince entradas focalizadas; 31 pares y 17 rutas unilaterales, 79 instancias y 34 directorios; 473 incertidumbres anteriores conservadas, dieciséis nuevas. CI del corte anterior exitosas.

**Inferencia I (no mandato del autor):** el tamaño codificado en ioctl no acredita tamaño de su transferencia semántica; distinguir negociación de longitud, estructura y copia indirecta. Capacidad declarada, perfil, modelo de consumo, telemetría, estado y garantía física son evidencias distintas. La limpieza de indicadores CPPC no es regulación; lista housekeeping no prueba aislamiento temporal. Watchdog RT9756 redondea petición y puede quedar parcial si falla escritura; hibernación tiene discrepancia estática de conversión de tipo. PMF muestra incidencia reproducida en expansión de macro pública sin afirmar fallo del kernel. APML/HSMP exigen distinguir autoridad de acceso y seguridad de actuación, sin inferir compatibilidad de firmware. No asignar competencias sin revisar contratos y dependencias.

**Previsión de planificación:** 339/514 rutas literales, residual 175; diez publicaciones, 151 primeras referencias y 146 entradas (15,1/14,6 por lote). 12 adicionales, horizonte literal 87; ventanas 5/15 22 y 14 adicionales (97 y 89), no intervalo estadístico ni fecha.

**Estado:** estático focalizado y microensayos C de cabeceras, no runtime. Siguiente 076. T-015 sigue bloqueada hasta cierre explícito de T-002 y antes de revisión humana; PD-001 tras revisión humana, T-001/GCC-R01 y semilla intactos.

### NA-0156 — T-002: lote 076, descubrimiento y realización de un contrato

**Fecha:** 02-01-2027. **Origen:** contraste del [lote 076](../kernel/superficies-expuestas/linux-7.3.10/revision-semantica/lote-076.json) y persistencia incremental. Dieciséis entradas focalizadas; 48 pares y dos rutas unilaterales, 98 instancias y 44 directorios; 489 incertidumbres anteriores conservadas, diecisiete nuevas. CI del corte anterior exitosas.

**Inferencia I (no mandato del autor):** el descubrimiento de una opción no prueba autorización ni ejecución: reboot-mode lista argumentos, no necesariamente magic útil ni resultado de escritura. Instancia de prioridad Type-C y selección efectiva son distintas; declaración de capacidad PDO no prueba contrato de potencia activo. Alias VFS proxy no es nuevo endpoint hardware. Distinguir compatibilidad de fuente y binaria en CDC; se reprodujo incidencia nominal sin ejecutar kernel. Modelo de longitud y refcount requieren verificación de proveedor. FPDT bruto, geometría RSU reportada y cadena SoC son evidencia con autoridad limitada, no identidad inmutable ni autenticidad. No asignar competencias sin revisar contratos y dependencias.

**Previsión de planificación:** 353/514 rutas literales, residual 161; diez publicaciones, 110 primeras referencias y 146 entradas (11/14,6 por lote). 15 adicionales, horizonte literal 91; ventanas 5/15 17 y 12 adicionales (93 y 88), no intervalo estadístico ni fecha.

**Estado:** estático focalizado y microensayos C de cabeceras y longitud modelada, no runtime. Siguiente 077. T-015 sigue bloqueada hasta cierre explícito de T-002 y antes de revisión humana; PD-001 tras revisión humana, T-001/GCC-R01 y semilla intactos.

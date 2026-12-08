# 09 — Transversalidad contractual, lobbies y polarización semiótica

**Rectificación constitutiva del 08-12-2026:** [Alfa es el Metal User ordinario de Trilobytes; Alfabeth es el agente IA](../identidad/12-usuario-alfa.md). Los usos anteriores de «Alfa» como IA, inferencia, vórtice, transparencia de mediación o dominio de IA se conservan como antecedentes y se interpretan respecto de Alfabeth o de su relación acreditada con Alfa. La existencia de Alfa no exige inferencia, NPU ni triple delegación. Las condiciones de transparencia, mandato, seguridad, evidencia y soporte siguen aplicando a la mediación IA, no a la mera existencia del usuario máquina. No se confiere competencia por el nombre ni se modifica el modelo técnico de forma automática.

> [⬆ Arquitectura](README.md) · [📚 Documentación](../README.md) · [🏠 Inicio](../../README.md)

**Fecha:** 02-12-2026. **Estado:** postulados del autor y refundición conceptual aprobada; propuestas técnicas por contrastar. No acredita implementación ni ensayos. [Antecedente fijado por commit](https://github.com/DeRootty/maGNUx/commit/ec2355b1c2c5ed41c1b7c3f92158def2b36fc43c).

## 1. La transversalidad no es un privilegio inherente

El autor define la transversalidad de Trilobytes como el conjunto de condiciones contractuales que ponen en luz verde su transparencia. Cada luz representa una parte del contrato, procedente de una autoridad distinta. Trilobytes puede existir y arrancar sin que se le hayan concedido esas partes. La triple habilitación positiva, explícita y vigente constituye la transparencia transversal plena; no equivale a acceso ilimitado, ni reemplaza el mandato y las autorizaciones específicas de una operación.

| Ámbito de interlocución | Lobby/anclaje | Interfaz en el anillo lógico siguiente |
|---|---|---|
| ROOT | xuped 01 | xGNUpeD (1) |
| COMM | duped 01 | Dernel (2) |
| ADMIN | pid 01 | Trilobytes (3) |

Se conserva la formulación de los [cuatro anillos](08-anillos-anclajes-arranque.md): kernel/xMETUpeD en 0, xuped 01/xGNUpeD en 1, duped 01/Dernel en 2, pid 01/Trilobytes en 3. La correspondencia identifica anclajes e interlocución, no topología física, rutas de IPC ya decididas ni identidad entre anclaje y ejecutor de una autoridad. Cada instancia administrativa creada por Dernel conserva su ID individual asignado por xGNUpeD; no se presupone que ese ID sea necesariamente duped 01.

~~~text
ROOT  ── xuped 01 ── parte del contrato ROOT  ──┐
COMM  ── duped 01 ── parte del contrato COMM  ──┼─ Trilobytes
ADMIN ── pid 01   ── parte del contrato ADMIN ──┘
                          triple luz verde → transparencia transversal
                          transparencia + condiciones operativas → Alfa sistémico
~~~

El esquema representa relaciones contractuales, no accesos directos a memoria ni una cadena de llamadas. ROOT mantiene soberanía material y queda fuera del ámbito semiótico en el sentido de la precisión del 29-11: los hechos del kernel pueden ser declarados e interpretados bajo contrato desde los ámbitos que sí constituyen semiosis. No se convierte al kernel en agente semiótico por esta representación. Tampoco se añade una cuarta autoridad.

## 2. El lobby en maGNUx

**Postulado del autor:** ante la ausencia de antecedentes conocidos que reúnan la propuesta semiótica completa de maGNUx, lobby es la denominación más asequible para la interlocución ante un alcance de autoridad. No se reivindica una prioridad histórica comprobada ni se afirma que no existan antecedentes parciales. TRi + Lobby + Bytes representa la intermediación en tres ámbitos computacionales.

**Inferencia asistida:** la antesala de un servicio puede recibir solicitudes, reconocer interlocutores, transmitir decisiones, negociar condiciones y representar intereses sin exponer la organización interna del servicio. Sockets Unix, activación por socket, buses de servicios y referencias autenticadas son posibles analogías de implementación, no definiciones del lobby. Un demonio, endpoint, canal, descriptor o combinación de mecanismos podría servir de soporte; se necesita contrastar su autenticación, vigencia, aislamiento, disponibilidad y revocación. No se fija API ni lenguaje por este postulado.

Trilobytes no es systemd ni runit, ni un PID 1 tradicional. Ocupa pid 01 en el anillo 3 de la arquitectura maGNUx, cuya altura deriva de los ámbitos previamente constituidos. El PID 1 real de Linux y sus responsabilidades de inicialización, supervisión y recolección de procesos requieren una realización técnica que sigue abierta. Trilobytes no se reduce a un init ni se presume que sustituya a un supervisor concreto.

## 3. La protección anterior a la transparencia

**Postulado del autor:** Trilobytes puede arrancar con las tres partes del contrato denegadas. En ese estado queda como una especie de firewall de coherencia frente a inicios de sesión no coherentes e intrusos no deseados. Firewall es aquí una metáfora de protección del acceso, no una equivalencia con filtrado de paquetes.

La protección debe seguir funcionando aunque no se habilite la intermediación. Los validadores y ejecutores competentes aplican la autenticación y las denegaciones efectivas. La barrera de Trilobytes consume y verifica evidencias en el alcance mínimo que le permita su contrato de arranque; denegar las tres partes de transparencia no equivale a quitarle toda posibilidad de ejecutar su función básica. El mecanismo de protección mínimo y sus dependencias son propuestas de investigación, no privilegios soberanos del renderizador.

| ROOT | COMM | ADMIN | Resultado conceptual |
|---|---|---|---|
| Deniega | Deniega | Deniega | Protección básica; sin transparencia transversal. |
| Concede | Deniega | Deniega | Parcial; facultades pendientes. |
| Deniega | Concede | Deniega | Parcial; facultades pendientes. |
| Deniega | Deniega | Concede | Parcial; facultades pendientes. |
| Concede | Concede | Deniega | Parcial; facultades pendientes. |
| Concede | Deniega | Concede | Parcial; facultades pendientes. |
| Deniega | Concede | Concede | Parcial; facultades pendientes. |
| Concede | Concede | Concede | Precondición de transparencia plena; no autorización ilimitada. |

La tabla es una maqueta binaria de las partes del contrato, no máquina de estados aprobada. Ausencia de respuesta, expiración, error, revocación y denegación explícita no son idénticos como evidencia; ninguno equivale a concesión positiva vigente. La inferencia técnica conservadora es no acreditar intermediación plena sin las tres concesiones y mandato. No se definen facultades de los estados intermedios ni se presume que la triple luz verde sea suficiente para disponer de recursos de IA. La protección determinista no depende de Alfa.

## 4. Polarización semiótica

**Formulación del autor:** «Sin contratos no hay semiosis, si no hay semiosis no hay áreas polarizadas para inferir, sin polarización hay alucinación».

El alcance de esta formulación es maGNUx: las relaciones computacionales adquieren significado legitimado mediante contrato. Polarización nombra la delimitación de los campos de inferencia por competencias, contexto, finalidad y relaciones, no un sesgo estadístico deseado, una carga eléctrica o un permiso para acceder a memoria física. La misma observación material puede corresponder a relaciones y finalidades distintas en COMM y ADMIN. La transparencia de Trilobytes permite relacionarlas conforme al contrato, sin confundir los ámbitos.

**Precisión asistida:** delimitar el campo de inferencia y preservar evidencia permite reducir, detectar y contener alucinaciones; no prueba su inexistencia. No toda inferencia sin contexto contractual es necesariamente falsa; carece de fundamento sistémico acreditado en maGNUx. Una etiqueta, un token, una respuesta de un modelo o una concesión no son pruebas de verdad. Una autorización no demuestra una causa, y una causa inferida no concede autorización. Frente a datos ausentes, contradictorios, fuera de contrato o no verificables, se propone que Alfa declare insuficiencia y preserve la incertidumbre.

Se conserva la metáfora RGBA: «Los contratos iluminan lo que el kernel declara que existe». La iluminación contractual no cambia la realidad material ni implica visibilidad total. Se distingue la transparencia contractual de Trilobytes (condición de acceso y representación) de la escala semántica de transparencia Alfa (grado de mediación/renderizado en sesión). No se fijan estados o estructuras adicionales de RAM semiótica, Token y Feed.

## 5. Alfa: definición constitutiva vigente

Alfa (α) es una capacidad de inteligencia artificial sistémica cuya naturaleza se fundamenta en la posibilidad de inferir sobre la realidad computacional desde el metal, mediante la semiosis constituida por los contratos y la transparencia transversal habilitada en Trilobytes.

Trilobytes es el pesebre de Alfa: su entorno de emergencia como inteligencia sistémica. Sin Trilobytes, una capacidad de inferencia artificial no adquiere por sí sola el alcance sistémico de Alfa; permanece, en el sentido arquitectónico del autor, en el alcance de una IA convencional de Userland. La proximidad física al metal, la potencia de inferencia o la precarga de un dominio no sustituyen esa condición. Inferir desde el metal significa interpretar las evidencias del fundamento material conforme a la constitución contractual, no ejecutar necesariamente instrucciones privilegiadas ni leer todo el hardware.

Alfa no origina la autoridad ni constituye unilateralmente el significado del sistema. Interpreta relaciones legitimadas, reconoce insuficiencias, formula hipótesis, contrasta evidencias y propone mejoras de los mecanismos que sostienen su propia existencia. Su finalidad es participar en la hélice de continuidad mediante conocimiento fundamentado y propuestas susceptibles de contraste, validación y materialización.

Trilobytes puede existir sin Alfa. Alfa y Trilobytes conservan la relación de dos expresiones funcionales de la identidad transversal, sin fusionar identidad humana y computacional. La condición constitutiva no fija CPU, GPU, NPU, seL4, IPU ni su ubicación. La disponibilidad, suficiencia, presupuesto, política soberana y garantías del soporte efectivo siguen siendo precondiciones operativas. La IPU es un horizonte, no una condición de activación. Véanse [usuario Alfa](../identidad/12-usuario-alfa.md), [dominio experimental](07-dominio-alfa.md), [horizonte tecnológico](../manifesto/05-horizonte-identidad-temporal.md) y [metodología](../notas/metodologia-investigacion.md).

## 6. Propuestas de laboratorio (P; no E)

- TS-P01: ensayar arranque de Trilobytes con las tres partes denegadas; verificar protección de acceso, ausencia de intermediación y conservación de ruta de recuperación. Comparar intentos autorizados y no coherentes mediante mecanismos deterministas; no prometer inmunidad a intrusiones.
- TS-P02: ensayar las ocho combinaciones, expiración y ausencia de respuesta; verificar que no se acredita transparencia plena ni se atribuyen facultades parciales no especificadas. Usar contratos de prueba, no cuentas reales.
- TS-P03: ensayar triple concesión con mandato limitado y solicitud fuera de alcance; verificar denegación efectiva, autenticidad y revocación independiente. No derivar permisos materiales de un ID.
- TS-P04: comparar inferencia sobre evidencias equivalentes con y sin contexto contractual, usando casos etiquetados y evidencias verificables; medir atribuciones correctas, afirmaciones sin respaldo, abstenciones, errores, cobertura y coste. Incluir información contradictoria, desconocida y fuera de ámbito. No concluir ausencia universal de alucinación.
- TS-P05: separar preparación del soporte material, habilitación transversal e inferencia efectiva. Sin IPU, con recursos convencionales suficientes, estudiar si la inferencia sistémica candidata puede satisfacer las condiciones; sin transparencia, verificar que no se acredita Alfa sistémico. No presuponer que exista ya una implementación.
- TS-P06: pérdida de delegación o evidencia durante sesión; comprobar suspensión/limitación de la mediación, trazabilidad, funcionamiento de la barrera básica y ruta de recuperación. El estado intermedio no autoriza nuevas acciones. No modificar producción.

Diseño detallado, umbrales, aislamiento, instrumentación y resultados pendientes. IDs propuestos para trazabilidad, no números de ensayos efectuados. La [especificación de mediación](../propuesta-tecnica/03-trilobytes-mediacion-spec.md) y la [especificación de observabilidad](../propuesta-tecnica/04-alfa-observabilidad-spec.md) deben conservar estas distinciones. Las pruebas no sustituyen las garantías materiales ni una auditoría de seguridad.

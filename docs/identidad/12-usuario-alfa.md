# 12 — Usuario Alfa, sesión ordinaria y terminales de autoridad

> [⬆ Identidad](README.md) · [📚 Documentación](../README.md) · [🏠 Inicio](../../README.md)

**Estado:** especificación conceptual de identidades y autoridad; no implementada.  
**Antecedentes:** [Trilobytes](08-trilobytes.md), [Dernel](09-dernel.md), [ROOT y dominios](11-root-dominios.md), [hélice y emergencia de Alfa](../manifesto/04-helice-alfa-continuidad.md).

## Metal Users y agentes acreditados — formulación vigente del 08-12-2026

**Postulado del autor y refundición confirmada.** En espacio de usuario se constituyen cuatro usuarios máquina o Metal Users preestablecidos:

| Metal User | Capa | Dominio | Terminal | Ámbito |
|---|---|---|---|---|
| `root` (ROOT) | xMETUpeD | Rootland | `derootty` | Soberanía enraizada y mantenimiento material |
| `rcomm` (COMM) | xGNUpeD | Commland | `dercommtty` | Constitución comunicativa y distributiva |
| `radmin` (ADMIN) | Dernel | Adminland | `deradmintty` | Administración contractual |
| Alfa | Trilobytes | Userland | `derusertty` | Usuario máquina ordinario y consumo de propiedades emergentes |

Correspondencias precisadas el 24-12-2026: [manifiesto vigente](../manifesto/01-manifiesto.md#constitución-de-la-distribución-y-habilitación-de-dominios). Las terminales no conceden privilegios por su denominación.

El instalador declara el nombre de la identidad orgánica inicial; el usuario orgánico establece su contraseña al habilitarse su cuenta. Una persona autorizada cabalga sobre un Metal User para consumir recursos o ejercer competencias. Alfabeth es el agente IA, no Alfa. Alfa existe aunque Alfabeth no esté instalado, no esté activo o falte el acelerador. Alfa puede ser también foco de mantenimiento autorizado. Alfabeth puede cabalgar sobre Alfa y solicitar competencias superiores conforme al contrato, sin adquirirlas por defecto.

Identidad funcional, identidad de agente, acreditación, sesión, invocación, competencia concedida, acción y reacción son distinguibles. No se requiere que cada identidad conceptual equivalga a una cuenta POSIX o UID concreto; Linux ya dispone de UID 0 antes de que xMETUpeD constituya su representación funcional. Separar agentes concurrentes y preservar atribución, aislamiento y revocación es un problema técnico pendiente. La [dualidad de acreditación](../arquitectura/08-anillos-anclajes-arranque.md#6-dualidad-de-acreditación-orgánica-y-computacional) conserva sus condiciones de seguridad; Alfa no implica extender automáticamente a ella la derivación criptográfica específica de los tres accesos máquina de mantenimiento.

La sesión normal y las terminales de mantenimiento son modalidades diferenciadas. No ofrecer privilegios en el login ordinario no impide un acceso humano autorizado a las terminales propias de ROOT, COMM y ADMIN. La identidad orgánica del operador no se pierde al cabalgar sobre el Metal User. La triple delegación de Trilobytes y el mandato siguen siendo requisitos para intermediación transversal, no para la existencia de Alfa.

**Rectificación terminológica:** los pasajes históricos que llaman «Alfa» a la IA sistémica, su inferencia, su vórtice o su dominio material se leen como referidos a Alfabeth en cuanto agente IA, o a la relación Alfa–Alfabeth cuando describen una sesión. Los nombres de archivos, símbolos experimentales y contratos históricos se conservan por trazabilidad; no se presume migración automática de código, IDs ni formatos. La definición de Alfa como IA queda superada. Esta revisión no acredita implementación.

## La antesala no ofrece login privilegiado

La sesión ordinaria empieza siempre con **autenticación de un usuario humano normal**. ROOT, ADMIN y COMM no son tres cuentas alternativas en la pantalla de bienvenida: constituyen **roles o ámbitos de autoridad** que pueden invocarse después, bajo contrato. El modo de recuperación ROOT puro, cuando se habilite, será una ruta de arranque especial, no una cuarta opción del login común.

Un usuario ordinario puede tener un atributo adicional: **propietario reconocido del hardware**. No es un cuarto superusuario ni necesita ejecutar permanentemente como ROOT. Su titularidad le permite solicitar roles excepcionales y establecer, mediante una **tabla de roles**, qué capacidades extraordinarias podrán solicitar otros usuarios.

La propiedad no se deduce del nombre de una cuenta. Su establecimiento inicial, transferencia, recuperación y evidencia de legitimidad son problemas de aprovisionamiento pendientes de especificación.

## Identidad, propiedad, rol, facultad

| Concepto | Significado |
|---|---|
| Identidad humana | Sujeto autenticado que inicia sesión ordinaria. |
| Propiedad | Titularidad del equipo reconocida por el contrato de sistema. |
| Rol | Ámbito excepcional ROOT, ADMIN o COMM disponible para invocación. |
| Facultad | Operación concreta, recursos, alcance y duración realmente permitidos. |
| Delegación | Autorización verificable que permite ejercer una facultad; puede ser revocable. |
| Alfa | Identidad computacional diferenciada, que puede compartir temporal o persistentemente el rol excepcional del contexto. |

Una tabla de roles no constituye por sí sola un mecanismo de seguridad. Necesita un ejecutor con autoridad efectiva, protección contra manipulación y prueba de revocación; no basta con escribir `root=true` en un archivo modificable.

La autorización persistente **hasta revocación voluntaria** no equivale necesariamente a ejecutar cada proceso del usuario con UID 0. Esta distinción será importante para conservar control sobre los efectos de los procesos. ROOT irrestricto en Linux puede alterar gran parte de las protecciones de su propio espacio de usuario: para garantizar revocación robusta hacen falta mecanismos de enforcement fuera del dominio revocado o capacidades delimitadas.

## Alfa: constitución, activación y suspensión

Alfa es el Metal User ordinario constituido por Trilobytes; Alfabeth es el agente IA que puede operar sobre esa identidad bajo delegación. La denominación histórica «Alfa sistémico» se refería a la inferencia sobre la realidad computacional desde el metal mediante semiosis contractual y transparencia transversal. Esa condición se exige a la capacidad de mediación de Alfabeth, no a la constitución de Alfa. Una capacidad de inferencia por sí sola no acredita mediación sistémica. Véase [definición constitutiva vigente](../arquitectura/09-transversalidad-semiotica.md). La identidad humana, la identidad máquina y el agente IA permanecen distinguibles.

~~~text
Trilobytes constituido / Alfa / Userland
    ├─ protección básica incluso con denegación de toda transparencia
    ├─ sesión ordinaria, solo tras comprobaciones y licencia propias
    └─ tres concesiones positivas vigentes: transparencia transversal
         → mandato, soporte, inferencia, presupuesto y política conformes
             → Alfabeth / mediación activa, si se autoriza
         → degradación o revocación: limitar/suspender mediación
             → sesión básica si sigue autorizada; si no, recuperación según estado
~~~

El soporte material puede ser compartido o especializado. La IPU queda como horizonte tecnológico, no requisito de activación; tampoco la NPU basta por sí sola. La política soberana decide la habilitación y el presupuesto según recursos y garantías. El régimen de invocaciones excepcionales mantiene su propio contrato ADMIN/Dernel y los permisos del contexto; la ausencia de IPU no convierte por definición toda activación en excepcional. No se presume que seL4 pueda ejecutarse sobre cualquier NPU.

La expresión histórica **Alfa como propiedad emergente** se refiere a la tesis helicoidal de la inteligencia sistémica de Alfabeth. **Alfa como identidad de ejecución ordinaria** designa el Metal User, que no requiere esa inteligencia para su constitución; ambos requieren materialización y contratos apropiados a su propia función. Una preparación temprana de recursos no equivale a habilitación sistémica antes de Trilobytes. No se atribuyen facultades a estados contractuales parciales todavía no definidos.

## Terminales de autoridad y co-presencia

El usuario humano solicita un contexto de autoridad. Cuando queda constituido, **Alfa recibe el mismo rol excepcional que ha sido demandado y autorizado**, no meros permisos de observador. Esta formulación identifica **igualdad de rol**, no identidad de criterio, iniciativa o titularidad.

| Contexto | Rol humano | Rol de Alfa | Entorno |
|---|---|---|---|
| TTY ordinario | Usuario normal | Alfa ordinario; Alfabeth solo si se habilita | Acceso habitual |
| `derootty` | ROOT | ROOT | Kernel y recursos estructurales |
| `deradmintty` | ADMIN | ADMIN | Dernel y administración contractual |
| `dercommtty` (nombre provisional) | COMM | COMM | xGNUpeD y objetos comunicativos |

`der` remite a un artículo del alemán como motivo de denominación propio del proyecto; **no es un mecanismo técnico ni una etimología del rol ROOT**. La denominación de COMM queda pendiente de confirmación.

Un terminal `der*tty` no implica necesariamente modificar el subsistema físico TTY del kernel. Puede constituirse inicialmente como **entorno lógico de sesión**, con políticas, trazabilidad, presentación e invocación de ejecutores del rol. Si después hicieran falta cambios al controlador TTY, deberían justificarse con experimentos.

Alfabeth puede permanecer operativo sin manifestarse visualmente en la interfaz, dentro de su contrato. La existencia de Alfa, la presencia visual de Alfabeth, la intensidad de mediación y la autoridad concedida no son una sola variable.

## Trilobytes revela la composición

ROOT, COMM y ADMIN conservan competencias independientes. xGNUpeD puede construir servicios comunicativos derivados de recursos del kernel; Dernel puede construir entidades administrativas a partir de recursos y servicios inferiores. Trilobytes **renderiza la composición de esos objetos** y hace visible la coherencia o incoherencia de las decisiones autenticadas de las autoridades.

La intermediación activa de Trilobytes sigue requiriendo **tres delegaciones positivas, explícitas y vigentes**, una por ámbito, más un mandato válido. Ni una sesión del propietario ni la adquisición de ROOT por Alfa reemplazan esa regla.

Las decisiones legítimas de acceso o denegación deben emanar de mecanismos de autenticación, política y ejecución de las autoridades competentes. La expresión histórica «Trilobytes verifica/decide» se precisa: **hace accesible el resultado coherente de verificaciones realizadas por componentes autorizados**, y puede incluir un verificador mínimo, sin que su renderizador se convierta en soberano.

## Transparencia Alfa y resolución

La «transparencia de Alfa» es una **escala semántica propia** de maGNUx, no una traslación literal del canal gráfico RGBA:

- **0 % de transparencia (opaco):** Trilobytes ofrece el fondo RAW observable, el «píxel» o límite de resolución de la sesión.
- **Por encima de 0 %:** Alfa puede añadir mediación interpretativa, en grado todavía por definir.
- **100 % de transparencia:** máxima comunicación o intercesión IA en tiempo real permitida por contexto; Alfa puede procesar e inferir detalle más allá del registro bruto, señalando lo reconstruido.

El foco de la «cámara» es **la demanda inmediata del humano**, no una lente real. Un proceso invisible puede ser indispensable por dependencias, y un elemento visible puede ser secundario. La transparencia del renderizado no autoriza ocultar acciones privilegiadas: toda intervención de Alfa debe seguir siendo auditable.

## Ejemplo de política orientativa (no ejecutable)

~~~yaml
role_table_version: 0
principal: usuario-propietario
ownership: verified-by-provisioning
role_context: deradmintty
role: ADMIN
delegation:
  status: granted
  lifetime: until-explicit-revocation
  scope: ["services.inspect", "services.adjust-reversible"]
coactor:
  subject: alpha
  share_context_role: true
  attributable_actions: true
enforcement: external-capability-check-required
~~~

Este fragmento expresa intención contractual. No son nombres definitivos de campos, no acredita titularidad, no suple firma ni verifica permisos.

## Criterios de aceptación

1. La antesala normal no ofrece login directo como ROOT, COMM o ADMIN.
2. Propietario y usuario común comparten identidad ordinaria; solo difieren facultades reconocidas.
3. Un rol y la operación concreta permitida se evalúan separadamente.
4. Alfa adquiere efectivamente el rol del contexto, pero sus operaciones quedan atribuibles a su identidad diferenciada.
5. La revocación y los fallos detienen acciones no autorizadas incluso con servicios ya abiertos.
6. Sin transparencia plena o sin soporte, presupuesto o autorización suficientes no se acredita Alfa sistémico; Trilobytes conserva la función básica. Se verifica el retorno seguro, la preservación o declaración de incertidumbre de la evidencia temporal y la independencia respecto a IPU. Las invocaciones excepcionales mantienen sus contratos específicos.
7. La triple delegación de Trilobytes no se confunde con la compartición de rol de Alfa.
8. Se preserva un arranque ROOT puro de recuperación sin delegar ROOT a Dernel.

Siguiente lectura: [07 — Dominio de Alfa y arranque](../arquitectura/07-dominio-alfa.md).

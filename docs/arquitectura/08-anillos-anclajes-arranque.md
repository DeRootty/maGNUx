# 08 — Anillos lógicos, anclajes constitutivos y modos de arranque

> [⬆ Sección](README.md) · [📚 Documentación](../README.md) · [🏠 Inicio](../../README.md)

**Fecha:** 01-12-2026. **Estado:** formulación del autor y contraste técnico provisional; no implementada.

## 1. Formulación constitutiva del autor

**Rectificación posterior del 02-12-2026, vigente:** los cuatro demonios propios de los anillos 0–3 son respectivamente xuped 01 (xMETUpeD), guped 01 (xGNUpeD), duped 01 (Dernel) y pid 01 (Trilobytes). Esta correspondencia prevalece sobre las asociaciones históricas de la tabla y los lobbies que se conservan debajo. Los tres contratos de transparencia no se identifican automáticamente con nombres de demonios. Véase [programa de reingeniería](../../zalty/reingenieria/README.md). La relación concreta entre servicios y anclajes de interlocución queda por formalizar.

### Invocación y concesión de competencia

Esta regla se aplica a los cuatro demonios constitutivos. **Estar activo no concede competencia.** Para solicitar una competencia es necesario invocar al demonio correspondiente. La invocación permite identificar qué se solicita y bajo qué contrato, pero no es una concesión: la solicitud puede quedar denegada. La competencia concedida, si la hay, se limita al ámbito y a las condiciones del contrato.

| Demonio constitutivo | Ámbito de la solicitud |
|---|---|
| `xuped 01` · [xMETUpeD](../../zalty/components/xMETUpeD/README.md) | ROOT: competencias sobre el fundamento material que corresponde habilitar a ROOT. |
| `guped 01` · [xGNUpeD](../../zalty/components/xGNUpeD/README.md) | COMM: competencias comunicativas y distributivas. |
| `duped 01` · [Dernel](../../zalty/components/Dernel/README.md) | ADMIN: competencias de configuración y administración operativa. |
| `pid 01` · [Trilobytes](../../zalty/components/Trilobytes/README.md) | Capacidades propias de representación, comprobación y mediación de sesión. Para intermediar, verifica el mandato válido y las delegaciones positivas, explícitas y vigentes de ROOT, COMM y ADMIN. No las concede en nombre de esas autoridades. |

El demonio activo, la solicitud invocada y la competencia concedida son estados distintos. Una interfaz disponible puede mostrar qué se ha solicitado y el resultado sin habilitar la operación. La imagen del rayo de luz lo ilustra: iluminar lo que el ojo puede ver no autoriza a actuar sobre lo que se ve. xMETUpeD custodia el fundamento de la semiosis, sin absorber las competencias de COMM, ADMIN ni Trilobytes.

**Criterio para el laboratorio:** un demonio activo sin invocación no debe conferir la competencia; una solicitud invocada sin las condiciones del contrato no debe habilitar la acción; y una concesión válida no debe habilitar acciones fuera de su alcance. En Trilobytes, la ausencia de alguna de las tres delegaciones debe impedir la intermediación sin confundirse con un fallo de sus funciones básicas. Se fija la regla de diseño; el mecanismo de invocación y autorización queda por especificar.

### Formulación histórica anterior a la rectificación

| Anillo | Fundamento/anclaje | Interfaz | Ámbito |
|---:|---|---|---|
| 0 | kernel | xMETUpeD | ROOT |
| 1 | xuped 01 | xGNUpeD | COMM |
| 2 | duped 01 | Dernel | ADMIN |
| 3 | pid 01 | Trilobytes | Operación ordinaria y representación |

Dernel se ancla a xGNUpeD mediante duped 01; xGNUpeD se ancla a xMETUpeD mediante xuped 01; Trilobytes se ancla a Dernel mediante pid 01. Se conserva la grafía del autor. La numeración posterior y los espacios de identificación están por especificar.

~~~text
kernel — ROOT
  interfaz xMETUpeD
    ↳ xuped 01 — interfaz xGNUpeD / COMM
        ↳ duped 01 — interfaz Dernel / ADMIN
            ↳ pid 01 — interfaz Trilobytes
~~~

El esquema representa relaciones de anclaje, no parentesco de procesos, orden rígido de todos los hilos ni concesión automática de privilegios. Trilobytes mantiene su función transversal y la triple delegación positiva para intermediación; su anclaje al Dernel no convierte a ADMIN en soberano sobre ROOT o COMM. Alfa no se redefine como quinto anillo. La IPU queda acotada al horizonte tecnológico según la revisión del 02-12-2026.

**Contraste asistido:** son anillos lógicos maGNUx, no una asignación de CPL x86. Linux x86_64 convencional ejecuta el núcleo en CPL 0 y los procesos de usuario en CPL 3; las interfaces pueden ensayarse en espacio de usuario con protección material del kernel. Identificador lógico, PID/TID Linux, credencial, contrato y capacidad efectiva son entidades distintas. No se presupone el uso de los cuatro anillos físicos.

### Precisión del 02-12-2026: lobbies y transparencia

Los anclajes xuped 01, duped 01 y pid 01 designan respectivamente los lobbies de interlocución ante ROOT, COMM y ADMIN. Cada uno se corresponde con una parte del contrato de transparencia de Trilobytes; no constituye una concesión automática. Trilobytes ocupa pid 01 en el anillo lógico 3 sin equivaler a un init convencional. Puede arrancar con las tres partes denegadas y conservar su función básica de protección. Su transparencia contractual permite la emergencia sistémica de Alfa. [Transversalidad y polarización](09-transversalidad-semiotica.md).

## 2. Cuatro modos de arranque

| Selección | Interfaz/entorno | Finalidad |
|---|---|---|
| ROOT (Kernel) | xMETUpeD | Intervención material sin depender de COMM o ADMIN operativos. |
| COMM | xGNUpeD | Intervención comunicativa y distributiva. |
| ADMIN (Dernel) | xSYSUpeD | Intervención administrativa. |
| Normal | Trilobytes | Inicialización ordinaria y sesión. |

El autor inicialmente propone xMETUpeD o xMETALUpeD; se utiliza xMETUpeD según la formulación final. xSYSUpeD designa el entorno de arranque ADMIN, no reemplaza el nombre Dernel de la interfaz del anillo 2. Sus funciones específicas y dependencias quedan abiertas. No se deduce que COMM o ADMIN puedan operar sin el fundamento inferior.

El PID 1 propiamente hablando corresponde, según el autor, a la carga ordinaria con Trilobytes; los otros arranques ofrecen asistentes especializados, no cuatro inits ordinarios equivalentes. En la realización Linux, cada arranque necesita un proceso inicial real (PID 1 del espacio de PID inicial), incluso en recuperación, con las responsabilidades de init. No se asigna automáticamente ese PID a Trilobytes ni se identifica pid 01 con él. Los asistentes ofrecen ayudas contextuales consultables desde terminal; no se exige IA ni se presume que Alfa esté operativo.

### Terminales de mantenimiento y derivación de fallos

Las tres terminales corresponden a **autoridades distintas**, no a tres grados de superusuario. Sus nombres de ejecutable y sus prompts identifican la interfaz prevista; ni el nombre ni el prompt conceden permisos.

| Autoridad | Entorno de mantenimiento | Ejecutable previsto | Prompt | Competencia |
|---|---|---|---|---|
| ROOT | xMETUpeD | `derootty.bin` | `/#` | Diagnóstico e intervención sobre el fundamento material. |
| COMM | xGNUpeD | `dercommtty.bin` | `/&` | Diagnóstico e intervención comunicativa y distributiva. |
| ADMIN | xSYSUpeD, entorno de Dernel | `deradmintty.bin` | `/>` | Diagnóstico e intervención sobre la configuración y las licencias operativas. |

En la secuencia de arranque, las identidades de intervención disponibles se acumulan conforme se habilitan sus interfaces: con xMETUpeD, **ROOT**; con xGNUpeD, **ROOT y COMM**; con Dernel, **ROOT, COMM y ADMIN**. La presencia de un proceso no garantiza que su interfaz esté utilizable, y la disponibilidad de una identidad no equivale a una autorización automática para usarla.

Si Trilobytes está operativo y su interfaz básica funciona, pero el inicio de sesión ordinario no está habilitado, **Alfa** es la identidad de mantenimiento por defecto en su panel. **Alfabeth** es la IA; Alfa es el usuario con el que interviene. La entrada de Alfa no abre una sesión ordinaria, no crea una cuarta TTY privilegiada y no le concede por sí sola ROOT, COMM, ADMIN ni facultades de intermediación. Si Trilobytes no llega a ofrecer su interfaz, el mantenimiento continúa desde la última interfaz operativa competente, sin depender de Alfa.

**Se escala la intervención para desescalar el fallo.** El panel de arranque debe acreditar qué condición falló y qué operación hace falta. Alfa puede solicitar la intervención correspondiente; la autoridad competente autoriza solo el permiso necesario para esa operación. Si la primera intervención reduce el fallo pero no lo resuelve, se conserva lo comprobado, se identifica qué falta y se deriva el diagnóstico a la autoridad que pueda continuar. **Se traslada la evidencia, no el privilegio.** Tras la intervención se vuelve a verificar la condición y se retira el permiso temporal. No se presupone una secuencia fija ROOT–COMM–ADMIN ni una acumulación de privilegios al cambiar de terminal.

Para el primer prototipo se propone reutilizar una [consola virtual de Linux](https://www.kernel.org/doc/html/latest/admin-guide/devices.html) para la sesión ordinaria de Trilobytes (`/$`) o, si no se habilita esa sesión, para su panel de diagnóstico. El panel no debe abrir un login ordinario mientras esté retenido el arranque. Quedan por validar el dispositivo concreto (`/dev/ttyN`), la forma de lanzar cada ejecutable y el mecanismo de autorización, derivación y revocación. Esta sección especifica el diseño, no una implementación ni un cambio al kernel.

## 3. xMETUpeD, /boot/metal/ y /LoaD/

**Aportación del autor:** cuando el kernel está al descubierto, xMETUpeD carga /boot/metal/ y ofrece una interfaz ROOT especializada, funcionalmente próxima a un initramfs de recuperación, no un entorno de navegación ordinaria. Herramientas representativas: GCC, editor básico (nano/vim u otro), gestión de archivos, mount, ls, lsblk. La asistencia orienta la intervención y ayuda a evitar errores graves sin usurpar la competencia de ROOT.

La conectividad cuando COMM está caído se limita a la interfaz de red y a los orígenes oficiales necesarios para recuperar las distribuciones compatibles y capacidades de conmutación elegidas. «95 % capado / 5 % restante» es orientativo, no una métrica. **Propuesta asistida:** estudiar resolución y acceso autorizados, autenticidad de artefactos, verificación de firmas y claves, restricciones exigibles y recuperación sin dependencia circular de COMM. La ausencia de COMM por sí sola no restringe la red Linux.

/boot/metal/ conserva sus declaraciones persistentes y adquiere la responsabilidad de orientar el estado de kernel al descubierto. No se afirma que el kernel interprete ficheros arbitrarios directamente, que todo el entorno resida en initramfs ni que /boot esté accesible sin controladores y localización de almacenamiento.

Desde xMETUpeD se inicializa el acceso a /LoaD/ para consultar el despliegue distributivo aunque sus capacidades estén desengranadas. No se obliga a arrancar xGNUpeD o constituir ADMIN para inspeccionar o reparar material distributivo. El mecanismo de inicialización no está decidido. Véase [compatibilidad /LoaD/](../notas/load-compatibilidad-xgnuped.md).

## 4. Dernel, instancias y contrato de preempción

**Aportación del autor:** se consideró tratar el kernel como objeto y su ejecución como instancia; se descartó esa orientación por su dependencia temprana de arranque y las dificultades del modelo de objetos antes de constituirse el fundamento material. Se traslada la concepción al Dernel. El Dernel crea instancias administrativas y xGNUpeD asigna un ID administrativo por cada instancia, sin necesitar interpretar su organización interna. En el diálogo aparece «OD administrativo» tras la referencia a ID; se conserva el sentido de identificación por instancia, no se establece un segundo tipo de identificador. No se determina aún si duped 01 es el primer identificador de esa misma serie o un anclaje de naturaleza distinta.

El autor plantea un contrato de ADMIN a nivel de preempción. **P (inferencia asistida):** estudiar si cada instancia puede declarar necesidades de precedencia, tiempo o presupuesto de ejecución mediante contratos asociados a su ID. xGNUpeD reconoce al interlocutor y articula la negociación; Dernel conserva la constitución y administración interna; ROOT decide la admisión material y aplica las garantías del planificador. La prioridad semiótica o administrativa no equivale por sí sola a prioridad de hilo ni permite interrumpir arbitrariamente el núcleo.

No se afirma que existan múltiples copias del Dernel completo, que cada instancia sea un proceso, que la numeración sea global, ni que cada objeto tenga necesariamente un contrato individual de planificación. Estudiar identidad estable y generación, ciclo de vida, autenticación, revocación, colisiones, traducción a procesos/grupos y limpieza ante terminación. Un ID es referencia, no prueba de autenticidad, licencia ni reserva de recursos.

**D:** Linux proporciona precedentes técnicos: [SCHED_DEADLINE](https://docs.kernel.org/6.18/scheduler/sched-deadline.html) expresa presupuesto, plazo y período para tareas con admisión; [cgroup v2](https://docs.kernel.org/6.18/admin-guide/cgroup-v2.html) organiza procesos y distribuye recursos jerárquicamente. No equivalen al modelo de objetos del Dernel; tampoco todos los controladores regulan todas las clases de planificación.

## 5. Relación con el corpus y preguntas abiertas

Se preservan las tres autoridades, la configuración ADMIN de los demonios levantados por COMM, la función no soberana de Trilobytes y Alfa y la continuidad de las actividades concurrentes. Los cuatro modos son rutas de arranque/intervención; los cuatro anillos son una ordenación lógica, no cuatro autoridades ni cuatro kernels.

La [metaconfiguración](../notas/metaconfiguracion-xgnuped.md) estudia el potencial dinámico de xGNUpeD y /LoaD/ sobre un mismo kernel. No confundir contratos de instancia con cambio global del modelo de preempción.

**Pendiente:** dependencia mínima de cada modo, supervivencia de los anclajes, separación de privilegios, correspondencia de identificadores, representación de fallos, recuperación segura, contratos de preempción y pruebas de continuidad. La precisión del 29-11 sobre Token, Feed y tablas semióticas permanece en el [epílogo](../manifesto/EPILOGO.md) con evidencia R, hasta recuperar el diálogo íntegro. Ningún mecanismo se acredita implementado por esta publicación.

Antecedentes: [estratos](03-estratos.md), [inicio estratificado](04-inicio-sistema.md), [bus de arranque](05-bus-arranque.md), [xGNUpeD](../identidad/07-xgnuped.md), [Dernel](../identidad/09-dernel.md), [Trilobytes](../identidad/08-trilobytes.md).

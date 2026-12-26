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

**Criterio para el laboratorio:** un demonio activo sin invocación no debe conferir la competencia; una solicitud invocada sin las condiciones del contrato no debe habilitar la acción; y una concesión válida no debe habilitar acciones fuera de su alcance. En Trilobytes, la ausencia de alguna de las tres delegaciones debe impedir la intermediación sin confundirse con un fallo de sus funciones básicas ni con la denegación de una sesión ordinaria que cumpla sus propias condiciones. Alfa no depende de la disponibilidad de Alfabeth. Se fija la regla de diseño; el mecanismo de invocación y autorización queda por especificar.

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

**Lectura vigente desde el 24-12-2026:** el esquema anterior conserva los anclajes originales; «kernel — ROOT» no atribuye semiosis al kernel. Las correspondencias constitutivas son xMETUpeD / `root` / Rootland / `derootty`; xGNUpeD / `rcomm` / Commland / `dercommtty`; Dernel / `radmin` / Adminland / `deradmintty`; Trilobytes / Alfa / Userland / `derusertty`. [Manifiesto](../manifesto/01-manifiesto.md#constitución-de-la-distribución-y-habilitación-de-dominios).

El esquema representa relaciones de anclaje, no parentesco de procesos, orden rígido de todos los hilos ni concesión automática de privilegios. Trilobytes mantiene su función transversal y la triple delegación positiva para intermediación; su anclaje al Dernel no convierte a ADMIN en soberano sobre ROOT o COMM. Alfa no se redefine como quinto anillo. La IPU queda acotada al horizonte tecnológico según la revisión del 02-12-2026.

**Contraste asistido:** son anillos lógicos maGNUx, no una asignación de CPL x86. Linux x86_64 convencional ejecuta el núcleo en CPL 0 y los procesos de usuario en CPL 3; las interfaces pueden ensayarse en espacio de usuario con protección material del kernel. Identificador lógico, PID/TID Linux, credencial, contrato y capacidad efectiva son entidades distintas. No se presupone el uso de los cuatro anillos físicos.

### Precisión del 02-12-2026: lobbies y transparencia

Los anclajes xuped 01, duped 01 y pid 01 designan respectivamente los lobbies de interlocución ante ROOT, COMM y ADMIN. Cada uno se corresponde con una parte del contrato de transparencia de Trilobytes; no constituye una concesión automática. Trilobytes ocupa pid 01 en el anillo lógico 3 sin equivaler a un init convencional. Puede arrancar con las tres partes denegadas y conservar su función básica de protección. Su transparencia contractual permite la emergencia sistémica de Alfa. [Transversalidad y polarización](09-transversalidad-semiotica.md).

## 2. Cuatro modos de arranque

| Selección | Interfaz/entorno | Finalidad |
|---|---|---|
| ROOT (sobre el kernel instrumental) | xMETUpeD | Intervención material sin depender de COMM o ADMIN operativos. |
| COMM | xGNUpeD | Intervención comunicativa y distributiva. |
| ADMIN (Dernel) | xSYSUpeD | Intervención administrativa. |
| Normal | Trilobytes | Inicialización ordinaria y sesión. |

El autor inicialmente propone xMETUpeD o xMETALUpeD; se utiliza xMETUpeD según la formulación final. xSYSUpeD designa el entorno de arranque ADMIN, no reemplaza el nombre Dernel de la interfaz del anillo 2. Sus funciones específicas y dependencias quedan abiertas. No se deduce que COMM o ADMIN puedan operar sin el fundamento inferior.

El PID 1 propiamente hablando corresponde, según el autor, a la carga ordinaria con Trilobytes; los otros arranques ofrecen asistentes especializados, no cuatro inits ordinarios equivalentes. En la realización Linux, cada arranque necesita un proceso inicial real (PID 1 del espacio de PID inicial), incluso en recuperación, con las responsabilidades de init. No se asigna automáticamente ese PID a Trilobytes ni se identifica pid 01 con él. Los asistentes ofrecen ayudas contextuales consultables desde terminal; no se exige IA ni se presume que Alfabeth esté operativo.

### Terminales de mantenimiento y derivación de fallos

Las tres terminales de mantenimiento corresponden a **autoridades distintas**, no a tres grados de superusuario. `derusertty` corresponde al cuarto dominio, Userland, y no es una cuarta terminal privilegiada. Sus nombres de ejecutable y sus prompts identifican la interfaz prevista; ni el nombre ni el prompt conceden permisos.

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

## 6. Dualidad de acreditación orgánica y computacional

**Fecha:** 07-12-2026. **Estado:** principio constitutivo aprobado expresamente por el autor; diseño criptográfico y realización experimental pendientes.

### Declaración constitutiva

ROOT, COMM y ADMIN son identidades funcionales preestablecidas del sistema soberano, no cuentas de elección personal. Una persona autorizada puede ejercer sus competencias desde `derootty.bin`, `dercommtty.bin` o `deradmintty.bin`, respectivamente. La identidad funcional no se identifica con la persona ni con el proceso que la ejerce.

Durante la instalación, el instalador humano aporta un fragmento suficientemente extenso de un libro como material constitutivo de la protección criptográfica de los tres accesos máquina. xMETUpeD habilita sus contratos. En el primer inicio de sesión humano autorizado de cada perfil se establece su contraseña orgánica. Las sesiones máquina permanecen vinculadas al material constitutivo de origen, sin depender de las contraseñas orgánicas. Cambiar o revocar una contraseña orgánica no debe invalidar por sí mismo la acreditación de máquina ni interrumpir los servicios autónomos autorizados.

La cuenta personal de acceso a Trilobytes se configura al habilitar al usuario, quien establece su propia contraseña. No se confunde la capa Trilobytes con la cuenta personal, ni su sesión con el fundamento de la soberanía. Identidad, agente, acreditación y concesión de competencia son entidades distintas: ninguna autenticación sustituye la invocación contractual del demonio competente.

| Autoridad | Contrato constitutivo | Acreditación máquina | Acreditación orgánica |
|---|---|---|---|
| ROOT / xMETUpeD | `/boot/metal/` | Vinculada al material de instalación | Primer acceso humano autorizado |
| COMM / xGNUpeD | `/LoaD/xGNUpeD/` | Vinculada al material de instalación | Primer acceso humano autorizado |
| ADMIN / Dernel | `/LoaD/Dernel/` | Vinculada al material de instalación | Primer acceso humano autorizado |
| Usuario / Trilobytes | Ubicación semiótica por concretar | No se prescribe una acreditación constitutiva equivalente | Contraseña propia al habilitar la cuenta |

Los anclajes de ROOT representan la soberanía enraizada; los de COMM y ADMIN registran estados de carga del sistema soberano. La carga soberana se considera completada cuando Dernel acredita sus condiciones de disponibilidad. Un fallo de Trilobytes no implica por sí mismo un arranque abortado: puede representar una manifestación emergente degradada o indisponible. Se conserva la regla de retención de dependientes y de derivación de fallos de este documento. No se presume que todos los servicios sigan disponibles ante cualquier fallo.

**Cuestión de ubicación:** el autor propone `/sys/trilobytes/` para la actividad del sistema plenamente activo y la actividad semiótica elevada al usuario. Linux usa normalmente `/sys` como montaje de sysfs; no admite crear libremente directorios ordinarios en él. `/Sys/trilobytes/` es una alternativa sugerida, no aprobada. Distinguir estado vivo de evidencia persistente. No modificar el kernel para acomodar la ruta sin demostrar necesidad.

### Condiciones técnicas de seguridad

El texto participa en la constitución criptográfica, pero un pasaje publicado no debe ser el único secreto. La derivación, el cifrado, la autenticación y la autorización son operaciones distintas. Como requisitos de diseño y contraste, se deberá estudiar la incorporación de aleatoriedad criptográfica independiente, la separación de credenciales de máquina por autoridad, el almacenamiento protegido, la autorización previa del primer acceso humano, la revocación y renovación de acreditaciones de máquina sin pérdida de identidad, y la recuperación segura. No se guardarán secretos en registros de actividad. No se fija algoritmo, formato, política de custodia ni protocolo de desbloqueo en esta declaración.

Una acreditación de máquina no es una contraseña humana compartida ni una concesión automática de ROOT, COMM o ADMIN. La modalidad de sesión debe poder acreditarse por medios verificables, no por una etiqueta autodeclarada. El diseño no presupone que una IA sea necesaria para constituir o mantener la soberanía.

### Evidencia semiótica y laboratorio

La procedencia orgánica o computacional de una acción, la autoridad ejercida y el contrato que la autoriza deben poder distinguirse en la evidencia. La ampliación de ID–Action–Reaction con Origin, Authority y Contract es una propuesta de modelado, no una modificación aprobada del formato de la tabla.

Criterios de aceptación para el futuro laboratorio, después de la semilla Linux vanilla + SysVinit:

1. Constituir las identidades ROOT, COMM y ADMIN independientemente de las cuentas personales.
2. Verificar que ningún primer acceso humano no autorizado permite reclamar una identidad de mantenimiento.
3. Establecer y cambiar una contraseña orgánica sin alterar la acreditación de máquina correspondiente; cerrar o revocar la sesión humana sin interrumpir los procesos autónomos autorizados.
4. Demostrar separación de credenciales y competencias entre autoridades; autenticar no equivale a conceder competencia.
5. Acreditar la carga hasta Dernel y provocar un fallo controlado de Trilobytes, verificando la continuidad segura de las capas independientes y la recuperación desde la autoridad competente.
6. Registrar la procedencia de las acciones sin exponer secretos.

Estos son objetivos de prueba, no resultados obtenidos. La fase inicial de SysVinit sigue siendo el arranque limpio hasta login TTY; no se presupone que SysVinit o Linux vanilla implementen por sí mismos los contratos semióticos.

## 7. Host ID, Metal 00 y constitución de Metal Users — 08-12-2026

Host ID es el **primer contrato** según el autor. Metal 00 alude a Local Machine, el fundamento material local. xMETUpeD lo reconoce desde /boot/metal/ antes de habilitar los contratos de las identidades funcionales. El Host ID particular identifica al host; distinguir alias contextual de acreditación particular es una inferencia pendiente de formalizar.

Sobre este fundamento, xMETUpeD, xGNUpeD, Dernel y Trilobytes constituyen respectivamente ROOT, COMM, ADMIN y Alfa en espacio de usuario. Véase [Metal Users y agentes](../identidad/12-usuario-alfa.md). La dualidad de la sección 6 permanece; se amplía la clasificación para reconocer Alfa como cuarto usuario máquina y la cuenta orgánica como identidad del agente, no como identidad sustitutiva de Alfa.

En el dominio monárquico el servidor reconoce Host ID 00 / Metal 00 como servidor y Host ID 01 / Metal 01, etc., como máquinas reconocidas. [Extensión intercomputacional](../manifesto/horizonte-soberania-intercomputacional.md). El reconocimiento no acredita disponibilidad de red, acceso ni pertenencia vigente por sí solo. xGNUpeD establece la conexión; la máquina semiótica resuelve las propiedades pactadas.

**Frontera experimental (P):** Linux inicializa sus mecanismos internos y puede ejecutar el primer programa de espacio de usuario como PID 1; sin un init utilizable puede producir un pánico. SYSTEM_RUNNING no equivale a una sesión ni a una pausa estable. Se propone observar en VM un arranque sin init válido, un PID 1 mínimo que permanece activo y una shell de laboratorio como init (no login autenticado), sin alterar la prioridad de la semilla SysVinit. Contrastar el código exacto de la versión elegida y registrar evidencias; no se ha realizado el ensayo ni se propone desplegar una shell privilegiada sin autenticación.

## 8. El arranque como habilitación progresiva de Metal Users — 08-12-2026

**Precisión histórica del autor (08-12-2026):** las etapas del arranque habilitan los Metal Users hacia sus estratos sistémicos. Kernel y Metal 00 preceden al primer estrato de userland. xMETUpeD habilita ROOT/Rootland (xuped 01); xGNUpeD habilita COMM y prepara Adminland (guped 01); Dernel habilita ADMIN y Userland (duped 01); Trilobytes habilita Alfa y la sesión ordinaria (pid 01). Los nombres de demonios no equivalen a números PID Linux ni a anillos físicos de privilegios.

**Rectificación constitutiva (24-12-2026):** xMETUpeD constituye ROOT/Rootland; xGNUpeD constituye COMM/Commland; Dernel constituye ADMIN/Adminland; Trilobytes constituye Alfa/Userland. Preparar las condiciones del sucesor no equivale a constituirlo ni a conceder automáticamente sus permisos. La formulación anterior se conserva como antecedente.

**I:** distinguir carga, constitución, habilitación, acreditación del agente y concesión de competencia; no deben suponerse simultáneas. ROOT puede estar habilitado sin sesión orgánica. El arranque habilita identidades funcionales; la sesión acredita agentes; el contrato legitima competencias. El único sucesor constitutivo que admite xMETUpeD es guped 01; esto no excluye servicios propios ni auxiliares. [Delimitación de R1](../../zalty/reingenieria/constitucion-userland/01-hito-root.md).

El estrato que retiene el paso permanece operativo dentro de sus competencias si puede sostenerse; el fallo corresponde al sucesor no listo. No se cambia la regla de mantenimiento propio, retención de dependientes y preservación de actividades independientes. La autonomía de cada estrato respecto al siguiente es una condición de diseño, no aislamiento acreditado. El éxtasis del kernel sin init válido sigue sin demostración en Linux vanilla; no existe retorno ordinario a GRUB y una shell es userland. No se declara resuelto por analogía.

## 9. Custodia preconstitutiva y KernelPanicShut — 08-12-2026

La recuperación basal de xMETUpeD queda delimitada en [KernelPanicShut](kernel-panic-shut.md). GRUB normal no constituye figura contingente; solicitar voluntariamente su prompt corresponde a Caveman Ninja; recuperarlo por fallo basal de xMETUpeD corresponde a Dungeon Keeper, mediante kps#_. No son Metal Users, nuevos estratos ni concesiones automáticas de autoridad. El autor propone una intervención mínima configurable en Linux si resulta necesaria. La recuperación de GRUB no equivale a conservar el kernel vivo en éxtasis si implica reiniciar. No se cambia la semiosis mínima ni la derivación de fallos de los estratos operativos.

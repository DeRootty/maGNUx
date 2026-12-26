# Constitución soberana, ejecución y homeostasis

11-12-2026. Consolidación editorial autorizada por el autor. Especificaciones conceptuales en maduración, no implementación acreditada.

[Manifiesto](README.md) · [Dernelización](horizonte-dernelizacion.md) · [Resolución peer](../arquitectura/resolucion-peer.md) · [Hélice](04-helice-alfa-continuidad.md) · [Cuaderno](../notas/notas-del-asistente.md)

## 1. Autoridad constitutiva y metal

El autor cuestiona que fabricar hardware otorgue autoridad permanente sobre el sistema operativo que ejecuta. Distinguir propiedad, autoría del metal y autoridad constitutiva. Estudiar raíces de confianza controlables por el propietario, sin presuponer que todo firmware lo permita. Android y systemd son referentes de investigación, no equivalentes acreditados ni tecnologías rechazadas. La propiedad distributiva de xGNUpeD debe investigar las capacidades comunes y especializaciones Android sin fragmentación innecesaria.

## 2. Host soberano y transición

Se declara aquí la arquitectura objetivo del autor, no el estado de Linux vanilla: la tabla, la criptografía por sesión, la conmutación y la exclusividad de la interfaz aún requieren contraste. No se presupone que el kernel ya haya sido desplazado a una región protegida ni se determina cómo realizar esa separación. El estudio de sus capacidades nativas precede al de las funciones de maGNUx, según la [base de idoneidad instrumental](base-axiomatica-idoneidad-instrumental.md).

El autor establece como horizonte un host que constituye una instancia soberana única del metal; el user space funciona como guest. xMETUpeD levanta semiosis, host y tabla inicial en plano. xGNUpeD, responsable de criptografía por sesión, sobreescribe los peer-out-task compilados a bajo nivel. No se anticipa la criptografía de política al levantamiento de semiosis: evitar cargar al kernel con competencias ajenas conforme a Unix. xMETUpeD debe conservar autonomía operativa, sin consultar Dernel ni retroceder a COMM por cada operación. Dernel expone la interfaz compatible a Trilobytes; la tabla de compatibilidad no es requisito de la vía soberana.

La interfaz tradicional deja de estar disponible al constituirse la protección. La transición y las operaciones pendientes son un riesgo crítico identificado por el autor. Queda abierto si la transformación afecta referencias, código o ambos, cómo se acredita el sello por sesión, quién expone cada vista y cómo se hace efectiva la exclusividad. Cifrado por sí solo no garantiza autorización ni aislamiento. La propuesta asistida de restringir admisión, resolver pendientes, acreditar nueva vía, conmutar y verificar es candidata, no protocolo probado. Véanse NA-0044–0047.

## 3. SEMIX y legitimidad de ejecución

Peer-in/out-task fundamenta una máquina virtual; su repertorio se inspira en la interfaz no cifrada del kernel, todavía por madurar. SEMIX soberano produce bytecode, de bajo nivel semiótico y medio respecto al silicio; modalidad compatible produce binario con capacidades semióticas desacopladas en bibliotecas y contratos. La soberanía se sostiene mediante la VM, no se transmite indiscriminadamente al programa. La vía compatible requiere servicios dernelizados.

El autor exige consentimiento de ejecución y metacontrato telemétrico; ausencia de consentimiento conduce a excepción y denegación, incluso si el binario es compatible. Ausencia de metacontrato también conduce a excepción, salvo autoría acreditada del propietario, cuya soberanía asume el contrato. No confundir observación interna con exportación autorizada por COMM. La excepción debe procurar aborto sin inestabilidad; efectos parciales y recuperación pendientes de acreditar.

**Precisión experimental (AX-04):** denegar antes de la actuación significa impedir su efecto no autorizado, no suprimir la evidencia legítima de la decisión. Si una condición se pierde durante una ejecución admitida, la vigencia, retención y eventual recuperación se contrastan con sus efectos reales; no se promete aborto atómico ni rollback universal. Una excepción no acredita por sí sola el estado protegido ni permite divulgar datos por el mero hecho de generar un testigo. [Z-R102](../../zalty/zalackware/acreditacion.md#precisión-de-z-r102--26-12-2026).

MGXFramework v0.1 es denominación inicial. El planteamiento de compilación comprende ejecutable (binario en modo compatible, bytecode en soberano), objeto de declaraciones contractuales y certificado del usuario desarrollador. La adaptación de los tres objetos a ambas modalidades es una cuestión abierta; carpetas auxiliares para Reaction, formatos y vínculo criptográfico pendientes. ID provisional: nombre, proveedor, desarrollador, mantenedor, versión, creación, última actualización, hash o firma, número de licencia y fecha de expiración o revocación. No confundir licencia jurídica con autorización operativa. Véanse NA-0038–0043.

## 4. Identidades R, DER y Alfabeth

Especificación del autor: la máquina es raíz durante el arranque. R designa la identidad raíz propia de la máquina y DER la identidad humana que ejerce privilegiadamente, no por delegación, la autoridad de las tres identidades sistémicas. Los procesos homeostáticos conservan identidad R aunque exista sesión humana DER. Alfabeth actúa siempre mediante delegación.

| Ámbito | Máquina | Humano privilegiado | Terminal |
|---|---|---|---|
| xMETUpeD | ROOT | DEROOT | derootty |
| xGNUpeD | RCOMM | DERCOMM | dercommtty |
| Dernel | RADMIN | DERADMIN | deradmintty |
| Trilobytes | RALFA | Identidad orgánica por precisar | deralfatty (pregunta abierta) |

RALFA es el estado user por defecto sin sesión humana y autoridad bajo la que se ejecutan los procesos desde Trilobytes, según el planteamiento del autor. Precisar su relación con credenciales particulares y sesiones humanas; no se establece DERALFA como cuarta identidad privilegiada. Se conserva Trilobytes como denominación editorial existente; variante Threelobytes pendiente. Esta tabla conserva las denominaciones y preguntas del 11-12. **Rectificación del 24-12-2026:** los Metal Users y dominios vigentes son `root` (ROOT) / Rootland / `derootty`; `rcomm` (COMM) / Commland / `dercommtty`; `radmin` (ADMIN) / Adminland / `deradmintty`; Alfa / Userland / `derusertty`. La pregunta histórica sobre `deralfatty` queda superada como nombre de la terminal ordinaria. La relación R–DER y las acreditaciones humanas conservan su propio ámbito de investigación. [Constitución vigente](01-manifiesto.md#constitución-de-la-distribución-y-habilitación-de-dominios).

## 5. Conflicto y hélice

Si existe conflicto R–DER, Alfabeth habilitada intermedia por delegación; si no está disponible, RALFA proporciona advertencias. El humano puede desatenderlas y provocar bloqueo o artefactos. Atender las opciones de RALFA debe preservar estabilidad como objetivo de ingeniería, no garantía absoluta frente a fallos desconocidos. El autor incorpora a la hélice la minimización de fricciones de esta dinámica.

Inferencias asistidas pendientes de validación: distinguir procedencia de acciones R, DER y delegadas; preservar detección y advertencia sin IA; correlacionar advertencia, decisión y Reaction sin atribuir causalidad automáticamente; evaluar reducción de fricciones sin menoscabar soberanía. Quedan abiertos arbitraje, conflictos irreversibles, medidas preventivas, autenticación, delegación, concurrencia y recuperación. No se presupone que RALFA tenga veto ni que Alfabeth sea soberana.

## 6. Camino de acreditación

Mantener Linux vanilla + SysVinit hasta login como semilla; [sysBinit y sysXinit](../laboratorios/aula-estudios/sysxinit.md) preceden a cuatro ejecutables independientes. Rectificación del 12-12-2026: sysBinit/sysXinit en C; xMETUpeD estable en Rust; xGNUpeD en Go; Dernel y Trilobytes inicial en Go o Rust por decidir; Trilobytes finalmente en SEMIX, condicionado a madurez y depuración del motor. Las motivaciones y el hito de acreditación aprobados se recogen en el plan sysXinit. [Aula de Estudios](../laboratorios/aula-estudios/README.md): investigar factores existentes y licencias antes de trasplantar. No se acredita código, seguridad, compatibilidad, completitud de Turing ni integración Android. Las decisiones abiertas no bloquean la primera práctica.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../README.md)

<!-- magnux:navigation:end -->

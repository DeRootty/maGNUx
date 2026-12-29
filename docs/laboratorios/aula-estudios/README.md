# Aula de Estudios — ingenierías paralelas y no fragmentación sistémica

> [Laboratorios](../README.md) · [Factorización de ingenierías](../../manifesto/horizonte-factorizacion-ingenierias.md) · [SEMIX](../../lenguajes/semix/README.md)

Fecha: 11-12-2026. Catálogo inicial de investigación, no dependencias aprobadas ni equivalencias acreditadas.

## Principio del autor

Evitar la fragmentación sistémica es un pilar de maGNUx. Investigar las ingenierías existentes antes de constituir otras, identificar factores reutilizables y justificar los nuevos. No confundir diversidad de implementaciones con fragmentación innecesaria; el aislamiento requerido por seguridad no es redundancia prescindible. La investigación puede ser distribuida sin fragmentar el resultado.

## Plan de estudios prioritario

[Estudio I — sysXinit: factorización de SysVinit por competencias](sysxinit.md). Primero acreditar la semilla hasta login; después disección, trasplante en cuatro clases y contraste de comportamiento. OpenJDK y los demás referentes permanecen como líneas posteriores o complementarias.

## Referentes ya discutidos

| Referente y fuente primaria | Factor a estudiar | Límite del paralelo |
|---|---|---|
| [Linux](https://github.com/torvalds/linux), [LFS](https://www.linuxfromscratch.org/lfs/), [SysVinit](https://github.com/slicer69/sysvinit), [Slackware](https://www.slackware.com/) | Arranque, ABI, PID 1, login, constitución ROOT | No proporcionan por sí mismos soberanía semiótica |
| [Gentoo/Portage](https://github.com/gentoo/portage), [GCC](https://gcc.gnu.org/) | Construcción, dependencias, configuración, compilación y objetos | No sustituir contratos ni atribuir autoridad al gestor |
| [Nix/NixOS](https://nixos.org/), [Nixpkgs](https://github.com/NixOS/nixpkgs) | Declaración reproducible, generaciones y recuperación | No imponer systemd ni equiparar rollback a reversión de todos los efectos |
| [Kubernetes](https://github.com/kubernetes/kubernetes), [EnvTest](https://book.kubebuilder.io/reference/envtest), [kcp](https://github.com/kcp-dev/kcp) | Observación, admisión, reconciliación, vigencia y colas | No trasladar el ecosistema completo ni confundir estado deseado con autoridad |
| [seL4](https://sel4.systems/) | Capacidades, aislamiento, núcleo de confianza | Verificación de seL4 no acredita maGNUx ni implica ejecución de seL4 en NPU |
| [OpenJDK/HotSpot](https://github.com/openjdk/jdk/tree/master/src/hotspot), [JVMS](https://docs.oracle.com/javase/specs/) | Bytecode, verificación, interpretación, despacho y JIT | JVM convencional no es host soberano ni frontera de seguridad suficiente |
| [Wine](https://gitlab.winehq.org/wine/wine), [Proton](https://github.com/ValveSoftware/Proton) | Compatibilidad de interfaces y binarios | No equivalen a dernelización ni garantizan observación completa |
| [Flatpak](https://github.com/flatpak/flatpak) | Aislamiento, permisos y portales; contraste con Portage | No equiparar distribución de paquetes a soberanía |

## Nuevas preguntas de estudio: host soberano y máquina virtual

Premisas del autor en maduración: xMETUpeD levanta host y tabla inicial en plano; xGNUpeD constituye protección y transforma peer-out-task de bajo nivel; user space invitado; SEMIX soberano en bytecode, compatible en binario con librerías y contratos. La tabla expuesta por Dernel no es requisito de ejecución soberana. No se decide aún si la transformación modifica referencias o código.

### OpenJDK: itinerario inicial

1. Fijar una revisión común y estudiar JVMS: formato class, instrucciones, verificación, enlace y ejecución.
2. Examinar [intérprete](https://github.com/openjdk/jdk/tree/master/src/hotspot/share/interpreter), [cargador y verificador](https://github.com/openjdk/jdk/tree/master/src/hotspot/share/classfile), [runtime](https://github.com/openjdk/jdk/tree/master/src/hotspot/share/runtime) y [implementaciones por CPU](https://github.com/openjdk/jdk/tree/master/src/hotspot/cpu).
3. Distinguir significado de opcode, rutina de despacho, referencia material, código generado y transición a servicios nativos. No asumir que HotSpot cifra interfaces o que su verificador concede autoridad contractual.
4. Contrastar intérprete mínimo y despacho con una transición de referencias simulada: operaciones pendientes, exclusividad, fallo y recuperación. Sin alterar kernel real en esta fase.

### Referentes complementarios propuestos (no estudiados todavía)

- [KVM](https://docs.kernel.org/virt/kvm/index.html) y [QEMU](https://www.qemu.org/docs/master/): separación host/guest, control de memoria y dispositivos; no constituyen por sí mismos una soberanía única.
- [Linux Security Modules](https://docs.kernel.org/security/lsm.html), [seccomp](https://docs.kernel.org/userspace-api/seccomp_filter.html) y [eBPF](https://docs.kernel.org/bpf/): mediación, verificación y límites de ejecución; no equivalen a la máquina SEMIX.
- [WebAssembly](https://webassembly.github.io/spec/core/): otra referencia de bytecode, validación e interfaces de importación; no concede aislamiento absoluto ni acceso soberano al metal.

## Android/AOSP — convergencia arquitectónica (11-12-2026)

**Observación del autor:** el estudio de Termux conduce a reconocer que maGNUx ha llegado independientemente a problemas ya abordados por Android: ejecución virtual y nativa sobre Linux, mediación de recursos y prevención de escaladas de autoridad no autorizadas. Investigar antes de duplicar ingeniería, conforme al principio de no fragmentación sistémica.

**Contraste documental:** [arquitectura Android](https://developer.android.com/guide/platform), [sandbox de aplicaciones](https://source.android.com/docs/security/app-sandbox) y [seguridad del kernel](https://source.android.com/docs/security/overview/kernel-security). Dalvik/ART proporciona ejecución de bytecode; el aislamiento de código nativo y gestionado se apoya en mecanismos del kernel (UID, SELinux, seccomp). No atribuir a la máquina virtual por sí sola la prevención de escaladas ni equiparar permisos Android a contratos semióticos.

**Itinerario posterior a sysXinit:**

- [init](https://android.googlesource.com/platform/system/core/+/refs/heads/main/init/): arranque, servicios y credenciales.
- [ART](https://android.googlesource.com/platform/art/): bytecode DEX, despacho y ejecución nativa; contrastar con OpenJDK.
- [Binder](https://source.android.com/docs/core/architecture/ipc/binder-overview) y [HAL](https://source.android.com/docs/core/architecture/hal): mediación de servicios, identidad del solicitante y acceso material.
- [SELinux](https://source.android.com/docs/security/features/selinux), [kernel Android](https://source.android.com/docs/core/architecture/kernel) y [Termux](https://github.com/termux/termux-app): fronteras efectivas, políticas, diferencias respecto de Linux vanilla y límites de compatibilidad.

**Pregunta de investigación:** qué factores pueden reutilizarse para el host soberano, la dernelización y la prevención de usurpación de competencias; qué falta para ID–Action–Reaction, testimonio y hélice. Separar mecanismos Linux existentes, configuración Android y modificaciones específicas antes de justificar código nuevo.

No se acredita identidad arquitectónica, motivación histórica exclusiva de Dalvik ni superioridad de maGNUx. No se ha auditado el código ni aprobado dependencias. Se mantiene la prioridad SysVinit → sysBinit → sysXinit; la secuencia detallada de estos últimos queda pendiente de actualizar en su plan específico.

## Ruta de investigación — Android y propiedad distributiva (11-12-2026)

**Objetivo del autor:** delimitar qué hace especial a Android y estudiar su integración mediante la propiedad distributiva de xGNUpeD, evitando fragmentar innecesariamente el kernel común. Cuestionar la atribución permanente de autoridad constitutiva al fabricante sobre el sistema operativo; distinguir propiedad del metal, autoría del hardware y autoridad operativa. No presupone que todo dispositivo permita sustituir su sistema.

| Etapa | Objeto de investigación | Resultado documental esperado |
|---|---|---|
| 1 | Procedencia, disponibilidad y licencias | Inventario por componente, revisión y archivo; distinguir AOSP, extensiones propietarias y firmware |
| 2 | Kernel Android, GKI, configuración, drivers y ABI | Diferencias frente a Linux vanilla; capacidades comunes y requisitos específicos |
| 3 | Bionic, init, Binder, HAL, ART/DEX y framework | Mapa de dependencias y especialización del userland |
| 4 | SELinux, seccomp, UID, arranque verificado y bootloader | Fronteras de autoridad, raíces de confianza, restricciones del fabricante y posibilidades de control por el propietario |
| 5 | Termux, Waydroid y mecanismos de compatibilidad | Contrastar ejecución de aplicaciones con integración de un entorno Android completo |
| 6 | Propiedad distributiva de xGNUpeD | Hipótesis de integración, interfaces necesarias, incompatibilidades y pruebas futuras; distinguir mecanismos de políticas |
| 7 | Contraste experimental | Fijar hardware y revisiones, comprobar arranque, servicios, aislamiento y coexistencia antes de acreditar resultados |

Fuentes iniciales: [AOSP](https://android.googlesource.com/), [licencias AOSP](https://source.android.com/docs/setup/contribute/licenses), [kernel común Android](https://android.googlesource.com/kernel/common/), [GKI](https://source.android.com/docs/core/architecture/kernel/generic-kernel-image), [Verified Boot](https://source.android.com/docs/security/features/verifiedboot), [Samsung Open Source](https://opensource.samsung.com/), [Waydroid](https://github.com/waydroid/waydroid).

**Filtro de licencia previo a cualquier trasplante:** Apache-2.0 predomina en AOSP; el kernel Linux se publica bajo GPL-2.0-only con las excepciones aplicables y Bionic contiene licencias diversas, incluidas BSD. Verificar cada archivo y dependencia. Apache-2.0 y GPL-2.0-only no son compatibles para una misma obra derivada combinada; estudiar interfaces independientes y reimplementación lícita sin presumir autorización. La ausencia de fuente pública no implica prohibición general de lectura de documentación pública. No se acredita auditoría jurídica ni disponibilidad del código propietario.

**Investigación transversal:** mantener el inventario de ingenierías paralelas, incluyendo [systemd](https://github.com/systemd/systemd) como referente de supervisión, unidades, dependencias y recuperación; estudiar individualmente cada factor, registrar novedades relevantes y evitar adopciones por analogía. La hipótesis de un gobierno del sistema constituido por etapas no equivale a demostrar que systemd carece de toda forma de soberanía. La vigilancia periódica queda pendiente de concretar.

Los pormenores se desarrollarán conforme avance la investigación. No se aprueba una implementación, dependencia ni cambio de licencia. Se conserva la prioridad SysVinit → sysBinit → sysXinit y la acreditación inicial Linux vanilla hasta login.

## Método y evidencia

Aplicar la ficha de factorización existente: necesidad, versión/commit, archivo, entradas/salidas, efectos, equivalencia y diferencia, competencia, licencia, prueba y decisión. Distinguir estudio, adaptación, composición y desarrollo original. Verificar licencias por archivo y dependencias antes de incorporar código; OpenJDK emplea GPLv2 y excepción Classpath donde corresponde, no una licencia uniforme para todo componente. Véase [política IA](../../../LICENSING-AI.md).

Prioridad constitutiva intacta: Linux vanilla + SysVinit hasta login. El catálogo no acredita pruebas ni auditorías, no modifica postulados ni obliga a adoptar tecnologías. Las fuentes externas son puntos de partida; fijar revisiones y verificar rutas antes de ensayar.

## Kotlin–DEX–ART: estudio troncal de ejecución (12-12-2026)

Ruta autorizada por el autor para comprender el motor que sostendría SEMIX, sin decidir su implementación. Kotlin no es exclusivo de Android: estudiar su compilación JVM, conversión D8/R8 a DEX y ejecución ART (interpretación, JIT, AOT). Distinguir lenguaje, compilador, framework, motor y seguridad del host. Estudiar en orden constitutivo init/kernel, Zygote, Binder/SELinux, DEX, ART (despacho, compilación, memoria), compilador Kotlin e integración. Los perfiles de ART son referente de realimentación para optimización, no equivalencia con la hélice semiótica.

Fuentes primarias de partida: [Kotlin](https://github.com/JetBrains/kotlin), [documentación Kotlin](https://kotlinlang.org/docs/home.html), [ART](https://android.googlesource.com/platform/art/), [runtime](https://source.android.com/docs/core/runtime), [DEX](https://source.android.com/docs/core/runtime/dex-format), [D8](https://developer.android.com/tools/d8), [R8](https://r8.googlesource.com/r8/), [Zygote](https://source.android.com/docs/core/runtime/zygote). Código abierto de estos proyectos no implica apertura de todo Android comercial; fijar revisión y verificar licencias por archivo antes de reutilizar. Véase [contraste de dureza semiótica](../../lenguajes/semix/programa-experimental.md). No altera prioridad de la semilla SysVinit.

## Binder y organización de la RAM semiótica — 13-12-2026

**Decisión del autor:** incorporar Binder a la ruta de estudio como base comparativa para comprender el formateo lógico de la RAM en el área semiótica. La explotación física de los rings 1 y 2 de x86 queda en el horizonte tecnológico, condicionada a circunstancias favorables; no es requisito de la ruta actual ni altera la prioridad SysVinit → sysBinit → sysXinit.

**Itinerario propuesto por el asistente (pendiente de contraste):** fijar revisión de Linux/AOSP; estudiar `drivers/android/binder.c`, `binder_alloc.c`, `binderfs.c`, interfaces ioctl/mmap, asignación y ciclo de vida de búferes, transacciones, referencias, credenciales y controles de seguridad; después AIDL y servicios en espacio de usuario. Comparar con IPC convencional y distinguir memoria física, virtual y representación de mensajes. Registrar formatos, propiedad, acceso, revocación, concurrencia, fallos y costes. Examinar qué estructuras podrían representar ID–Action–Reaction, competencia, contrato, estado y evidencia en RAM semiótica, sin decidir todavía su formato ni residencia.

**Límites:** Binder gestiona búferes IPC, no toda la RAM; la analogía de aplicaciones como periféricos lógicos es heurística, no una clasificación del kernel. IPC no equivale a semiosis ni a autorización contractual. Los rings físicos intermedios no proporcionan por sí solos aislamiento de memoria entre dominios supervisor; estudiar portabilidad, paginación, transiciones y ABI en un futuro laboratorio independiente. No se aprueba dependencia, trasplante de código ni modificación del kernel.

Fuentes de partida: [Binder](https://source.android.com/docs/core/architecture/ipc/binder-overview), [AIDL](https://source.android.com/docs/core/architecture/aidl), [código Linux](https://github.com/torvalds/linux/tree/master/drivers/android), [Binderfs](https://www.kernel.org/doc/html/latest/admin-guide/binderfs.html). Conexión: [máquina semiótica](../../lenguajes/semix/maquina-semiotica.md), [programa experimental](../../lenguajes/semix/programa-experimental.md) y [anillos y anclajes](../../arquitectura/08-anillos-anclajes-arranque.md). Evidencia actual: decisión de planificación del autor; ninguna prueba ejecutada ni auditoría de código realizada.

## Especialización avanzada — 15-12-2026

[Aula de constitución y protección de la RAM semiótica](ram-semiotica.md): decisión del autor de reservar las cuestiones de gobierno/servicio, relevo del PID 1 y protección de memoria a una materia equivalente a último curso. Temario propuesto, no calendario ni requisito de la semilla. Binder conserva su ruta de estudio; Artix es referente comparativo propuesto. Rings físicos 1 y 2 siguen en horizonte tecnológico.

## Línea docente progresiva y reutilizable — 29-12-2026

Por mandato del autor, las aulas de maGNUx deben permitir a cualquier estudiante progresar de manera asequible, tanto leyendo el corpus por sí mismo como trabajando con una IA conectada al repositorio. La ruta docente es transversal y escalable a cualquier ingeniería emergente; no exige acceso a un asistente concreto ni sustituye la revisión humana o el laboratorio.

- **Fundamentos:** conceptos, vocabulario, dependencias y lecturas previas; declarar qué se presupone y ofrecer una entrada desde conocimientos básicos.
- **Lectura técnica:** fuentes y versiones exactas, explicación gradual del contrato y de sus mecanismos, ejemplos acotados, diferencias entre evidencia e hipótesis; remitir a los manuales y al código sin confundirlos con pruebas realizadas.
- **Factorización:** identificar capacidades y límites de ingeniería preexistente, factores FIE candidatos y relaciones, no imponerlos como diseño. El registro `investigacion/ingenieria-emergente` conserva la trazabilidad y los PLE propuestos.
- **Laboratorio progresivo:** objetivos, requisitos, configuración, procedimiento reproducible, observables, criterios de éxito, fallo e inconclusión, resultados y preguntas de autoevaluación. Los casos no ejecutados quedan expresamente como tales.
- **Lectura autónoma o asistida:** navegación por niveles y referencias, identificadores estables, estados explícitos y enlaces a evidencia exacta; una IA puede ayudar a localizar, explicar y contrastar, no dar por demostrado lo que permanece abierto.

Primer itinerario de aplicación: superficie dernelizable Linux → cribado T-015 ([registro de pendientes](../../notas/PENDIENTES.md), [NA-0120](../../notas/notas-del-asistente.md#na-0120--t-015-cribado-integral-previo-a-la-revisión-humana)) → revisión humana → operaciones de laboratorio autorizadas → resultados y combinaciones candidatas. Este mandato no crea todavía un temario completo ni adelanta T-002, ni altera la prioridad de la semilla Linux vanilla + SysVinit.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../README.md)

<!-- magnux:navigation:end -->

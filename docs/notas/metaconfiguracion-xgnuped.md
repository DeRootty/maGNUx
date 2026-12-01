# Metaconfiguración y potencial dinámico de xGNUpeD

> [⬆ Notas](README.md) · [📚 Documentación](../README.md) · [🏠 Inicio](../../README.md)

**Fecha:** 01-12-2026. **Estado:** postulado del autor, contraste documental acotado y programa de ensayos propuesto. D = documentado; H = hipótesis; P = procedimiento propuesto; E = evidencia experimental (aún ausente).

## 1. Postulado y alcance

/LoaD/ explica a xGNUpeD cómo interactuar con el kernel para engranar capacidades distributivas. El autor desea explotar todo el potencial dinámico de xGNUpeD sobre un mismo kernel cargado, sin recompilarlo, sustituirlo ni reiniciarlo en la conmutación. Arch con Wayland/GNOME y una capacidad de audio/grabación en directo de baja latencia ilustran el principio, **no delimitan el objetivo**. También interesa estudiar cómputo, servicios, gráficos, memoria, I/O, energía, conectividad, seguridad y coexistencia. Las necesidades se negocian en vez de imponer indiscriminadamente una política global.

El kernel constituye mecanismos y garantías comunes; las particularidades distributivas se expresan mediante xGNUpeD y /LoaD/ dentro de sus posibilidades. LinuxZ conserva el corpus legítimo de Linux vanilla y especializa su construcción por hardware y capacidades previstas; no debe habilitar todas las opciones indiscriminadamente ni perseguir cada distribución. La metaconfiguración no crea mecanismos ausentes. Véase [fundamento Linux](kernel-fundamento-magnux.md).

| Operación | Objeto | Límite |
|---|---|---|
| Configuración constitutiva | Kconfig/Kbuild y artefactos kernel | Cambios estáticos exigen otra construcción o un artefacto compatible ya existente. |
| Configuración inicial | Parámetros de arranque y /boot/metal/ | Determinados cambios exigen otro arranque. |
| Compilación xGNUpeD | Universo de compatibilidades | Según postulado vigente, ampliarlo requiere recompilar xGNUpeD y adecuar /LoaD/; transición en caliente no demostrada. |
| Metaconfiguración | Mecanismos y recursos dinámicos del kernel efectivo | Permisos, interfaces, dependencias, ámbito, concurrencia y reversibilidad. |
| Conmutación | Activación/composición/selección de semiosis | No necesariamente sustituye userland o detiene otras actividades. |

Una capacidad puede estar admitida, desplegada, accesible desde xMETUpeD, validada, autorizada, engranada y/o seleccionada como perspectiva. Estas condiciones no son una máquina de estados aprobada ni son todas mutuamente excluyentes. Véase [anillos y arranque](../arquitectura/08-anillos-anclajes-arranque.md).

## 2. Contraste técnico (D y preguntas por ampliar)

Referencia acotada: código upstream etiquetado v6.18 y documentación Linux 6.18. El laboratorio Gentoo declara 6.18.65 como objetivo; debe cotejarse su fuente y configuración efectiva antes de aplicar esta matriz. No se ha comprobado el equipo del autor ni se presume que sus opciones estén habilitadas. La investigación avanzada anterior comunicó resultados resumidos; el informe íntegro no se recuperó para esta publicación. Se conservan conclusiones contrastables y preguntas de estudio, no se certifica el informe completo.

| Mecanismo candidato | Ámbito y cambio en ejecución | Requisito/límite |
|---|---|---|
| PREEMPT_DYNAMIC | Modelo global; preempt= al arranque y control sched/preempt en debugfs cuando existe | CONFIG_PREEMPT_DYNAMIC, arquitectura compatible, debugfs y permisos; leer modos efectivos. |
| PREEMPT_RT | Constitución del núcleo | CONFIG_PREEMPT_RT cambia primitivas y contextos; no se activa RT en un binario no-RT por metaconfiguración. |
| SCHED_FIFO/RR/DEADLINE, nice, afinidad | Hilo/tarea, con autorización; políticas, presupuesto y CPU | Admisión, límites de RT, prioridades, dependencias y contención; evitar inanición. |
| cgroup v2 / cpuset | Grupos, jerarquía, cuotas, pesos, conjuntos CPU/memoria | CONFIG_CGROUPS y controladores efectivos; cpu.max/weight no constituyen una reserva universal de RT. |
| IRQ / aislamiento | Afinidad de IRQ seleccionadas, cpusets | No toda IRQ es desplazable; nohz_full y ciertas opciones de aislamiento/RCU requieren arranque. |
| Temporización | Parámetros y temporizadores disponibles | CONFIG_HZ no cambia en caliente. |
| Memoria / I/O | Controladores de memoria e I/O, límites y protección, políticas de tarea | Dependencias, reclamación, dispositivos compartidos; mlock sujeto a permisos y límites, no revierte I/O ya ejecutado. |
| Energía | Políticas CPUfreq y QoS, donde el hardware/controlador lo permita | Alcance por política/CPU/dispositivo; efectos térmicos y globales. |
| Módulos | Carga de artefactos compatibles y autorizados | CONFIG_MODULES, ABI, firmas, dependencias, referencias; retirada no garantizada; no añade cualquier mecanismo estático. |
| sched_ext/eBPF | Política de planificación extensible en ejecución | CONFIG_SCHED_CLASS_EXT, BPF_SYSCALL, BPF_JIT, DEBUG_INFO_BTF en v6.18; no reemplaza toda clase de planificación. |
| Audio | Configuración ALSA/PipeWire/JACK, tamaño de búfer, planificación de hilos | No todo es configuración kernel; latencia extremo a extremo y xruns dependen del sistema completo. |

Comprobación de fuente concreta: en [Kconfig.preempt v6.18](https://github.com/torvalds/linux/blob/v6.18/kernel/Kconfig.preempt), PREEMPT_DYNAMIC depende de HAVE_PREEMPT_DYNAMIC y PREEMPT_RT es una opción de construcción separada. [kernel/sched/debug.c](https://github.com/torvalds/linux/blob/v6.18/kernel/sched/debug.c) crea el fichero sched/preempt cuando está habilitado el soporte correspondiente; con debugfs montado en /sys/kernel/debug la ruta usual es /sys/kernel/debug/sched/preempt. [kernel/sched/core.c](https://github.com/torvalds/linux/blob/v6.18/kernel/sched/core.c) admite none y voluntary solo fuera de PREEMPT_RT, full, y lazy si ARCH_HAS_PREEMPT_LAZY. No fijar una lista universal de modos; leer la interfaz del kernel efectivo. debugfs no es ABI estable. PREEMPT_DYNAMIC no equivale a convertir un kernel no-RT en RT; el cambio de modelo afecta globalmente al kernel, no a una sola distribución.

Fuentes contrastadas: [diferencias PREEMPT_RT](https://docs.kernel.org/6.18/core-api/real-time/differences.html), [SCHED_DEADLINE](https://docs.kernel.org/6.18/scheduler/sched-deadline.html), [cgroup v2](https://docs.kernel.org/6.18/admin-guide/cgroup-v2.html). Referencias para ampliar y verificar antes de experimentar: [sched_ext](https://docs.kernel.org/6.18/scheduler/sched-ext.html), [parámetros kernel](https://docs.kernel.org/6.18/admin-guide/kernel-parameters.html), [IRQ affinity](https://docs.kernel.org/6.18/core-api/irq/irq-affinity.html), [CPUfreq](https://docs.kernel.org/6.18/admin-guide/pm/cpufreq.html). No se afirma haber verificado aquí exhaustivamente cada controlador, plataforma o ABI.

## 3. Negociación concurrente (H/P)

La aportación del autor ratifica que la metaconfiguración debe exponer el potencial general de xGNUpeD, no una colección de perfiles exclusivos. Si una semiosis compila, otra sirve datos y otra requiere latencia baja, las tres pueden seguir activas. La selección de perspectiva no equivale a la desactivación de las demás. El contrato de una instancia Dernel puede ser una referencia para identificar la demanda; no se traduce automáticamente en tarea, cgroup, prioridad ni reserva de CPU.

Propuesta asistida: catalogar cada mecanismo por alcance (tarea, grupo, CPU, dispositivo, global), dependencia, autoridad, coste, exclusividad, restricciones y efectos sobre otros contratos. Preferir controles locales cuando basten; un cambio global necesita comprobar compatibilidad de todas las actividades afectadas. Si no hay recursos o garantías, rechazar, aplazar o acordar degradación; no simular éxito. La configuración de los demonios de negociación sigue siendo ADMIN; COMM no recibe por ello acceso ilimitado al kernel. ROOT conserva ejecución y protección materiales.

P: contrato declarativo candidato en /LoaD/ con versión, identidad de compatibilidad, requisitos/alternativas, ámbito, solicitante y beneficiario, límites, mecanismo y ejecutor autorizado, comprobaciones, estado esperado, evidencia y política de retirada. No se aprueba formato ni API. Antes de aplicar: inventario y lectura de estado, validación y admisión, concurrencia controlada, aplicación acotada, verificación y registro. Ante fallo, compensar los cambios reversibles y declarar explícitamente los irreversibles o indeterminados. No prometer transacciones atómicas de múltiples sysfs/sysctl ni restauración de actividad perdida.

La RAM semiótica, Token, Feed y tablas son una línea de relación por investigar; no se les asignan significados adicionales ni esquema de implementación. Alfa podría contribuir con evidencia sobre suficiencia o regresión cuando exista y esté autorizado; no dicta autoridad ni es requisito para metaconfigurar.

## 4. Programa de ensayos (P, no E)

Gentoo mantiene su prioridad: G01–G04 (GCC, Kbuild, Portage y registro de evidencia). Ampliar el atlas CONFIG_* con condiciones de ejecución, alcance, interfaz, dependencias, efecto, permisos, reversibilidad y prueba, conservando la distinción entre opción configurada y capacidad realmente presente. No modificar la cola de traducción GCC.

1. Preparar VM o máquina de ensayo recuperable, copia de configuración y consola de rescate; identificar versión, fuente, .config, hash del artefacto arrancado y boot_id. Inventariar mecanismos antes de efectuar cambios. Comparar únicamente mediciones con variables controladas; no inferir identidad del binario a partir de uname.
2. Diseñar experimentos A/B/A (base, cambio autorizado, restitución comprobada) para CPU, memoria, I/O, energía, IRQ, servicios, gráficos y latencia. Establecer métricas y umbrales por caso antes de ejecutar; repetir con cargas concurrentes, controlar frecuencia, temperatura, drivers y estado de servicios.
3. Medir planificación con cyclictest/rtla timerlat/osnoise si están disponibles; para audio, además, xruns, latencia extremo a extremo, configuración de búfer y grafo efectivo. Registrar distribución de latencias, percentiles, máximos, carga y errores. Un máximo observado no es garantía de tiempo real duro.
4. Verificar identidad del kernel y boot_id; que se respetan contratos ajenos, que los cambios efectivos coinciden con lo declarado y que el retorno funciona o declara su límite. Ensayar solicitudes incompatibles, ausencia de mecanismo, revocación y recuperación sin tocar producción. Las prioridades RT, cambios globales y retirada de módulos requieren controles específicos y acceso de recuperación.
5. Contrastar separadamente en Slackware, Arch y LFS (LFS como referencia del fundamento vanilla, no cuarta filosofía conmutable); no transferir resultados. Estudiar capacidad distributiva añadida dentro y fuera del conjunto compilado de xGNUpeD como casos distintos.

Criterio: demostrar transiciones específicas con un mismo binario y arranque, sin confundir las mejoras de usuario con cambios kernel ni extrapolar una prueba de audio a todo el potencial dinámico. No se han ejecutado ensayos ni se prescribe aquí una configuración de producción.

## 5. Valoración editorial

La hipótesis merece publicación como principio arquitectónico y programa falsable: no depende de inventar desde cero mecanismos de Linux, pero sí requiere demostrar una composición contractual segura y verificable. Se conserva el modelo previo de compatibilidad y las competencias ROOT/COMM/ADMIN. La capacidad de modificar cada parámetro, la conmutación sin interrupción y la materialización completa de anillos e instancias no están acreditadas.

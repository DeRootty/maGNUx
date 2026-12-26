# perf_event_open(2) — cotejo documental parcial

[Registro central](cotejo-directo.md) · [Borrador íntegro](../perf_event_open.md) · [Original roff](../original/perf_event_open.2)

**21-12-2026. Pendiente de cotejo completo.** Esta página permanece entre las 41 pendientes del acumulado de 460/501. El fragmento que figura a continuación está cotejado con el original, pero aún no se ha integrado en el manual español ni se ha actualizado su estado en metadatos. Las pruebas de ejecución y la revisión humana quedan pendientes.

Autoría del original: Copyright 2012, Vincent Weaver <vincent.weaver@maine.edu>; Copyright, the authors of the Linux man-pages project. Licencia original: [GPL-2.0-or-later](../licencias/GPL-2.0-or-later.txt).

## Punto de continuidad

- Base de trabajo: [97c46f667d8537404f816439786f423e1713583f](https://github.com/DeRootty/maGNUx/commit/97c46f667d8537404f816439786f423e1713583f).
- Edición: Linux man-pages 6.20, ruta `man/man2/perf_event_open.2`.
- Original: blob `dc9e69b75072a68dcf19543f4e05f1fd31228e9b`. SHA-256 `f804cde9c3d0cc934d93525eb70e9be34daadb9cacd54c38eb4ca313c2aee85e`.
- Borrador español: blob `496bb9ec894fbfa8bec44e14c000955aeb9d0f08`. SHA-256 `9c1914c56c9d9ffafab8fe81b8331666d1e190989de847008971bc87fb67625e`.
- Tramo cotejado: líneas 7–767 del roff (NAME, LIBRARY, SYNOPSIS, DESCRIPTION y la parte de Arguments que comprende pid, cpu, group_fd, flags, la declaración de perf_event_attr, type, size, config, los campos de sondas y sample_period/sample_freq).
- Correspondencia en el borrador anterior: líneas 11–502, ambas incluidas. El texto entre los marcadores HTML de este informe sustituirá exactamente ese tramo cuando se integre el cotejo completo, conservando el encabezamiento y la atribución del manual.
- Siguiente tramo: línea 768 del roff, entrada `sample_type` (campo en la línea 769); línea 504 del borrador anterior. Comprobar las huellas citadas antes de usar este fragmento. Si el borrador cambia, volver a resolver los límites por contenido.
- Se comprobaron los cuatro bloques literales de este tramo, incluidos la declaración de la estructura y la ecuación de configuración de caché. Los demás apartados y bloques aún no se consideran cotejados en esta revisión.

### Discrepancias corregidas en el tramo

- Se recuperaron los seis casos de pid/cpu y la distinción proceso/hilo, las condiciones de permisos y la planificación conjunta de los eventos.
- Se restituyó el sentido de los indicadores PERF_FLAG_* y el contexto de la restricción de permisos de cgroup.
- Se corrigieron los significados de instrucciones retiradas, ciclos bloqueados, puntos de traza, fallos de página mayores y menores, cachés, cambios de contexto y identificadores de PMU. Se conservó la ruta con sus dos comodines de debugfs y la ecuación con desplazamientos y OR bit a bit.
- Se recuperó el sentido del período y frecuencia de muestreo y el ritmo de ajuste basado en ticks del temporizador.

## Texto revisado para integración posterior

<!-- BEGIN PERF_EVENT_OPEN REPLACEMENT 11-502 -->
## Nombre

`perf_event_open` - configurar la monitorización del rendimiento

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <linux/perf_event.h>    /* Definition of PERF_* constants */
#include <linux/hw_breakpoint.h> /* Definition of HW_* constants */
#include <sys/syscall.h>         /* Definition of SYS_* constants */
#include <unistd.h>
```

```
int syscall(SYS_perf_event_open, struct perf_event_attr *attr,
            pid_t pid, int cpu, int group_fd, unsigned long flags);
```

*Nota.* glibc no proporciona una función envoltorio para `perf_event_open()`, por lo que es necesario utilizar `syscall(2)`.

## Descripción

Dada una lista de parámetros, `perf_event_open()` devuelve un descriptor de archivo que se utilizará en llamadas al sistema posteriores (`read(2)`, `mmap(2)`, `prctl(2)`, `fcntl(2)`, etc.).

Una llamada a `perf_event_open()` crea un descriptor de archivo que permite realizar mediciones de rendimiento. Cada descriptor de archivo corresponde a un evento que se mide. Estos eventos pueden agruparse para medir varios eventos simultáneamente.

Los eventos pueden habilitarse y deshabilitarse de dos maneras, mediante `ioctl(2)` y mediante `prctl(2)`. Cuando un evento está deshabilitado, no cuenta ni genera desbordamientos, pero sigue existiendo y conserva el valor de su contador.

Hay dos clases de eventos, los de recuento y los de muestreo. Un evento de recuento se utiliza para contar el número total de eventos que se producen. En general, los resultados de un evento de recuento se recogen mediante una llamada a `read(2)`. Un evento de muestreo escribe periódicamente mediciones en un búfer al que se puede acceder mediante `mmap(2)`.

### Argumentos

Los argumentos `pid` y `cpu` permiten especificar el proceso y la CPU que se van a monitorizar.

`pid == 0` y `cpu == -1`

: Mide el proceso o hilo invocante en cualquier CPU.

`pid == 0` y `cpu >= 0`

: Mide el proceso o hilo invocante solo cuando se ejecuta en la CPU especificada.

`pid > 0` y `cpu == -1`

: Mide el proceso o hilo especificado en cualquier CPU.

`pid > 0` y `cpu >= 0`

: Mide el proceso o hilo especificado solo cuando se ejecuta en la CPU especificada.

`pid == -1` y `cpu >= 0`

: Mide todos los procesos o hilos en la CPU especificada. Esto requiere la capacidad `CAP_PERFMON` (desde Linux 5.8), la capacidad `CAP_SYS_ADMIN` o que `/proc/sys/kernel/perf_event_paranoid` tenga un valor menor que 1.

`pid == -1` y `cpu == -1`

: Esta configuración no es válida y devolverá un error.

Cuando `pid` es mayor que cero, el permiso para realizar esta llamada al sistema se rige por `CAP_PERFMON` (desde Linux 5.9) y, en versiones anteriores de Linux, por una comprobación del modo de acceso de ptrace `PTRACE_MODE_READ_REALCREDS`. Véase `ptrace(2)`.

El argumento `group_fd` permite crear grupos de eventos. Un grupo de eventos tiene un evento que actúa como líder del grupo. El líder se crea primero, con `group_fd = -1`. Los demás miembros del grupo se crean mediante llamadas posteriores a `perf_event_open()` en las que `group_fd` se establece en el descriptor de archivo del líder del grupo. (Un evento independiente se crea con `group_fd = -1` y se considera un grupo de un solo miembro.) Un grupo de eventos se planifica en la CPU como una unidad: solo se programará en ella si todos los eventos del grupo pueden programarse en la CPU. De este modo, los valores de los eventos miembros se pueden comparar entre sí con sentido (sumarlos, dividirlos para obtener cocientes, etc.), puesto que han contado eventos para el mismo conjunto de instrucciones ejecutadas.

El argumento `flags` se forma combinando mediante OR bit a bit cero o más de los siguientes valores.

`PERF_FLAG_FD_CLOEXEC` (desde Linux 3.14)

: Este indicador activa el cierre durante exec (close-on-exec) para el descriptor de archivo del evento creado, de modo que el descriptor se cierra automáticamente al ejecutar `execve(2)`. Establecer los indicadores de cierre durante exec en el momento de la creación, en lugar de hacerlo posteriormente mediante `fcntl(2)`, evita posibles condiciones de carrera en las que el hilo invocante llama a `perf_event_open()` y a `fcntl(2)` al mismo tiempo que otro hilo llama a `fork(2)` y después a `execve(2)`.

`PERF_FLAG_FD_NO_GROUP`

: Este indicador ordena al evento ignorar el parámetro `group_fd` excepto para configurar la redirección de salida mediante el indicador `PERF_FLAG_FD_OUTPUT`.

`PERF_FLAG_FD_OUTPUT` (defectuoso desde Linux 2.6.35)

: Este indicador redirige las muestras de salida del evento para incluirlas en el búfer mmap del evento especificado por `group_fd`.

`PERF_FLAG_PID_CGROUP` (desde Linux 2.6.39)

: Este indicador activa la monitorización de todo el sistema por contenedor. Un contenedor es una abstracción que aísla un conjunto de recursos (CPU, memoria, etc.) para permitir un control más detallado. En este modo, el evento solo se mide si el hilo que se ejecuta en la CPU monitorizada pertenece al contenedor designado (cgroup). El cgroup se identifica pasando un descriptor de archivo abierto sobre su directorio en el sistema de archivos cgroupfs. Por ejemplo, si el cgroup que se va a monitorizar se llama `test`, se debe pasar como parámetro `pid` un descriptor de archivo abierto sobre `/dev/cgroup/test` (suponiendo que cgroupfs esté montado en `/dev/cgroup`). La monitorización de cgroups solo está disponible para eventos de todo el sistema y, por tanto, puede requerir permisos adicionales.

La estructura `perf_event_attr` proporciona información detallada de configuración sobre el evento que se está creando.

```
struct perf_event_attr {

    __u32 type;                 /* Type of event */

    __u32 size;                 /* Size of attribute structure */

    __u64 config;               /* Type-specific configuration */

    union {

        __u64 sample_period;    /* Period of sampling */

        __u64 sample_freq;      /* Frequency of sampling */

    };

    __u64 sample_type;  /* Specifies values included in sample */

    __u64 read_format;  /* Specifies values returned in read */

    __u64 disabled       : 1,   /* off by default */

          inherit        : 1,   /* children inherit it */

          pinned         : 1,   /* must always be on PMU */

          exclusive      : 1,   /* only group on PMU */

          exclude_user   : 1,   /* don't count user */

          exclude_kernel : 1,   /* don't count kernel */

          exclude_hv     : 1,   /* don't count hypervisor */

          exclude_idle   : 1,   /* don't count when idle */

          mmap           : 1,   /* include mmap data */

          comm           : 1,   /* include comm data */

          freq           : 1,   /* use freq, not period */

          inherit_stat   : 1,   /* per task counts */

          enable_on_exec : 1,   /* next exec enables */

          task           : 1,   /* trace fork/exit */

          watermark      : 1,   /* wakeup_watermark */

          precise_ip     : 2,   /* skid constraint */

          mmap_data      : 1,   /* non-exec mmap data */

          sample_id_all  : 1,   /* sample_type all events */

          exclude_host   : 1,   /* don't count in host */

          exclude_guest  : 1,   /* don't count in guest */

          exclude_callchain_kernel : 1,

                                /* exclude kernel callchains */

          exclude_callchain_user   : 1,

                                /* exclude user callchains */

          mmap2          :  1,  /* include mmap with inode data */

          comm_exec      :  1,  /* flag comm events that are

                                   due to exec */

          use_clockid    :  1,  /* use clockid for time fields */

          context_switch :  1,  /* context switch data */

          write_backward :  1,  /* Write ring buffer from end

                                   to beginning */

          namespaces     :  1,  /* include namespaces data */

          ksymbol        :  1,  /* include ksymbol events */

          bpf_event      :  1,  /* include bpf events */

          aux_output     :  1,  /* generate AUX records

                                   instead of events */

          cgroup         :  1,  /* include cgroup events */

          text_poke      :  1,  /* include text poke events */

          build_id       :  1,  /* use build id in mmap2 events */

          inherit_thread :  1,  /* children only inherit */

                                /* if cloned with CLONE_THREAD */

          remove_on_exec :  1,  /* event is removed from task

                                   on exec */

          sigtrap        :  1,  /* send synchronous SIGTRAP

                                   on event */

          __reserved_1   : 26;

    union {

        __u32 wakeup_events;    /* wakeup every n events */

        __u32 wakeup_watermark; /* bytes before wakeup */

    };

    __u32     bp_type;          /* breakpoint type */

    union {

        __u64 bp_addr;          /* breakpoint address */

        __u64 kprobe_func;      /* for perf_kprobe */

        __u64 uprobe_path;      /* for perf_uprobe */

        __u64 config1;          /* extension of config */

    };

    union {

        __u64 bp_len;           /* breakpoint size */

        __u64 kprobe_addr;      /* with kprobe_func == NULL */

        __u64 probe_offset;     /* for perf_[k,u]probe */

        __u64 config2;          /* extension of config1 */

    };

    __u64 branch_sample_type;   /* enum perf_branch_sample_type */

    __u64 sample_regs_user;     /* user regs to dump on samples */

    __u32 sample_stack_user;    /* size of stack to dump on

                                   samples */

    __s32 clockid;              /* clock to use for time fields */

    __u64 sample_regs_intr;     /* regs to dump on samples */

    __u32 aux_watermark;        /* aux bytes before wakeup */

    __u16 sample_max_stack;     /* max frames in callchain */

    __u16 __reserved_2;         /* align to u64 */

    __u32 aux_sample_size;      /* max aux sample size */

    __u32 __reserved_3;         /* align to u64 */

    __u64 sig_data;             /* user data for sigtrap */
};
```

Los campos de la estructura `perf_event_attr` se describen con más detalle a continuación.

`type`

: Este campo especifica el tipo general del evento. Puede adoptar uno de los valores siguientes.

`PERF_TYPE_HARDWARE`

: Indica uno de los eventos de hardware «generalizados» que proporciona el núcleo. Véase la definición del campo `config` para más detalles.

`PERF_TYPE_SOFTWARE`

: Indica uno de los eventos definidos por software que proporciona el núcleo (incluso si no hay compatibilidad de hardware disponible).

`PERF_TYPE_TRACEPOINT`

: Indica un punto de traza proporcionado por la infraestructura de puntos de traza del núcleo.

`PERF_TYPE_HW_CACHE`

: Indica un evento de caché de hardware. Tiene una codificación especial que se describe en la definición del campo `config`.

`PERF_TYPE_RAW`

: Indica un evento «raw» específico de la implementación, especificado en el campo `config`.

`PERF_TYPE_BREAKPOINT` (desde Linux 2.6.33)

: Indica un punto de ruptura de hardware proporcionado por la CPU. Los puntos de ruptura pueden corresponder a accesos de lectura o escritura a una dirección, así como a la ejecución de una instrucción en una dirección.

PMU dinámica

: Desde Linux 2.6.38, `perf_event_open()` admite varias PMU (unidades de monitorización del rendimiento). Para ello se puede utilizar en el campo `type` un valor exportado por el núcleo que indique qué PMU debe utilizarse. El valor se puede encontrar en el sistema de archivos sysfs. Hay un subdirectorio por cada instancia de PMU bajo `/sys/bus/event_source/devices`. En cada subdirectorio hay un archivo `type` cuyo contenido es un entero que se puede utilizar en el campo `type`. Por ejemplo, `/sys/bus/event_source/devices/cpu/type` contiene el valor correspondiente a la PMU del núcleo de la CPU, que suele ser 4.

`kprobe`

`uprobe` (ambos desde Linux 4.17)

: Estas dos PMU dinámicas crean una kprobe o uprobe y la asocian al descriptor de archivo generado por `perf_event_open()`. La kprobe o uprobe se destruirá cuando se destruya el descriptor de archivo. Véanse los campos `kprobe_func`, `uprobe_path`, `kprobe_addr` y `probe_offset` para más detalles.

`size`

: El tamaño de la estructura `perf_event_attr`, para mantener la compatibilidad con versiones anteriores y posteriores. Debe establecerse mediante `sizeof(struct perf_event_attr)` para que el núcleo conozca el tamaño de la estructura en el momento de la compilación.

: La macro relacionada `PERF_ATTR_SIZE_VER0` está definida con el valor 64, que era el tamaño de la primera estructura publicada. `PERF_ATTR_SIZE_VER1` vale 72 y corresponde a la incorporación de los puntos de ruptura en Linux 2.6.33. `PERF_ATTR_SIZE_VER2` vale 80 y corresponde a la incorporación del muestreo de saltos en Linux 3.4. `PERF_ATTR_SIZE_VER3` vale 96 y corresponde a la incorporación de `sample_regs_user` y `sample_stack_user` en Linux 3.7. `PERF_ATTR_SIZE_VER4` vale 104 y corresponde a la incorporación de `sample_regs_intr` en Linux 3.19. `PERF_ATTR_SIZE_VER5` vale 112 y corresponde a la incorporación de `aux_watermark` en Linux 4.1.

`config`

: Especifica el evento deseado en combinación con el campo `type`. Los campos `config1` y `config2` también se tienen en cuenta cuando 64 bits no son suficientes para especificar plenamente el evento. La codificación de estos campos depende del evento.

: Hay varias formas de establecer el campo `config`, que dependen del valor del campo `type` descrito anteriormente. A continuación se presentan distintas configuraciones posibles de `config` según el valor de `type`.

: Si `type` es `PERF_TYPE_HARDWARE`, se mide uno de los eventos generalizados de hardware de la CPU. No todos están disponibles en todas las plataformas. Se establece `config` en uno de los valores siguientes.

`PERF_COUNT_HW_CPU_CYCLES`

: Ciclos totales. Hay que tener cuidado con lo que sucede durante el escalado de frecuencia de la CPU.

`PERF_COUNT_HW_INSTRUCTIONS`

: Instrucciones retiradas. Hay que tener precaución, pues pueden verse afectadas por diversas circunstancias, especialmente los recuentos de interrupciones de hardware.

`PERF_COUNT_HW_CACHE_REFERENCES`

: Accesos a la caché. Normalmente indica accesos a la caché de último nivel, aunque puede variar según la CPU. Puede incluir precargas y mensajes de coherencia. Esto depende, nuevamente, del diseño de la CPU.

`PERF_COUNT_HW_CACHE_MISSES`

: Fallos de caché. Normalmente indica fallos en la caché de último nivel. Está previsto utilizarlo junto con el evento `PERF_COUNT_HW_CACHE_REFERENCES` para calcular las tasas de fallos de caché.

`PERF_COUNT_HW_BRANCH_INSTRUCTIONS`

: Instrucciones de salto retiradas. Antes de Linux 2.6.35 utilizaba el evento equivocado en los procesadores AMD.

`PERF_COUNT_HW_BRANCH_MISSES`

: Instrucciones de salto cuya predicción fue incorrecta.

`PERF_COUNT_HW_BUS_CYCLES`

: Ciclos de bus, que pueden ser distintos de los ciclos totales.

`PERF_COUNT_HW_STALLED_CYCLES_FRONTEND` (desde Linux 3.0)

: Ciclos de bloqueo durante la emisión de instrucciones.

`PERF_COUNT_HW_STALLED_CYCLES_BACKEND` (desde Linux 3.0)

: Ciclos de bloqueo durante la retirada de instrucciones.

`PERF_COUNT_HW_REF_CPU_CYCLES` (desde Linux 3.3)

: Ciclos totales, sin verse afectados por el escalado de frecuencia de la CPU.

: Si `type` es `PERF_TYPE_SOFTWARE`, se miden eventos de software proporcionados por el núcleo. Se establece `config` en uno de los valores siguientes.

`PERF_COUNT_SW_CPU_CLOCK`

: Informa del reloj de la CPU, un temporizador de alta resolución por CPU.

`PERF_COUNT_SW_TASK_CLOCK`

: Proporciona un recuento de reloj específico de la tarea en ejecución.

`PERF_COUNT_SW_PAGE_FAULTS`

: Informa del número de fallos de página.

`PERF_COUNT_SW_CONTEXT_SWITCHES`

: Cuenta los cambios de contexto. Hasta Linux 2.6.34, todos se notificaban como eventos del espacio de usuario. Después se notifican como eventos producidos en el núcleo.

`PERF_COUNT_SW_CPU_MIGRATIONS`

: Informa del número de veces que el proceso ha migrado a una nueva CPU.

`PERF_COUNT_SW_PAGE_FAULTS_MIN`

: Cuenta los fallos de página menores. Para resolverlos no se necesitó realizar E/S de disco.

`PERF_COUNT_SW_PAGE_FAULTS_MAJ`

: Cuenta los fallos de página mayores. Para resolverlos se necesitó realizar E/S de disco.

`PERF_COUNT_SW_ALIGNMENT_FAULTS` (desde Linux 2.6.33)

: Cuenta los fallos de alineación. Se producen al realizar accesos a memoria no alineados. El núcleo puede tratarlos, pero se reduce el rendimiento. Esto solo sucede en algunas arquitecturas (nunca en x86).

`PERF_COUNT_SW_EMULATION_FAULTS` (desde Linux 2.6.33)

: Cuenta los fallos de emulación. A veces el núcleo intercepta las instrucciones no implementadas y las emula para el espacio de usuario. Esto puede perjudicar el rendimiento.

`PERF_COUNT_SW_DUMMY` (desde Linux 3.12)

: Es un evento de relleno que no cuenta nada. Los tipos de registro de muestras informativas, como mmap o comm, deben estar asociados a un evento activo. Este evento ficticio permite recoger tales registros sin necesitar un evento de recuento.

`PERF_COUNT_SW_BPF_OUTPUT` (desde Linux 4.4)

: Se utiliza para generar datos de muestras en bruto desde BPF. Los programas BPF pueden escribir en este evento mediante la función auxiliar `bpf_perf_event_output`.

`PERF_COUNT_SW_CGROUP_SWITCHES` (desde Linux 5.13)

: Cuenta los cambios de contexto hacia una tarea de un cgroup distinto. En otras palabras, si la siguiente tarea pertenece al mismo cgroup, no contará el cambio.

Si `type` es `PERF_TYPE_TRACEPOINT`, se miden los puntos de traza del núcleo. El valor que debe utilizarse en `config` se puede obtener en `tracing/events/*/*/id` dentro de debugfs, si ftrace está habilitado en el núcleo.

Si `type` es `PERF_TYPE_HW_CACHE`, se mide un evento de la caché de hardware de la CPU. Para calcular el valor adecuado de `config` se utiliza la siguiente ecuación.

```
config = (perf_hw_cache_id) |

         (perf_hw_cache_op_id << 8) |

         (perf_hw_cache_op_result_id << 16);
```

El valor de `perf_hw_cache_id` es uno de los siguientes.

`PERF_COUNT_HW_CACHE_L1D`

: Para medir la caché de datos de nivel 1.

`PERF_COUNT_HW_CACHE_L1I`

: Para medir la caché de instrucciones de nivel 1.

`PERF_COUNT_HW_CACHE_LL`

: Para medir la caché de último nivel.

`PERF_COUNT_HW_CACHE_DTLB`

: Para medir la TLB de datos.

`PERF_COUNT_HW_CACHE_ITLB`

: Para medir la TLB de instrucciones.

`PERF_COUNT_HW_CACHE_BPU`

: Para medir la unidad de predicción de saltos.

`PERF_COUNT_HW_CACHE_NODE` (desde Linux 3.1)

: Para medir los accesos a memoria local.

El valor de `perf_hw_cache_op_id` es uno de los siguientes.

`PERF_COUNT_HW_CACHE_OP_READ`

: Para accesos de lectura.

`PERF_COUNT_HW_CACHE_OP_WRITE`

: Para accesos de escritura.

`PERF_COUNT_HW_CACHE_OP_PREFETCH`

: Para accesos de precarga.

El valor de `perf_hw_cache_op_result_id` es uno de los siguientes.

`PERF_COUNT_HW_CACHE_RESULT_ACCESS`

: Para medir los accesos.

`PERF_COUNT_HW_CACHE_RESULT_MISS`

: Para medir los fallos.

Si `type` es `PERF_TYPE_RAW`, se necesita un valor «raw» personalizado de `config`. La mayoría de las CPU admite eventos no cubiertos por los eventos «generalizados». Estos dependen de la implementación. Véase el manual de la CPU (por ejemplo, la documentación Intel Volume 3B o la AMD BIOS and Kernel Developer Guide). La biblioteca libpfm4 puede utilizarse para traducir el nombre usado en los manuales de arquitectura al valor hexadecimal raw que `perf_event_open()` espera en este campo.

Si `type` es `PERF_TYPE_BREAKPOINT`, se deja `config` establecido en cero. Sus parámetros se establecen en otros campos.

Si `type` es `kprobe` o `uprobe`, se activa `retprobe` (bit 0 de `config`, véase `/sys/bus/event_source/devices/[k,u]probe/format/retprobe`) para kretprobe o uretprobe. Véanse los campos `kprobe_func`, `uprobe_path`, `kprobe_addr` y `probe_offset` para más detalles.

`kprobe_func`

`uprobe_path`

`kprobe_addr`

`probe_offset`

: Estos campos describen la kprobe o uprobe de las PMU dinámicas `kprobe` y `uprobe`. Para `kprobe`, se utiliza `kprobe_func` junto con `probe_offset`, o se utiliza `kprobe_addr` y se deja `kprobe_func` con el valor `NULL`. Para `uprobe`, se utilizan `uprobe_path` y `probe_offset`.

`sample_period`

`sample_freq`

: Un evento de muestreo genera una notificación de desbordamiento cada N eventos, donde N viene dado por `sample_period`. Un evento de muestreo tiene `sample_period > 0`. Cuando se produce un desbordamiento, los datos solicitados se registran en el búfer mmap. El campo `sample_type` controla qué datos se registran en cada desbordamiento.

: Puede utilizarse `sample_freq` si se desea emplear una frecuencia en lugar de un período. En este caso se activa el indicador `freq`. El núcleo ajustará el período de muestreo para intentar alcanzar la frecuencia deseada. El ajuste se realiza al ritmo de los ticks del temporizador.
<!-- END PERF_EVENT_OPEN REPLACEMENT 11-502 -->

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../../README.md) · [Índice de sección](README.md)

<!-- magnux:navigation:end -->

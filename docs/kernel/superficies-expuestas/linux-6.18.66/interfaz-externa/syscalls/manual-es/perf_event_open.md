# perf_event_open(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/perf_event_open.2) · [Fuentes](../fuentes-man-pages.md)

**Cotejo directo completo por asistente, 22-12-2026 (CD-20261222-119). Revisión semántica humana pendiente.** Traducción inicial automática del 17-12-2026; cotejada y rectificada frente al original roff, conservando los bloques literales. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original. [Registro del cotejo](auditoria-semantica/cotejo-directo-119.md).

Autoría: Copyright 2012, Vincent Weaver <vincent.weaver@maine.edu>; Copyright, the authors of the Linux man-pages project. Licencia original: [GPL-2.0-or-later](licencias/GPL-2.0-or-later.txt)

Fuente exacta: `man/man2/perf_event_open.2`; SHA-256 `f804cde9c3d0cc934d93525eb70e9be34daadb9cacd54c38eb4ca313c2aee85e`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 12; segmentos con conservación literal por fragmentos: 11.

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

`sample_type`

: Los distintos bits de este campo especifican qué valores se incluirán en la muestra. Se registrarán en un búfer circular, accesible desde el espacio de usuario mediante `mmap(2)`. El orden en que se guardan los valores en la muestra se documenta más adelante en el apartado «Disposición del área MMAP»; no coincide con el orden de `enum perf_event_sample_format`.

`PERF_SAMPLE_IP`

: Registra el puntero de instrucción.

`PERF_SAMPLE_TID`

: Registra los identificadores de proceso e hilo.

`PERF_SAMPLE_TIME`

: Registra una marca de tiempo.

`PERF_SAMPLE_ADDR`

: Registra una dirección, si procede.

`PERF_SAMPLE_READ`

: Registra los valores de los contadores de todos los eventos de un grupo, no solamente del líder del grupo.

`PERF_SAMPLE_CALLCHAIN`

: Registra la cadena de llamadas (traza retrospectiva de la pila).

`PERF_SAMPLE_ID`

: Registra un identificador único del líder del grupo del evento abierto.

`PERF_SAMPLE_CPU`

: Registra el número de CPU.

`PERF_SAMPLE_PERIOD`

: Registra el período de muestreo actual.

`PERF_SAMPLE_STREAM_ID`

: Registra un identificador único para el evento abierto. A diferencia de `PERF_SAMPLE_ID`, se devuelve el identificador real del evento y no el del líder del grupo. Este identificador es el mismo que devuelve `PERF_FORMAT_ID`.

`PERF_SAMPLE_RAW`

: Registra datos adicionales, si procede. Normalmente los devuelven eventos de puntos de traza.

`PERF_SAMPLE_BRANCH_STACK` (desde Linux 3.4)

: Proporciona un registro de las bifurcaciones recientes, según lo proporciona el hardware de muestreo de bifurcaciones de la CPU (por ejemplo, Intel Last Branch Record). No todo el hardware admite esta funcionalidad.

: Véase el campo `branch_sample_type` para saber cómo filtrar las bifurcaciones que se comunican.

`PERF_SAMPLE_REGS_USER` (desde Linux 3.7)

: Registra el estado actual de los registros de CPU de nivel de usuario (los valores del proceso antes de la llamada al núcleo).

`PERF_SAMPLE_STACK_USER` (desde Linux 3.7)

: Registra la pila de nivel de usuario, permitiendo reconstruir su secuencia de llamadas (stack unwinding).

`PERF_SAMPLE_WEIGHT` (desde Linux 3.10)

: Registra un valor de peso proporcionado por el hardware que expresa lo costoso que fue el evento muestreado. Esto permite que el hardware destaque los eventos costosos en un perfil.

`PERF_SAMPLE_DATA_SRC` (desde Linux 3.10)

: Registra el origen de los datos: el lugar de la jerarquía de memoria del que procedían los datos asociados a la instrucción muestreada. Solo está disponible si el hardware subyacente admite esta funcionalidad.

`PERF_SAMPLE_IDENTIFIER` (desde Linux 3.12)

: Coloca el valor `SAMPLE_ID` en una posición fija del registro, al principio si se trata de un evento de muestra o al final si no lo es.

: Esto era necesario porque un flujo de muestras podía contener registros de distintas fuentes de eventos con diferentes ajustes de `sample_type`. No era posible analizar correctamente el flujo de eventos porque para encontrar `SAMPLE_ID` se necesitaba conocer el formato del registro, pero no se podía determinar el formato sin saber a qué evento pertenecía la muestra (lo que provocaba una dependencia circular).

: El ajuste `PERF_SAMPLE_IDENTIFIER` hace que siempre sea posible analizar el flujo de eventos al situar `SAMPLE_ID` en una ubicación fija, aunque ello suponga duplicar los valores `SAMPLE_ID` en los registros.

`PERF_SAMPLE_TRANSACTION` (desde Linux 3.13)

: Registra los motivos de los eventos de aborto de memoria transaccional (por ejemplo, del soporte de memoria transaccional Intel TSX).

: El ajuste `precise_ip` debe ser mayor que 0 y debe medirse un evento de aborto de memoria transaccional; de lo contrario, no se registrará ningún valor. Obsérvese también que algunas mediciones perf_event, como el recuento de ciclos muestreado, pueden causar abortos ajenos a la medición (al provocar una interrupción durante una transacción).

`PERF_SAMPLE_REGS_INTR` (desde Linux 3.19)

: Registra un subconjunto del estado actual de los registros de CPU, según lo que especifica `sample_regs_intr`. A diferencia de `PERF_SAMPLE_REGS_USER`, los valores de registro devolverán el estado de los registros del núcleo si el desbordamiento ocurrió mientras se ejecutaba código del núcleo. Si la CPU admite el muestreo por hardware del estado de los registros (por ejemplo, PEBS en Intel x86) y `precise_ip` se establece en un valor superior a cero, los valores devueltos son los capturados por el hardware en el momento de la retirada de la instrucción muestreada.

`PERF_SAMPLE_PHYS_ADDR` (desde Linux 4.13)

: Registra la dirección física de los datos como en `PERF_SAMPLE_ADDR`.

`PERF_SAMPLE_CGROUP` (desde Linux 5.7)

: Registra el identificador de cgroup (perf_event) del proceso. Corresponde al campo `id` del evento `PERF_RECORD_CGROUP`.

`PERF_SAMPLE_DATA_PAGE_SIZE` (desde Linux 5.11)

: Registra el tamaño de página de los datos como en `PERF_SAMPLE_ADDR`.

`PERF_SAMPLE_CODE_PAGE_SIZE` (desde Linux 5.11)

: Registra el tamaño de página de la dirección del puntero de instrucción (ip), como en `PERF_SAMPLE_IP`.

`PERF_SAMPLE_WEIGHT_STRUCT` (desde Linux 5.12)

: Registra valores de peso proporcionados por el hardware, como `PERF_SAMPLE_WEIGHT`, pero puede representar varios valores en una estructura. Comparte el mismo espacio que `PERF_SAMPLE_WEIGHT`, por lo que los usuarios pueden aplicar uno u otro, pero no ambos. Tiene el siguiente formato y el significado de cada campo depende de la implementación del hardware:

```
union perf_sample_weight {

    u64  full;           /* PERF_SAMPLE_WEIGHT */

    struct {             /* PERF_SAMPLE_WEIGHT_STRUCT */

        u32  var1_dw;

        u16  var2_w;

        u16  var3_w;

    };
};
```

`read_format`

: Este campo especifica el formato de los datos devueltos por `read(2)` en un descriptor de archivo de `perf_event_open()`.

`PERF_FORMAT_TOTAL_TIME_ENABLED`

: Añade el campo de 64 bits `time_enabled`. Puede utilizarse para calcular totales estimados si la demanda supera los recursos de la PMU y se están multiplexando los eventos.

`PERF_FORMAT_TOTAL_TIME_RUNNING`

: Añade el campo de 64 bits `time_running`. Puede utilizarse para calcular totales estimados si la demanda supera los recursos de la PMU y se están multiplexando los eventos.

`PERF_FORMAT_ID`

: Añade un valor único de 64 bits que corresponde al grupo de eventos.

`PERF_FORMAT_GROUP`

: Permite leer los valores de todos los contadores de un grupo de eventos mediante una sola lectura.

`PERF_FORMAT_LOST` (desde Linux 6.0)

: Añade un valor de 64 bits que indica el número de muestras perdidas de este evento. Solo tiene sentido cuando está establecido `sample_period` o `sample_freq`.

`disabled`

: El bit `disabled` especifica si el contador comienza deshabilitado o habilitado. Si está deshabilitado, posteriormente puede habilitarse mediante `ioctl(2)`, `prctl(2)` o `enable_on_exec`.

: Al crear un grupo de eventos, normalmente se inicializa el líder del grupo con `disabled` establecido en 1 y los eventos hijos con `disabled` establecido en 0. Pese a que `disabled` sea 0, los eventos hijos no comenzarán hasta que se habilite el líder del grupo.

`inherit`

: El bit `inherit` especifica que este contador debe contar los eventos de las tareas hijas además de los de la tarea especificada. Solo se aplica a los nuevos hijos, no a los que ya existan al crear el contador (ni a los nuevos hijos de hijos ya existentes).

: La herencia no funciona para ciertas combinaciones de valores de `read_format`, como `PERF_FORMAT_GROUP`. Además, utilizarla junto con `cpu == -1` impide crear el búfer circular mmap utilizado para registrar eventos asíncronos en modo de muestreo.

`pinned`

: El bit `pinned` especifica que el contador debe estar siempre en la CPU si es posible. Solo se aplica a contadores de hardware y a líderes de grupo. Si no puede colocarse en la CPU un contador fijado (por ejemplo, porque no hay suficientes contadores de hardware o por un conflicto con otro evento), el contador entra en estado de error, en el que las lecturas devuelven fin de archivo (es decir, `read(2)` devuelve 0) hasta que el contador se habilite o deshabilite posteriormente.

`exclusive`

: El bit `exclusive` especifica que, cuando el grupo de este contador esté en la CPU, debe ser el único grupo que utilice los contadores de la CPU. En el futuro, esto puede permitir que los programas de monitorización admitan funcionalidades de la PMU que necesiten ejecutarse solas para no interferir con otros contadores de hardware.

: Obsérvese que muchas situaciones inesperadas pueden impedir que se ejecuten en absoluto los eventos con `exclusive` activado. Esto incluye a cualquier usuario que esté ejecutando una medición de todo el sistema, así como cualquier uso de los contadores de rendimiento por el núcleo (incluida la interfaz del temporizador de vigilancia NMI, habitualmente habilitada).

`exclude_user`

: Si se establece, el recuento excluye los eventos que ocurren en el espacio de usuario.

`exclude_kernel`

: Si se establece, el recuento excluye los eventos que ocurren en el espacio del núcleo.

`exclude_hv`

: Si se establece, el recuento excluye los eventos que ocurren en el hipervisor. Está destinado principalmente a las PMU con soporte integrado para ello (como POWER). En la mayoría de las máquinas se necesita soporte adicional para las mediciones del hipervisor.

`exclude_idle`

: Si se establece, no se cuentan eventos cuando la CPU está ejecutando la tarea inactiva. Aunque actualmente puede habilitarse para cualquier tipo de evento, se ignora en todos salvo los eventos de software.

`mmap`

: El bit `mmap` habilita la generación de muestras `PERF_RECORD_MMAP` para todas las llamadas a `mmap(2)` con `PROT_EXEC` establecido. Esto permite que las herramientas detecten nuevo código ejecutable que se está mapeando en un programa (por ejemplo, bibliotecas compartidas dinámicas), de modo que se pueda relacionar las direcciones con el código original.

`comm`

: El bit `comm` habilita el seguimiento del nombre de comando del proceso, según lo modifiquen las llamadas al sistema `execve(2)` y `prctl(PR_SET_NAME)`, así como las escrituras en `/proc/self/comm`. Si también se establece satisfactoriamente el indicador `comm_exec` (posible desde Linux 3.16), puede utilizarse el indicador misc `PERF_RECORD_MISC_COMM_EXEC` para distinguir el caso de `execve(2)` de los demás.

`freq`

: Si se establece este bit, se utiliza `sample_frequency` en lugar de `sample_period` al configurar el intervalo de muestreo (nombre de campo tal como aparece en el original; la estructura declara `sample_freq`).

`inherit_stat`

: Habilita guardar los recuentos de eventos al cambiar de contexto en las tareas heredadas. Solo tiene sentido si está establecido el campo `inherit`.

`enable_on_exec`

: Si se establece, se habilita automáticamente un contador después de una llamada a `execve(2)`.

`task`

: Si se establece, se incluyen notificaciones de fork/exit en el búfer circular.

`watermark`

: Si se establece, se produce una notificación de desbordamiento al cruzar el umbral `wakeup_watermark`. En caso contrario, se producen notificaciones de desbordamiento después de `wakeup_events` muestras.

`precise_ip` (desde Linux 2.6.35)

: Controla la magnitud del desfase de muestreo (skid). El desfase es el número de instrucciones que se ejecutan entre el momento en que ocurre un evento de interés y aquel en que el núcleo puede detenerse y registrar el evento. Un desfase menor es preferible y permite comunicar con mayor exactitud qué eventos corresponden a qué instrucciones, pero el hardware suele limitar cuán pequeño puede ser.

: Los valores posibles del campo son:

`0`

: `SAMPLE_IP` puede tener un desfase arbitrario.

`1`

: `SAMPLE_IP` debe tener un desfase constante.

`2`

: Se solicita que `SAMPLE_IP` tenga un desfase de 0.

`3`

: `SAMPLE_IP` debe tener un desfase de 0. Véase también la descripción de `PERF_RECORD_MISC_EXACT_IP`.

`mmap_data` (desde Linux 2.6.36)

: Es la contrapartida del campo `mmap`. Habilita la generación de muestras `PERF_RECORD_MMAP` para las llamadas a `mmap(2)` que no tienen establecido `PROT_EXEC` (por ejemplo, datos y memoria compartida SysV).

`sample_id_all` (desde Linux 2.6.38)

: Si se establece, también pueden incluirse TID, TIME, ID, STREAM_ID y CPU en registros distintos de `PERF_RECORD_SAMPLE` si se selecciona el `sample_type` correspondiente.

: Si se especifica `PERF_SAMPLE_IDENTIFIER`, se incluye un valor ID adicional como último valor para facilitar el análisis del flujo de registros. Esto puede hacer que el valor `id` aparezca dos veces.

: La disposición se describe mediante esta pseudoestructura:

```
struct sample_id {

    { u32 pid, tid; }   /* if PERF_SAMPLE_TID set */

    { u64 time;     }   /* if PERF_SAMPLE_TIME set */

    { u64 id;       }   /* if PERF_SAMPLE_ID set */

    { u64 stream_id;}   /* if PERF_SAMPLE_STREAM_ID set  */

    { u32 cpu, res; }   /* if PERF_SAMPLE_CPU set */

    { u64 id;       }   /* if PERF_SAMPLE_IDENTIFIER set */
};
    
```

`exclude_host` (desde Linux 3.2)

: Al efectuar mediciones que incluyan procesos que ejecutan instancias de máquinas virtuales (es decir, que han ejecutado una operación `KVM_RUN` de `ioctl(2)`), solo mide los eventos que ocurren dentro de una instancia invitada. Solo tiene sentido fuera de los invitados; este ajuste no modifica los recuentos obtenidos dentro de un invitado. Actualmente, esta funcionalidad solo existe en x86.

`exclude_guest` (desde Linux 3.2)

: Al efectuar mediciones que incluyan procesos que ejecutan instancias de máquinas virtuales (es decir, que han ejecutado una operación `KVM_RUN` de `ioctl(2)`), no mide los eventos que ocurren dentro de las instancias invitadas. Solo tiene sentido fuera de los invitados; este ajuste no modifica los recuentos obtenidos dentro de un invitado. Actualmente, esta funcionalidad solo existe en x86.

`exclude_callchain_kernel` (desde Linux 3.7)

: No incluye las cadenas de llamadas del núcleo.

`exclude_callchain_user` (desde Linux 3.7)

: No incluye las cadenas de llamadas del usuario.

`mmap2` (desde Linux 3.16)

: Genera un registro mmap ejecutable ampliado que contiene suficiente información adicional para identificar de manera única los mapeos compartidos. El indicador `mmap` también debe estar establecido para que funcione.

`comm_exec` (desde Linux 3.16)

: Es exclusivamente un indicador de detección de funcionalidad, que no cambia el comportamiento del núcleo. Si puede establecerse correctamente, cuando `comm` está habilitado se establecerá el indicador `PERF_RECORD_MISC_COMM_EXEC` en el campo `misc` de la cabecera de un registro comm si el evento de cambio de nombre comunicado fue causado por una llamada a `execve(2)`. Esto permite a las herramientas distinguir los diferentes tipos de cambio de nombre de procesos.

`use_clockid` (desde Linux 4.1)

: Permite seleccionar qué reloj interno de Linux se utilizará para generar marcas de tiempo mediante el campo `clockid`. Esto facilita correlacionar los tiempos de las muestras de perf con las marcas de tiempo generadas por otras herramientas.

`context_switch` (desde Linux 4.3)

: Habilita la generación de registros `PERF_RECORD_SWITCH` cuando se produce un cambio de contexto. También habilita la generación de registros `PERF_RECORD_SWITCH_CPU_WIDE` cuando se muestrea en modo de toda la CPU. Esta funcionalidad se suma a los puntos de traza y eventos de software existentes para medir cambios de contexto. La ventaja de este método es que proporciona información completa incluso con ajustes estrictos de `perf_event_paranoid`.

`write_backward` (desde Linux 4.6)

: Hace que el búfer circular se escriba desde el final hacia el principio. Esto permite la lectura de un búfer circular sobrescribible.

`namespaces` (desde Linux 4.11)

: Habilita la generación de registros `PERF_RECORD_NAMESPACES` cuando una tarea entra en un nuevo espacio de nombres. Cada espacio de nombres tiene una combinación de números de dispositivo e inodo.

`ksymbol` (desde Linux 5.0)

: Habilita la generación de registros `PERF_RECORD_KSYMBOL` cuando se registran o se anula el registro de nuevos símbolos del núcleo. Esto sirve para analizar funciones dinámicas del núcleo, como eBPF.

`bpf_event` (desde Linux 5.0)

: Habilita la generación de registros `PERF_RECORD_BPF_EVENT` cuando se carga o descarga un programa eBPF.

`aux_output` (desde Linux 5.4)

: Permite que los eventos normales (no AUX) generen datos para eventos AUX, si lo admite el hardware.

`cgroup` (desde Linux 5.7)

: Habilita la generación de registros `PERF_RECORD_CGROUP` cuando se crea (y se activa) un nuevo cgroup.

`text_poke` (desde Linux 5.8)

: Habilita la generación de registros `PERF_RECORD_TEXT_POKE` cuando hay un cambio en el segmento de texto del núcleo (es decir, código automodificable).

`build_id` (desde Linux 5.12)

: Cambia el contenido de `PERF_RECORD_MMAP2` para que contenga un identificador de compilación (build-id) en lugar de los números de dispositivo e inodo.

`inherit_thread` (desde Linux 5.13)

: Deshabilita la herencia del evento por parte de un proceso hijo. Solo heredarán el evento los nuevos hilos del mismo proceso (clonados con `CLONE_THREAD`).

`remove_on_exec` (desde Linux 5.13)

: Cierra el evento cuando se inicia una nueva imagen de proceso mediante `execve(2)`.

`sigtrap` (desde Linux 5.13)

: Habilita la entrega síncrona de la señal `SIGTRAP` al desbordarse el evento.

`wakeup_events`

`wakeup_watermark`

: Esta unión establece cuántas muestras (`wakeup_events`) o bytes (`wakeup_watermark`) se producen antes de que tenga lugar una notificación de desbordamiento. El bit indicador `watermark` selecciona cuál de los dos se utiliza.

: `wakeup_events` solo cuenta registros de tipo `PERF_RECORD_SAMPLE`. Para recibir notificaciones de desbordamiento de todos los tipos PERF_RECORD, selecciónese watermark y establézcase `wakeup_watermark` en 1.

: Antes de Linux 3.0, establecer `wakeup_events` en 0 daba como resultado que no se emitieran notificaciones de desbordamiento; los núcleos más recientes tratan 0 igual que 1.

`bp_type` (desde Linux 2.6.33)

: Selecciona el tipo de punto de interrupción, que puede ser uno de los siguientes:

`HW_BREAKPOINT_EMPTY`

: Ningún punto de interrupción.

`HW_BREAKPOINT_R`

: Cuenta al leer la ubicación de memoria.

`HW_BREAKPOINT_W`

: Cuenta al escribir en la ubicación de memoria.

`HW_BREAKPOINT_RW`

: Cuenta al leer o escribir en la ubicación de memoria.

`HW_BREAKPOINT_X`

: Cuenta al ejecutar código en la ubicación de memoria.

Los valores pueden combinarse mediante una operación OR bit a bit, pero no se permite combinar `HW_BREAKPOINT_R` o `HW_BREAKPOINT_W` con `HW_BREAKPOINT_X`.

`bp_addr` (desde Linux 2.6.33)

: Es la dirección del punto de interrupción. Para puntos de interrupción de ejecución, es la dirección en memoria de la instrucción de interés; para puntos de interrupción de lectura y escritura, es la dirección de memoria de la ubicación de interés.

`config1` (desde Linux 2.6.39)

: Se utiliza para configurar eventos que necesitan un registro adicional o que no caben de otro modo en el campo config ordinario. Los eventos raw `OFFCORE_EVENTS` en Nehalem/Westmere/SandyBridge utilizan este campo en Linux 3.3 y núcleos posteriores.

`bp_len` (desde Linux 2.6.33)

: Es el tamaño del punto de interrupción que se mide si `type` es `PERF_TYPE_BREAKPOINT`. Las opciones son `HW_BREAKPOINT_LEN_1`, `HW_BREAKPOINT_LEN_2`, `HW_BREAKPOINT_LEN_4` y `HW_BREAKPOINT_LEN_8`. Para un punto de interrupción de ejecución, establézcase en `sizeof(long)`.

`config2` (desde Linux 2.6.39)

: Es una extensión adicional del campo `config1`.

`branch_sample_type` (desde Linux 3.4)

: Si está habilitado `PERF_SAMPLE_BRANCH_STACK`, especifica qué bifurcaciones incluir en el registro de bifurcaciones.

: La primera parte del valor es el nivel de privilegios, que es una combinación de los valores enumerados a continuación. Si el usuario no establece explícitamente el nivel de privilegio, el núcleo utiliza el nivel del evento. El nivel de privilegio del evento y el de la bifurcación no tienen por qué coincidir.

`PERF_SAMPLE_BRANCH_USER`

: El destino de la bifurcación está en el espacio de usuario.

`PERF_SAMPLE_BRANCH_KERNEL`

: El destino de la bifurcación está en el espacio del núcleo.

`PERF_SAMPLE_BRANCH_HV`

: El destino de la bifurcación está en el hipervisor.

`PERF_SAMPLE_BRANCH_PLM_ALL`

: Valor de conveniencia que combina los tres valores anteriores mediante OR bit a bit.

Además del valor de privilegios, debe establecerse al menos uno de los siguientes bits.

`PERF_SAMPLE_BRANCH_ANY`

: Cualquier tipo de bifurcación.

`PERF_SAMPLE_BRANCH_ANY_CALL`

: Cualquier bifurcación de llamada (incluye llamadas directas, indirectas y saltos lejanos).

`PERF_SAMPLE_BRANCH_IND_CALL`

: Llamadas indirectas.

`PERF_SAMPLE_BRANCH_CALL` (desde Linux 4.4)

: Llamadas directas.

`PERF_SAMPLE_BRANCH_ANY_RETURN`

: Cualquier bifurcación de retorno.

`PERF_SAMPLE_BRANCH_IND_JUMP` (desde Linux 4.2)

: Saltos indirectos.

`PERF_SAMPLE_BRANCH_COND` (desde Linux 3.16)

: Bifurcaciones condicionales.

`PERF_SAMPLE_BRANCH_ABORT_TX` (desde Linux 3.11)

: Abortos de memoria transaccional.

`PERF_SAMPLE_BRANCH_IN_TX` (desde Linux 3.11)

: Bifurcación dentro de una transacción de memoria transaccional.

`PERF_SAMPLE_BRANCH_NO_TX` (desde Linux 3.11)

: Bifurcación fuera de una transacción de memoria transaccional.

`PERF_SAMPLE_BRANCH_CALL_STACK` (desde Linux 4.1)

: La bifurcación forma parte de una pila de llamadas generada por hardware. Requiere soporte de hardware, que según la fuente actualmente solo se encuentra en Intel x86 Haswell o más reciente.

`sample_regs_user` (desde Linux 3.7)

: Esta máscara de bits define el conjunto de registros de CPU de usuario que se volcarán en las muestras. La disposición de la máscara de registros depende de la arquitectura y se describe en el archivo de cabecera del núcleo `arch/ARCH/include/uapi/asm/perf_regs.h`.

`sample_stack_user` (desde Linux 3.7)

: Define el tamaño de la pila de usuario que se volcará si se especifica `PERF_SAMPLE_STACK_USER`.

`clockid` (desde Linux 4.1)

: Si está establecido `use_clockid`, este campo selecciona qué temporizador interno de Linux se utilizará para las marcas de tiempo. Los temporizadores disponibles se definen en `linux/time.h`; actualmente se admiten `CLOCK_MONOTONIC`, `CLOCK_MONOTONIC_RAW`, `CLOCK_REALTIME`, `CLOCK_BOOTTIME` y `CLOCK_TAI`.

`aux_watermark` (desde Linux 4.1)

: Especifica qué cantidad de datos se requiere para desencadenar una muestra `PERF_RECORD_AUX`.

`sample_max_stack` (desde Linux 4.8)

: Cuando `sample_type` incluye `PERF_SAMPLE_CALLCHAIN`, especifica cuántos marcos de pila se comunicarán al generar la cadena de llamadas.

`aux_sample_size` (desde Linux 5.5)

: Cuando está establecido el indicador `PERF_SAMPLE_AUX`, especifica el tamaño deseado de los datos AUX. Obsérvese que puede obtenerse una cantidad menor que el tamaño especificado.

`sig_data` (desde Linux 5.13)

: Estos datos se copiarán al manejador de señales del usuario (mediante `si_perf` de `siginfo_t`) para distinguir qué evento desencadenó la señal.

### Lectura de resultados

Una vez abierto un descriptor de archivo de `perf_event_open()`, se pueden leer los valores de los eventos desde dicho descriptor. Los valores disponibles se especifican mediante el campo `read_format` de la estructura `attr` en el momento de la apertura.

Si se intenta leer en un búfer que no es suficientemente grande para contener los datos, se produce el error `ENOSPC`.

La disposición de los datos devueltos por una lectura es la siguiente:

Si se especificó `PERF_FORMAT_GROUP` para permitir leer todos los eventos de un grupo a la vez:

```
struct read_format {

    u64 nr;            /* The number of events */

    u64 time_enabled;  /* if PERF_FORMAT_TOTAL_TIME_ENABLED */

    u64 time_running;  /* if PERF_FORMAT_TOTAL_TIME_RUNNING */

    struct {

        u64 value;     /* The value of the event */

        u64 id;        /* if PERF_FORMAT_ID */

        u64 lost;      /* if PERF_FORMAT_LOST */

    } values[nr];
};
    
```

Si no se especificó `PERF_FORMAT_GROUP`:

```
struct read_format {

    u64 value;         /* The value of the event */

    u64 time_enabled;  /* if PERF_FORMAT_TOTAL_TIME_ENABLED */

    u64 time_running;  /* if PERF_FORMAT_TOTAL_TIME_RUNNING */

    u64 id;            /* if PERF_FORMAT_ID */

    u64 lost;          /* if PERF_FORMAT_LOST */
};
    
```

Los valores leídos son los siguientes:

`nr`

: Número de eventos en este descriptor de archivo. Solo está disponible si se especificó `PERF_FORMAT_GROUP`.

`time_enabled`

`time_running`

: Tiempo total durante el cual el evento estuvo habilitado y en ejecución, respectivamente. Normalmente estos valores coinciden. Se produce multiplexación si el número de eventos supera el número de posiciones de contador de la PMU disponibles. En ese caso, los eventos solo se ejecutan durante parte del tiempo y pueden utilizarse los valores de `time_enabled` y `time_running` para calcular mediante escalado un valor estimado del recuento.

`value`

: Valor sin signo de 64 bits que contiene el resultado del contador.

`id`

: Valor globalmente único para este evento concreto; solo está presente si se especificó `PERF_FORMAT_ID` en `read_format`.

`lost`

: Número de muestras perdidas de este evento; solo está presente si se especificó `PERF_FORMAT_LOST` en `read_format`.

### Disposición del área MMAP

Al utilizar `perf_event_open()` en modo de muestreo, se registran los eventos asíncronos (como el desbordamiento de un contador o el seguimiento de mapeos con `PROT_EXEC`) en un búfer circular. Dicho búfer se crea y se accede mediante `mmap(2)`.

El tamaño del mapeo mmap debe ser de 1+2^n páginas, donde la primera es una página de metadatos (`struct perf_event_mmap_page`) que contiene diversos datos, como la ubicación de la cabeza del búfer circular.

Antes de Linux 2.6.39 existía un fallo que obligaba a asignar un búfer circular mmap al muestrear, incluso si no se pretendía acceder a él.

La estructura de la primera página de metadatos del mapeo mmap es la siguiente:

```
struct perf_event_mmap_page {

    __u32 version;        /* version number of this structure */

    __u32 compat_version; /* lowest version this is compat with */

    __u32 lock;           /* seqlock for synchronization */

    __u32 index;          /* hardware counter identifier */

    __s64 offset;         /* add to hardware counter value */

    __u64 time_enabled;   /* time event active */

    __u64 time_running;   /* time event on CPU */

    union {

        __u64   capabilities;

        struct {

            __u64 cap_usr_time / cap_usr_rdpmc / cap_bit0 : 1,

                  cap_bit0_is_deprecated : 1,

                  cap_user_rdpmc         : 1,

                  cap_user_time          : 1,

                  cap_user_time_zero     : 1,

        };

    };

    __u16 pmc_width;

    __u16 time_shift;

    __u32 time_mult;

    __u64 time_offset;

    __u64 __reserved[120];   /* Pad to 1 k */

    __u64 data_head;         /* head in the data section */

    __u64 data_tail;         /* user-space written tail */

    __u64 data_offset;       /* where the buffer starts */

    __u64 data_size;         /* data buffer size */

    __u64 aux_head;

    __u64 aux_tail;

    __u64 aux_offset;

    __u64 aux_size;
}
```

La lista siguiente describe los campos de la estructura `perf_event_mmap_page` con más detalle:

`version`

: Número de versión de esta estructura.

`compat_version`

: Versión más antigua con la que es compatible.

`lock`

: Un bloqueo de secuencia (seqlock) para sincronización.

`index`

: Identificador único de contador de hardware.

`offset`

: Al utilizar rdpmc para las lecturas, debe añadirse este valor de desplazamiento al que devuelve rdpmc para obtener el recuento total actual del evento.

`time_enabled`

: Tiempo durante el cual el evento estuvo activo.

`time_running`

: Tiempo durante el cual el evento estuvo ejecutándose.

`cap_usr_time` / `cap_usr_rdpmc` / `cap_bit0` (desde Linux 3.4)

: Hubo un fallo en la definición de `cap_usr_time` y `cap_usr_rdpmc` desde Linux 3.4 hasta Linux 3.11. Ambos bits se definieron de modo que apuntaran a la misma ubicación, por lo que resultaba imposible saber si realmente estaban establecidos `cap_usr_time` o `cap_usr_rdpmc`.

: A partir de Linux 3.12 se les cambia el nombre a `cap_bit0` y deben utilizarse en su lugar los campos `cap_user_time` y `cap_user_rdpmc`.

`cap_bit0_is_deprecated` (desde Linux 3.12)

: Si se establece, indica que el núcleo admite los bits `cap_user_time` y `cap_user_rdpmc` correctamente separados.

: Si no se establece, indica un núcleo más antiguo en el que `cap_usr_time` y `cap_usr_rdpmc` corresponden al mismo bit y, por tanto, ambas funcionalidades deben utilizarse con precaución.

`cap_user_rdpmc` (desde Linux 3.12)

: Si el hardware admite la lectura de contadores de rendimiento desde el espacio de usuario sin llamada al sistema (la instrucción rdpmc en x86), puede utilizarse el siguiente código para realizar una lectura:

```
u32 seq, time_mult, time_shift, idx, width;
u64 count, enabled, running;
u64 cyc, time_offset;
do {

    seq = pc->lock;

    barrier();

    enabled = pc->time_enabled;

    running = pc->time_running;

    if (pc->cap_usr_time && enabled != running) {

        cyc = rdtsc();

        time_offset = pc->time_offset;

        time_mult   = pc->time_mult;

        time_shift  = pc->time_shift;

    }

    idx = pc->index;

    count = pc->offset;

    if (pc->cap_usr_rdpmc && idx) {

        width = pc->pmc_width;

        count += rdpmc(idx - 1);

    }

    barrier();
} while (pc->lock != seq);
    
```

`cap_user_time` (desde Linux 3.12)

: Indica que el hardware dispone de un contador de marcas de tiempo constante e ininterrumpido (TSC en x86).

`cap_user_time_zero` (desde Linux 3.12)

: Indica la presencia de `time_zero`, que permite relacionar valores de marcas de tiempo con el reloj de hardware.

`pmc_width`

: Si `cap_usr_rdpmc` está establecido, este campo proporciona el ancho en bits del valor leído mediante la instrucción rdpmc u otra equivalente. Puede utilizarse para extender el signo del resultado, como sigue:

```
pmc <<= 64 - pmc_width;
pmc >>= 64 - pmc_width;  // signed shift right
count += pmc;
    
```

`time_shift`

`time_mult`

`time_offset`

: Si `cap_usr_time` está establecido, pueden utilizarse estos campos para calcular la diferencia de tiempo desde `time_enabled` (en nanosegundos) utilizando rdtsc o similar.

```
u64 quot, rem;
u64 delta;
quot  = cyc >> time_shift;
rem   = cyc & (((u64)1 << time_shift) - 1);
delta = time_offset + quot * time_mult +

        ((rem * time_mult) >> time_shift);
    
```

: Donde `time_offset`, `time_mult`, `time_shift` y `cyc` se leen en el bucle del contador de secuencia descrito antes. Esta diferencia de tiempo puede añadirse entonces a enabled y posiblemente a running (si idx), mejorando el escalado:

```
enabled += delta;
if (idx)

    running += delta;
quot  = count / running;
rem   = count % running;
count = quot * enabled + (rem * enabled) / running;
    
```

`time_zero` (desde Linux 3.12)

: Si está establecido `cap_usr_time_zero`, puede calcularse el reloj de hardware (el contador de marcas de tiempo TSC en x86) a partir de los valores `time_zero`, `time_mult` y `time_shift`:

```
time = timestamp - time_zero;
quot = time / time_mult;
rem  = time % time_mult;
cyc  = (quot << time_shift) + (rem << time_shift) / time_mult;
    
```

: Y a la inversa:

```
quot = cyc >> time_shift;
rem  = cyc & (((u64)1 << time_shift) - 1);
timestamp = time_zero + quot * time_mult +

            ((rem * time_mult) >> time_shift);
    
```

`data_head`

: Apunta a la cabeza de la sección de datos. El valor aumenta continuamente, no vuelve al principio. Debe aplicarse manualmente el ajuste circular según el tamaño del búfer mmap antes de acceder a las muestras.

: En plataformas con capacidad SMP, después de leer `data_head`, el espacio de usuario debe emitir una barrera de lectura `rmb()`.

`data_tail`

: Cuando el mapeo es `PROT_WRITE`, el espacio de usuario debe escribir el valor `data_tail` para reflejar los últimos datos leídos. En este caso, el núcleo no sobrescribirá los datos no leídos.

`data_offset` (desde Linux 4.1)

: Contiene el desplazamiento de la ubicación del búfer mmap donde comienzan los datos de las muestras de perf.

`data_size` (desde Linux 4.1)

: Contiene el tamaño de la región de muestras de perf dentro del búfer mmap.

`aux_head`

`aux_tail`

`aux_offset`

`aux_size` (desde Linux 4.1)

: La región AUX permite mapear mediante `mmap(2)` un búfer de muestras independiente para flujos de datos de alto ancho de banda (separado del búfer principal de muestras de perf). Un ejemplo de un flujo de alto ancho de banda es el soporte de trazado de instrucciones presente en procesadores Intel más recientes.

: Para configurar una región AUX, primero debe establecerse `aux_offset` en un desplazamiento mayor que `data_offset + data_size` y `aux_size` en el tamaño de búfer deseado. El desplazamiento y el tamaño deseados deben estar alineados a página, y el tamaño debe ser una potencia de dos. Estos valores se pasan a mmap para mapear el búfer AUX. Las páginas del búfer AUX se incluyen tanto en el límite de recursos `RLIMIT_MEMLOCK` (véase `setrlimit(2)`) como en la asignación `perf_event_mlock_kb`.

: Por defecto, el búfer AUX se trunca si no cabe en el espacio disponible del búfer circular. Si se mapea como búfer de solo lectura, funciona en modo de búfer circular, donde los datos nuevos sobrescriben los anteriores. En modo de sobrescritura, quizá no sea posible deducir dónde empezaron los datos nuevos, y corresponde al consumidor desactivar la medición durante la lectura para evitar posibles condiciones de carrera de los datos.

: Los punteros del búfer circular `aux_head` y `aux_tail` tienen el mismo comportamiento y las mismas reglas de ordenación que `data_head` y `data_tail`, descritos anteriormente.

Las siguientes 2^n páginas del búfer circular tienen la disposición descrita a continuación.

Si se establece `perf_event_attr.sample_id_all`, todos los tipos de eventos tendrán los campos relacionados con dónde o cuándo tuvo lugar (identidad) un evento, seleccionados por sample_type (TID, TIME, ID, CPU, STREAM_ID), que se describen en `PERF_RECORD_SAMPLE` más adelante. Se guardarán justo después de `perf_event_header` y de los campos ya presentes, es decir, al final de la carga útil. Esto permite que herramientas perf antiguas admitan un archivo perf.data más reciente ignorando los nuevos campos opcionales.

Los valores del mapeo mmap comienzan con una cabecera:

```
struct perf_event_header {

    __u32   type;

    __u16   misc;

    __u16   size;
};
```

A continuación se describen detalladamente los campos de `perf_event_header`. Para facilitar la lectura, se presentan primero los campos con descripciones más breves.

`size`

: Indica el tamaño del registro.

`misc`

: Contiene información adicional sobre la muestra.

: Puede determinarse el modo de CPU a partir de este valor aplicando la máscara `PERF_RECORD_MISC_CPUMODE_MASK` y buscando uno de los valores siguientes (obsérvese que no son máscaras de bits; solo puede establecerse uno a la vez):

`PERF_RECORD_MISC_CPUMODE_UNKNOWN`

: Modo de CPU desconocido.

`PERF_RECORD_MISC_KERNEL`

: La muestra se produjo en el núcleo.

`PERF_RECORD_MISC_USER`

: La muestra se produjo en el código de usuario.

`PERF_RECORD_MISC_HYPERVISOR`

: La muestra se produjo en el hipervisor.

`PERF_RECORD_MISC_GUEST_KERNEL` (desde Linux 2.6.35)

: La muestra se produjo en el núcleo del invitado.

`PERF_RECORD_MISC_GUEST_USER` (desde Linux 2.6.35)

: La muestra se produjo en el código de usuario del invitado.

Puesto que los tres estados siguientes son generados por tipos de registro distintos, comparten el mismo bit:

`PERF_RECORD_MISC_MMAP_DATA` (desde Linux 3.10)

: Se establece cuando el mapeo no es ejecutable; de lo contrario, el mapeo es ejecutable.

`PERF_RECORD_MISC_COMM_EXEC` (desde Linux 3.16)

: Se establece para un registro `PERF_RECORD_COMM` en núcleos más recientes que Linux 3.16 si el cambio de nombre del proceso fue provocado por una llamada al sistema `execve(2)`.

`PERF_RECORD_MISC_SWITCH_OUT` (desde Linux 4.3)

: Cuando se genera un registro `PERF_RECORD_SWITCH` o `PERF_RECORD_SWITCH_CPU_WIDE`, este bit indica que el cambio de contexto se produce saliendo del proceso actual (en vez de entrando en él).

Además, pueden establecerse los siguientes bits:

`PERF_RECORD_MISC_EXACT_IP`

: Indica que el contenido de `PERF_SAMPLE_IP` apunta a la instrucción real que desencadenó el evento. Véase también `perf_event_attr.precise_ip`.

`PERF_RECORD_MISC_SWITCH_OUT_PREEMPT` (desde Linux 4.17)

: Cuando se genera un registro `PERF_RECORD_SWITCH` o `PERF_RECORD_SWITCH_CPU_WIDE`, indica que el cambio de contexto fue provocado por un desalojo (preemption).

`PERF_RECORD_MISC_MMAP_BUILD_ID` (desde Linux 5.12)

: Indica que el contenido de `PERF_SAMPLE_MMAP2` contiene datos del identificador de compilación (build-ID) en lugar de los números mayor y menor del dispositivo y del número de inodo (nombre tal como figura en el original; véase `PERF_RECORD_MMAP2`).

`PERF_RECORD_MISC_EXT_RESERVED` (desde Linux 2.6.35)

: Indica que existen datos ampliados disponibles (actualmente no utilizados).

`PERF_RECORD_MISC_PROC_MAP_PARSE_TIMEOUT`

: Este bit no lo establece el núcleo. Está reservado para que la utilidad perf del espacio de usuario indique que el análisis de `/proc/pid/maps` estaba tardando demasiado y se detuvo, de modo que los registros mmap pueden estar truncados.

`type`

: El valor de `type` es uno de los valores siguientes. Los valores del registro correspondiente (que sigue a la cabecera) dependen del `type` seleccionado, según se muestra.

`PERF_RECORD_MMAP`

: Los eventos MMAP registran los mapeos `PROT_EXEC` para poder correlacionar los punteros de instrucción (IP) del espacio de usuario con el código. Tienen la estructura siguiente:

```
struct {

    struct perf_event_header header;

    u32    pid, tid;

    u64    addr;

    u64    len;

    u64    pgoff;

    char   filename[];
};
    
```

`pid`

: Identificador de proceso.

`tid`

: Identificador de hilo.

`addr`

: Dirección de la memoria asignada.

`len`

: Tamaño de la memoria asignada.

`pgoff`

: Desplazamiento en páginas de la memoria asignada.

`filename`

: Cadena que describe el respaldo de la memoria asignada.

`PERF_RECORD_LOST`

: Indica cuándo se pierden eventos.

```
struct {

    struct perf_event_header header;

    u64    id;

    u64    lost;

    struct sample_id sample_id;
};
    
```

`id`

: Identificador único de evento de las muestras que se perdieron.

`lost`

: Número de eventos que se perdieron.

`PERF_RECORD_COMM`

: Indica un cambio de nombre del proceso.

```
struct {

    struct perf_event_header header;

    u32    pid;

    u32    tid;

    char   comm[];

    struct sample_id sample_id;
};
    
```

`pid`

: Identificador de proceso.

`tid`

: Identificador de hilo.

`comm`

: Cadena que contiene el nuevo nombre del proceso.

`PERF_RECORD_EXIT`

: Indica un evento de terminación de proceso.

```
struct {

    struct perf_event_header header;

    u32    pid, ppid;

    u32    tid, ptid;

    u64    time;

    struct sample_id sample_id;
};
    
```

`PERF_RECORD_THROTTLE`

`PERF_RECORD_UNTHROTTLE`

: Indica un evento de limitación o retirada de la limitación (throttle/unthrottle).

```
struct {

    struct perf_event_header header;

    u64    time;

    u64    id;

    u64    stream_id;

    struct sample_id sample_id;
};
    
```

`PERF_RECORD_FORK`

: Indica un evento de fork.

```
struct {

    struct perf_event_header header;

    u32    pid, ppid;

    u32    tid, ptid;

    u64    time;

    struct sample_id sample_id;
};
    
```

`PERF_RECORD_READ`

: Indica un evento de lectura.

```
struct {

    struct perf_event_header header;

    u32    pid, tid;

    struct read_format values;

    struct sample_id sample_id;
};
    
```

`PERF_RECORD_SAMPLE`

: Indica una muestra.

```
struct {

    struct perf_event_header header;

    u64    sample_id;   /* if PERF_SAMPLE_IDENTIFIER */

    u64    ip;          /* if PERF_SAMPLE_IP */

    u32    pid, tid;    /* if PERF_SAMPLE_TID */

    u64    time;        /* if PERF_SAMPLE_TIME */

    u64    addr;        /* if PERF_SAMPLE_ADDR */

    u64    id;          /* if PERF_SAMPLE_ID */

    u64    stream_id;   /* if PERF_SAMPLE_STREAM_ID */

    u32    cpu, res;    /* if PERF_SAMPLE_CPU */

    u64    period;      /* if PERF_SAMPLE_PERIOD */

    struct read_format v;

                        /* if PERF_SAMPLE_READ */

    u64    nr;          /* if PERF_SAMPLE_CALLCHAIN */

    u64    ips[nr];     /* if PERF_SAMPLE_CALLCHAIN */

    u32    size;        /* if PERF_SAMPLE_RAW */

    char   data[size];  /* if PERF_SAMPLE_RAW */

    u64    bnr;         /* if PERF_SAMPLE_BRANCH_STACK */

    struct perf_branch_entry lbr[bnr];

                        /* if PERF_SAMPLE_BRANCH_STACK */

    u64    abi;         /* if PERF_SAMPLE_REGS_USER */

    u64    regs[weight(mask)];

                        /* if PERF_SAMPLE_REGS_USER */

    u64    size;        /* if PERF_SAMPLE_STACK_USER */

    char   data[size];  /* if PERF_SAMPLE_STACK_USER */

    u64    dyn_size;    /* if PERF_SAMPLE_STACK_USER &&

                           size != 0 */

    union perf_sample_weight weight;

                        /* if PERF_SAMPLE_WEIGHT */

                        /* || PERF_SAMPLE_WEIGHT_STRUCT */

    u64    data_src;    /* if PERF_SAMPLE_DATA_SRC */

    u64    transaction; /* if PERF_SAMPLE_TRANSACTION */

    u64    abi;         /* if PERF_SAMPLE_REGS_INTR */

    u64    regs[weight(mask)];

                        /* if PERF_SAMPLE_REGS_INTR */

    u64    phys_addr;   /* if PERF_SAMPLE_PHYS_ADDR */

    u64    cgroup;      /* if PERF_SAMPLE_CGROUP */

    u64    data_page_size;

                      /* if PERF_SAMPLE_DATA_PAGE_SIZE */

    u64    code_page_size;

                      /* if PERF_SAMPLE_CODE_PAGE_SIZE */

    u64    size;        /* if PERF_SAMPLE_AUX */

    char   data[size];  /* if PERF_SAMPLE_AUX */
};
    
```

`sample_id`

: Si está habilitado `PERF_SAMPLE_IDENTIFIER`, se incluye un identificador único de 64 bits. Es una duplicación del valor `id` de `PERF_SAMPLE_ID`, pero se incluye al comienzo de la muestra para que los analizadores puedan obtener fácilmente el valor.

`ip`

: Si está habilitado `PERF_SAMPLE_IP`, se incluye un valor de puntero de instrucción de 64 bits.

`pid`

`tid`

: Si está habilitado `PERF_SAMPLE_TID`, se incluyen un identificador de proceso de 32 bits y un identificador de hilo de 32 bits.

`time`

: Si está habilitado `PERF_SAMPLE_TIME`, se incluye una marca de tiempo de 64 bits. Se obtiene mediante local_clock(), que proporciona una marca de tiempo de hardware si está disponible y el valor de jiffies en caso contrario.

`addr`

: Si está habilitado `PERF_SAMPLE_ADDR`, se incluye una dirección de 64 bits. Suele ser la dirección de un punto de traza, punto de interrupción o evento de software; de lo contrario, el valor es 0.

`id`

: Si está habilitado `PERF_SAMPLE_ID`, se incluye un identificador único de 64 bits. Si el evento es miembro de un grupo de eventos, se devuelve el identificador del líder del grupo. Este identificador es el mismo que devuelve `PERF_FORMAT_ID`.

`stream_id`

: Si está habilitado `PERF_SAMPLE_STREAM_ID`, se incluye un identificador único de 64 bits. A diferencia de `PERF_SAMPLE_ID`, se devuelve el identificador real, no el del líder del grupo. Este identificador es el mismo que devuelve `PERF_FORMAT_ID`.

`cpu`

`res`

: Si está habilitado `PERF_SAMPLE_CPU`, se incluye un valor de 32 bits que indica qué CPU se estaba utilizando, más un valor reservado (no utilizado) de 32 bits.

`period`

: Si está habilitado `PERF_SAMPLE_PERIOD`, se escribe un valor de 64 bits que indica el período de muestreo actual.

`v`

: Si está habilitado `PERF_SAMPLE_READ`, se incluye una estructura de tipo read_format que contiene valores de todos los eventos del grupo de eventos. Los valores incluidos dependen del valor de `read_format` utilizado en el momento de `perf_event_open()`.

`nr`

`ips[nr]`

: Si está habilitado `PERF_SAMPLE_CALLCHAIN`, se incluye un número de 64 bits que indica cuántos punteros de instrucción de 64 bits vienen a continuación. Esta es la cadena de llamadas actual.

`size`

`data[size]`

: Si está habilitado `PERF_SAMPLE_RAW`, se incluye un valor de 32 bits que indica el tamaño, seguido de un array de valores de 8 bits de tamaño `size`. Los valores se rellenan con 0 para obtener alineación de 64 bits.

: Estos datos de registro RAW son opacos con respecto a la ABI. La ABI no ofrece garantías de estabilidad de su contenido, que puede variar según el evento, el hardware y la versión del núcleo.

`bnr`

`lbr[bnr]`

: Si está habilitado `PERF_SAMPLE_BRANCH_STACK`, se incluye un valor de 64 bits que indica el número de registros, seguido de `bnr` estructuras `perf_branch_entry` que incluyen cada una los siguientes campos:

`from`

: Indica la instrucción de origen (puede no ser una bifurcación).

`to`

: Destino de la bifurcación.

`mispred`

: El destino de la bifurcación se predijo incorrectamente.

`predicted`

: El destino de la bifurcación fue predicho.

`in_tx` (desde Linux 3.11)

: La bifurcación estaba dentro de una transacción de memoria transaccional.

`abort` (desde Linux 3.11)

: La bifurcación estaba dentro de una transacción de memoria transaccional abortada.

`cycles` (desde Linux 4.3)

: Comunica el número de ciclos transcurridos desde la actualización anterior de la pila de bifurcaciones.

Las entradas se ordenan de la más reciente a la menos reciente, por lo que la primera entrada contiene la bifurcación más reciente.

El soporte de `mispred`, `predicted` y `cycles` es opcional; si no está disponible, los valores serán 0.

El tipo de bifurcaciones registradas se especifica mediante el campo `branch_sample_type`.

`abi`

`regs[weight(mask)]`

: Si está habilitado `PERF_SAMPLE_REGS_USER`, se registran los registros de CPU de usuario.

: El campo `abi` es uno de `PERF_SAMPLE_REGS_ABI_NONE`, `PERF_SAMPLE_REGS_ABI_32` o `PERF_SAMPLE_REGS_ABI_64`.

: El campo `regs` es un array de los registros de CPU especificados mediante el campo attr `sample_regs_user`. El número de valores es el número de bits establecidos en la máscara de bits `sample_regs_user`.

`size`

`data[size]`

`dyn_size`

: Si está habilitado `PERF_SAMPLE_STACK_USER`, se registra la pila de usuario. Puede utilizarse para generar trazas retrospectivas de la pila. `size` es el tamaño solicitado por el usuario en `sample_stack_user` o, en su defecto, el tamaño máximo del registro. `data` contiene los datos de la pila (un volcado raw de la memoria a la que apuntaba el puntero de pila en el momento del muestreo). `dyn_size` es la cantidad de datos efectivamente volcados (puede ser menor que `size`). Obsérvese que se omite `dyn_size` si `size` es 0.

`weight`

: Si está habilitado `PERF_SAMPLE_WEIGHT` o `PERF_SAMPLE_WEIGHT_STRUCT`, se registra un valor de 64 bits proporcionado por el hardware que indica lo costoso que fue el evento. Esto permite destacar más claramente en los perfiles los eventos costosos.

`data_src`

: Si está habilitado `PERF_SAMPLE_DATA_SRC`, se registra un valor de 64 bits compuesto por los campos siguientes:

`mem_op`

: Tipo de código de operación, una combinación bit a bit de:

| Constante | Significado |
|---|---|
| `PERF_MEM_OP_NA` | No disponible |
| `PERF_MEM_OP_LOAD` | Instrucción de carga |
| `PERF_MEM_OP_STORE` | Instrucción de almacenamiento |
| `PERF_MEM_OP_PFETCH` | Precarga (prefetch) |
| `PERF_MEM_OP_EXEC` | Código ejecutable |

`mem_lvl`

: Acierto o fallo del nivel de la jerarquía de memoria, combinación bit a bit de los siguientes valores, desplazada a la izquierda por `PERF_MEM_LVL_SHIFT`:

| Constante | Significado |
|---|---|
| `PERF_MEM_LVL_NA` | No disponible |
| `PERF_MEM_LVL_HIT` | Acierto |
| `PERF_MEM_LVL_MISS` | Fallo |
| `PERF_MEM_LVL_L1` | Caché de nivel 1 |
| `PERF_MEM_LVL_LFB` | Búfer de llenado de línea |
| `PERF_MEM_LVL_L2` | Caché de nivel 2 |
| `PERF_MEM_LVL_L3` | Caché de nivel 3 |
| `PERF_MEM_LVL_LOC_RAM` | DRAM local |
| `PERF_MEM_LVL_REM_RAM1` | DRAM remota a 1 salto |
| `PERF_MEM_LVL_REM_RAM2` | DRAM remota a 2 saltos |
| `PERF_MEM_LVL_REM_CCE1` | Caché remota a 1 salto |
| `PERF_MEM_LVL_REM_CCE2` | Caché remota a 2 saltos |
| `PERF_MEM_LVL_IO` | Memoria de E/S |
| `PERF_MEM_LVL_UNC` | Memoria no cacheada |

`mem_snoop`

: Modo de sondeo de coherencia (snoop), combinación bit a bit de los siguientes valores, desplazada a la izquierda por `PERF_MEM_SNOOP_SHIFT`:

| Constante | Significado |
|---|---|
| `PERF_MEM_SNOOP_NA` | No disponible |
| `PERF_MEM_SNOOP_NONE` | Sin sondeo |
| `PERF_MEM_SNOOP_HIT` | Acierto de sondeo |
| `PERF_MEM_SNOOP_MISS` | Fallo de sondeo |
| `PERF_MEM_SNOOP_HITM` | Acierto de sondeo en estado modificado |

`mem_lock`

: Instrucción con bloqueo, combinación bit a bit de los siguientes valores, desplazada a la izquierda por `PERF_MEM_LOCK_SHIFT`:

| Constante | Significado |
|---|---|
| `PERF_MEM_LOCK_NA` | No disponible |
| `PERF_MEM_LOCK_LOCKED` | Transacción bloqueada |

`mem_dtlb`

: Acierto o fallo de acceso a la TLB, combinación bit a bit de los siguientes valores, desplazada a la izquierda por `PERF_MEM_TLB_SHIFT`:

| Constante | Significado |
|---|---|
| `PERF_MEM_TLB_NA` | No disponible |
| `PERF_MEM_TLB_HIT` | Acierto |
| `PERF_MEM_TLB_MISS` | Fallo |
| `PERF_MEM_TLB_L1` | TLB de nivel 1 |
| `PERF_MEM_TLB_L2` | TLB de nivel 2 |
| `PERF_MEM_TLB_WK` | Hardware de recorrido de tablas |
| `PERF_MEM_TLB_OS` | Gestor de fallos del sistema operativo |

`transaction`

: Si está establecido el indicador `PERF_SAMPLE_TRANSACTION`, se registra un campo de 64 bits que describe los orígenes de los abortos de memoria transaccional.

: El campo es una combinación bit a bit de los valores siguientes:

`PERF_TXN_ELISION`

: Aborto procedente de una transacción de tipo elisión (específico de las CPU Intel).

`PERF_TXN_TRANSACTION`

: Aborto de una transacción genérica.

`PERF_TXN_SYNC`

: Aborto síncrono (relacionado con la instrucción comunicada).

`PERF_TXN_ASYNC`

: Aborto asíncrono (no relacionado con la instrucción comunicada).

`PERF_TXN_RETRY`

: Aborto susceptible de reintento (reintentar la transacción podría haber tenido éxito).

`PERF_TXN_CONFLICT`

: Aborto debido a conflictos de memoria con otros hilos.

`PERF_TXN_CAPACITY_WRITE`

: Aborto por desbordamiento de la capacidad de escritura.

`PERF_TXN_CAPACITY_READ`

: Aborto por desbordamiento de la capacidad de lectura.

: Además, puede obtenerse un código de aborto especificado por el usuario de los 32 bits de mayor peso del campo, desplazando a la derecha por `PERF_TXN_ABORT_SHIFT` y aplicando la máscara `PERF_TXN_ABORT_MASK`.

`abi`

`regs[weight(mask)]`

: Si está habilitado `PERF_SAMPLE_REGS_INTR`, se registran los registros de CPU de usuario (formulación del original; véase también la descripción de este indicador, que contempla los registros del núcleo).

: El campo `abi` es uno de `PERF_SAMPLE_REGS_ABI_NONE`, `PERF_SAMPLE_REGS_ABI_32` o `PERF_SAMPLE_REGS_ABI_64`.

: El campo `regs` es un array de los registros de CPU especificados mediante el campo attr `sample_regs_intr`. El número de valores es el número de bits establecidos en la máscara de bits `sample_regs_intr`.

`phys_addr`

: Si está establecido el indicador `PERF_SAMPLE_PHYS_ADDR`, se registra la dirección física de 64 bits.

`cgroup`

: Si está establecido el indicador `PERF_SAMPLE_CGROUP`, se registra el identificador de cgroup de 64 bits (para el subsistema perf_event). Para obtener la ruta del cgroup, debe corresponder el identificador con uno de un registro `PERF_RECORD_CGROUP`.

`data_page_size`

: Si está establecido el indicador `PERF_SAMPLE_DATA_PAGE_SIZE`, se registra el valor de 64 bits del tamaño de página de la dirección `data`.

`code_page_size`

: Si está establecido el indicador `PERF_SAMPLE_CODE_PAGE_SIZE`, se registra el valor de 64 bits del tamaño de página de la dirección `ip`.

`size`

`data[size]`

: Si está habilitado `PERF_SAMPLE_AUX`, se registra una instantánea del búfer aux.

`PERF_RECORD_MMAP2`

: Incluye información ampliada sobre llamadas a `mmap(2)` que devuelven mapeos ejecutables. Su formato es similar al del registro `PERF_RECORD_MMAP`, pero incluye valores adicionales que permiten identificar de forma única los mapeos compartidos. Según el bit `PERF_RECORD_MISC_MMAP_BUILD_ID` en la cabecera, los valores adicionales tienen distinta disposición y significado.

```
struct {

    struct perf_event_header header;

    u32    pid;

    u32    tid;

    u64    addr;

    u64    len;

    u64    pgoff;

    union {

        struct {

            u32    maj;

            u32    min;

            u64    ino;

            u64    ino_generation;

        };

        struct {   /* if PERF_RECORD_MISC_MMAP_BUILD_ID */

            u8     build_id_size;

            u8     __reserved_1;

            u16    __reserved_2;

            u8     build_id[20];

        };

    };

    u32    prot;

    u32    flags;

    char   filename[];

    struct sample_id sample_id;
};
    
```

`pid`

: Identificador de proceso.

`tid`

: Identificador de hilo.

`addr`

: Dirección de la memoria asignada.

`len`

: Tamaño de la memoria asignada.

`pgoff`

: Desplazamiento en páginas de la memoria asignada.

`maj`

: Identificador mayor del dispositivo subyacente.

`min`

: Identificador menor del dispositivo subyacente.

`ino`

: Número de inodo.

`ino_generation`

: Generación del inodo.

`build_id_size`

: Tamaño real del campo `build_id` (hasta 20).

`build_id`

: Datos raw para identificar un binario.

`prot`

: Información de protección.

`flags`

: Información de indicadores.

`filename`

: Cadena que describe el respaldo de la memoria asignada.

`PERF_RECORD_AUX` (desde Linux 4.1)

: Comunica que hay datos nuevos disponibles en la región independiente del búfer AUX.

```
struct {

    struct perf_event_header header;

    u64    aux_offset;

    u64    aux_size;

    u64    flags;

    struct sample_id sample_id;
};
    
```

`aux_offset`

: Desplazamiento en la región mmap de AUX en el que comienzan los datos nuevos.

`aux_size`

: Tamaño de los datos puestos a disposición.

`flags`

: Describe la actualización AUX.

`PERF_AUX_FLAG_TRUNCATED`

: Si está establecido, los datos devueltos se han truncado para que quepan en el tamaño de búfer disponible.

`PERF_AUX_FLAG_OVERWRITE`

: Si está establecido, los datos devueltos han sobrescrito datos anteriores.

`PERF_RECORD_ITRACE_START` (desde Linux 4.1)

: Indica qué proceso ha iniciado un evento de trazado de instrucciones, permitiendo a las herramientas correlacionar correctamente las direcciones de instrucción del búfer AUX con el ejecutable correspondiente.

```
struct {

    struct perf_event_header header;

    u32    pid;

    u32    tid;
};
    
```

`pid`

: Identificador de proceso del hilo que inicia un trazado de instrucciones.

`tid`

: Identificador de hilo del hilo que inicia un trazado de instrucciones.

`PERF_RECORD_LOST_SAMPLES` (desde Linux 4.2)

: Cuando se utiliza el muestreo por hardware (como Intel PEBS), indica un número de muestras que pueden haberse perdido.

```
struct {

    struct perf_event_header header;

    u64    lost;

    struct sample_id sample_id;
};
    
```

`lost`

: Número de muestras potencialmente perdidas.

`PERF_RECORD_SWITCH` (desde Linux 4.3)

: Indica que se ha producido un cambio de contexto. El bit `PERF_RECORD_MISC_SWITCH_OUT` del campo `misc` indica si el cambio de contexto se produjo entrando en el proceso actual o saliendo de él.

```
struct {

    struct perf_event_header header;

    struct sample_id sample_id;
};
    
```

`PERF_RECORD_SWITCH_CPU_WIDE` (desde Linux 4.3)

: Al igual que `PERF_RECORD_SWITCH`, indica que se ha producido un cambio de contexto, pero solo ocurre al muestrear en modo de toda la CPU y proporciona información adicional sobre el proceso hacia el que se cambia o del que se sale. El bit `PERF_RECORD_MISC_SWITCH_OUT` del campo `misc` indica si el cambio de contexto se produjo entrando en el proceso actual o saliendo de él.

```
struct {

    struct perf_event_header header;

    u32 next_prev_pid;

    u32 next_prev_tid;

    struct sample_id sample_id;
};
    
```

`next_prev_pid`

: Identificador de proceso del proceso anterior (si se está entrando en el actual) o siguiente (si se está saliendo del actual) en la CPU.

`next_prev_tid`

: Identificador de hilo del hilo anterior (si se está entrando en el actual) o siguiente (si se está saliendo del actual) en la CPU.

`PERF_RECORD_NAMESPACES` (desde Linux 4.11)

: Incluye información sobre diversos espacios de nombres de un proceso.

```
struct {

    struct perf_event_header header;

    u32    pid;

    u32    tid;

    u64    nr_namespaces;

    struct { u64 dev, inode } [nr_namespaces];

    struct sample_id sample_id;
};
    
```

`pid`

: Identificador de proceso.

`tid`

: Identificador de hilo.

`nr_namespace`

: Número de espacios de nombres de este registro (nombre de campo que figura en la descripción original; la estructura declara `nr_namespaces`).

Cada espacio de nombres tiene los campos `dev` e `inode` y se registra en una posición fija, como se indica a continuación:

| Constante | Posición | Espacio de nombres |
|---|---:|---|
| `NET_NS_INDEX` | 0 | Red |
| `UTS_NS_INDEX` | 1 | UTS |
| `IPC_NS_INDEX` | 2 | IPC |
| `PID_NS_INDEX` | 3 | PID |
| `USER_NS_INDEX` | 4 | Usuario |
| `MNT_NS_INDEX` | 5 | Montaje |
| `CGROUP_NS_INDEX` | 6 | Cgroup |

`PERF_RECORD_KSYMBOL` (desde Linux 5.0)

: Indica eventos de registro o retirada del registro de símbolos del núcleo.

```
struct {

    struct perf_event_header header;

    u64    addr;

    u32    len;

    u16    ksym_type;

    u16    flags;

    char   name[];

    struct sample_id sample_id;
};
    
```

`addr`

: Dirección del símbolo del núcleo.

`len`

: Tamaño del símbolo del núcleo.

`ksym_type`

: Tipo del símbolo del núcleo. Actualmente están disponibles los siguientes tipos:

`PERF_RECORD_KSYMBOL_TYPE_BPF`

: El símbolo del núcleo es una función BPF.

`flags`

: Si está establecido `PERF_RECORD_KSYMBOL_FLAGS_UNREGISTER`, este evento corresponde a la retirada del registro del símbolo del núcleo.

`PERF_RECORD_BPF_EVENT` (desde Linux 5.0)

: Indica que se carga o descarga un programa BPF.

```
struct {

    struct perf_event_header header;

    u16 type;

    u16 flags;

    u32 id;

    u8 tag[BPF_TAG_SIZE];

    struct sample_id sample_id;
};
    
```

`type`

: Es uno de los valores siguientes:

`PERF_BPF_EVENT_PROG_LOAD`

: Se carga un programa BPF.

`PERF_BPF_EVENT_PROG_UNLOAD`

: Se descarga un programa BPF.

`id`

: Identificador del programa BPF.

`tag`

: Etiqueta del programa BPF. Actualmente, `BPF_TAG_SIZE` está definido como 8.

`PERF_RECORD_CGROUP` (desde Linux 5.7)

: Indica que se crea y activa un nuevo cgroup.

```
struct {

    struct perf_event_header header;

    u64    id;

    char   path[];

    struct sample_id sample_id;
};
    
```

`id`

: Identificador del cgroup. También puede obtenerse mediante `name_to_handle_at(2)` sobre la ruta del cgroup (como identificador de archivo, file handle).

`path`

: Ruta del cgroup desde la raíz.

`PERF_RECORD_TEXT_POKE` (desde Linux 5.8)

: Indica un cambio en el segmento de texto del núcleo. Incluye la adición y eliminación de texto, en cuyo caso el tamaño correspondiente es cero.

```
struct {

    struct perf_event_header header;

    u64    addr;

    u16    old_len;

    u16    new_len;

    u8     bytes[];

    struct sample_id sample_id;
};
    
```

`addr`

: Dirección del cambio.

`old_len`

: Tamaño antiguo.

`new_len`

: Tamaño nuevo.

`bytes`

: Contiene los bytes antiguos seguidos inmediatamente de los bytes nuevos.

### Gestión de desbordamientos

Los eventos pueden configurarse para notificar que se ha cruzado un umbral, indicando un desbordamiento. Las condiciones de desbordamiento pueden capturarse monitorizando el descriptor de archivo del evento mediante `poll(2)`, `select(2)` o `epoll(7)`. Como alternativa, los eventos de desbordamiento pueden capturarse mediante un manejador de señales, habilitando la señalización de E/S en el descriptor de archivo; véase la descripción de las operaciones `F_SETOWN` y `F_SETSIG` en `fcntl(2)`.

Solo generan desbordamientos los eventos de muestreo (`sample_period` debe tener un valor distinto de cero).

Hay dos formas de generar notificaciones de desbordamiento.

La primera es establecer un valor de `wakeup_events` o `wakeup_watermark` que se active cuando se haya escrito en el búfer circular mmap un determinado número de muestras o bytes. En este caso, se indica `POLL_IN`.

La otra forma consiste en utilizar la operación ioctl `PERF_EVENT_IOC_REFRESH`. Esta operación suma un valor a un contador que se decrementa cada vez que el evento se desborda. Mientras es distinto de cero se indica `POLL_IN`, pero una vez que el contador llega a 0 se indica `POLL_HUP` y se deshabilita el evento subyacente.

La renovación (refresh) de un líder de grupo de eventos renueva todos los eventos hermanos, y renovar con un parámetro de 0 actualmente permite renovaciones ilimitadas; estos comportamientos no están soportados y no se debe depender de ellos.

A partir de Linux 3.18, se indica `POLL_HUP` si el evento que se está monitorizando está vinculado a otro proceso y este termina.

### Instrucción rdpmc

Desde Linux 3.4 en x86, puede utilizarse la instrucción `rdpmc` para obtener lecturas de baja latencia sin tener que entrar en el núcleo. Obsérvese que utilizar `rdpmc` no es necesariamente más rápido que otros métodos de lectura de los valores de los eventos.

El soporte de esta funcionalidad puede detectarse mediante el campo `cap_usr_rdpmc` de la página mmap; la documentación sobre cómo calcular los valores de los eventos se encuentra en aquel apartado (véanse también los campos nuevos allí descritos).

Originalmente, cuando estaba habilitado el soporte de rdpmc, cualquier proceso (no solo los que tenían un evento perf activo) podía utilizar la instrucción rdpmc para acceder a los contadores. A partir de Linux 4.0, solo se permite rdpmc si hay un evento habilitado en ese momento en el contexto de un proceso. Para restaurar el comportamiento anterior, el original indica escribir el valor 2 en `/sys/devices/cpu/rdpmc`.

### Llamadas ioctl de perf_event

Varias operaciones ioctl actúan sobre los descriptores de archivo de `perf_event_open()`:

`PERF_EVENT_IOC_ENABLE`

: Habilita el evento individual o grupo de eventos especificado mediante el argumento de descriptor de archivo.

: Si se establece el bit `PERF_IOC_FLAG_GROUP` en el argumento de ioctl, se habilitan todos los eventos de un grupo, aunque el evento especificado no sea el líder del grupo (pero véase Fallos).

`PERF_EVENT_IOC_DISABLE`

: Deshabilita el contador individual o grupo de eventos especificado mediante el argumento de descriptor de archivo.

: Habilitar o deshabilitar el líder de un grupo habilita o deshabilita todo el grupo: es decir, mientras el líder esté deshabilitado, ninguno de los contadores del grupo contará. Habilitar o deshabilitar un miembro del grupo distinto del líder solo afecta a ese contador; deshabilitarlo detiene su recuento pero no afecta a ningún otro contador.

: Si se establece el bit `PERF_IOC_FLAG_GROUP` en el argumento de ioctl, se deshabilitan todos los eventos de un grupo, aunque el evento especificado no sea el líder del grupo (pero véase Fallos).

`PERF_EVENT_IOC_REFRESH`

: Los contadores de desbordamiento no heredados pueden utilizar esta operación para habilitar un contador durante el número de desbordamientos especificado por el argumento, tras lo cual se deshabilita. Las llamadas posteriores a esta operación ioctl suman el valor del argumento al recuento actual. Se producirá una notificación de desbordamiento con `POLL_IN` establecido en cada desbordamiento hasta que el recuento llegue a 0; cuando esto sucede, se envía una notificación con `POLL_HUP` establecido y se deshabilita el evento. Utilizar un argumento de 0 se considera comportamiento indefinido.

`PERF_EVENT_IOC_RESET`

: Restablece a cero el recuento del evento especificado mediante el argumento de descriptor de archivo. Solo restablece los recuentos; no hay forma de restablecer los valores de multiplexación `time_enabled` o `time_running`.

: Si se establece el bit `PERF_IOC_FLAG_GROUP` en el argumento de ioctl, se restablecen todos los eventos de un grupo, aunque el evento especificado no sea el líder del grupo (pero véase Fallos).

`PERF_EVENT_IOC_PERIOD`

: Actualiza el período de desbordamiento del evento.

: Desde Linux 3.7 (en ARM) y Linux 3.14 (en todas las demás arquitecturas), el nuevo período surte efecto inmediatamente. En núcleos más antiguos, el nuevo período no surtía efecto hasta después del próximo desbordamiento.

: El argumento es un puntero a un valor de 64 bits que contiene el nuevo período deseado.

: Antes de Linux 2.6.36, esta operación ioctl siempre fallaba debido a un fallo del núcleo.

`PERF_EVENT_IOC_SET_OUTPUT`

: Indica al núcleo que comunique las notificaciones de eventos al descriptor de archivo especificado en lugar del predeterminado. Todos los descriptores de archivo deben estar en la misma CPU.

: El argumento especifica el descriptor de archivo deseado, o -1 si se debe ignorar la salida.

`PERF_EVENT_IOC_SET_FILTER` (desde Linux 2.6.33)

: Añade un filtro ftrace a este evento.

: El argumento es un puntero al filtro ftrace deseado.

`PERF_EVENT_IOC_ID` (desde Linux 3.12)

: Devuelve el identificador de evento para el descriptor de archivo de evento dado.

: El argumento es un puntero a un entero de 64 bits sin signo donde se almacena el resultado.

`PERF_EVENT_IOC_SET_BPF` (desde Linux 4.1)

: Permite vincular un programa Berkeley Packet Filter (BPF) a un evento de punto de traza kprobe existente. Se necesitan privilegios `CAP_PERFMON` (desde Linux 5.8) o `CAP_SYS_ADMIN` para utilizar esta operación ioctl.

: El argumento es un descriptor de archivo de programa BPF que fue creado por una llamada al sistema `bpf(2)` anterior.

`PERF_EVENT_IOC_PAUSE_OUTPUT` (desde Linux 4.7)

: Permite pausar y reanudar el búfer circular del evento. Un búfer circular en pausa no impide la generación de muestras, sino que simplemente las descarta. Las muestras descartadas se consideran perdidas y hacen que se genere una muestra `PERF_RECORD_LOST` cuando es posible. Una muestra descartada todavía puede desencadenar una señal de desbordamiento pese a que el búfer circular permanezca vacío.

: El argumento es un entero de 32 bits sin signo. Un valor distinto de cero pausa el búfer circular; un valor cero lo reanuda.

`PERF_EVENT_MODIFY_ATTRIBUTES` (desde Linux 4.17)

: Permite modificar un evento existente sin la sobrecarga de cerrar y volver a abrir un nuevo evento. Actualmente solo está soportado para eventos de punto de interrupción (nombre de operación tal como figura en el original).

: El argumento es un puntero a una estructura `perf_event_attr` que contiene la configuración actualizada del evento.

`PERF_EVENT_IOC_QUERY_BPF` (desde Linux 4.16)

: Permite consultar qué programas Berkeley Packet Filter (BPF) están vinculados a un punto de traza kprobe existente. Solo se puede vincular un programa BPF por evento, pero pueden vincularse varios eventos a un punto de traza. La consulta de este valor en un evento de punto de traza devuelve los identificadores de todos los programas BPF de todos los eventos vinculados al punto de traza. Se necesitan privilegios `CAP_PERFMON` (desde Linux 5.8) o `CAP_SYS_ADMIN` para utilizar esta operación ioctl.

: El argumento es un puntero a una estructura:

```
struct perf_event_query_bpf {

    __u32    ids_len;

    __u32    prog_cnt;

    __u32    ids[0];
};
    
```

: El campo `ids_len` indica el número de identificadores que caben en el array `ids` proporcionado. El núcleo rellena `prog_cnt` con el número de programas BPF vinculados. El array `ids` se rellena con el identificador de cada programa BPF vinculado. Si hay más programas de los que caben en el array, el núcleo devuelve `ENOSPC` e `ids_len` indica el número de identificadores de programa copiados correctamente.

### Uso de prctl(2)

Un proceso puede habilitar o deshabilitar todos los grupos de eventos actualmente abiertos mediante las operaciones `PR_TASK_PERF_EVENTS_ENABLE` y `PR_TASK_PERF_EVENTS_DISABLE` de `prctl(2)`. Solo se aplica a los eventos creados localmente por el proceso invocante. No se aplica a eventos creados por otros procesos vinculados al proceso invocante ni a eventos heredados de un proceso padre. Solo se habilitan y deshabilitan los líderes de grupo, no los demás miembros de los grupos.

### Archivos de configuración relacionados con perf_event

Archivos en `/proc/sys/kernel/`:

`/proc/sys/kernel/perf_event_paranoid`

: Puede configurarse el archivo `perf_event_paranoid` para restringir el acceso a los contadores de rendimiento.

`2`

: Solo permite mediciones en el espacio de usuario (valor predeterminado desde Linux 4.6).

`1`

: Permite mediciones tanto del núcleo como del usuario (valor predeterminado antes de Linux 4.6).

`0`

: Permite el acceso a datos específicos de CPU, pero no a muestras raw de puntos de traza.

`-1`

: Sin restricciones.

: La existencia del archivo `perf_event_paranoid` es el método oficial para determinar si un núcleo admite `perf_event_open()`.

`/proc/sys/kernel/perf_event_max_sample_rate`

: Establece la frecuencia de muestreo máxima. Establecerla en un valor demasiado alto puede permitir que los usuarios muestreen a una frecuencia que afecta al rendimiento general de la máquina y que puede llegar a bloquearla. El valor predeterminado es 100000 (muestras por segundo).

`/proc/sys/kernel/perf_event_max_stack`

: Establece la profundidad máxima de las entradas de marcos de pila que se comunican al generar una traza de llamadas.

`/proc/sys/kernel/perf_event_mlock_kb`

: Número máximo de páginas que un usuario sin privilegios puede bloquear mediante `mlock(2)`. El valor predeterminado es 516 (kB). (Se conserva la formulación de unidades del original.)

Archivos en `/sys/bus/event_source/devices/`:

Desde Linux 2.6.34, el núcleo admite múltiples PMU disponibles para monitorización. Puede encontrarse información sobre cómo programarlas bajo `/sys/bus/event_source/devices/`. Cada subdirectorio corresponde a una PMU distinta.

`/sys/bus/event_source/devices/*/type` (desde Linux 2.6.38)

: Contiene un entero que puede utilizarse en el campo `type` de `perf_event_attr` para indicar que se desea utilizar esta PMU.

`/sys/bus/event_source/devices/cpu/rdpmc` (desde Linux 3.4)

: Si este archivo vale 1, se permite el acceso directo desde el espacio de usuario a los registros de contadores de rendimiento mediante la instrucción rdpmc. Puede deshabilitarse escribiendo 0 en el archivo.

: En Linux 4.0 cambió el comportamiento: ahora 1 significa permitir el acceso solo a procesos con eventos perf activos, y 2 indica el comportamiento anterior que permitía el acceso a cualquiera.

`/sys/bus/event_source/devices/*/format/` (desde Linux 3.4)

: Este subdirectorio contiene información sobre los subcampos específicos de la arquitectura disponibles para programar los distintos campos `config` de la estructura `perf_event_attr`.

: El contenido de cada archivo es el nombre del campo config, seguido de dos puntos, seguido de una serie de rangos de bits expresados como enteros y separados por comas. Por ejemplo, el archivo `event` puede contener el valor `config1:1,6-10,44`, que indica que event es un atributo que ocupa los bits 1, 6–10 y 44 de `perf_event_attr::config1`.

`/sys/bus/event_source/devices/*/events/` (desde Linux 3.4)

: Este subdirectorio contiene archivos con eventos predefinidos. Sus contenidos son cadenas que describen los ajustes del evento en términos de los campos del directorio `./format/` mencionado anteriormente. No constituyen necesariamente listas completas de todos los eventos que admite una PMU, sino que suelen ser un subconjunto de los eventos considerados útiles o interesantes.

: El contenido de cada archivo es una lista de nombres de atributos separados por comas. Cada entrada tiene un valor opcional (hexadecimal o decimal). Si no se especifica ningún valor, se supone que es un campo de un solo bit de valor 1. Una entrada de ejemplo puede ser `event=0x2,inv,ldlat=3`.

`/sys/bus/event_source/devices/*/uevent`

: Es la interfaz de dispositivos estándar del núcleo para inyectar eventos de conexión en caliente (hotplug).

`/sys/bus/event_source/devices/*/cpumask` (desde Linux 3.7)

: El archivo `cpumask` contiene una lista de enteros separados por comas que indican un número de CPU representativo de cada zócalo (paquete) de la placa base. Es necesario al configurar eventos uncore o northbridge, ya que esas PMU presentan eventos que abarcan todo el zócalo.

## Valor de retorno

En caso de éxito, `perf_event_open()` devuelve el nuevo descriptor de archivo. En caso de error, se devuelve -1 y se establece `errno` para indicar el error.

## Errores

Los errores devueltos por `perf_event_open()` pueden ser incoherentes y variar según las arquitecturas de procesador y las unidades de monitorización del rendimiento.

`E2BIG`

: Se devuelve si el valor `size` de `perf_event_attr` es demasiado pequeño (menor que `PERF_ATTR_SIZE_VER0`), demasiado grande (mayor que el tamaño de página), o mayor que el que admite el núcleo y los bytes adicionales no son cero. Cuando se devuelve `E2BIG`, el núcleo sobrescribe el campo `size` de `perf_event_attr` con el tamaño de la estructura que esperaba.

`EACCES`

: Se devuelve cuando el evento solicitado requiere permisos `CAP_PERFMON` (desde Linux 5.8) o `CAP_SYS_ADMIN` (o un ajuste más permisivo de perf_event_paranoid). Algunos casos habituales en los que un proceso sin privilegios puede encontrar este error son: vincularse a un proceso perteneciente a un usuario diferente; monitorizar todos los procesos en una CPU dada (es decir, especificar -1 como argumento `pid`); y no establecer `exclude_kernel` cuando lo exige el ajuste paranoid.

`EBADF`

: Se devuelve si el descriptor de archivo `group_fd` no es válido o, si está establecido `PERF_FLAG_PID_CGROUP`, si el descriptor de archivo de cgroup en `pid` no es válido.

`EBUSY` (desde Linux 4.1)

: Se devuelve si otro evento ya tiene acceso exclusivo a la PMU.

`EFAULT`

: Se devuelve si el puntero `attr` apunta a una dirección de memoria no válida.

`EINTR`

: Se devuelve al intentar mezclar la gestión de perf y ftrace para una uprobe.

`EINVAL`

: Se devuelve si el evento especificado no es válido. Existen muchos motivos posibles. Una lista no exhaustiva: `sample_freq` es superior al ajuste máximo; la CPU `cpu` que se va a monitorizar no existe; `read_format` está fuera de rango; `sample_type` está fuera de rango; el valor de `flags` está fuera de rango; está establecido `exclusive` o `pinned` y el evento no es líder de grupo; los valores `config` del evento están fuera de rango o establecen bits reservados; no se admite el evento genérico seleccionado; o no queda espacio suficiente para añadir el evento seleccionado.

`EMFILE`

: Cada evento abierto utiliza un descriptor de archivo. Si se abre un número elevado de eventos, se alcanzará el límite por proceso del número de descriptores de archivo abiertos y no podrán crearse más eventos.

`ENODEV`

: Se devuelve cuando el evento implica una funcionalidad que no admite la CPU actual.

`ENOENT`

: Se devuelve si el ajuste `type` no es válido. También se devuelve para algunos eventos genéricos no admitidos.

`ENOSPC`

: Antes de Linux 3.3, si no había espacio suficiente para el evento, se devolvía `ENOSPC`. En Linux 3.3 esto se cambió a `EINVAL`. Todavía se devuelve `ENOSPC` si se intenta añadir más eventos de punto de interrupción de los que admite el hardware.

`ENOSYS`

: Se devuelve si se establece `PERF_SAMPLE_STACK_USER` en `sample_type` y el hardware no lo admite.

`EOPNOTSUPP`

: Se devuelve si se solicita un evento que requiere una funcionalidad de hardware específica y no hay soporte en el hardware. Esto incluye solicitar eventos de bajo desfase (skid) si no se admiten, el trazado de bifurcaciones si no está disponible, el muestreo si no hay una interrupción de PMU disponible, y pilas de bifurcaciones para eventos de software.

`EOVERFLOW` (desde Linux 4.8)

: Se devuelve si se solicita `PERF_SAMPLE_CALLCHAIN` y `sample_max_stack` es mayor que el máximo especificado en `/proc/sys/kernel/perf_event_max_stack`.

`EPERM`

: Se devuelve en muchas arquitecturas (pero no en todas) cuando se especifica un ajuste no admitido de `exclude_hv`, `exclude_idle`, `exclude_user` o `exclude_kernel`.

: También puede ocurrir, como con `EACCES`, cuando el evento solicitado requiere permisos `CAP_PERFMON` (desde Linux 5.8) o `CAP_SYS_ADMIN` (o un ajuste más permisivo de perf_event_paranoid). Esto incluye establecer un punto de interrupción en una dirección del núcleo y (desde Linux 3.13) establecer un punto de traza de seguimiento de funciones del núcleo.

`ESRCH`

: Se devuelve si se intenta vincular a un proceso que no existe.

## Estándares

Linux.

## Historia

`perf_event_open()` se introdujo en Linux 2.6.31, pero se llamaba `perf_counter_open()`. Se le cambió el nombre en Linux 2.6.32.

## Notas

La forma oficial de saber si está habilitado el soporte de `perf_event_open()` es comprobar la existencia del archivo `/proc/sys/kernel/perf_event_paranoid`.

La capacidad `CAP_PERFMON` (desde Linux 5.8) proporciona un enfoque seguro para las operaciones de monitorización del rendimiento y observabilidad de un sistema de acuerdo con el principio de privilegio mínimo (POSIX IEEE 1003.1e). Según el original, acceder a las operaciones de monitorización del rendimiento y observabilidad mediante `CAP_PERFMON` en lugar de la mucho más potente `CAP_SYS_ADMIN` evita posibilidades de uso indebido de credenciales y hace que las operaciones sean más seguras. Se desaconseja usar `CAP_SYS_ADMIN` para la monitorización y observabilidad seguras del rendimiento del sistema en favor de la capacidad `CAP_PERFMON`.

## Fallos

Se necesita la opción `F_SETOWN_EX` de `fcntl(2)` para recibir correctamente las señales de desbordamiento en los hilos. Se introdujo en Linux 2.6.32.

Antes de Linux 2.6.33 (al menos en x86), el núcleo no comprobaba si podían planificarse juntos los eventos hasta el momento de la lectura. Lo mismo ocurre en todos los núcleos conocidos por la fuente si está habilitado el temporizador de vigilancia NMI. Esto significa que, para determinar si funciona un conjunto dado de eventos, hay que efectuar `perf_event_open()`, iniciar los eventos y después leerlos antes de saber con certeza si pueden obtenerse mediciones válidas.

Antes de Linux 2.6.34, el núcleo no imponía las restricciones de los eventos. En ese caso, algunos eventos devolvían silenciosamente «0» si el núcleo los planificaba en una posición de contador inadecuada.

Antes de Linux 2.6.34, existía un fallo de multiplexación por el cual podían devolverse resultados incorrectos.

En los núcleos de Linux 2.6.35 a Linux 2.6.39, habilitar inherit e iniciar muchos hilos puede provocar rápidamente el fallo del núcleo.

Antes de Linux 2.6.35, `PERF_FORMAT_GROUP` no funcionaba con procesos vinculados.

Hay un fallo en el código del núcleo entre Linux 2.6.36 y Linux 3.0 que ignora el campo watermark y actúa como si se hubiera elegido `wakeup_event` cuando la unión tiene un valor distinto de cero (nombre de campo tal como aparece en el original).

Desde Linux 2.6.31 hasta Linux 3.4, el argumento ioctl `PERF_IOC_FLAG_GROUP` no funcionaba correctamente y operaba repetidamente sobre el evento especificado en lugar de recorrer todos los eventos hermanos de un grupo.

Desde Linux 3.4 hasta Linux 3.11, los bits `cap_usr_rdpmc` y `cap_usr_time` del mmap correspondían a la misma ubicación. El código debe migrar a los nuevos campos `cap_user_rdpmc` y `cap_user_time`.

¡Compruébense siempre los resultados! Varios eventos generalizados han tenido valores incorrectos. Por ejemplo, las bifurcaciones retiradas medían algo incorrecto en las máquinas AMD hasta Linux 2.6.35.

## Ejemplos

A continuación se muestra un breve ejemplo que mide el recuento total de instrucciones de una llamada a `printf(3)`.

```
#include <err.h>
#include <linux/perf_event.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <sys/ioctl.h>
#include <sys/syscall.h>
#include <sys/types.h>
#include <unistd.h>
static long
perf_event_open(struct perf_event_attr *hw_event, pid_t pid,

                int cpu, int group_fd, unsigned long flags)
{

    int ret;

    ret = syscall(SYS_perf_event_open, hw_event, pid, cpu,

                  group_fd, flags);

    return ret;
}
int
main(void)
{

    int                     fd;

    long long               count;

    struct perf_event_attr  pe;

    memset(&pe, 0, sizeof(pe));

    pe.type = PERF_TYPE_HARDWARE;

    pe.size = sizeof(pe);

    pe.config = PERF_COUNT_HW_INSTRUCTIONS;

    pe.disabled = 1;

    pe.exclude_kernel = 1;

    pe.exclude_hv = 1;

    fd = perf_event_open(&pe, 0, -1, -1, 0);

    if (fd == -1)

        err(EXIT_FAILURE, "Error opening leader %llx\n", pe.config);

    if (ioctl(fd, PERF_EVENT_IOC_RESET, 0) == -1)

        err(EXIT_FAILURE, "PERF_EVENT_IOC_RESET");

    if (ioctl(fd, PERF_EVENT_IOC_ENABLE, 0) == -1)

        err(EXIT_FAILURE, "PERF_EVENT_IOC_ENABLE");

    printf("Measuring instruction count for this printf\n");

    if (ioctl(fd, PERF_EVENT_IOC_DISABLE, 0) == -1)

        err(EXIT_FAILURE, "PERF_EVENT_IOC_DISABLE");

    if (read(fd, &count, sizeof(count)) != sizeof(count))

        err(EXIT_FAILURE, "read");

    printf("Used %lld instructions\n", count);

    if (close(fd) == -1)

        err(EXIT_FAILURE, "close");
}
```

## Véase también

`perf(1)`, `fcntl(2)`, `mmap(2)`, `open(2)`, `prctl(2)`, `read(2)`

`Documentation/admin-guide/perf-security.rst` en el árbol de código fuente del núcleo.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->

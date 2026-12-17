# perf_event_open(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/perf_event_open.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2012, Vincent Weaver <vincent.weaver@maine.edu>; Copyright, the authors of the Linux man-pages project. Licencia original: [GPL-2.0-or-later](licencias/GPL-2.0-or-later.txt)

Fuente exacta: `man/man2/perf_event_open.2`; SHA-256 `f804cde9c3d0cc934d93525eb70e9be34daadb9cacd54c38eb4ca313c2aee85e`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 12; segmentos con conservación literal por fragmentos: 11.

## Nombre

`perf_event_open` - configurar el monitoreo de rendimiento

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

`Note`: glibc no proporciona envoltura para `perf_event_open()`, necesitando el uso de `syscall(2)`.

## Descripción

Dada una lista de parámetros, `perf_event_open()` devuelve un descriptor de archivos, para su uso en llamadas posteriores del sistema (`read(2)`, `mmap(2)`, `prctl(2)`, `fcntl(2)`, etc.).

Una llamada a `perf_event_open()` crea un descriptor de archivos que permite medir la información de rendimiento. Cada descriptor de archivos corresponde a un evento que se mide; estos pueden agruparse para medir múltiples eventos simultáneamente.

Los eventos pueden ser habilitados y desactivados de dos maneras: vía `ioctl(2)` y vía `prctl(2)`. Cuando un evento está desactivado no cuenta o genera desbordamientos, pero sigue existiendo y mantiene su valor contable.

Los eventos vienen en dos sabores: contando y muestreado. Un evento `counting` es uno que se utiliza para contar el número agregado de eventos que ocurren. En general, los resultados de la cuenta se reúnen con una llamada `read(2)`. Un evento `sampling` periódicamente escribe mediciones a un buffer que se puede acceder a través de `mmap(2)`.

### Argumentos

Los argumentos `pid` y `cpu` permiten especificar qué proceso y `CPU` para monitorizar:

`pid == 0` y `cpu == -1`

: Esto mide el proceso invocante/tírculo en cualquier `CPU`.

`pid == 0` y `cpu >= 0`

: Esto mide el proceso invocante/solo cuando se ejecuta en el `CPU` especificado.

`pid > 0` y `cpu == -1`

: Esto mide el proceso/trabajo especificado en cualquier `CPU`.

`pid > 0` y `cpu >= 0`

: Esto mide el proceso/menda especificado sólo cuando se ejecuta en el `CPU` especificado.

`pid == -1` y `cpu >= 0`

: Esto mide todos los procesos/típicos en el `CPU` especificado. Esto requiere `CAP_PERFMON` (desde Linux 5.8) o `CAP_SYS_ADMIN` capacidad o un valor `/proc/sys/kernel/perf_event_paranoid` de menos de 1.

`pid == -1` y `cpu == -1`

: Este ajuste es inválido y devolverá un error.

Cuando `pid` es mayor que cero, el permiso para realizar esta llamada al sistema se rige por `CAP_PERFMON` (desde Linux 5.9) y un modo de acceso ptrace `PTRACE_MODE_READ_REALCREDS` ver las versiones anteriores de Linux; ver `ptrace(2)`.

El argumento `group_fd` permite crear grupos de eventos. Un grupo de eventos tiene un evento que es el líder del grupo. El líder se crea primero, con `group_fd` = -1. El resto de miembros del grupo se crean con posteriores llamadas `perf_event_open()` con `group_fd` que se establece en el descriptor de archivos del líder del grupo. (Un evento único por su cuenta se crea con `group_fd` = -1 y se considera un grupo con sólo 1 miembro.) Un grupo de eventos está programado en la `CPU` como unidad: se pondrá en la `CPU` sólo si todos los eventos del grupo se pueden poner en la `CPU`. Esto significa que los valores de los eventos miembros pueden compararse significativamente —adiciones, divididas (para obtener ratios), y así sucesivamente— entre sí, ya que han contado eventos para el mismo conjunto de instrucciones ejecutadas.

El argumento `flags` se forma mediante ORing juntos cero o más de los siguientes valores:

`PERF_FLAG_FD_CLOEXEC` (desde Linux 3.14)

: Esta indicador permite el indicador close-on-exec para el descriptor de archivos de evento creado, de modo que el descriptor de archivo se cierra automáticamente en `execve(2)`. Configuración de los indicadores close-on-exec a la hora de creación, en lugar de más tarde con `fcntl(2)`, evita las condiciones de carrera potenciales donde el hilo invocante invoca `perf_event_open()` y `fcntl(2)` al mismo tiempo que otro hilo llama `fork(2)` luego `execve(2)`.

`PERF_FLAG_FD_NO_GROUP`

: Esta indicador indica que el evento ignora el parámetro `group_fd` excepto con el propósito de configurar la redireccion de salida utilizando el indicador `PERF_FLAG_FD_OUTPUT`.

`PERF_FLAG_FD_OUTPUT` (desherido desde Linux 2.6.35)

: Esta indicador redirige la salida muestrada del evento para incluirla en el búfer mmap del evento especificado por `group_fd`.

`PERF_FLAG_PID_CGROUP` (desde Linux 2.6.39)

: Esta indicador activa la vigilancia por sistema de contenedores. Un contenedor es una abstracción que aísla un conjunto de recursos para el control de afinado (CPUs, memoria, etc.). En este modo, el evento se mide sólo si el hilo que se ejecuta en el monitor `CPU` pertenece al contenedor designado (cgroup). El grupo se identifica mediante la aprobación de un descriptor de archivos abierto en su directorio en el sistema de archivos cgroupfs. Por ejemplo, si el grupo a monitor se llama `test`, entonces se debe pasar un descriptor de archivos abierto en `/dev/cgroup/test` (asumiendo que los cgroupfs se montan en `/dev/cgroup`) como el parámetro `pid`. el monitoreo de cgroup está disponible sólo para eventos en todo el sistema y puede requerir permisos adicionales.

La estructura `perf_event_attr` proporciona información detallada de configuración para el evento que se está creando.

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

Los campos de la estructura `perf_event_attr` se describen en más detalle a continuación:

`type`

: Este campo especifica el tipo de evento general. Tiene uno de los siguientes valores:

`PERF_TYPE_HARDWARE`

: Esto indica uno de los eventos de hardware "generalizados" proporcionados por el núcleo. Vea la definición de campo `config` para más detalles.

`PERF_TYPE_SOFTWARE`

: Esto indica uno de los eventos definidos por el software proporcionados por el núcleo (incluso si no hay soporte de hardware disponible).

`PERF_TYPE_TRACEPOINT`

: Esto indica un trazado proporcionado por la infraestructura de trazado del núcleo.

`PERF_TYPE_HW_CACHE`

: Esto indica un evento de caché de hardware. Esto tiene una codificación especial, descrita en la definición de campo `config`.

`PERF_TYPE_RAW`

: Esto indica un evento de implementación "raw" en el campo `config`.

`PERF_TYPE_BREAKPOINT` (desde Linux 2.6.33)

: Esto indica un punto de ruptura de hardware proporcionado por `CPU`. Los puntos de ruptura pueden ser leídos/escribir accesos a una dirección, así como la ejecución de una dirección de instrucción.

dinámica `PMU`

: Desde Linux 2.6.38, `perf_event_open()` puede soportar múltiples UPM. Para habilitar esto, un valor exportado por el núcleo puede ser utilizado en el `type` sobre el terreno para indicar qué `PMU` para usar. El valor a utilizar se puede encontrar en el sistema de archivos de sysfs: hay un subdirectorio por `PMU` instancias `/sys/bus/event_source/devices`. En cada subdirectorio hay un `type` archivo cuyo contenido es un entero que se puede utilizar en el `type` campo. Por ejemplo, `/sys/bus/event_source/devices/cpu/type` contiene el valor para el núcleo `CPU` `PMU`, que es usualmente 4.

`kprobe`

`uprobe` (ambos desde Linux 4.17)

: Estos dos PMUs dinámicos crean un kprobe/uprobe y lo adjuntan al descriptor de archivos generado por `perf_event_open`. El kprobe/uprobe será destruido en la destrucción del descriptor de archivos. Ver campos `kprobe_func`, `uprobe_path`, `kprobe_addr`, y `probe_offset` para más detalles.

`size`

: El tamaño de la estructura `perf_event_attr` para compatibilidad con adelante/atrasado. Establecer esto utilizando `sizeof(struct perf_event_attr)` para permitir que el núcleo vea el tamaño de la estructura en el momento de la compilación.

: La definición correspondiente `PERF_ATTR_SIZE_VER0` está listo 64; este era el tamaño de la primera estructura publicada. `PERF_ATTR_SIZE_VER1` es 72, correspondiente a la adición de puntos de ruptura en Linux 2.6.33. `PERF_ATTR_SIZE_VER2` es 80 correspondiente a la adición de muestreo de rama en Linux 3.4. `PERF_ATTR_SIZE_VER3` es 96 correspondiente a la adición de `sample_regs_user` y `sample_stack_user` en Linux 3.7. `PERF_ATTR_SIZE_VER4` es 104 correspondiente a la adición de `sample_regs_intr` en Linux 3.19. `PERF_ATTR_SIZE_VER5` es 112 correspondiente a la adición de `aux_watermark` en Linux 4.1.

`config`

: Esto especifica qué evento desea, en conjunto con el campo `type`. Los campos `config1` y `config2` también se tienen en cuenta en casos en los que 64 bits no es suficiente para especificar el evento. La codificación de estos campos son dependientes de eventos.

: Hay varias maneras de establecer el campo `config` que dependen del valor del campo `type` anteriormente descrito. Lo que sigue son varios ajustes posibles para `config` separados por `type`.

: Si `type` es `PERF_TYPE_HARDWARE`, estamos midiendo uno de los eventos generalizados `CPU`. No todos estos están disponibles en todas las plataformas. Juego `config` a uno de los siguientes:

`PERF_COUNT_HW_CPU_CYCLES`

: Ciclos totales. Tenga cuidado de lo que sucede durante `CPU` escalada de frecuencia.

`PERF_COUNT_HW_INSTRUCTIONS`

: Instrucciones jubiladas. Tenga cuidado, estos pueden ser afectados por varios problemas, sobre todo los recuentos de interrupción de hardware.

`PERF_COUNT_HW_CACHE_REFERENCES`

: Accede a la caché. Normalmente esto indica accesos a la Caché de Último Nivel pero esto puede variar dependiendo de tu `CPU`. Esto puede incluir prefetches y mensajes de coherencia; de nuevo, esto depende del diseño de tu `CPU`.

`PERF_COUNT_HW_CACHE_MISSES`

: Cache misses. Normalmente esto indica que se pierde el último nivel de Cache; esto se pretende utilizar en conjunto con el evento `PERF_COUNT_HW_CACHE_REFERENCES` para calcular las tasas de falta de caché.

`PERF_COUNT_HW_BRANCH_INSTRUCTIONS`

: Instrucciones de rama jubiladas. Antes de Linux 2.6.35, esto utilizó el evento equivocado en los procesadores `AMD`.

`PERF_COUNT_HW_BRANCH_MISSES`

: Instrucciones de rama malpredecidas.

`PERF_COUNT_HW_BUS_CYCLES`

: Ciclos de autobús, que pueden ser diferentes de ciclos totales.

`PERF_COUNT_HW_STALLED_CYCLES_FRONTEND` (desde Linux 3.0)

: Ciclos apilados durante el problema.

`PERF_COUNT_HW_STALLED_CYCLES_BACKEND` (desde Linux 3.0)

: Ciclos fijos durante la jubilación.

`PERF_COUNT_HW_REF_CPU_CYCLES` (desde Linux 3.3)

: Ciclos totales; no afectados por el escalado de frecuencia `CPU`.

: Si `type` es `PERF_TYPE_SOFTWARE`, estamos midiendo los eventos de software proporcionados por el kernel. Establecer `config` a uno de los siguientes:

`PERF_COUNT_SW_CPU_CLOCK`

: Esto reporta el `CPU` reloj, un temporizador de alta resolución per-`CPU`.

`PERF_COUNT_SW_TASK_CLOCK`

: Esto reporta un reloj cuenta específico para la tarea que está funcionando.

`PERF_COUNT_SW_PAGE_FAULTS`

: Esto reporta el número de fallas de página.

`PERF_COUNT_SW_CONTEXT_SWITCHES`

: Esto cuenta los interruptores de contexto. Hasta Linux 2.6.34, todos ellos fueron reportados como eventos de usuario-espacio, después de que se reportan como sucesos en el núcleo.

`PERF_COUNT_SW_CPU_MIGRATIONS`

: Esto reporta el número de veces que el proceso ha migrado a una nueva `CPU`.

`PERF_COUNT_SW_PAGE_FAULTS_MIN`

: Esto cuenta el número de fallas menores de página. Esto no requiere que el disco I/O se encargue.

`PERF_COUNT_SW_PAGE_FAULTS_MAJ`

: Esto cuenta el número de fallos principales de página. Estos discos requeridos I/O para manejar.

`PERF_COUNT_SW_ALIGNMENT_FAULTS` (desde Linux 2.6.33)

: Esto cuenta el número de fallas de alineación. Esto ocurre cuando los accesos de memoria no deseados suceden; el núcleo puede manejar estos pero reduce el rendimiento. Esto ocurre sólo en algunas arquitecturas (nunca en x86).

`PERF_COUNT_SW_EMULATION_FAULTS` (desde Linux 2.6.33)

: Esto cuenta el número de fallas de emulación. El núcleo a veces atrapa instrucciones no aplicadas y las emula para el espacio de usuario. Esto puede afectar negativamente el rendimiento.

`PERF_COUNT_SW_DUMMY` (desde Linux 3.12)

: Este es un evento de marcadores de lugar que no cuenta nada. Tipos de registro de muestras informativas como mmap o coma deben estar asociados con un evento activo. Este evento de simulación permite reunir tales registros sin requerir un evento de conteo.

`PERF_COUNT_SW_BPF_OUTPUT` (desde Linux 4.4)

: Esto se utiliza para generar datos de muestra cruda de `BPF`. `BPF` programas pueden escribir a este evento utilizando `bpf_perf_event_output` helper.

`PERF_COUNT_SW_CGROUP_SWITCHES` (desde Linux 5.13)

: Este contexto cuenta con una tarea en un grupo diferente. En otras palabras, si la siguiente tarea está en el mismo grupo, no contará el interruptor.

Si `type` es `PERF_TYPE_TRACEPOINT`, entonces estamos midiendo los puntos de traza del núcleo. El valor a utilizar en `config` se puede obtener desde bajo depuros `tracing/events/`/`/id` si el ftrace está habilitado en el núcleo.

Si `type` es `PERF_TYPE_HW_CACHE`, entonces estamos midiendo un evento de hardware `CPU` cache. Para calcular el valor `config` apropiado, utilice la siguiente ecuación:

```
config = (perf_hw_cache_id) |

         (perf_hw_cache_op_id << 8) |

         (perf_hw_cache_op_result_id << 16);
```

donde `perf_hw_cache_id` es uno de:

`PERF_COUNT_HW_CACHE_L1D`

: para medir el nivel 1

`PERF_COUNT_HW_CACHE_L1I`

: para medir nivel 1 Caché de instrucciones

`PERF_COUNT_HW_CACHE_LL`

: para medir el último cuchón de nivel

`PERF_COUNT_HW_CACHE_DTLB`

: para medir los datos `TLB`

`PERF_COUNT_HW_CACHE_ITLB`

: para medir la instrucción `TLB`

`PERF_COUNT_HW_CACHE_BPU`

: para medir la unidad de predicción de rama

`PERF_COUNT_HW_CACHE_NODE` (desde Linux 3.1)

: para medir los accesos de memoria locales

y `perf_hw_cache_op_id` es uno de:

`PERF_COUNT_HW_CACHE_OP_READ`

: para los accesos leídos

`PERF_COUNT_HW_CACHE_OP_WRITE`

: para los accesos de escritura

`PERF_COUNT_HW_CACHE_OP_PREFETCH`

: para accesos prefetch

y `perf_hw_cache_op_result_id` es uno de:

`PERF_COUNT_HW_CACHE_RESULT_ACCESS`

: para medir los accesos

`PERF_COUNT_HW_CACHE_RESULT_MISS`

: para medir las faltas

Si `type` es `PERF_TYPE_RAW`, se necesita un valor «raw» personalizado de `config`. La mayoría de las CPU admite eventos no cubiertos por los eventos «generalizados». Estos dependen de la implementación; consulte el manual de su CPU (por ejemplo, la documentación Intel Volume 3B o el AMD BIOS and Kernel Developer Guide). La biblioteca libpfm4 permite traducir el nombre utilizado en los manuales de arquitectura al valor hexadecimal raw que `perf_event_open()` espera en este campo.

Si `type` es `PERF_TYPE_BREAKPOINT`, entonces deja `config` configurado a cero. Sus parámetros se establecen en otros lugares.

Si `type` es `kprobe` o `uprobe`, set `retprobe` (bit 0 de `config`, ver `/sys/bus/event_source/devices/[k,u]probe/format/retprobe`) para kretprobe/uretprobe. Ver campos `kprobe_func`, `uprobe_path`, `kprobe_addr`, y `probe_offset` para más detalles.

`kprobe_func`

`uprobe_path`

`kprobe_addr`

`probe_offset`

: Estos campos describen el kprobe/uprobe para PMUs dinámicas `kprobe` y `uprobe`. Para `kprobe`: use `kprobe_func` y `probe_offset`, o use `kprobe_addr` y déjese `kprobe_func` como `NULL`. Para `uprobe`: use `uprobe_path` y `probe_offset`.

`sample_period`

`sample_freq`

: Un evento de «muestreo» genera una notificación de desbordamiento cada N eventos, donde N viene dado por `sample_period`. Un evento de muestreo tiene `sample_period > 0`. Al producirse un desbordamiento, los datos solicitados se registran en el búfer mmap. El campo `sample_type` controla qué datos se registran en cada desbordamiento.

: `sample_freq` se puede utilizar si desea utilizar la frecuencia en lugar de la época. En este caso, se establece el indicador `freq`. El kernel ajustará el periodo de muestreo para intentar alcanzar la tasa deseada. La tasa de ajuste es una marca de tiempo.

`sample_type`

: Los diferentes bits en este campo especifican qué valores incluir en la muestra. Se registrarán en un tampón, que está disponible para el espacio de usuario utilizando `mmap(2)`. El orden en el que se guardan los valores en la muestra se documentan en la subsección `MMAP` Layout a continuación; no es el orden `enum perf_event_sample_format`.

`PERF_SAMPLE_IP`

: Instructor de registros.

`PERF_SAMPLE_TID`

: Registros del proceso y los IDs de hilo.

`PERF_SAMPLE_TIME`

: Expedeten un tiempo.

`PERF_SAMPLE_ADDR`

: Registra una dirección, si es aplicable.

`PERF_SAMPLE_READ`

: Recordar valores de contador para todos los eventos en un grupo, no sólo el líder del grupo.

`PERF_SAMPLE_CALLCHAIN`

: Registra la cadena de llamadas (traza retrospectiva de la pila).

`PERF_SAMPLE_ID`

: Registra una identificación única para el líder del grupo abierto del evento.

`PERF_SAMPLE_CPU`

: Registros `CPU` número.

`PERF_SAMPLE_PERIOD`

: Registra el período de muestreo actual.

`PERF_SAMPLE_STREAM_ID`

: Registra un ID único para el evento abierto. A diferencia de `PERF_SAMPLE_ID` el ID real es devuelto, no el líder del grupo. Este ID es el mismo que el devuelto por `PERF_FORMAT_ID`.

`PERF_SAMPLE_RAW`

: Registros de datos adicionales, si es aplicable. Por lo general devueltos por eventos de trazado.

`PERF_SAMPLE_BRANCH_STACK` (desde Linux 3.4)

: Esto proporciona un registro de las ramas recientes, como lo proporcionan `CPU` el hardware de muestreo de rama (como Intel Last Branch Record). No todo el hardware soporta esta característica.

: Vea el campo `branch_sample_type` para cómo filtrar las ramas que se reportan.

`PERF_SAMPLE_REGS_USER` (desde Linux 3.7)

: Registra el estado actual de registro `CPU` (los valores en el proceso antes de que se llamara el kernel).

`PERF_SAMPLE_STACK_USER` (desde Linux 3.7)

: Registros de la pila de nivel de usuario, permitiendo la eliminación de la pila.

`PERF_SAMPLE_WEIGHT` (desde Linux 3.10)

: Registra un hardware que proporciona valor de peso que expresa lo costoso que fue el evento muestreado. Esto permite que el hardware resaltar eventos costosos en un perfil.

`PERF_SAMPLE_DATA_SRC` (desde Linux 3.10)

: Registros de la fuente de datos: de dónde en la jerarquía de memoria los datos asociados con la instrucción muestrada procedían. Esto está disponible sólo si el hardware subyacente soporta esta característica.

`PERF_SAMPLE_IDENTIFIER` (desde Linux 3.12)

: Coloca el valor `SAMPLE_ID` en una posición fija en el registro, ya sea al principio (para eventos de muestra) o al final (si un evento no muestreo).

: Esto era necesario porque un flujo de muestras podía contener registros de distintas fuentes de eventos con diferentes ajustes de `sample_type`. No era posible analizar correctamente el flujo de eventos porque para encontrar `SAMPLE_ID` se necesitaba conocer el formato del registro, pero no se podía determinar el formato sin saber a qué evento pertenecía la muestra (lo que provocaba una dependencia circular).

: El ajuste `PERF_SAMPLE_IDENTIFIER` hace que el flujo de eventos sea siempre parásable poniendo `SAMPLE_ID` en una ubicación fija, aunque significa tener duplicados los valores `SAMPLE_ID` en los registros.

`PERF_SAMPLE_TRANSACTION` (desde Linux 3.13)

: Registros de los eventos de memoria transaccional abortar (por ejemplo, desde Intel `TSX` soporte de memoria transaccional).

: El ajuste `precise_ip` debe ser mayor que 0 y un evento de aborto de memoria transaccional debe medirse o no se registrarán valores. También tenga en cuenta que algunas mediciones `perf_event`, como el recuento de ciclos muestrados, pueden causar abortos extraneosos (por causar una interrupción durante una transacción).

`PERF_SAMPLE_REGS_INTR` (desde Linux 3.19)

: Registra un subconjunto del estado actual `CPU` registrado según especificado por `sample_regs_intr`. A diferencia de `PERF_SAMPLE_REGS_USER` los valores de registro devolverán el estado del registro del kernel si el flujo ocurrió mientras el código del kernel está funcionando. Si el `CPU` admite muestreo de hardware del estado de registro (es decir, `PEBS` en Intel x86) y `precise_ip` se establece más alto que cero entonces los valores de registro devueltos son los capturados por hardware en el momento de la instrucción muestra.

`PERF_SAMPLE_PHYS_ADDR` (desde Linux 4.13)

: Registros dirección física de datos como en `PERF_SAMPLE_ADDR`.

`PERF_SAMPLE_CGROUP` (desde Linux 5.7)

: Registros (`perf_event`) cgroup ID del proceso. Esto corresponde al campo `id` en el evento `PERF_RECORD_CGROUP`.

`PERF_SAMPLE_DATA_PAGE_SIZE` (desde Linux 5.11)

: Registros tamaño de página de datos como en `PERF_SAMPLE_ADDR`.

`PERF_SAMPLE_CODE_PAGE_SIZE` (desde Linux 5.11)

: Registros tamaño de página de ip como en `PERF_SAMPLE_IP`.

`PERF_SAMPLE_WEIGHT_STRUCT` (desde Linux 5.12)

: El hardware de registros proporciona valores de peso como en `PERF_SAMPLE_WEIGHT`, pero puede representar múltiples valores en una struct. Esto comparte el mismo espacio que `PERF_SAMPLE_WEIGHT`, por lo que los usuarios pueden aplicar cualquiera de ellos, no ambos. Tiene el siguiente formato y el significado de cada campo depende de la implementación del hardware.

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

: Este campo especifica el formato de los datos devueltos por `read(2)` en un descriptor de archivos `perf_event_open()`.

`PERF_FORMAT_TOTAL_TIME_ENABLED`

: Añada el campo 64-bit `time_enabled`. Esto se puede utilizar para calcular los totales estimados si el `PMU` está sobrecommitado y está ocurriendo multiplexación.

`PERF_FORMAT_TOTAL_TIME_RUNNING`

: Añada el campo 64-bit `time_running`. Esto se puede utilizar para calcular los totales estimados si el `PMU` está sobrecommitado y está ocurriendo multiplexación.

`PERF_FORMAT_ID`

: Añade un valor único 64-bit que corresponde al grupo de eventos.

`PERF_FORMAT_GROUP`

: Permite que todos los valores de contrarretro en un grupo de eventos sean leídos con una lectura.

`PERF_FORMAT_LOST (since Linux 6.0)`

: Añade un valor 64-bit que es el número de muestras perdidas para este evento. Esto sólo sería significativo cuando se establece `sample_period` o `sample_freq`.

`disabled`

: El bit `disabled` especifica si el contador comienza desactivado o habilitado. Si está deshabilitado, el evento puede ser habilitado más adelante por `ioctl(2)`, `prctl(2)`, o `enable_on_exec`.

: Al crear un grupo de eventos, normalmente el líder del grupo se inicializa con `disabled` set a 1 y cualquier evento infantil se inicializa con `disabled` set a 0. A pesar de `disabled` siendo 0, los eventos infantiles no comenzarán hasta que el líder del grupo esté habilitado.

`inherit`

: El bit `inherit` especifica que este contador debe contar eventos de tareas infantiles así como la tarea especificada. Esto se aplica sólo a los nuevos niños, no a los niños existentes en el momento en que se crea el contador (ni a los nuevos hijos de los niños existentes).

: Inherit no funciona para algunas combinaciones de valores `read_format`, como `PERF_FORMAT_GROUP`. Además, utilizarlo junto con `cpu == -1` evita la creación del acoplador de mmap utilizado para registrar eventos asincrónicos en modo muestrado.

`pinned`

: El `pinned` bit especifica que el contador debe estar siempre en el `CPU` si es posible. Se aplica sólo a los contadores de hardware y sólo a los líderes de grupo. Si un contador con pins no se puede poner en el `CPU` (por ejemplo, porque no hay suficientes contadores de hardware o debido a un conflicto con algún otro evento), entonces el contador entra en un estado de "error", donde lee el final de archivo (es decir, `read(2)` de retornos 0) hasta que el contador sea habilitado o desactivado posteriormente.

`exclusive`

: El bit `exclusive` especifica que cuando este grupo de contrapeso está en el `CPU`, debe ser el único grupo que utiliza los contadores `CPU`. En el futuro esto puede permitir que los programas de monitoreo apoyen las funciones `PMU` que necesitan correr solos para que no interrumpan otros contadores de hardware.

: Tenga en cuenta que muchas situaciones inesperadas pueden evitar que los eventos con el juego `exclusive` bit se ejecuten. Esto incluye a cualquier usuario que ejecute una medición a nivel de todo el sistema, así como cualquier uso del kernel de los contadores de rendimiento (incluyendo la interfaz de temporizador `NMI` Watchdog).

`exclude_user`

: Si se establece este bit, el conteo excluye eventos que suceden en el espacio de usuario.

`exclude_kernel`

: Si se establece este bit, el conteo excluye eventos que suceden en el espacio del núcleo.

`exclude_hv`

: Si se establece este bit, el conteo excluye eventos que ocurren en el hipervisor. Esto es principalmente para las UPM que tienen soporte incorporado para manejar esto (como `POWER`). Se necesita soporte adicional para manejar mediciones de hipervisor en la mayoría de las máquinas.

`exclude_idle`

: Si se establece, no cuente cuando el `CPU` está ejecutando la tarea de ocio. Mientras que actualmente puede habilitar esto para cualquier tipo de evento, se ignora para todos menos eventos de software.

`mmap`

: El bit `mmap` permite la generación de muestras `PERF_RECORD_MMAP` para cada llamada `mmap(2)` que tiene `PROT_EXEC` set. Esto permite que las herramientas noten que se está asignando un nuevo código ejecutable a un programa (por ejemplo, bibliotecas compartidas dinamizadas) para que las direcciones puedan ser traducidas al código original.

`comm`

: El `comm` bit permite el seguimiento del nombre de comando de proceso como modificado por el `execve(2)` y `prctl`(`PR_SET_NAME`) llamadas al sistema, así como escribir a `/proc/self/comm`Si el `comm_exec` indicador también se establece con éxito (posible desde Linux 3.16), entonces el indicador de la malc `PERF_RECORD_MISC_COMM_EXEC` se puede utilizar para diferenciar el `execve(2)` caso de los otros.

`freq`

: Si se establece este bit, entonces `sample_frequency` no `sample_period` se utiliza cuando se establece el intervalo de muestreo.

`inherit_stat`

: Este bit permite el ahorro de eventos cuenta con el interruptor de contexto para tareas heredadas. Esto es significativo sólo si se establece el campo `inherit`.

`enable_on_exec`

: Si se establece este bit, se habilita automáticamente un contador después de una llamada a `execve(2)`.

`task`

: Si se establece este bit, las notificaciones de tenedor/exito se incluyen en el búfer de anillo.

`watermark`

: Si se establece, se realizará una notificación de desbordamiento cuando cruzamos el límite `wakeup_watermark`. De lo contrario, las notificaciones de desbordamiento se producen después de las muestras `wakeup_events`.

`precise_ip` (desde Linux 2.6.35)

: Esto controla la cantidad de esquiar. El esquí es cuántas instrucciones se ejecutan entre un evento de interés que sucede y el núcleo es capaz de parar y grabar el evento. El esquiado más pequeño es mejor y permite un reporte más preciso de qué eventos corresponden a qué instrucciones, pero el hardware suele limitarse con lo pequeño que puede ser.

: Los posibles valores de este campo son los siguientes:

`0`

: `SAMPLE_IP` puede haber esquiado arbitrariamente.

`1`

: `SAMPLE_IP` debe haber esquiado constantemente.

`2`

: `SAMPLE_IP` pidió tener 0 esquid.

`3`

: `SAMPLE_IP` debe tener 0esquido. Vea también la descripción de `PERF_RECORD_MISC_EXACT_IP`.

`mmap_data` (desde Linux 2.6.36)

: Esta es la contraparte del campo `mmap`. Esto permite la generación de muestras `PERF_RECORD_MMAP` para `mmap(2)` llamadas que no tienen `PROT_EXEC` set (por ejemplo, datos y memoria compartida SysV).

`sample_id_all` (desde Linux 2.6.38)

: Si se establece, entonces `TID`, `TIME`, ID, `STREAM_ID` y `CPU` se puede incluir adicionalmente en no-`PERF_RECORD_SAMPLE`s si se selecciona el correspondiente `sample_type`.

: Si se especifica `PERF_SAMPLE_IDENTIFIER`, se incluye un valor de identificación adicional como el último valor para facilitar la parización de la secuencia de registro. Esto puede llevar al valor `id` que aparece dos veces.

: La disposición es descrita por esta pseudoestructura:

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

: Al realizar mediciones que incluyen procesos que ejecutan instancias de VM (es decir, han ejecutado un `KVM_RUN` `ioctl(2)`), sólo mide eventos que ocurren dentro de una instancia de invitados. Esto es significativo fuera de los invitados; este ajuste no cambia los recuentos recogidos dentro de un invitado. Actualmente, esta funcionalidad es sólo x86.

`exclude_guest` (desde Linux 3.2)

: Cuando se realizan mediciones que incluyen procesos que ejecutan instancias de VM (es decir, han ejecutado un `KVM_RUN` `ioctl(2)`), no miden los eventos que ocurren dentro de las instancias de invitados. Esto es sólo significativo fuera de los invitados; este ajuste no cambia los recuentos recogidos dentro de un invitado. Actualmente, esta funcionalidad es sólo x86.

`exclude_callchain_kernel` (desde Linux 3.7)

: No incluya las llamadas del núcleo.

`exclude_callchain_user` (desde Linux 3.7)

: No incluya las llamadas de usuario.

`mmap2` (desde Linux 3.16)

: Generar un registro de mmap ejecutable ampliado que contiene suficiente información adicional para identificar mapas compartidos de forma única. La indicador `mmap` también debe ser establecida para que esto funcione.

`comm_exec` (desde Linux 3.16)

: Esto es puramente un indicador de detección de características, no cambia el comportamiento del kernel. Si esta indicador puede configurarse con éxito, entonces, cuando `comm` está habilitado, el indicador `PERF_RECORD_MISC_COMM_EXEC` se establecerá en el campo `misc` de un encabezado de registro de comunicaciones si el evento de renombre que se reporta fue causado por una llamada a `execve(2)`. Esto permite que las herramientas se distingan entre los diversos tipos de renaming de proceso.

`use_clockid` (desde Linux 4.1)

: Esto permite seleccionar qué reloj interno de Linux utilizar cuando genera timetamps a través del campo `clockid`. Esto puede facilitar la correlación de los tiempos de muestra de perf con los tiempostamps generados por otras herramientas.

`context_switch` (desde Linux 4.3)

: Esto permite la generación de registros `PERF_RECORD_SWITCH` cuando se produce un cambio de contexto. También permite la generación de registros `PERF_RECORD_SWITCH_CPU_WIDE` cuando se muestre en modo `CPU`-wide. Esta funcionalidad se suma a los eventos existentes de trazado y software para medir los interruptores de contexto. La ventaja de este método es que dará información completa incluso con ajustes estrictos `perf_event_paranoid`.

`write_backward` (desde Linux 4.6)

: Esto hace que el búfer de anillo se escriba desde el final hasta el principio. Esto es para apoyar la lectura de buffer de anillos sobrescritos.

`namespaces` (desde Linux 4.11)

: Esto permite la generación de registros `PERF_RECORD_NAMESPACES` cuando una tarea entra en un nuevo espacio de nombres. Cada espacio de nombres tiene una combinación de dispositivos y números de inodo.

`ksymbol` (desde Linux 5.0)

: Esto permite la generación de registros `PERF_RECORD_KSYMBOL` cuando se registran nuevos símbolos del núcleo o no registrados. Esto es analizar funciones dinámicas del núcleo como eBPF.

`bpf_event` (desde Linux 5.0)

: Esto permite la generación de registros `PERF_RECORD_BPF_EVENT` cuando se carga o descarga un programa eBPF.

`aux_output` (desde Linux 5.4)

: Esto permite eventos normales (no-`AUX`) para generar datos para eventos `AUX` si el hardware lo soporta.

`cgroup` (desde Linux 5.7)

: Esto permite la generación de registros `PERF_RECORD_CGROUP` cuando se crea un nuevo grupo cgroup (y se activa).

`text_poke` (desde Linux 5.8)

: Esto permite la generación de registros `PERF_RECORD_TEXT_POKE` cuando hay un cambio en el texto del kernel (es decir, código automodificador).

`build_id` (desde Linux 5.12)

: Esto cambia el contenido en la `PERF_RECORD_MMAP2` para tener un compás en lugar de los números de dispositivo y de inodo.

`inherit_thread` (desde Linux 5.13)

: Esto desactiva la herencia del evento a un proceso infantil. Sólo los nuevos hilos en el mismo proceso (que se clona con `CLONE_THREAD`) heredarán el evento.

`remove_on_exec` (desde Linux 5.13)

: Esto cierra el evento cuando comienza una nueva imagen de proceso por `execve(2)`.

`sigtrap` (desde Linux 5.13)

: Esto permite la entrega de señal sincronizada de `SIGTRAP` en el flujo de eventos.

`wakeup_events`

`wakeup_watermark`

: Este sindicato establece cuántas muestras (`wakeup_events`) o bytes (`wakeup_watermark`) suceden antes de que se presente una notificación de desbordamiento. La que se utiliza es seleccionada por el indicador `watermark` bit.

: `wakeup_events` cuenta sólo `PERF_RECORD_SAMPLE` tipos de registro. Para recibir notificación de desbordamiento para todos los tipos `PERF_RECORD` elige marca de agua y establece `wakeup_watermark` a 1.

: Antes de Linux 3.0, el ajuste `wakeup_events` a 0 resultó en ninguna notificación de desbordamiento; los kernels más recientes tratan 0 igual que 1.

`bp_type` (desde Linux 2.6.33)

: Esto elige el tipo de punto de ruptura. Es uno de:

`HW_BREAKPOINT_EMPTY`

: No hay punto de partida.

`HW_BREAKPOINT_R`

: Cuenta cuando leemos la ubicación de la memoria.

`HW_BREAKPOINT_W`

: Cuenta cuando escribimos la ubicación de la memoria.

`HW_BREAKPOINT_RW`

: Cuenta cuando leemos o escribimos la ubicación de memoria.

`HW_BREAKPOINT_X`

: Cuenta cuando ejecutamos código en la ubicación de memoria.

Los valores se pueden combinar mediante un bitwise o, pero no se permite la combinación de `HW_BREAKPOINT_R` o `HW_BREAKPOINT_W` con `HW_BREAKPOINT_X`.

`bp_addr` (desde Linux 2.6.33)

: Esta es la dirección del punto de ruptura. Para los puntos de ejecución, esta es la dirección de memoria de la instrucción de interés; para leer y escribir puntos de ruptura, es la dirección de memoria de la ubicación de memoria de interés.

`config1` (desde Linux 2.6.39)

: `config1` se utiliza para configurar eventos que necesitan un registro extra o de otro modo no encajan en el campo de configuración regular. Raw `OFFCORE_EVENTS` en Nehalem/Westmere/SandyBridge utilizan este campo en Linux 3.3 y núcleos posteriores.

`bp_len` (desde Linux 2.6.33)

: `bp_len` es el tamaño del punto de descanso que se mide si `type` es `PERF_TYPE_BREAKPOINT`. Las opciones son `HW_BREAKPOINT_LEN_1`, `HW_BREAKPOINT_LEN_2`, `HW_BREAKPOINT_LEN_4`, y `HW_BREAKPOINT_LEN_8`. Para un punto de ejecución, establece esto a `sizeof(long)`.

`config2` (desde Linux 2.6.39)

: `config2` es una nueva extensión del campo `config1`.

`branch_sample_type` (desde Linux 3.4)

: Si `PERF_SAMPLE_BRANCH_STACK` está habilitado, entonces esto especifica qué ramas incluir en el registro de rama.

: La primera parte del valor es el nivel de privilegio, que es una combinación de los valores enumerados a continuación. Si el usuario no establece explícitamente el nivel de privilegio, el kernel utiliza el nivel del evento. El nivel de privilegio del evento y el de la rama no tienen por qué coincidir.

`PERF_SAMPLE_BRANCH_USER`

: El objetivo de la rama está en el espacio de usuario.

`PERF_SAMPLE_BRANCH_KERNEL`

: El objetivo de la rama está en el espacio del núcleo.

`PERF_SAMPLE_BRANCH_HV`

: El objetivo de la rama está en hipervisor.

`PERF_SAMPLE_BRANCH_PLM_ALL`

: Un valor de conveniencia que son los tres valores anteriores ORDados juntos.

Además del valor de privilegio, se debe establecer al menos una o más de las siguientes partes.

`PERF_SAMPLE_BRANCH_ANY`

: Cualquier tipo de rama.

`PERF_SAMPLE_BRANCH_ANY_CALL`

: Cualquier llamada (incluye llamadas directas, llamadas indirectas y saltos lejanos).

`PERF_SAMPLE_BRANCH_IND_CALL`

: Llamadas indirectas.

`PERF_SAMPLE_BRANCH_CALL` (desde Linux 4.4)

: Llamadas directas.

`PERF_SAMPLE_BRANCH_ANY_RETURN`

: Cualquier rama de retorno.

`PERF_SAMPLE_BRANCH_IND_JUMP` (desde Linux 4.2)

: saltos indirectos.

`PERF_SAMPLE_BRANCH_COND` (desde Linux 3.16)

: Ramas condicionales.

`PERF_SAMPLE_BRANCH_ABORT_TX` (desde Linux 3.11)

: La memoria transaccional aborta.

`PERF_SAMPLE_BRANCH_IN_TX` (desde Linux 3.11)

: Rama en transacción de memoria transaccional.

`PERF_SAMPLE_BRANCH_NO_TX` (desde Linux 3.11)

: Rama no en la transacción de memoria transaccional.

`PERF_SAMPLE_BRANCH_CALL_STACK` (desde Linux 4.1)

: Branch es parte de una pila de llamadas generada por hardware. Esto requiere soporte de hardware, actualmente sólo se encuentra en Intel x86 Haswell o más reciente.

`sample_regs_user` (desde Linux 3.7)

: Esta máscara de bit define el conjunto de registros `CPU` para volcar en muestras. La distribución de la máscara de registro es específica para arquitectura y se describe en el fichero de encabezado del núcleo `arch/ARCH/include/uapi/asm/perf_regs.h`.

`sample_stack_user` (desde Linux 3.7)

: Esto define el tamaño de la pila de usuario para volcar si se especifica `PERF_SAMPLE_STACK_USER`.

`clockid` (desde Linux 4.1)

: Si `use_clockid` está establecido, este campo selecciona qué temporizador interno de Linux para usar para los horarios. Los temporizadores disponibles se definen en `linux/time.h`, con `CLOCK_MONOTONIC`, `CLOCK_MONOTONIC_RAW`, `CLOCK_REALTIME`, `CLOCK_BOOTTIME`, y `CLOCK_TAI` actualmente compatible.

`aux_watermark` (desde Linux 4.1)

: Esto especifica cuántos datos se requieren para activar una muestra `PERF_RECORD_AUX`.

`sample_max_stack` (desde Linux 4.8)

: Cuando `sample_type` incluye `PERF_SAMPLE_CALLCHAIN`, este campo especifica cuántos marcos de pila para informar cuando genera la llamada.

`aux_sample_size` (desde Linux 5.5)

: Cuando se establece el indicador `PERF_SAMPLE_AUX`, especifique el tamaño deseado de los datos `AUX`. Observe que puede obtener datos más pequeños que el tamaño especificado.

`sig_data` (desde Linux 5.13)

: Estos datos serán copiados al controlador de señales del usuario (a través de `si_perf` en el `siginfo_t`) para desambiguar qué evento provocó la señal.

### Resultados de lectura

Una vez que se ha abierto un descriptor de archivos `perf_event_open()`, los valores de los eventos pueden leerse desde el descriptor de archivos. Los valores que están allí se especifican por el campo `read_format` en la estructura `attr` a tiempo abierto.

Si intenta leer en un búfer que no es lo suficientemente grande para mantener los datos, el error `ENOSPC` resultados.

Aquí está el diseño de los datos devueltos por una lectura:

•

: Si `PERF_FORMAT_GROUP` fue especificado para permitir la lectura de todos los eventos en un grupo a la vez:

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

•

: Si `PERF_FORMAT_GROUP` no se especificó:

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

: El número de eventos en este descriptor de archivo. Disponible sólo si `PERF_FORMAT_GROUP` fue especificado.

`time_enabled`

`time_running`

: El tiempo total del evento fue habilitado y funcionando. Normalmente estos valores son los mismos. La multiplexación ocurre si el número de eventos es más que el número de ranuras de contador disponibles `PMU`. En ese caso los eventos funcionan sólo parte del tiempo y los valores `time_enabled` y de ejecución del tiempo se pueden utilizar para escalar un valor estimado para el conteo.

`value`

: Un valor unsigned 64-bit que contiene el resultado del contador.

`id`

: Un valor globalmente único para este evento particular; sólo presente si `PERF_FORMAT_ID` fue especificado en `read_format`.

`lost`

: El número de muestras perdidas de este evento; sólo presente si `PERF_FORMAT_LOST` fue especificado en `read_format`.

### `MMAP` layout

Al utilizar `perf_event_open()` en modo muestrado, eventos asincrónicos (como el desbordamiento de contados o `PROT_EXEC` mmap tracking) se registran en un tampón. Este tampón de anillo se crea y accede a través de `mmap(2)`.

El tamaño de mmap debe ser 1+2^n pages, donde la primera página es una página de metadatos (`struct perf_event_mmap_page`) que contiene varios bits de información como dónde está el cabezal de la unidad de anillo.

Antes de Linux 2.6.39, hay un error que significa que debe asignar un búfer de anillo de mmap cuando muestre incluso si no planea acceder a él.

La estructura de la primera página de metadatos mmap es la siguiente:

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

La siguiente lista describe los campos en la estructura `perf_event_mmap_page` con más detalle:

`version`

: Número de versión de esta estructura.

`compat_version`

: La versión más baja es compatible con.

`lock`

: Un segundo para sincronizar.

`index`

: Un identificador de contador de hardware único.

`offset`

: Al utilizar rdpmc para leer este valor offset debe añadirse al que se devuelve por rdpmc para obtener el recuento total de eventos actual.

`time_enabled`

: Hora de que el evento estuviera activo.

`time_running`

: Hora de que el evento se haya puesto en marcha.

`cap_usr_time` / `cap_usr_rdpmc` / `cap_bit0` (desde Linux 3.4)

: Hubo un error en la definición de `cap_usr_time` y `cap_usr_rdpmc` desde Linux 3.4 hasta Linux 3.11. Ambos bits fueron definidos para apuntar a la misma ubicación, por lo que era imposible saber si `cap_usr_time` o `cap_usr_rdpmc` estaban realmente establecidos.

: Empezando con Linux 3.12, estos son renombrados a `cap_bit0` y debe utilizar los campos `cap_user_time` y `cap_user_rdpmc` en su lugar.

`cap_bit0_is_deprecated` (desde Linux 3.12)

: Si se establece, este bit indica que el núcleo soporta los bits `cap_user_time` y `cap_user_rdpmc` debidamente separados.

: Si no se ajusta, indica un núcleo antiguo donde `cap_usr_time` y `cap_usr_rdpmc` mapa al mismo bit y por lo tanto ambas características deben ser usadas con precaución.

`cap_user_rdpmc` (desde Linux 3.12)

: Si el hardware admite lectura de contadores de rendimiento por espacio-usuario sin síscall (es la instrucción "rdpmc" en x86), entonces el siguiente código se puede utilizar para hacer una lectura:

:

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

: Este bit indica que el hardware tiene un contador de tempotec constante y sin parar (`TSC` en x86).

`cap_user_time_zero` (desde Linux 3.12)

: Indica la presencia de `time_zero` que permite el mapeo de valores de temporizador al reloj de hardware.

`pmc_width`

: Si `cap_usr_rdpmc`, este campo proporciona el ancho de bit del valor leído utilizando la instrucción rdpmc o equivalente. Esto se puede utilizar para firmar extender el resultado como:

:

```
pmc <<= 64 - pmc_width;
pmc >>= 64 - pmc_width;  // signed shift right
count += pmc;
    
```

`time_shift`

`time_mult`

`time_offset`

: Si `cap_usr_time`, estos campos pueden ser utilizados para calcular el tiempo delta desde `time_enabled` (en nanosegundos) utilizando rdtsc o similar. :

```
u64 quot, rem;
u64 delta;
quot  = cyc >> time_shift;
rem   = cyc & (((u64)1 << time_shift) - 1);
delta = time_offset + quot * time_mult +

        ((rem * time_mult) >> time_shift);
    
```

: Donde `time_offset`, `time_mult`, `time_shift`, y `cyc` se leen en el bucle de seqcount descrito anteriormente. Este delta se puede añadir a habilitado y posible funcionamiento (si idx), mejorando el escalado:

```
enabled += delta;
if (idx)

    running += delta;
quot  = count / running;
rem   = count % running;
count = quot * enabled + (rem * enabled) / running;
    
```

`time_zero` (desde Linux 3.12)

: Si `cap_usr_time_zero` está establecido, el reloj de hardware (el contador `TSC` de la marca de tiempo en x86) se puede calcular a partir de los valores `time_zero`, `time_mult` y `time_shift`:

```
time = timestamp - time_zero;
quot = time / time_mult;
rem  = time % time_mult;
cyc  = (quot << time_shift) + (rem << time_shift) / time_mult;
    
```

: Y viceversa:

```
quot = cyc >> time_shift;
rem  = cyc & (((u64)1 << time_shift) - 1);
timestamp = time_zero + quot * time_mult +

            ((rem * time_mult) >> time_shift);
    
```

`data_head`

: Esto apunta a la cabeza de la sección de datos. El valor aumenta continuamente, no envuelve. El valor debe ser envuelto manualmente por el tamaño del búfer de mmap antes de acceder a las muestras.

: En las plataformas `SMP`-capable, después de leer el valor `data_head`, el espacio de usuario debe emitir un `rmb()`.

`data_tail`

: Cuando la asignación es `PROT_WRITE`, el valor `data_tail` debe ser escrito por espacio de usuario para reflejar los últimos datos leídos. En este caso, el kernel no sobreescribirá datos no leídos.

`data_offset` (desde Linux 4.1)

: Contiene el offset de la ubicación en el búfer de mmap donde comienzan los datos de muestra de perf.

`data_size` (desde Linux 4.1)

: Contiene el tamaño de la región de la muestra de perf dentro del búfer de mmap.

`aux_head`

`aux_tail`

`aux_offset`

`aux_size (since Linux 4.1)`

: La región `AUX` permite `mmap(2)`-ing un buffer de muestra separado para flujos de datos de ancho de banda alta (separado del buffer de muestra principal de perf). Un ejemplo de un flujo de ancho de banda alta es el soporte de trazado de instrucciones, como se encuentra en procesadores Intel más recientes.

: Para configurar una zona `AUX`, primero `aux_offset` necesita ser configurado con un offset mayor que `data_offset`+`data_size` y `aux_size` necesita ser configurado al tamaño de buffer deseado. El offset y tamaño deseado deben ser alineados con la página, y el tamaño debe ser un poder de dos. Estos valores se pasan a mmap para mapear el buffer `AUX`. Las páginas del buffer `AUX` se incluyen como parte del límite de recursos `RLIMIT_MEMLOCK` (ver `setrlimit(2)`), y también como parte de la asignación `perf_event_mlock_kb`.

: Por defecto, el búfer `AUX` se trunca si no cabe en el espacio disponible del búfer circular. Si se mapea como búfer de solo lectura, funciona en modo de búfer circular, donde los datos nuevos sobrescriben los anteriores. En modo de sobrescritura, quizá no sea posible deducir dónde empezaron los datos nuevos, y corresponde al consumidor desactivar la medición durante la lectura para evitar posibles condiciones de carrera de los datos.

: Los punteros `aux_head` y `aux_tail` sonor de buffer tienen el mismo comportamiento y ordenando reglas como el anterior descrito `data_head` y `data_tail`.

Las siguientes páginas 2^n son de captación de anillos tienen el diseño descrito a continuación.

Si se establece `perf_event_attr.sample_id_all`, todos los tipos de eventos tendrán los campos seleccionados `sample_type` relacionados con dónde/cuando (identidad) se realizó un evento (`TID`, `TIME`, ID, `CPU`, `STREAM_ID`) descrito en `PERF_RECORD_SAMPLE` a continuación, se estancará justo después de la `perf_event_header` y los campos ya presentes para los campos existentes, es decir, al final de la carga útil. Esto permite que un archivo perf.data más nuevo sea apoyado por herramientas de perf más antiguas, con los nuevos campos opcionales siendo ignorados.

Los valores de mmap comienzan con un encabezado:

```
struct perf_event_header {

    __u32   type;

    __u16   misc;

    __u16   size;
};
```

A continuación, describimos los campos `perf_event_header` en más detalle. Para la facilidad de lectura, los campos con descripciones más cortas se presentan primero.

`size`

: Esto indica el tamaño del registro.

`misc`

: El campo `misc` contiene información adicional sobre la muestra.

: El modo `CPU` se puede determinar desde este valor enmascarando con `PERF_RECORD_MISC_CPUMODE_MASK` y buscando uno de los siguientes (no se nota que no son máscaras bit, sólo se puede configurar a la vez):

`PERF_RECORD_MISC_CPUMODE_UNKNOWN`

: Desconocido `CPU` modo.

`PERF_RECORD_MISC_KERNEL`

: La muestra ocurrió en el núcleo.

`PERF_RECORD_MISC_USER`

: La muestra ocurrió en el código de usuario.

`PERF_RECORD_MISC_HYPERVISOR`

: La muestra ocurrió en el hipervisor.

`PERF_RECORD_MISC_GUEST_KERNEL` (desde Linux 2.6.35)

: La muestra ocurrió en el núcleo invitado.

`PERF_RECORD_MISC_GUEST_USER (since Linux 2.6.35)`

: La muestra ocurrió en el código de usuario invitado.

Dado que los tres estados siguientes son generados por diferentes tipos de registros, se alian al mismo bit:

`PERF_RECORD_MISC_MMAP_DATA` (desde Linux 3.10)

: Esto se establece cuando el mapeo no es ejecutable; de lo contrario el mapeo es ejecutable.

`PERF_RECORD_MISC_COMM_EXEC` (desde Linux 3.16)

: Esto se establece para un registro `PERF_RECORD_COMM` en kernels más recientes que Linux 3.16 si un cambio de nombre de proceso fue causado por una llamada al sistema `execve(2)`.

`PERF_RECORD_MISC_SWITCH_OUT` (desde Linux 4.3)

: Cuando se genera un registro `PERF_RECORD_SWITCH` o `PERF_RECORD_SWITCH_CPU_WIDE`, este bit indica que el cambio de contexto se produce saliendo del proceso actual (en vez de entrando en él).

Además, se pueden establecer los siguientes bits:

`PERF_RECORD_MISC_EXACT_IP`

: Esto indica que el contenido de `PERF_SAMPLE_IP` apunta a la instrucción real que provocó el evento. Vea también `perf_event_attr.precise_ip`.

`PERF_RECORD_MISC_SWITCH_OUT_PREEMPT` (desde Linux 4.17)

: Cuando se genera un registro `PERF_RECORD_SWITCH` o `PERF_RECORD_SWITCH_CPU_WIDE`, indica que el cambio de contexto fue provocado por un desalojo (preemption).

`PERF_RECORD_MISC_MMAP_BUILD_ID` (desde Linux 5.12)

: Esto indica que el contenido de `PERF_SAMPLE_MMAP2` contiene datos de compilación-ID en lugar de números mayores y menores de dispositivo, así como el número de inodo.

`PERF_RECORD_MISC_EXT_RESERVED` (desde Linux 2.6.35)

: Esto indica que hay datos ampliados disponibles (actualmente no utilizados).

`PERF_RECORD_MISC_PROC_MAP_PARSE_TIMEOUT`

: Este bit no está fijado por el núcleo. Se reserva para la utilidad de perf del espacio-usuario para indicar que `/proc/`pid`/maps` parsing estaba tomando demasiado tiempo y se detuvo, y por lo tanto los registros de mmap pueden ser truncados.

`type`

: El valor `type` es uno de los siguientes valores. Los valores en el registro correspondiente (que sigue al encabezado) dependen de la `type` seleccionada como se muestra.

`PERF_RECORD_MMAP`

: Los eventos `MMAP` registran las asignaciones `PROT_EXEC` para que podamos correlacionar IPs de espacio-usuario para código. Tienen la siguiente estructura:

:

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

: es el ID de proceso.

`tid`

: es la identificación de hilos.

`addr`

: `len` es el tamaño de la memoria asignada. `pgoff` es la página offset de la memoria asignada. `filename` es una cadena que describe el respaldo de la memoria asignada.

`PERF_RECORD_LOST`

: Este registro indica cuándo se pierden los eventos.

:

```
struct {

    struct perf_event_header header;

    u64    id;

    u64    lost;

    struct sample_id sample_id;
};
    
```

`id`

: es el único ID de evento para las muestras que se perdieron.

`lost`

: es el número de eventos que se perdieron.

`PERF_RECORD_COMM`

: Este registro indica un cambio en el nombre del proceso.

:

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

: es el ID de proceso.

`tid`

: es la identificación de hilos.

`comm`

: es una cadena que contiene el nuevo nombre del proceso.

`PERF_RECORD_EXIT`

: Este registro indica un evento de salida de proceso.

:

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

: Este registro indica un evento acelerado/intravente.

:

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

: Este registro indica un evento de tenedor.

:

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

: Este registro indica un evento de lectura.

:

```
struct {

    struct perf_event_header header;

    u32    pid, tid;

    struct read_format values;

    struct sample_id sample_id;
};
    
```

`PERF_RECORD_SAMPLE`

: Este registro indica una muestra.

:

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

: Si `PERF_SAMPLE_IDENTIFIER` está habilitado, se incluye un ID único 64-bit. Esta es una duplicación del valor `PERF_SAMPLE_ID` `id`, pero incluido al principio de la muestra para que los parásers puedan obtener fácilmente el valor.

`ip`

: Si `PERF_SAMPLE_IP` está habilitado, se incluye un valor de puntero de instrucción 64-bit.

`pid`

`tid`

: Si `PERF_SAMPLE_TID` está habilitado, se incluye un ID de proceso 32-bit y 32-bit.

`time`

: Si `PERF_SAMPLE_TIME` está habilitado, se incluye un temporizador 64-bit. Esto se obtiene a través de `local_clock`() que es un temporizador de hardware si está disponible y el valor jiffies si no.

`addr`

: Si `PERF_SAMPLE_ADDR` está habilitado, se incluye una dirección 64-bit. Esta es generalmente la dirección de un trazado, punto de ruptura o evento de software; de lo contrario el valor es 0.

`id`

: Si `PERF_SAMPLE_ID` está habilitado, se incluye un ID único 64-bit. Si el evento es miembro de un grupo de eventos, se devuelve el ID líder del grupo. Este ID es el mismo que el devuelto por `PERF_FORMAT_ID`.

`stream_id`

: Si `PERF_SAMPLE_STREAM_ID` está habilitado, se incluye un ID único 64-bit. A diferencia de `PERF_SAMPLE_ID` el ID real es devuelto, no el líder del grupo. Este ID es el mismo que el devuelto por `PERF_FORMAT_ID`.

`cpu`

`res`

: Si `PERF_SAMPLE_CPU` está habilitado, este es un valor 32-bit indicando qué `CPU` estaba siendo utilizado, además de un valor reservado (no utilizado) 32-bit.

`period`

: Si `PERF_SAMPLE_PERIOD` está habilitado, se escribe un valor 64-bit que indica el período de muestreo actual.

`v`

: Si `PERF_SAMPLE_READ` está habilitada, se incluye una estructura de tipo `read_format` que tiene valores para todos los eventos en el grupo de eventos. Los valores incluidos dependen del valor `read_format` utilizado a la hora `perf_event_open()`.

`nr`

`ips[nr]`

: Si `PERF_SAMPLE_CALLCHAIN` está habilitado, se incluye un número 64-bit que indica cuántos siguen a los punteros de instrucción 64-bit. Esta es la llamada actual.

`size`

`data[size]`

: Si `PERF_SAMPLE_RAW` está habilitado, entonces un valor 32-bit indicando tamaño se incluye seguido de una matriz de valores 8-bit de tamaño `size`. Los valores se acolchan con 0 para tener alineación 64-bit.

: Este `RAW` registra datos es opaco con respecto a la `ABI`. El `ABI` no hace ninguna promesa con respecto a la estabilidad de su contenido, puede variar dependiendo de la versión de evento, hardware y kernel.

`bnr`

`lbr[bnr]`

: Si `PERF_SAMPLE_BRANCH_STACK` está habilitado, entonces se incluye un valor 64-bit indicando el número de registros, seguido de `bnr` `perf_branch_entry` estructuras que incluyen cada uno los campos:

`from`

: Esto indica la instrucción de origen (puede no ser una rama).

`to`

: El objetivo de la rama.

`mispred`

: El objetivo de la rama fue mal acusado.

`predicted`

: Se predijo el objetivo de la rama.

`in_tx` (desde Linux 3.11)

: La rama estaba en una transacción de memoria transaccional.

`abort` (desde Linux 3.11)

: La rama estaba en una transacción de memoria transaccional abortada.

`cycles` (desde Linux 4.3)

: Esto reporta el número de ciclos transcurridos desde la pila de actualización de rama anterior.

Las entradas son de lo más a lo menos recientes, por lo que la primera entrada tiene la rama más reciente.

El soporte para `mispred`, `predicted`, y `cycles` es opcional; si no es compatible, esos valores serán 0.

El tipo de ramas registradas se especifica en el campo `branch_sample_type`.

`abi`

`regs[weight(mask)]`

: Si `PERF_SAMPLE_REGS_USER` está habilitado, el usuario `CPU` registra los registros.

: El campo `abi` es uno de `PERF_SAMPLE_REGS_ABI_NONE`, `PERF_SAMPLE_REGS_ABI_32`, o `PERF_SAMPLE_REGS_ABI_64`.

: El campo `regs` es una matriz de los registros `CPU` que fueron especificados por el campo `sample_regs_user` attr. El número de valores es el número de bits fijados en la máscara `sample_regs_user` bit.

`size`

`data[size]`

`dyn_size`

: Si `PERF_SAMPLE_STACK_USER` está habilitado, entonces se registra la pila de usuario. Esto se puede utilizar para generar retrocesos de pila. `size` es el tamaño solicitado por el usuario en `sample_stack_user` o el tamaño máximo del registro. `data` es los datos de pila (una vertiente cruda de la memoria apuntada por el puntero de la pila en el momento de muestreo). `dyn_size` es la cantidad de datos realmente vertidos (puede ser menos que `size`). Tenga en cuenta que `dyn_size` si se omite `size` es 0.

`weight`

: Si `PERF_SAMPLE_WEIGHT` o `PERF_SAMPLE_WEIGHT_STRUCT` está habilitado, se registra un valor 64-bit proporcionado por el hardware que indica lo costoso que fue el evento. Esto permite que eventos costosos se destacan más claramente en los perfiles.

`data_src`

: Si `PERF_SAMPLE_DATA_SRC` está habilitado, se registra un valor 64-bit que está compuesto por los siguientes campos:

`mem_op`

: Tipo de opcode, una combinación de bitwise de:

`PERF_MEM_OP_NA`

: No disponible

`PERF_MEM_OP_LOAD`

: Enseñanza de carga

`PERF_MEM_OP_STORE`

: Instrucción de tiendas

`PERF_MEM_OP_PFETCH`

: Prefetch

`PERF_MEM_OP_EXEC`

: Código ejecutable

`mem_lvl`

: Nivel de la jerarquía de memoria alcanzado o falta, una combinación poco a poco de lo siguiente, desplazado a la izquierda por `PERF_MEM_LVL_SHIFT`:

`PERF_MEM_LVL_NA`

: No disponible

`PERF_MEM_LVL_HIT`

: Golpear

`PERF_MEM_LVL_MISS`

: Señorita.

`PERF_MEM_LVL_L1`

: Nivel 1 cache

`PERF_MEM_LVL_LFB`

: Buffer de relleno de línea

`PERF_MEM_LVL_L2`

: Nivel 2 cache

`PERF_MEM_LVL_L3`

: Nivel 3 cache

`PERF_MEM_LVL_LOC_RAM`

: Local `DRAM`

`PERF_MEM_LVL_REM_RAM1`

: Remote `DRAM` 1 hop

`PERF_MEM_LVL_REM_RAM2`

: Remote `DRAM` 2 hops

`PERF_MEM_LVL_REM_CCE1`

: Caché a distancia 1 hop

`PERF_MEM_LVL_REM_CCE2`

: Caché remoto 2 hops

`PERF_MEM_LVL_IO`

: Memoria I/O

`PERF_MEM_LVL_UNC`

: Memoria incalculable

`mem_snoop`

: Modo Snoop, una combinación poco a poco de lo siguiente, desplazado a la izquierda por `PERF_MEM_SNOOP_SHIFT`:

`PERF_MEM_SNOOP_NA`

: No disponible

`PERF_MEM_SNOOP_NONE`

: No hay ronop

`PERF_MEM_SNOOP_HIT`

: Golpe de la boca

`PERF_MEM_SNOOP_MISS`

: Snoop miss

`PERF_MEM_SNOOP_HITM`

: Snoop hit modified

`mem_lock`

: Instrucciones de bloqueo, una combinación poco a poco de lo siguiente, desplazado a la izquierda por `PERF_MEM_LOCK_SHIFT`:

`PERF_MEM_LOCK_NA`

: No disponible

`PERF_MEM_LOCK_LOCKED`

: Transmisión bloqueada

`mem_dtlb`

: `TLB` acceso golpe o falta, una combinación poco a poco de lo siguiente, desplazado a la izquierda por `PERF_MEM_TLB_SHIFT`:

`PERF_MEM_TLB_NA`

: No disponible

`PERF_MEM_TLB_HIT`

: Golpear

`PERF_MEM_TLB_MISS`

: Señorita.

`PERF_MEM_TLB_L1`

: Nivel 1 `TLB`

`PERF_MEM_TLB_L2`

: Nivel 2 `TLB`

`PERF_MEM_TLB_WK`

: Caminata de hardware

`PERF_MEM_TLB_OS`

: Controlador de fallas de OS

`transaction`

: Si se establece el indicador `PERF_SAMPLE_TRANSACTION`, se registra un campo 64-bit que describe las fuentes de cualquier memoria transaccional aborta.

: El campo es una combinación poco profunda de los siguientes valores:

`PERF_TXN_ELISION`

: Abortar desde una transacción tipo elision (Intel-`CPU`-specific).

`PERF_TXN_TRANSACTION`

: Abortar de una transacción genérica.

`PERF_TXN_SYNC`

: Aborto sincrónico (relacionado con la instrucción reportada).

`PERF_TXN_ASYNC`

: Aborto asincrónico (no relacionado con la instrucción reportada).

`PERF_TXN_RETRY`

: Aborto retrínseco (que la transacción puede haber tenido éxito).

`PERF_TXN_CONFLICT`

: Abortar debido a conflictos de memoria con otros hilos.

`PERF_TXN_CAPACITY_WRITE`

: Abortar debido a la sobrefluencia de capacidad de escritura.

`PERF_TXN_CAPACITY_READ`

: Aborto debido a la reflujo de capacidad de lectura.

: Además, se puede obtener un código de aborto especificado por el usuario desde los bits 32 del campo, cambiando a la derecha por `PERF_TXN_ABORT_SHIFT` y enmascarando con el valor `PERF_TXN_ABORT_MASK`.

`abi`

`regs[weight(mask)]`

: Si `PERF_SAMPLE_REGS_INTR` está habilitado, el usuario `CPU` registra los registros.

: El campo `abi` es uno de `PERF_SAMPLE_REGS_ABI_NONE`, `PERF_SAMPLE_REGS_ABI_32`, o `PERF_SAMPLE_REGS_ABI_64`.

: El campo `regs` es una matriz de los registros `CPU` que fueron especificados por el campo `sample_regs_intr` attr. El número de valores es el número de bits fijados en la máscara `sample_regs_intr` bit.

`phys_addr`

: Si se establece el indicador `PERF_SAMPLE_PHYS_ADDR`, se registra la dirección física 64-bit.

`cgroup`

: Si se establece el indicador `PERF_SAMPLE_CGROUP`, se registra el ID de grupo 64-bit (para el subsistema `perf_event`). Para obtener el nombre de ruta del grupo, el ID debe coincidir con uno en un `PERF_RECORD_CGROUP`.

`data_page_size`

: Si se establece el indicador `PERF_SAMPLE_DATA_PAGE_SIZE`, se registra el valor de página 64-bit de la dirección `data`.

`code_page_size`

: Si se establece el indicador `PERF_SAMPLE_CODE_PAGE_SIZE`, se registra el valor de página 64-bit de la dirección `ip`.

`size`

`data`[`size`]

: Si `PERF_SAMPLE_AUX` está habilitado, se registra una instantánea del buffer aux.

`PERF_RECORD_MMAP2`

: Este registro incluye información ampliada sobre las asignaciones ejecutables de `mmap(2)` que regresan. El formato es similar al del registro `PERF_RECORD_MMAP`, pero incluye valores extra que permiten identificar mapas compartidos de forma única. Dependiendo del bit `PERF_RECORD_MISC_MMAP_BUILD_ID` en el encabezado, los valores extra tienen diferentes diseños y significados.

:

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

: es el ID de proceso.

`tid`

: es la identificación de hilos.

`addr`

: es la dirección de la memoria asignada.

`len`

: es el tamaño de la memoria asignada.

`pgoff`

: es la página offset de la memoria asignada.

`maj`

: es la identificación principal del dispositivo subyacente.

`min`

: es la identificación menor del dispositivo subyacente.

`ino`

: es el número de inodo.

`ino_generation`

: es la generación de inodos.

`build_id_size`

: es el tamaño real de `build_id` campo (hasta 20).

`build_id`

: es un dato bruto para identificar un binario.

`prot`

: es la información de protección.

`flags`

: es la información de los indicadores.

`filename`

: es una cadena que describe el respaldo de la memoria asignada.

`PERF_RECORD_AUX` (desde Linux 4.1)

: Este registro informa que hay nuevos datos disponibles en la región separada `AUX` buffer.

:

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

: offset in the `AUX` mmap region where the new data starts.

`aux_size`

: tamaño de los datos disponibles.

`flags`

: describe la actualización `AUX`.

`PERF_AUX_FLAG_TRUNCATED`

: si se establece, entonces los datos devueltos se truncó para ajustar el tamaño de buffer disponible.

`PERF_AUX_FLAG_OVERWRITE`

: si se establece, los datos devueltos han sobrescrito datos anteriores.

`PERF_RECORD_ITRACE_START` (desde Linux 4.1)

: Este registro indica qué proceso ha iniciado un evento de traza de instrucciones, permitiendo que las herramientas correlacionen adecuadamente las direcciones de instrucción en el buffer `AUX` con el ejecutable adecuado.

:

```
struct {

    struct perf_event_header header;

    u32    pid;

    u32    tid;
};
    
```

`pid`

: proceso ID del hilo que comienza un rastro de instrucción.

`tid`

: ID de hilo del hilo que comienza un rastro de instrucción.

`PERF_RECORD_LOST_SAMPLES` (desde Linux 4.2)

: Al utilizar el muestreo de hardware (como Intel `PEBS`) este registro indica un número de muestras que pueden haberse perdido.

:

```
struct {

    struct perf_event_header header;

    u64    lost;

    struct sample_id sample_id;
};
    
```

`lost`

: el número de muestras potencialmente perdidas.

`PERF_RECORD_SWITCH` (desde Linux 4.3)

: Este registro indica que ha ocurrido un cambio de contexto. El bit `PERF_RECORD_MISC_SWITCH_OUT` en el campo `misc` indica si fue un cambio de contexto dentro o fuera del proceso actual.

:

```
struct {

    struct perf_event_header header;

    struct sample_id sample_id;
};
    
```

`PERF_RECORD_SWITCH_CPU_WIDE` (desde Linux 4.3)

: Como con `PERF_RECORD_SWITCH` este registro indica que ha ocurrido un cambio de contexto, pero sólo ocurre cuando se muestre en modo `CPU`-wide y proporciona información adicional sobre el proceso que se está cambiando a/des. El bit `PERF_RECORD_MISC_SWITCH_OUT` en el campo `misc` indica si fue un cambio de contexto dentro o fuera del proceso actual.

:

```
struct {

    struct perf_event_header header;

    u32 next_prev_pid;

    u32 next_prev_tid;

    struct sample_id sample_id;
};
    
```

`next_prev_pid`

: El ID de proceso del proceso anterior (si se cambia) o siguiente (si se apaga) proceso en el `CPU`.

`next_prev_tid`

: El ID de hilo del hilo anterior (si se cambia) o siguiente (si se apaga) en el hilo `CPU`.

`PERF_RECORD_NAMESPACES` (desde Linux 4.11)

: Este registro incluye varias informaciones de espacio de nombres de un proceso.

:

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

: es el ID de proceso

`tid`

: es la identificación del hilo

`nr_namespace`

: es el número de espacios de nombres en este registro

: Cada espacio de nombres tiene `dev` y `inode` campos y se registra en la posición fija como abajo:

`NET_NS_INDEX`=`0`

: Espacio de nombre de red

`UTS_NS_INDEX`=`1`

: `UTS` namespace

`IPC_NS_INDEX`=`2`

: `IPC` namespace

`PID_NS_INDEX`=`3`

: `PID` namespace

`USER_NS_INDEX`=`4`

: Nombre de usuario

`MNT_NS_INDEX`=`5`

: Espacio de nombre del monte

`CGROUP_NS_INDEX`=`6`

: Espacio de nombre del grupo

`PERF_RECORD_KSYMBOL` (desde Linux 5.0)

: Este registro indica el registro de símbolos del núcleo/eventos no registrados.

:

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

: es la dirección del símbolo del núcleo.

`len`

: es el tamaño del símbolo del núcleo.

`ksym_type`

: es el tipo de símbolo del núcleo. Actualmente están disponibles los siguientes tipos:

`PERF_RECORD_KSYMBOL_TYPE_BPF`

: El símbolo del núcleo es una función `BPF`.

`flags`

: Si se establece el `PERF_RECORD_KSYMBOL_FLAGS_UNREGISTER`, este evento es para desregistrar el símbolo del núcleo.

`PERF_RECORD_BPF_EVENT` (desde Linux 5.0)

: Este registro indica que `BPF` programa está cargado o descargado.

:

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

: es uno de los siguientes valores:

`PERF_BPF_EVENT_PROG_LOAD`

: Un programa `BPF` está cargado

`PERF_BPF_EVENT_PROG_UNLOAD`

: Un programa `BPF` se descarga

`id`

: es la identificación del programa `BPF`.

`tag`

: es la etiqueta del programa `BPF`. Actualmente, `BPF_TAG_SIZE` se define como 8.

`PERF_RECORD_CGROUP` (desde Linux 5.7)

: Este registro indica que se crea y activa un nuevo grupo.

:

```
struct {

    struct perf_event_header header;

    u64    id;

    char   path[];

    struct sample_id sample_id;
};
    
```

`id`

: es el identificador de cgroup. Esto también puede ser recuperado por `name_to_handle_at(2)` en la ruta de cgroup (como un mango de archivo).

`path`

: es el camino del grupo desde la raíz.

`PERF_RECORD_TEXT_POKE` (desde Linux 5.8)

: Este registro indica un cambio en el texto del kernel, lo que incluye la adición y eliminación del texto y el tamaño correspondiente es cero en este caso.

:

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

: es la dirección del cambio

`old_len`

: es el tamaño viejo

`new_len`

: es el nuevo tamaño

`bytes`

: contiene viejos bytes inmediatamente seguido por nuevos bytes.

### Gestión de las aguas residuales

Los eventos se pueden configurar para notificar cuando se cruza un umbral, indicando un flujo de flujo. Las condiciones de desbordamiento se pueden capturar mediante el monitoreo del descriptor de archivos de eventos con `poll(2)`, `select(2)`, o `epoll(7)`. Alternativamente, los eventos de desbordamiento se pueden capturar a través de controlador de señales sa, permitiendo la señalización I/O en el descriptor de archivos; ver la discusión de las operaciones `F_SETOWN` y `F_SETSIG` en `fcntl(2)`.

Las reflujo se generan sólo por eventos de muestreo (`sample_period` debe tener un valor no cero).

Hay dos maneras de generar notificaciones de desbordamiento.

El primero es establecer un valor `wakeup_events` o `wakeup_watermark` que activará si se ha escrito un cierto número de muestras o bytes al búfer de anillo de mmap. En este caso, se indica `POLL_IN`.

El otro modo es mediante el uso de `PERF_EVENT_IOC_REFRESH` ioctl. Este ioctl añade a un contador que decree cada vez que el evento se desborda. Cuando nozero, `POLL_IN` se indica, pero una vez que el contador llega a 0 `POLL_HUP` se indica y el evento subyacente es deshabilitado.

Refrescar un líder del grupo de eventos refresca a todos los hermanos y refresca con un parámetro de 0 actualmente permite refrescos infinitos; estos comportamientos no son compatibles y no deben ser confiados en.

Empezando con Linux 3.18, `POLL_HUP` se indica si el evento que se está monitorizando se adjunta a un proceso diferente y que se despliega.

### instrucción rdpmc

Empezando con Linux 3.4 en x86, puedes utilizar la instrucción `rdpmc` para obtener lecturas de baja latencia sin tener que entrar en el núcleo. Tenga en cuenta que el uso de `rdpmc` no es necesariamente más rápido que otros métodos para leer los valores del evento.

La ayuda para esto se puede detectar con el campo `cap_usr_rdpmc` en la página mmap; la documentación sobre cómo calcular los valores de eventos se puede encontrar en esa sección.

Originalmente, cuando se habilitaba el soporte rdpmc, cualquier proceso (no sólo los que tienen un evento activo de perf) podría utilizar la instrucción rdpmc para acceder a los contadores. Comenzando con Linux 4.0, rdpmc solo se permite si un evento está habilitado actualmente en el contexto de un proceso. Para restaurar el comportamiento antiguo, escriba el valor 2 a `/sys/devices/cpu/rdpmc`.

### `perf_event` ioctl llamadas

Varios ioctls actúan en los descriptores de archivos `perf_event_open()`:

`PERF_EVENT_IOC_ENABLE`

: Esto permite al evento individual o grupo de eventos especificado por el argumento descriptor de archivo.

: Si el bit `PERF_IOC_FLAG_GROUP` se establece en el argumento ioctl, entonces todos los eventos en un grupo están habilitados, incluso si el evento especificado no es el líder del grupo (pero ver `BUGS`).

`PERF_EVENT_IOC_DISABLE`

: Esto desactiva el contador individual o grupo de eventos especificado por el argumento descriptor del archivo.

: El hecho de que el líder de un grupo pueda o desactivar a todo el grupo, es decir, mientras el líder del grupo está desactivado, ninguno de los contadores del grupo contará. Habilitar o desactivar a un miembro de un grupo distinto al líder afecta sólo a ese contador; desactivar a un no líder para que contrate contando pero no afecta a ningún otro contador.

: Si el bit `PERF_IOC_FLAG_GROUP` se establece en el argumento ioctl, entonces todos los eventos en un grupo son deshabilitados, incluso si el evento especificado no es el líder del grupo (pero ver `BUGS`).

`PERF_EVENT_IOC_REFRESH`

: Los contadores de desbordamiento no heredados pueden utilizar esto para permitir un contador para una serie de desbordamientos especificados por el argumento, después de lo cual se desactiva. Las llamadas posteriores de este ioctl añaden el valor de argumento al conteo actual. `POLL_IN` el conjunto sucederá en cada flujo hasta que el conteo alcance 0; cuando eso sucede una notificación con `POLL_HUP` set es enviado y el evento es deshabilitado. Usando un argumento de 0 es considerado comportamiento indefinido.

`PERF_EVENT_IOC_RESET`

: Reiniciar el recuento de eventos especificado por el argumento descriptor de archivo a cero. Esto reajusta sólo los recuentos; no hay manera de restablecer los valores multiplexing `time_enabled` o `time_running`.

: Si el bit `PERF_IOC_FLAG_GROUP` se establece en el argumento ioctl, todos los eventos en un grupo se reasientan, incluso si el evento especificado no es el líder del grupo (pero ver `BUGS`).

`PERF_EVENT_IOC_PERIOD`

: Esto actualiza el período de desbordamiento para el evento.

: Desde Linux 3.7 (on `ARM`) y Linux 3.14 (todas las otras arquitecturas), el nuevo periodo tiene efecto inmediatamente. En los núcleos antiguos, el nuevo período no entró en vigor hasta después de la próxima desbordamiento.

: El argumento es un puntero a un valor 64-bit que contiene el nuevo período deseado.

: Antes de Linux 2.6.36, este ioctl siempre falló debido a un error en el núcleo.

`PERF_EVENT_IOC_SET_OUTPUT`

: Esto le dice al núcleo que informe las notificaciones de eventos al descriptor de archivos especificado en lugar del predeterminado. Los descriptores de archivo deben estar todos en el mismo `CPU`.

: El argumento especifica el descriptor de archivos deseado, o -1 si la salida debe ser ignorada.

`PERF_EVENT_IOC_SET_FILTER` (desde Linux 2.6.33)

: Esto añade un filtro de ftrace a este evento.

: El argumento es un puntero del filtro de ftrace deseado.

`PERF_EVENT_IOC_ID` (desde Linux 3.12)

: Esto devuelve el valor ID de evento para el descriptor de archivo de evento dado.

: El argumento es un puntero a un entero de 64 bits sin signo donde se almacena el resultado.

`PERF_EVENT_IOC_SET_BPF` (desde Linux 4.1)

: Esto permite adjuntar un programa de Filtro de Paquetes de Berkeley (`BPF`) a un evento de localización kprobe existente. Necesita `CAP_PERFMON` (desde Linux 5.8) o privilegios `CAP_SYS_ADMIN` para usar este ioctl.

: El argumento es un descriptor de archivos `BPF` programa que fue creado por una llamada anterior del sistema `bpf(2)`.

`PERF_EVENT_IOC_PAUSE_OUTPUT` (desde Linux 4.7)

: Esto permite pausar y reanudar el acoplamiento del evento. Un acoplamiento pausado no impide la generación de muestras, sino simplemente los descarta. Las muestras desechadas se consideran perdidas, y causan que una muestra `PERF_RECORD_LOST` se genere cuando sea posible. Una señal de desbordamiento puede ser activada por la muestra desechada, aunque el acoplador de anillos permanece vacío.

: El argumento es un entero de 32 bits sin signo. Un valor distinto de cero pausa el búfer circular; un valor cero reanuda el búfer circular.

`PERF_EVENT_MODIFY_ATTRIBUTES` (desde Linux 4.17)

: Esto permite modificar un evento existente sin la cabeza de cierre y reapertura de un nuevo evento. Actualmente esto es compatible sólo para eventos de punto de ruptura.

: El argumento es un puntero a una estructura `perf_event_attr` que contiene la configuración actualizada del evento.

`PERF_EVENT_IOC_QUERY_BPF` (desde Linux 4.16)

: Esto permite la consulta que Berkeley Packet Filter (`BPF`) los programas están conectados a un punto de traza kprobe existente. Sólo se puede adjuntar uno `BPF` programa por evento, pero puede tener múltiples eventos conectados a un trazado. Consultar este valor en un evento de trazado devuelve el ID de todos `BPF` programas en todos los eventos adjuntos al trazado. Necesita `CAP_PERFMON` (desde Linux 5.8) o `CAP_SYS_ADMIN` privilegios para usar este ioctl.

: El argumento es un puntero de una estructura

```
struct perf_event_query_bpf {

    __u32    ids_len;

    __u32    prog_cnt;

    __u32    ids[0];
};
    
```

: El campo `ids_len` indica el número de identificadores que caben en el array `ids` proporcionado. El kernel rellena `prog_cnt` con el número de programas BPF adjuntos. El array `ids` se rellena con el identificador de cada programa BPF adjunto. Si hay más programas de los que caben en el array, el kernel devuelve `ENOSPC` e `ids_len` indica el número de identificadores de programa copiados correctamente.

### Utilizando `prctl(2)`

Un proceso puede permitir o desactivar a todos los grupos de eventos abiertos actualmente utilizando las operaciones `prctl(2)` `PR_TASK_PERF_EVENTS_ENABLE` y `PR_TASK_PERF_EVENTS_DISABLE`. Esto se aplica solamente a eventos creados localmente por el proceso de convocatoria. Esto no se aplica a eventos creados por otros procesos apegados al proceso de convocatoria o eventos heredados de un proceso padre. Sólo los líderes de grupo están habilitados y discapacitados, no cualquier otro miembro de los grupos.

### archivos de configuración relacionados con `perf_event`

Archivos en `/proc/sys/kernel/`

`/proc/sys/kernel/perf_event_paranoid`

: El archivo `perf_event_paranoid` se puede configurar para restringir el acceso a los contadores de rendimiento.

`2`

: permite sólo mediciones de espacio-usuario (por defecto desde Linux 4.6).

`1`

: permite mediciones tanto del núcleo como del usuario (default antes de Linux 4.6).

`0`

: permite el acceso a datos `CPU` específicos pero no muestras de trazado crudo.

`-1`

: sin restricciones.

: La existencia del archivo `perf_event_paranoid` es el método oficial para determinar si un kernel es compatible con `perf_event_open()`.

`/proc/sys/kernel/perf_event_max_sample_rate`

: Esto establece la velocidad máxima de muestra. Configurar esta cantidad demasiado alta puede permitir a los usuarios probar a una tasa que impacta el rendimiento general de la máquina y potencialmente bloquea la máquina. El valor predeterminado es 100000 (samples por segundo).

`/proc/sys/kernel/perf_event_max_stack`

: Este archivo establece la profundidad máxima de las entradas de marcos de pila reportadas al generar un rastro de llamada.

`/proc/sys/kernel/perf_event_mlock_kb`

: El número máximo de páginas que un usuario no privilegiado puede `mlock(2)`. El valor predeterminado es 516 (kB).

Archivos en `/sys/bus/event_source/devices/`

Desde Linux 2.6.34, el núcleo admite tener múltiples UPM disponibles para monitorización. Información sobre cómo programar estos UPM se puede encontrar bajo `/sys/bus/event_source/devices/`. Cada subdirectorio corresponde a un `PMU` diferente.

`/sys/bus/event_source/devices/`/tipo* (desde Linux 2.6.38)

: Esto contiene un entero que se puede utilizar en el campo `type` de `perf_event_attr` para indicar que desea utilizar este `PMU`.

`/sys/bus/event_source/devices/cpu/rdpmc` (desde Linux 3.4)

: Si este archivo es 1, entonces el acceso directo al espacio-usuario a los registros de contadores de rendimiento se permite mediante la instrucción rdpmc. Esto puede deshabilitarse haciendo eco 0 al archivo.

: En Linux 4.0 el comportamiento ha cambiado, de modo que 1 ahora solo permite el acceso a procesos con eventos activos de perf, con 2 indicando el viejo comportamiento de acceso-todo-acceso.

`/sys/bus/event_source/devices/`/format/* (desde Linux 3.4)

: Este subdirectorio contiene información sobre los subcampos específicos de arquitectura disponibles para la programación de los diversos campos `config` en la estructura `perf_event_attr`.

: El contenido de cada archivo es el nombre del campo de config, seguido de un colon, seguido de una serie de intervalos enteros separados por comas. Por ejemplo, el archivo `event` puede contener el valor `config1:1,6-10,44` que indica que el evento es un atributo que ocupa bits 1,6–10, y 44 de `perf_event_attr::config1`.

`/sys/bus/event_source/devices/`/events/* (desde Linux 3.4)

: Este subdirectorio contiene archivos con eventos predefinidos. Los contenidos son cadenas que describen la configuración del evento expresada en términos de los campos encontrados en el directorio `./format/` anteriormente mencionado. Estas no son necesariamente listas completas de todos los eventos apoyados por `PMU`, pero generalmente un subconjunto de eventos considerados útiles o interesantes.

: El contenido de cada archivo es una lista de nombres de atributos separados por comas. Cada entrada tiene un valor opcional (ya sea hex o decimal). Si no se especifica ningún valor, se supone que es un campo de un solo bit con un valor de 1. Una entrada de ejemplo puede parecerse a esto: `event=0x2,inv,ldlat=3`.

`/sys/bus/event_source/devices/`/uevent*

: Este archivo es la interfaz estándar del dispositivo del núcleo para inyectar eventos hotplug.

`/sys/bus/event_source/devices/`/cpumask* (desde Linux 3.7)

: El archivo `cpumask` contiene una lista separada de entradas que indican un número `CPU` representante para cada socket (paquete) en la placa base. Esto es necesario cuando se organizan eventos de uncore o Northbridge, ya que los PMUs presentan socket-ancho eventos.

## Valor de retorno

En caso de éxito, `perf_event_open()` devuelve el nuevo descriptor de archivos. En caso de error, -1 es devuelto y `errno` se establece para indicar el error.

## Errores

Los errores devueltos por `perf_event_open()` pueden ser inconsistentes, y pueden variar entre arquitecturas de procesadores y unidades de monitoreo de rendimiento.

`E2BIG`

: Regresado si el valor `perf_event_attr` `size` es demasiado pequeño (smaller que `PERF_ATTR_SIZE_VER0`), demasiado grande (más grande que el tamaño de la página), o mayor que el núcleo soporta y los bytes extra no son cero. Cuando `E2BIG` es devuelto, el campo `perf_event_attr` `size` es sobrescrito por el kernel para ser el tamaño de la estructura que esperaba.

`EACCES`

: Regresado cuando el evento solicitado requiere `CAP_PERFMON` (desde Linux 5.8) o `CAP_SYS_ADMIN` permisos (o más permisivos) `perf_event` algunos casos comunes en los que un proceso no privilegiado puede encontrar este error: el apego a un proceso de propiedad de un usuario diferente; el monitoreo de todos los procesos en un determinado `CPU` (es decir, especificando el `pid` argumentación -1); y no establecer `exclude_kernel` cuando el ajuste paranoico lo requiere.

`EBADF`

: Devolvido si el descriptor de archivos `group_fd` no es válido, o, si se establece `PERF_FLAG_PID_CGROUP`, el descriptor de archivo cgroup en `pid` no es válido.

`EBUSY` (desde Linux 4.1)

: Regresado si otro evento ya tiene acceso exclusivo a la `PMU`.

`EFAULT`

: Regresó si el puntero `attr` apunta a una dirección de memoria inválida.

`EINTR`

: Regresó al intentar mezclar el manejo de perf y ftrace para una subida.

`EINVAL`

: Regresado si el evento especificado es inválido. Hay muchas razones posibles para esto. Una lista no exhaustiva: `sample_freq` es superior a la configuración máxima; la `cpu` para monitor no existe; `read_format` está fuera de rango; `sample_type` está fuera de rango; el valor `flags` está fuera de rango; `exclusive` o `pinned` conjunto y el evento no es un líder de grupo; el evento `config` o no hay suficiente espacio para añadir el evento seleccionado.

`EMFILE`

: Cada evento abierto utiliza un descriptor de archivos. Si se abre un gran número de eventos, se alcanzará el límite de procesamiento por número descriptores de archivos abiertos y no se pueden crear más eventos.

`ENODEV`

: Regresado cuando el evento involucra una característica no apoyada por la actual `CPU`.

`ENOENT`

: Regresado si el ajuste `type` no es válido. Este error también se devuelve para algunos eventos genéricos no compatibles.

`ENOSPC`

: Antes de Linux 3.3, si no había suficiente espacio para el evento, `ENOSPC` fue devuelto. En Linux 3.3, esto fue cambiado a `EINVAL`. `ENOSPC` todavía se devuelve si intenta agregar más eventos de punto de ruptura que apoyado por el hardware.

`ENOSYS`

: Regresado si `PERF_SAMPLE_STACK_USER` se establece en `sample_type` y no es compatible con hardware.

`EOPNOTSUPP`

: Regresado si se solicita un evento que requiera una característica específica del hardware pero no hay soporte para hardware. Esto incluye solicitar eventos de baja distancia si no es compatible, rastreo de ramas si no está disponible, muestreo si no hay `PMU`interrupción disponible, y pilas de rama para eventos de software.

`EOVERFLOW` (desde Linux 4.8)

: Regresado si se solicita `PERF_SAMPLE_CALLCHAIN` y `sample_max_stack` es mayor que el máximo especificado en `/proc/sys/kernel/perf_event_max_stack`.

`EPERM`

: Regresó en muchas arquitecturas (pero no todas) cuando se especifica un ajuste `exclude_hv`, `exclude_idle`, `exclude_user`, o `exclude_kernel`.

: También puede ocurrir, como con `EACCES`, cuando el evento solicitado requiere `CAP_PERFMON` (ya que Linux 5.8) o permisos `CAP_SYS_ADMIN` (o un ajuste más permisivo `perf_event` paranoide). Esto incluye establecer un punto de ruptura en una dirección del kernel, y (desde Linux 3.13) establecer un perfil de función-trace del núcleo.

`ESRCH`

: Regresado si intenta apegarse a un proceso que no existe.

## Estándares

Linux.

## Historia

`perf_event_open()` fue introducido en Linux 2.6.31 pero se llamó `perf_counter_open()`. Fue renombrado en Linux 2.6.32.

## Notas

La forma oficial de saber si se habilita `perf_event_open()` soporte es comprobar la existencia del archivo `/proc/sys/kernel/perf_event_paranoid`.

`CAP_PERFMON` capacidad (desde Linux 5.8) proporciona un enfoque seguro de las operaciones de vigilancia y observabilidad del desempeño en un sistema según el principio de mínimo privilegio (`POSIX` `IEEE` 1003.1e). Acceso a operaciones de vigilancia y observabilidad del desempeño del sistema mediante `CAP_PERFMON` más que el más poderoso `CAP_SYS_ADMIN` excluye las posibilidades de utilizar indebidamente las credenciales y hace que las operaciones sean más seguras. `CAP_SYS_ADMIN` el uso para el monitoreo y observabilidad del funcionamiento del sistema seguro se desalienta a favor de la `CAP_PERFMON` capacidad.

## Fallos

La opción `F_SETOWN_EX` a `fcntl(2)` es necesaria para obtener correctamente señales de desbordamiento en los hilos. Esto fue introducido en Linux 2.6.32.

Antes de Linux 2.6.33 (al menos para x86), el kernel no compruebe si los eventos pueden programarse juntos hasta que se lea el tiempo. Lo mismo ocurre en todos los kernels conocidos si se activa el monitor `NMI`. Esto significa ver si un conjunto dado de eventos funciona a `perf_event_open()`, empezar, leer antes de que usted sepa seguro que puede obtener mediciones válidas.

Antes de Linux 2.6.34, las restricciones de eventos no fueron aplicadas por el núcleo. En ese caso, algunos eventos devolverían silenciosamente "0" si el kernel las programara en una contra ranura inadecuada.

Antes de Linux 2.6.34, había un error cuando se multixing donde los resultados incorrectos podían ser devueltos.

Los kernels de Linux 2.6.35 a Linux 2.6.39 pueden chocar rápidamente el núcleo si "hered" está habilitado y se inician muchos hilos.

Antes de Linux 2.6.35, `PERF_FORMAT_GROUP` no trabajaba con procesos adjuntos.

Hay un error en el código del núcleo entre Linux 2.6.36 y Linux 3.0 que ignora el campo "watermark" y actúa como si un `wakeup_event` fuera elegido si el sindicato tiene un valor no cero en él.

Desde Linux 2.6.31 a Linux 3.4, el argumento `PERF_IOC_FLAG_GROUP` ioctl se rompió y operaría repetidamente en el evento especificado en lugar de iterar en todos los eventos de hermanos en un grupo.

Desde Linux 3.4 a Linux 3.11, el mmap `cap_usr_rdpmc` y `cap_usr_time` bits se mapearon a la misma ubicación. El código debe migrar a los nuevos campos `cap_user_rdpmc` y `cap_user_time`.

Siempre comprueba tus resultados! Varios eventos generalizados han tenido valores errados. Por ejemplo, las ramas retiradas midieron lo incorrecto en las máquinas `AMD` hasta Linux 2.6.35.

## Ejemplos

A continuación se muestra un breve ejemplo que mide el recuento total de instrucción de una llamada a `printf(3)`.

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

`Documentation/admin-guide/perf-security.rst` en el árbol fuente del núcleo

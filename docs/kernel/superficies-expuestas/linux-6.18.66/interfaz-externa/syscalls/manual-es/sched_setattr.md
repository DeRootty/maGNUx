# sched_setattr(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/sched_setattr.2) · [Fuentes](../fuentes-man-pages.md)

**Cotejo directo por el asistente el 21-12-2026.** Traducción automática inicial del 17-12-2026. [Informe del lote](auditoria-semantica/cotejo-directo-083.md). Quedan pendientes la revisión humana y la validación en Linux 6.18.66. Para decisiones de autorización o ABI deben consultarse el original y la interfaz del núcleo.

Autoría: Copyright 2014, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright 2014, Peter Zijlstra <peterz@infradead.org>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/sched_setattr.2`; SHA-256 `4f1ad651969681da2a1b60893b38479c83199ddcd26f439c216b719337bfe8f7`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 11; segmentos con conservación literal por fragmentos: 1.

## Nombre

`sched_setattr, sched_getattr` - establecer y obtener la política y los atributos de planificación

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <sched.h>            /* Definition of SCHED_* constants */
#include <sys/syscall.h>      /* Definition of SYS_* constants */
#include <unistd.h>
```

```
int syscall(SYS_sched_setattr, pid_t pid, struct sched_attr *attr,
            unsigned int flags);
int syscall(SYS_sched_getattr, pid_t pid, struct sched_attr *attr,
            unsigned int size, unsigned int flags);
```

*Nota:* glibc no proporciona funciones envoltorio para estas llamadas al sistema, por lo que es necesario utilizar `syscall(2)`.

## Descripción

### `sched_setattr()`

La llamada al sistema `sched_setattr()` establece la política de planificación y los atributos asociados del hilo cuyo ID se especifica en `pid`. Si `pid` es igual a cero, se establecen la política de planificación y los atributos del hilo invocante.

Actualmente Linux admite las siguientes políticas de planificación «normales» (es decir, que no son de tiempo real) como valores que pueden especificarse en `policy`:

`SCHED_OTHER`

: La política estándar de tiempo compartido mediante turnos rotatorios (round-robin);

`SCHED_BATCH`

: Para la ejecución de procesos por lotes (batch); y

`SCHED_IDLE`

: Para ejecutar trabajos en segundo plano de prioridad *muy* baja.

También se admiten diversas políticas de «tiempo real», destinadas a aplicaciones especiales con restricciones temporales críticas que necesitan un control preciso sobre cómo se seleccionan para su ejecución los hilos ejecutables. Para las reglas que rigen cuándo un proceso puede utilizar estas políticas, véase `sched(7)`. Las políticas de tiempo real que pueden especificarse en `policy` son:

`SCHED_FIFO`

: Una política de primero en entrar, primero en salir; y

`SCHED_RR`

: Una política por turnos rotatorios (round-robin).

Linux proporciona además la siguiente política:

`SCHED_DEADLINE`

: Una política de planificación por plazos; véase `sched(7)` para conocer los detalles.

El argumento `attr` es un puntero a una estructura que define la nueva política de planificación y los atributos del hilo especificado. Esta estructura tiene la siguiente forma:

```
struct sched_attr {

    u32 size;              /* Size of this structure */

    u32 sched_policy;      /* Policy (SCHED_*) */

    u64 sched_flags;       /* Flags */

    s32 sched_nice;        /* Nice value (SCHED_OTHER,

                              SCHED_BATCH) */

    u32 sched_priority;    /* Static priority (SCHED_FIFO,

                              SCHED_RR) */

    /* For SCHED_DEADLINE */

    u64 sched_runtime;

    u64 sched_deadline;

    u64 sched_period;

    /* Utilization hints */

    u32 sched_util_min;

    u32 sched_util_max;
};
```

Los campos de la estructura `sched_attr` son los siguientes:

`size`

: Este campo debe establecerse al tamaño de la estructura en bytes, como en `sizeof(struct sched_attr)`. Si la estructura suministrada es menor que la del núcleo, se supone que los campos adicionales valen 0. Si la estructura suministrada es mayor que la del núcleo, este comprueba que todos los campos adicionales valgan 0; si no es así, `sched_setattr()` falla con el error `E2BIG` y actualiza `size` para que contenga el tamaño de la estructura del núcleo.

: El comportamiento anterior, cuando el tamaño de la estructura `sched_attr` de espacio de usuario no coincide con el de la estructura del núcleo, permite ampliar la interfaz en el futuro. Las aplicaciones mal formadas que pasen estructuras de tamaño excesivo no dejarán de funcionar en el futuro si aumenta el tamaño de la estructura `sched_attr` del núcleo. En el futuro, podría permitir también que las aplicaciones que conocen una estructura `sched_attr` de espacio de usuario más grande determinen si se están ejecutando en un núcleo más antiguo que no admite esa estructura de mayor tamaño.

`sched_policy`

: Este campo especifica la política de planificación como uno de los valores `SCHED_*` enumerados anteriormente.

`sched_flags`

: Contiene cero o más de los siguientes indicadores combinados mediante OR bit a bit para controlar el comportamiento de planificación:

  `SCHED_FLAG_RESET_ON_FORK`

  : Los hijos creados mediante `fork(2)` no heredan las políticas de planificación privilegiadas. Véase `sched(7)` para más detalles.

  `SCHED_FLAG_RECLAIM` (desde Linux 4.13)

  : Este indicador permite que un hilo `SCHED_DEADLINE` recupere ancho de banda no utilizado por otros hilos de tiempo real.

  `SCHED_FLAG_DL_OVERRUN` (desde Linux 4.16)

  : Este indicador permite notificar a una aplicación los excesos del tiempo de ejecución en hilos `SCHED_DEADLINE`. Estos excesos pueden deberse, por ejemplo, a una contabilización poco precisa del tiempo de ejecución o a una asignación incorrecta de parámetros. La notificación consiste en una señal `SIGXCPU` que se genera en cada exceso.

  : Esta señal `SIGXCPU` está dirigida al proceso (véase `signal(7)`) en lugar de estar dirigida al hilo. Probablemente esto es un fallo. Por una parte, `sched_setattr()` se utiliza para establecer un atributo individual de un hilo. Por otra, si la señal dirigida al proceso se entrega a un hilo de ese proceso distinto del que excedió el tiempo de ejecución, la aplicación no tiene forma de saber qué hilo lo excedió.

  `SCHED_FLAG_UTIL_CLAMP_MIN`

  `SCHED_FLAG_UTIL_CLAMP_MAX` (ambos desde Linux 5.3)

  : Estos indicadores señalan que están presentes, respectivamente, los campos `sched_util_min` o `sched_util_max`, que representan la utilización mínima y máxima esperadas del hilo.

  : Los atributos de utilización proporcionan al planificador los límites dentro de los cuales debe planificar el hilo, lo que puede influir en sus decisiones sobre la asignación de tareas a CPU y la selección de frecuencias.

`sched_nice`

: Este campo especifica el valor nice que se establecerá cuando se especifique `SCHED_OTHER` o `SCHED_BATCH` como `sched_policy`. El valor nice es un número comprendido entre -20 (prioridad alta) y +19 (prioridad baja); véase `sched(7)`.

`sched_priority`

: Este campo especifica la prioridad estática que se establecerá cuando se especifique `SCHED_FIFO` o `SCHED_RR` como `sched_policy`. El intervalo de prioridades permitido para estas políticas se puede determinar mediante `sched_get_priority_min(2)` y `sched_get_priority_max(2)`. Para las demás políticas, este campo debe especificarse como 0.

`sched_runtime`

: Este campo especifica el parámetro «Runtime» (tiempo de ejecución) de la planificación por plazos. El valor se expresa en nanosegundos. Este campo y los dos siguientes se utilizan únicamente para la planificación `SCHED_DEADLINE`; para más detalles, véase `sched(7)`.

`sched_deadline`

: Este campo especifica el parámetro «Deadline» (plazo) de la planificación por plazos. El valor se expresa en nanosegundos.

`sched_period`

: Este campo especifica el parámetro «Period» (período) de la planificación por plazos. El valor se expresa en nanosegundos.

`sched_util_min`

`sched_util_max` (ambos desde Linux 5.3)

: Estos campos especifican, respectivamente, la utilización mínima y máxima esperadas. Se ignoran a menos que esté establecido su correspondiente indicador `SCHED_FLAG_UTIL_CLAMP_MIN` o `SCHED_FLAG_UTIL_CLAMP_MAX` en `sched_flags`.

: La utilización es un valor en el intervalo [0, 1024] que representa el porcentaje de tiempo de CPU utilizado por una tarea cuando se ejecuta a la frecuencia máxima en la CPU de mayor capacidad del sistema. Es una representación de punto fijo, en la que 1024 corresponde al 100 % y 0 corresponde al 0 %. Por ejemplo, una tarea con una utilización del 20 % es una tarea que se ejecuta durante 2 ms cada 10 ms a la frecuencia máxima y se representa mediante un valor de utilización de `0.2 * 1024 = 205`.

: Es más probable que una tarea con un valor de utilización mínima mayor que 0 sea planificada en una CPU cuya capacidad sea suficiente para el valor especificado. Es más probable que una tarea con un valor de utilización máxima menor que 1024 sea planificada en una CPU cuya capacidad no supere el valor especificado.

: Un límite de utilización de tarea puede restablecerse estableciendo su campo a `UINT32_MAX` (desde Linux 5.11).

El argumento `flags` se proporciona para permitir futuras ampliaciones de la interfaz; en la implementación actual debe especificarse como 0.

### `sched_getattr()`

La llamada al sistema `sched_getattr()` obtiene la política de planificación y los atributos asociados del hilo cuyo ID se especifica en `pid`. Si `pid` es igual a cero, se obtienen la política de planificación y los atributos del hilo invocante.

El argumento `size` debe establecerse al tamaño de la estructura `sched_attr` tal como la conoce el espacio de usuario. El valor debe ser al menos igual al tamaño de la estructura `sched_attr` publicada inicialmente, o la llamada falla con el error `EINVAL`.

Los atributos de planificación obtenidos se colocan en los campos de la estructura `sched_attr` a la que apunta `attr`. El núcleo establece `attr.size` al tamaño de su estructura `sched_attr`.

Si el búfer `attr` suministrado por el invocante es mayor que la estructura `sched_attr` del núcleo, no se modifican los bytes adicionales de la estructura de espacio de usuario. Si la estructura suministrada por el invocante es menor que la estructura `sched_attr` del núcleo, este omite silenciosamente la devolución de los valores que quedarían almacenados fuera del espacio proporcionado. Al igual que en `sched_setattr()`, esta semántica permite ampliar la interfaz en el futuro.

El argumento `flags` se proporciona para permitir futuras ampliaciones de la interfaz; en la implementación actual debe especificarse como 0.

## Valor de retorno

En caso de éxito, `sched_setattr()` y `sched_getattr()` devuelven 0. En caso de error se devuelve -1 y se establece `errno` para indicar el error.

## Errores

`sched_getattr()` y `sched_setattr()` pueden fallar por los siguientes motivos:

`EINVAL`

: `attr` es NULL; o `pid` es negativo; o `flags` no es cero.

`ESRCH`

: No se encontró el hilo cuyo ID es `pid`.

Además, `sched_getattr()` puede fallar por los siguientes motivos:

`E2BIG`

: El búfer especificado por `size` y `attr` es demasiado pequeño.

`EINVAL`

: `size` no es válido; es decir, es menor que la versión inicial de la estructura `sched_attr` (48 bytes) o mayor que el tamaño de página del sistema.

Además, `sched_setattr()` puede fallar por los siguientes motivos:

`E2BIG`

: El búfer especificado por `size` y `attr` es mayor que la estructura del núcleo y uno o más de los bytes sobrantes tienen un valor distinto de cero.

`EBUSY`

: Fallo del control de admisión de `SCHED_DEADLINE`; véase `sched(7)`.

`EINVAL`

: `attr.sched_policy` no es una de las políticas reconocidas.

`EINVAL`

: `attr.sched_flags` contiene un indicador distinto de `SCHED_FLAG_RESET_ON_FORK`.

`EINVAL`

: `attr.sched_priority` no es válido.

`EINVAL`

: `attr.sched_policy` es `SCHED_DEADLINE` y los parámetros de planificación por plazos de `attr` no son válidos.

`EINVAL`

: `attr.sched_flags` contiene `SCHED_FLAG_UTIL_CLAMP_MIN` o `SCHED_FLAG_UTIL_CLAMP_MAX`, y `attr.sched_util_min` o `attr.sched_util_max` están fuera de los límites.

`EOPNOTSUPP`

: Se especificó `SCHED_FLAG_UTIL_CLAMP`, pero el núcleo no se compiló con el soporte de `CONFIG_UCLAMP_TASK`.

`EPERM`

: El invocante no tiene los privilegios adecuados.

`EPERM`

: La máscara de afinidad de CPU del hilo especificado por `pid` no incluye todas las CPU del sistema (véase `sched_setaffinity(2)`).

## Estándares

Linux.

## Historia

Linux 3.14.

## Notas

glibc no proporciona funciones envoltorio para estas llamadas al sistema; invóquense mediante `syscall(2)`.

`sched_setattr()` proporciona un superconjunto de la funcionalidad de `sched_setscheduler(2)`, `sched_setparam(2)`, `nice(2)` y (salvo la capacidad de establecer la prioridad de todos los procesos pertenecientes a un usuario especificado o de todos los procesos de un grupo especificado) `setpriority(2)`. De forma análoga, `sched_getattr()` proporciona un superconjunto de la funcionalidad de `sched_getscheduler(2)`, `sched_getparam(2)` y (parcialmente) `getpriority(2)`.

## Fallos

En las versiones de Linux hasta la 3.15, `sched_setattr()` fallaba con el error `EFAULT` en lugar de `E2BIG` en el caso descrito en «Errores».

Hasta Linux 5.3, `sched_getattr()` fallaba con el error `EFBIG` si la estructura `sched_attr` del núcleo era mayor que el `size` pasado por el espacio de usuario.

## Véase también

`chrt(1)`, `nice(2)`, `sched_get_priority_max(2)`, `sched_get_priority_min(2)`, `sched_getaffinity(2)`, `sched_getparam(2)`, `sched_getscheduler(2)`, `sched_rr_get_interval(2)`, `sched_setaffinity(2)`, `sched_setparam(2)`, `sched_setscheduler(2)`, `sched_yield(2)`, `setpriority(2)`, `pthread_getschedparam(3)`, `pthread_setschedparam(3)`, `pthread_setschedprio(3)`, `capabilities(7)`, `cpuset(7)`, `sched(7)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->

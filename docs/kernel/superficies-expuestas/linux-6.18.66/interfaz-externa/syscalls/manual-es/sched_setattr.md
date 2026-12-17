# sched_setattr(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/sched_setattr.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2014, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright 2014, Peter Zijlstra <peterz@infradead.org>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/sched_setattr.2`; SHA-256 `4f1ad651969681da2a1b60893b38479c83199ddcd26f439c216b719337bfe8f7`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 11; segmentos con conservación literal por fragmentos: 1.

## Nombre

`sched_setattr, sched_getattr` - set and get scheduling policy and attributeds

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

`Note`: glibc no proporciona envolturas para estas llamadas al sistema, lo que requiere el uso de `syscall(2)`.

## Descripción

### `sched_setattr`()

La llamada al sistema `sched_setattr()` establece la política de programación y los atributos asociados para el hilo cuyo ID se especifica en `pid`. Si `pid` equivale a cero, se establecerá la política de programación y los atributos del hilo invocante.

Actualmente, Linux soporta las siguientes políticas de programación "normales" (es decir, no en tiempo real) como valores que pueden especificarse en `policy`:

`SCHED_OTHER`

: la política estándar de intercambio de tiempo de la plataforma redonda;

`SCHED_BATCH`

: para la ejecución de los procesos de estilo "batch"; y

`SCHED_IDLE`

: para ejecutar `very` empleos de fondo de baja prioridad.

También se apoyan varias políticas "tiempo real", para aplicaciones especiales de tiempo crítico que necesitan control preciso sobre la forma en que se seleccionan los hilos ejecutables para su ejecución. Para las reglas que rigen cuando un proceso puede usar estas políticas, véase `sched(7)`. Las políticas en tiempo real que pueden ser especificadas en `policy` son:

`SCHED_FIFO`

: una política de primer orden y primera salida; y

`SCHED_RR`

: una política de la rotulación.

Linux también proporciona la siguiente política:

`SCHED_DEADLINE`

: a la política de programación de plazos; véase `sched(7)` para más detalles.

El argumento `attr` es un puntero a una estructura que define la nueva política de programación y atributos para el hilo especificado. Esta estructura tiene el siguiente formulario:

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

: Este campo debe ajustarse al tamaño de la estructura en bytes, como en `sizeof(struct sched_attr)`. Si la estructura proporcionada es más pequeña que la estructura del núcleo, se supone que cualquier campo adicional es '0'. Si la estructura proporcionada es mayor que la estructura del kernel, el núcleo verifica que todos los campos adicionales son 0; si no lo son, `sched_setattr()` falla con el error `E2BIG` y actualiza `size` para contener el tamaño del kernel.

: El comportamiento anterior cuando el tamaño de la estructura `sched_attr` del espacio de usuario no coincide con el tamaño de la estructura del núcleo permite la extensibilidad futura de la interfaz. Las aplicaciones malformadas que pasan estructuras de sobredimensionamiento no se romperán en el futuro si aumenta el tamaño del kernel `sched_attr`. En el futuro, también podría permitir aplicaciones que conozcan sobre una estructura más grande `sched_attr` para determinar si están funcionando en un núcleo más grande que no.

`sched_policy`

: Este campo especifica la política de programación, como uno de los valores `SCHED_`* enumerados anteriormente.

`sched_flags`

: Este campo contiene cero o más de las siguientes indicadores que se ordenan juntas para controlar el comportamiento de programación:

`SCHED_FLAG_RESET_ON_FORK`

: Niños creados por `fork(2)` no heredar políticas privilegiadas de programación. `sched(7)` para detalles.

`SCHED_FLAG_RECLAIM` (desde Linux 4.13)

: Esta indicador permite un hilo `SCHED_DEADLINE` para recuperar ancho de banda no utilizado por otros hilos en tiempo real.

`SCHED_FLAG_DL_OVERRUN` (desde Linux 4.16)

: Esta indicador permite que una aplicación se informe sobre los sobrecostos de ejecución en `SCHED_DEADLINE`. Tales sobrecostos pueden ser causados por (por ejemplo) contabilidad de tiempo de ejecución gruesa o asignación incorrecta del parámetro. La notificación toma la forma de una señal `SIGXCPU` que se genera en cada sobrecosto.

: Esta señal `SIGXCPU` es `process-directed` (ver `signal(7)`) en lugar de redireccionado por hilo. Probablemente es un error. Por un lado, `sched_setattr()` se está utilizando para establecer un atributo per-tele. Por otro lado, si la señal dirigida por el proceso se entrega a un hilo dentro del proceso, aparte del que tuvo una sobrecostura de tiempo de ejecución, la aplicación no tiene forma de saber qué hilo sobreran.

`SCHED_FLAG_UTIL_CLAMP_MIN`

`SCHED_FLAG_UTIL_CLAMP_MAX` (ambos desde Linux 5.3)

: Estas indicadores indican que los campos `sched_util_min` o `sched_util_max`, respectivamente, están presentes, representando el mínimo esperado y la máxima utilización del hilo.

: Los atributos de utilización proporcionan al cronograma límites dentro de los cuales debe programar el hilo, informando potencialmente sus decisiones sobre colocación de tareas y selección de frecuencias.

`sched_nice`

: Este campo especifica el valor agradable que se establecerá al especificar `sched_policy` como `SCHED_OTHER` o `SCHED_BATCH`. El valor agradable es un número en el rango -20 (alta prioridad) a +19 (bajo prioridad); véase `sched(7)`.

`sched_priority`

: Este campo especifica la prioridad estática que se establecerá al especificar `sched_policy` como `SCHED_FIFO` o `SCHED_RR`. El rango permitido de prioridades para estas políticas se puede determinar utilizando `sched_get_priority_min(2)` y `sched_get_priority_max(2)`. Para otras políticas, este campo debe ser especificado como 0.

`sched_runtime`

: Este campo especifica el parámetro "Runtime" para la programación de plazos. El valor se expresa en nanosegundos. Este campo, y los dos campos siguientes, se utilizan sólo para la programación `SCHED_DEADLINE`; para más detalles, véase `sched(7)`.

`sched_deadline`

: Este campo especifica el parámetro "Deadline" para la programación de plazos. El valor se expresa en nanosegundos.

`sched_period`

: Este campo especifica el parámetro "Period" para la programación de plazos. El valor se expresa en nanosegundos.

`sched_util_min`

`sched_util_max` (ambos desde Linux 5.3)

: Estos campos especifican el mínimo y máximo uso esperado, respectivamente. Se ignoran a menos que su correspondiente `SCHED_FLAG_UTIL_CLAMP_MIN` o `SCHED_FLAG_UTIL_CLAMP_MAX` se establezca en `sched_flags`.

: La utilización es un valor en el rango [0, 1024], representando el porcentaje de `CPU` tiempo utilizado por una tarea al correr a la frecuencia máxima en la mayor capacidad `CPU` del sistema. Se trata de una representación de punto fijo, donde 1024 corresponde a 100%, y 0 corresponde a 0%. Por ejemplo, una tarea de utilización 20% es una tarea que se ejecuta para 2ms cada 10ms a la máxima frecuencia y está representada por un valor de utilización de `0.2 ` 1024 = 205*.

: Una tarea con un valor mínimo de utilización mayor que 0 es más probable programada en un `CPU` con una capacidad lo suficientemente grande para adaptarse al valor especificado. Una tarea con un valor máximo de utilización más pequeño que 1024 es más probable programada en un `CPU` sin más capacidad que el valor especificado.

: Un límite de utilización de tareas se puede restablecer estableciendo su campo a `UINT32_MAX` (desde Linux 5.11).

El argumento `flags` se proporciona para permitir futuras extensiones a la interfaz; en la implementación actual debe ser especificado como 0.

### `sched_getattr`()

El sistema `sched_getattr()` llama a apretar la política de programación y los atributos asociados para el hilo cuyo ID se especifica en `pid`. Si `pid` equivale a cero, se recuperará la política de programación y los atributos del hilo invocante.

El argumento `size` debe ajustarse al tamaño de la estructura `sched_attr` conocida por el espacio de usuario. El valor debe ser al menos tan grande como el tamaño de la estructura `sched_attr` inicialmente publicada, o la llamada falla con el error `EINVAL`.

Los atributos de programación recuperados se colocan en los campos de la estructura `sched_attr` apuntada por `attr`. El núcleo establece `attr.size` al tamaño de su estructura `sched_attr`.

Si el dispositivo `attr` proporcionado por el callador es mayor que la estructura `sched_attr` del kernel, no se tocan los bytes adicionales en la estructura del espacio-usuario. Si la estructura proporcionada por el callador es más pequeña que la estructura del kernel `sched_attr`, el núcleo no devolverá silenciosamente ningún valor que se almacenaría fuera del espacio proporcionado. Como con `sched_setattr()`, estos semánticos permiten una futura extensibilidad de la interfaz.

El argumento `flags` se proporciona para permitir futuras extensiones a la interfaz; en la implementación actual debe ser especificado como 0.

## Valor de retorno

En caso de éxito, `sched_setattr()` y `sched_getattr()` volver 0. En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

## Errores

`sched_getattr()` y `sched_setattr()` pueden fallar por las siguientes razones:

`EINVAL`

: `attr` es `NULL`; o `pid` es negativo; o `flags` no es cero.

`ESRCH`

: El hilo cuyo ID es `pid` no se pudo encontrar.

Además, `sched_getattr()` puede fallar por las siguientes razones:

`E2BIG`

: El búfer especificado por `size` y `attr` es demasiado pequeño.

`EINVAL`

: `size` es inválido; es decir, es más pequeño que la versión inicial de la estructura `sched_attr` (48 bytes) o más grande que el tamaño de la página del sistema.

Además, `sched_setattr()` puede fallar por las siguientes razones:

`E2BIG`

: El búfer especificado por `size` y `attr` es más grande que la estructura del núcleo, y uno o más de los bytes de exceso es no cero.

`EBUSY`

: `SCHED_DEADLINE` fallo de control de admisión, ver `sched(7)`.

`EINVAL`

: `attr.sched_policy` no es una de las políticas reconocidas.

`EINVAL`

: `attr.sched_flags` contiene un indicador que no es `SCHED_FLAG_RESET_ON_FORK`.

`EINVAL`

: `attr.sched_priority` es inválido.

`EINVAL`

: `attr.sched_policy` es `SCHED_DEADLINE`, y los parámetros de programación de plazos en `attr` son inválidos.

`EINVAL`

: `attr.sched_flags` contiene `SCHED_FLAG_UTIL_CLAMP_MIN` o `SCHED_FLAG_UTIL_CLAMP_MAX`, y `attr.sched_util_min` o `attr.sched_util_max` están fuera de límites.

`EOPNOTSUPP`

: `SCHED_FLAG_UTIL_CLAMP` fue proporcionado, pero el núcleo no fue construido con `CONFIG_UCLAMP_TASK` soporte.

`EPERM`

: El solicitante no tiene privilegios apropiados.

`EPERM`

: La máscara de afinidad `CPU` del hilo especificado por `pid` no incluye todas las CPU en el sistema (ver `sched_setaffinity(2)`).

## Estándares

Linux.

## Historia

Linux 3.14.

## Notas

glibc no proporciona envolturas para estas llamadas al sistema; llámalos usando `syscall(2)`.

`sched_setattr()` proporciona un superset de la funcionalidad de `sched_setscheduler(2)`, `sched_setparam(2)`, `nice(2)`, y (excepto la capacidad de establecer la prioridad de todos los procesos pertenecientes a un usuario específico o todos los procesos en un grupo especificado) `setpriority(2)`. Analógicamente, `sched_getattr()` proporciona un superconjunto de la funcionalidad de `sched_getscheduler(2)`, `sched_getparam(2)`, y (en parte) `getpriority(2)`.

## Fallos

En versiones de Linux hasta 3.15, `sched_setattr()` falló con el error `EFAULT` en lugar de `E2BIG` para el caso descrito en `ERRORS`.

Hasta Linux 5.3, `sched_getattr()` falló con el error `EFBIG` si la estructura en el canal `sched_attr` era mayor que la `size` pasada por el espacio de usuario.

## Véase también

`chrt(1)`, `nice(2)`, `sched_get_priority_max(2)`, `sched_get_priority_min(2)`, `sched_getaffinity(2)`, `sched_getparam(2)`, `sched_getscheduler(2)`, `sched_rr_get_interval(2)`, `sched_setaffinity(2)`, `sched_setparam(2)`, `sched_setscheduler(2)`, `sched_yield(2)`, `setpriority(2)`, `pthread_getschedparam(3)`, `pthread_setschedparam(3)`, `pthread_setschedprio(3)`, `capabilities(7)`, `cpuset(7)`, `sched(7)`

# sched_setscheduler(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/sched_setscheduler.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2014, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/sched_setscheduler.2`; SHA-256 `d8c4e02d4355a5edfcc8bb122e11418adc69b3d48257484959791c1a2ca05705`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 12; segmentos con conservación literal por fragmentos: 1.

## Nombre

`sched_setscheduler, sched_getscheduler` - establecer y obtener la programación de políticas/parameters

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <sched.h>
```

```
int sched_setscheduler(pid_t pid, int policy,
                       const struct sched_param *param);
int sched_getscheduler(pid_t pid);
```

## Descripción

La llamada al sistema `sched_setscheduler()` establece tanto la política de programación como los parámetros para el hilo cuyo ID se especifica en `pid`. Si `pid` equivale a cero, se establecerá la política de programación y los parámetros del hilo invocante.

Los parámetros de programación se especifican en el argumento `param`, que es un puntero a una estructura del siguiente formulario:

```
struct sched_param {

    ...

    int sched_priority;

    ...
};
```

En la implementación actual, la estructura contiene sólo un campo, `sched_priority`. La interpretación de `param` depende de la política seleccionada.

Actualmente, Linux soporta las siguientes políticas de programación "normales" (es decir, no en tiempo real) como valores que pueden especificarse en `policy`:

`SCHED_OTHER`

: la política estándar de intercambio de tiempo de la plataforma redonda;

`SCHED_BATCH`

: para la ejecución de los procesos de estilo "batch"; y

`SCHED_IDLE`

: para ejecutar `very` empleos de fondo de baja prioridad.

Para cada una de las políticas anteriores, `param->sched_priority` debe ser 0.

También se apoyan varias políticas "tiempo real", para aplicaciones especiales de tiempo crítico que necesitan control preciso sobre la forma en que se seleccionan los hilos ejecutables para su ejecución. Para las reglas que rigen cuando un proceso puede usar estas políticas, véase `sched(7)`. Las políticas en tiempo real que pueden ser especificadas en `policy` son:

`SCHED_FIFO`

: una política de primer orden y primera salida; y

`SCHED_RR`

: una política de la rotulación.

Para cada una de las políticas anteriores, `param->sched_priority` especifica una prioridad de programación para el hilo. Este es un número en el rango devuelto llamando a `sched_get_priority_min(2)` y `sched_get_priority_max(2)` con el especificado `policy`. En Linux, estos sistemas llaman a la vuelta, respectivamente, 1 y 99.

Desde Linux 2.6.32, el `SCHED_RESET_ON_FORK` indicador puede ser ORed en `policy` cuando llama `sched_setscheduler()`Como resultado de la inclusión de esta indicador, niños creados por `fork(2)` no heredar políticas privilegiadas de programación. `sched(7)` para detalles.

`sched_getscheduler()` devuelve la actual política de programación del hilo identificada por `pid`. Si `pid` equivale a cero, se recuperará la política del hilo invocante.

## Valor de retorno

En caso de éxito, `sched_setscheduler()` devuelve cero. En caso de éxito, `sched_getscheduler()` devuelve la política para el hilo (un entero no negativo). En caso de error, ambas llamadas regresan -1, y `errno` se establece para indicar el error.

## Errores

`EINVAL`

: Discusiones inválidas: `pid` es negativo o `param` es `NULL`.

`EINVAL`

: (`sched_setscheduler()`) `policy` no es una de las políticas reconocidas.

`EINVAL`

: (`sched_setscheduler()`) `param` no tiene sentido para el `policy` especificado.

`EPERM`

: El hilo invocante no tiene privilegios apropiados.

`ESRCH`

: El hilo cuyo ID es `pid` no se pudo encontrar.

## Versiones

`POSIX.1` no detallará los permisos que un hilo no privilegiado requiere para llamar a `sched_setscheduler()`, y los detalles varían en todos los sistemas. Por ejemplo, la página manual Solaris 7 dice que el ID de usuario real o efectivo del callador debe coincidir con el ID de usuario real o el set-user-ID del objetivo.

La política de programación y los parámetros son en realidad atributos per-tread en Linux. El valor de retorno de una llamada a `gettid(2)` se puede pasar en el argumento `pid`. Especificar `pid` como 0 funcionará en los atributos del hilo invocante, y pasar el valor de retorno de una llamada a `getpid(2)` funcionará en los atributos del hilo principal del grupo de hilos. (Si utilizas los hilos `POSIX` `API`, utiliza `pthread_setschedparam(3)`, `pthread_getschedparam(3)`, y `pthread_setschedprio(3)`, en lugar de las llamadas al sistema `sched_`*(2).

## Estándares

`POSIX.1`-2024 (pero véase `BUGS` abajo).

`SCHED_BATCH` y `SCHED_IDLE` son Linux-specific.

## Historia

`POSIX.1`-2001.

## Notas

Más detalles de la semántica de todas las políticas de programación "normales" y "tiempo real" anteriores se pueden encontrar en la página manual `sched(7)`. Esa página también describe una política adicional, `SCHED_DEADLINE`, que se establece sólo a través de `sched_setattr(2)`.

`POSIX` sistemas en los que `sched_setscheduler()` y `sched_getscheduler()` están disponibles definen `_POSIX_PRIORITY_SCHEDULING` en `<unistd.h>`.

## Fallos

`POSIX.1` dice que en el éxito, `sched_setscheduler()` debe devolver la política de programación anterior. Linux `sched_setscheduler()` no se ajusta a este requisito, ya que siempre vuelve 0 en el éxito.

## Véase también

`chrt(1)`, `nice(2)`, `sched_get_priority_max(2)`, `sched_get_priority_min(2)`, `sched_getaffinity(2)`, `sched_getattr(2)`, `sched_getparam(2)`, `sched_rr_get_interval(2)`, `sched_setaffinity(2)`, `sched_setattr(2)`, `sched_setparam(2)`, `sched_yield(2)`, `setpriority(2)`, `capabilities(7)`, `cpuset(7)`, `sched(7)`

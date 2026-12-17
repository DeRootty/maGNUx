# clock_getres(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/clock_getres.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2003, Nick Clifford <zaf@nrc.co.nz>; Copyright 2003, Andries E. Brouwer <aeb@cwi.nl>; Copyright 2020, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/clock_getres.2`; SHA-256 `a2deef9444a71bde2db6b96bb2c067bc17cabe6aec73ad4615edd686bbf448c9`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 12; segmentos con conservación literal por fragmentos: 7.

## Nombre

`clock_getres, clock_gettime, clock_settime` - funciones de reloj y hora

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`), desde glibc 2.17

Antes de glibc 2.17, biblioteca en tiempo real (`librt`, `-lrt`)

## Sinopsis

```
#include <time.h>
```

```
int clock_getres(clockid_t clockid, struct timespec *_Nullable res);
```

```
int clock_gettime(clockid_t clockid, struct timespec *tp);
int clock_settime(clockid_t clockid, const struct timespec *tp);
```

Requisitos para el análisis de imágenes para el macro (ver `feature_test_macros(7)`):

`clock_getres()`, `clock_gettime()`, `clock_settime()`:

```


    _POSIX_C_SOURCE >= 199309L
```

## Descripción

La función `clock_getres()` encuentra la resolución (precisión) del reloj especificado `clockid`, y, si `res` no es`NULL`, almacena en la estructura timespec apuntado por `res`. La resolución de los relojes depende de la implementación y no puede ser configurada por un proceso determinado. Si el valor de tiempo señalado por el argumento `tp` de `clock_settime()` no es un múltiple de `res`, entonces se trunca a un múltiplo de `res`.

Las funciones `clock_gettime()` y `clock_settime()` recuperar y fijar el tiempo del reloj especificado `clockid`.

Los argumentos `res` y `tp` son estructuras `timespec(3)`.

El argumento `clockid` es el identificador del reloj en particular en el que actuar. Un reloj puede ser a nivel de todo el sistema y por lo tanto visible para todos los procesos, o por proceso si mide tiempo sólo dentro de un solo proceso.

Todas las implementaciones apoyan el reloj en tiempo real de todo el sistema, que es identificado por `CLOCK_REALTIME`. Su tiempo representa segundos y nanosegundos desde la época. Cuando su tiempo se cambia, los temporizadores para un intervalo relativo no son afectados, pero los temporizadores para un punto absoluto en el tiempo son afectados.

Se pueden implementar más relojes. La interpretación de los valores de tiempo correspondientes y el efecto en los temporizadores no es especificada.

Versiones muy recientes de glibc y el kernel de Linux soportan los siguientes relojes:

`CLOCK_REALTIME`

: Un reloj sistema-amplio que mide tiempo real (es decir, en la pared). La configuración de este reloj requiere privilegios apropiados. Este reloj se ve afectado por saltos discontinuous en el tiempo del sistema (por ejemplo, si el administrador del sistema cambia manualmente el reloj), y por ajustes de frecuencia realizados por `NTP` y aplicaciones similares a través de `adjtime(3)`, `adjtimex(2)`, `clock_adjtime(2)`, y `ntp_adjtime(3)`. Este reloj normalmente cuenta el número de segundos desde 1970-01-01 00:00:00 Tiempo Universal Coordinado (`UTC`) excepto que ignora los segundos salto; cerca de un salto segundo que se ajusta normalmente por `NTP` para permanecer aproximadamente en sincronía con `UTC`.

`CLOCK_REALTIME_ALARM` (desde Linux 3.0; Linux-specific)

: Como `CLOCK_REALTIME`, pero sólo estable indirectamente por el establecimiento `CLOCK_REALTIME`, y se comporta de manera diferente si el sistema está suspendido. `timer_create(2)`.

`CLOCK_REALTIME_COARSE` (desde Linux 2.6.32; Linux-specific)

: Una versión más rápida pero menos precisa de `CLOCK_REALTIME`. Es fijable sólo indirectamente estableciendo `CLOCK_REALTIME`. Usar cuando usted necesita muy rápido, pero no tiempos finos. Requiere soporte por arquitectura, y probablemente también soporte de arquitectura para esta indicador en el `vdso(7)`.

`CLOCK_TAI` (desde Linux 3.10; Linux-specific)

: Un reloj de todo el sistema derivado del tiempo de pared pero contando segundos de salto. Este reloj no experimenta ajustes del reloj causado por insertar segundos de salto como `CLOCK_REALTIME` cuenta segundos desde entonces 1970-01-01 00:00 `TAI` (1969-12-31 23:59:50 `UTC`), por lo que su época es diez segundos antes `CLOCK_REALTIME`Es. Sin embargo, su implementación requiere ayuda de `NTP`, y si esa ayuda no está disponible se comporta como `CLOCK_REALTIME` en lugar.

: Su relación con `CLOCK_REALTIME` para los tempoles antes 1972 es sólo aproximado, ya que el segundo salto de régimen fue introducido en 1972-01-01. Debido a que se planea suspender los segundos de salto, su valor a partir de ahora seguirá siendo exactamente 37 segundos más grandes que `CLOCK_REALTIME`'s durante muchos años, después de lo cual su compensación de `CLOCK_REALTIME`'s probablemente será ajustado por algún otro mecanismo aún no especificado. Es sólo fijable indirectamente estableciendo `CLOCK_REALTIME`.

: El acrónimo `TAI` representa el "temps atomique international" francés o el tiempo internacional atómico.

`CLOCK_MONOTONIC`

: Un reloj no ajustable en todo el sistema que representa tiempo monotónico desde entonces —como lo describe `POSIX`—"un punto no especificado en el pasado".En Linux, ese punto corresponde al número de segundos que el sistema ha estado funcionando desde que fue arrancado.

: El reloj `CLOCK_MONOTONIC` no se ve afectado por saltos discontinuas en el tiempo del sistema (por ejemplo, si el administrador del sistema cambia manualmente el reloj), pero se ve afectado por ajustes de frecuencia. Este reloj no cuenta el tiempo que el sistema está suspendido. Todas las variantes `CLOCK_MONOTONIC` garantizan que el tiempo devuelto por llamadas consecutivas no va hacia atrás, pero las llamadas sucesivas pueden —dependiendo de la arquitectura— volver valores idénticos (no-.

`CLOCK_MONOTONIC_COARSE` (desde Linux 2.6.32; Linux-specific)

: Una versión más rápida pero menos precisa de `CLOCK_MONOTONIC`. Usar cuando necesites tiempos muy rápidos, pero no finos. Requiere soporte por arquitectura, y probablemente también soporte de arquitectura para esta indicador en el `vdso(7)`.

`CLOCK_MONOTONIC_RAW` (desde Linux 2.6.28; Linux-specific)

: Similar a `CLOCK_MONOTONIC`, pero proporciona acceso a un tiempo basado en hardware crudo que no está sujeto a ajustes de frecuencia. Este reloj no cuenta el tiempo que el sistema está suspendido.

`CLOCK_BOOTTIME` (desde Linux 2.6.39; Linux-specific)

: Un reloj no ajustable a nivel de todo el sistema que es idéntico a `CLOCK_MONOTONIC`, excepto que también incluye cualquier momento en que el sistema está suspendido. Esto permite a las aplicaciones conseguir un reloj monotónico de suspensión-aware sin tener que lidiar con las complicaciones de `CLOCK_REALTIME`, que puede tener discontinuidades si el tiempo se cambia utilizando `settimeofday(2)` o similar.

`CLOCK_BOOTTIME_ALARM` (desde Linux 3.0; Linux-specific)

: Como `CLOCK_BOOTTIME`, pero se comporta de manera diferente si el sistema está suspendido. `timer_create(2)`.

`CLOCK_PROCESS_CPUTIME_ID` (desde Linux 2.6.12)

: Este reloj mide `CPU` tiempo consumido por este proceso (es decir, `CPU` tiempo consumido por todos los hilos en el proceso). En Linux, este reloj no es estable.

`CLOCK_THREAD_CPUTIME_ID` (desde Linux 2.6.12)

: Este reloj mide `CPU` tiempo consumido por este hilo. En Linux, este reloj no es estable.

Linux también implementa instancias de reloj dinámicas como se describe a continuación.

### Relojes dinámicos

Además de los ID de reloj de estilo System-V de código duro descritos anteriormente, Linux también admite operaciones de reloj `POSIX` en ciertos dispositivos de carácter. Estos dispositivos se llaman relojes "dinámicos", y son compatibles desde Linux 2.6.39.

Utilizando las macros apropiadas, los descriptores de archivos abiertos pueden convertirse en ID de reloj y pasar a `clock_gettime()`, `clock_settime()`, y `clock_adjtime(2)`. El siguiente ejemplo muestra cómo convertir un descriptor de archivos en un ID de reloj dinámico.

```
#define CLOCKFD 3
#define FD_TO_CLOCKID(fd)   ((~(clockid_t) (fd) << 3) | CLOCKFD)
#define CLOCKID_TO_FD(clk)  ((unsigned int) ~((clk) >> 3))
struct timespec ts;
clockid_t clkid;
int fd;
fd = open("/dev/ptp0", O_RDWR);
clkid = FD_TO_CLOCKID(fd);
clock_gettime(clkid, &ts);
```

## Valor de retorno

`clock_gettime()`, `clock_settime()`, y `clock_getres()` volver 0 para el éxito. En caso de error, -1 es devuelto y `errno` se establece para indicar el error.

## Errores

`EACCES`

: `clock_settime()` no tiene permiso de escritura para el dispositivo dinámico `POSIX` reloj indicado.

`EFAULT`

: `tp` puntos fuera del espacio de dirección accesible.

`EINVAL`

: El `clockid` especificado es inválido por una de dos razones. O el valor positivo codificado de estilo System-V está fuera de rango, o el ID de reloj dinámico no se refiere a una instancia válida de un objeto de reloj.

`EINVAL`

: (`clock_settime()`): `tp.tv_sec` es negativo o `tp.tv_nsec` está fuera de la gama [0, 999,999,999].

`EINVAL`

: El `clockid` especificado en una llamada a `clock_settime()` no es un reloj fijo.

`EINVAL` (desde Linux 4.3)

: Una llamada a `clock_settime()` con `clockid` de `CLOCK_REALTIME` intentó fijar el tiempo a un valor inferior al valor actual del reloj `CLOCK_MONOTONIC`.

`ENODEV`

: El dispositivo de alta velocidad (como `USB` por ejemplo) representado por una dinámica `clk_id` ha desaparecido después de que se abrió su dispositivo de carácter.

`ENOTSUP`

: La operación no está respaldada por el dispositivo dinámico `POSIX` reloj especificado.

`EOVERFLOW`

: El tempo no encajaría en `time_t` Esto puede suceder si un ejecutable con 32-bito `time_t` se ejecuta en un 64-bit kernel cuando el tiempo es 2038-01-19 03:14:08 `UTC` o más tarde. Sin embargo, cuando el tiempo del sistema está fuera de `time_t` rango en otras situaciones, el comportamiento es indefinido.

`EPERM`

: `clock_settime()` no tiene permiso para fijar el reloj indicado.

## Atributos

Para una explicación de los términos utilizados en esta sección, véase `attributes(7)`.

|  |  |  |
| --- | --- | --- |
| `Interface` | `Attribute` | `Value` |
| `clock_getres` (), `clock_gettime` (), `clock_settime` () | Seguridad de los panes | MT-Safe |

## Versiones

`POSIX.1` especifica lo siguiente:

El establecimiento del valor del `CLOCK_REALTIME` reloj a través de `clock_settime()` no tendrá efecto en los hilos que están bloqueados esperando un servicio de tiempo relativo basado en este reloj, incluyendo la función `nanosleep()`; ni en la expiración de los temporizadores relativos basados en este reloj. Por consiguiente, estos servicios de tiempo expirarán cuando el intervalo relativo solicitado se elimine, independientemente del nuevo o antiguo valor del reloj.

Según `POSIX.1`-2001, un proceso con "premios apropiados" puede establecer los relojes `CLOCK_PROCESS_CPUTIME_ID` y `CLOCK_THREAD_CPUTIME_ID` utilizando `clock_settime()`. En Linux, estos relojes no son estables (es decir, ningún proceso tiene "premios apropiados").

### Diferencias de biblioteca/canal C

En algunas arquitecturas, se proporciona una implementación de `clock_gettime()` en la `vdso(7)`.

## Estándares

`POSIX.1`-2024.

## Historia

`POSIX.1`-1996, Linux 2.6.

En los sistemas `POSIX` en los que se encuentran disponibles estas funciones, el símbolo `_POSIX_TIMERS` se define en `<unistd.h>` a un valor mayor que 0. `POSIX.1`-2008 hace que estas funciones sean obligatorias.

Los símbolos `_POSIX_MONOTONIC_CLOCK`, `_POSIX_CPUTIME`, `_POSIX_THREAD_CPUTIME` indican que `CLOCK_MONOTONIC`, `CLOCK_PROCESS_CPUTIME_ID`, `CLOCK_THREAD_CPUTIME_ID` están disponibles. (Ver también `sysconf(3)`.)

`POSIX.1`-2024 hizo `CLOCK_MONOTONIC` obligatorio.

### Nota histórica para sistemas `SMP`

Antes de que Linux agregue el soporte del kernel para `CLOCK_PROCESS_CPUTIME_ID` y `CLOCK_THREAD_CPUTIME_ID`, glibc implementó estos relojes en muchas plataformas utilizando registros de temporizador de los CPUs (`TSC` en i386, AR.`ITC` en Itanium). Estos registros pueden diferir entre CPUs y como consecuencia estos relojes pueden devolver resultados falsos si un proceso se migra a otro `CPU`.

Si los CPU en un sistema `SMP` tienen diferentes fuentes de reloj, entonces no hay manera de mantener una correlación entre los registros de temporizador ya que cada `CPU` se ejecutará a una frecuencia ligeramente diferente. Si es así, entonces `clock_getcpuclockid(0)` devolverá `ENOENT` para significar esta condición. Los dos relojes serán útiles sólo si se puede asegurar que un proceso se queda en un determinado `CPU`.

Los procesadores en un sistema `SMP` no comienzan todo exactamente al mismo tiempo y por lo tanto los registros de temporizador se ejecutan normalmente en un offset. Algunas arquitecturas incluyen código que intenta limitar estos offsets en el arranque. Sin embargo, el código no puede garantizar afinar con precisión los offsets. glibc no contiene disposiciones para tratar estos offsets (a diferencia del kernel de Linux). Típicamente estos offsets son pequeños y por lo tanto los efectos pueden ser insignificantes.

Desde glibc 2.4, las funciones de envoltura para las llamadas al sistema descritas en esta página evitan los problemas mencionados empleando la implementación del kernel de `CLOCK_PROCESS_CPUTIME_ID` y `CLOCK_THREAD_CPUTIME_ID`, en sistemas que proporcionan tal implementación (es decir, Linux 2.6.12 y posterior).

## Ejemplos

El programa que aparece a continuación muestra el uso de `clock_gettime()` y `clock_getres()` con varios relojes. Este es un ejemplo de lo que podemos ver al ejecutar el programa:

```
$ ./clock_times x;
CLOCK_REALTIME : 1585985459.446 (18356 days +  7h 30m 59s)

     resolution:          0.000000001
CLOCK_TAI      : 1585985496.447 (18356 days +  7h 31m 36s)

     resolution:          0.000000001
CLOCK_MONOTONIC:      52395.722 (14h 33m 15s)

     resolution:          0.000000001
CLOCK_BOOTTIME :      72691.019 (20h 11m 31s)

     resolution:          0.000000001
```

### Código fuente del programa

```
/* clock_times.c

   Licensed under GNU General Public License v2 or later.
*/
#define _XOPEN_SOURCE 600
#include <stdbool.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <sys/types.h>
#include <time.h>
#define SECS_IN_DAY (24 * 60 * 60)
static void
displayClock(clockid_t clock, const char *name, bool showRes)
{

    long             days;

    struct timespec  ts;

    if (clock_gettime(clock, &ts) == -1) {

        perror("clock_gettime");

        exit(EXIT_FAILURE);

    }

    printf("%-15s: %10jd.%03ld (", name,

           (intmax_t) ts.tv_sec, ts.tv_nsec / 1000000);

    days = ts.tv_sec / SECS_IN_DAY;

    if (days > 0)

        printf("%ld days + ", days);

    printf("%2dh %2dm %2ds",

           (int) (ts.tv_sec % SECS_IN_DAY) / 3600,

           (int) (ts.tv_sec % 3600) / 60,

           (int) ts.tv_sec % 60);

    printf(")\n");

    if (clock_getres(clock, &ts) == -1) {

        perror("clock_getres");

        exit(EXIT_FAILURE);

    }

    if (showRes)

        printf("     resolution: %10jd.%09ld\n",

               (intmax_t) ts.tv_sec, ts.tv_nsec);
}
int
main(int argc, char *[])
{

    bool showRes = argc > 1;

    displayClock(CLOCK_REALTIME, "CLOCK_REALTIME", showRes);
#ifdef CLOCK_TAI

    displayClock(CLOCK_TAI, "CLOCK_TAI", showRes);
#endif

    displayClock(CLOCK_MONOTONIC, "CLOCK_MONOTONIC", showRes);
#ifdef CLOCK_BOOTTIME

    displayClock(CLOCK_BOOTTIME, "CLOCK_BOOTTIME", showRes);
#endif

    exit(EXIT_SUCCESS);
}
```

## Véase también

`date(1)`, `gettimeofday(2)`, `settimeofday(2)`, `time(2)`, `adjtime(3)`, `clock_getcpuclockid(3)`, `ctime(3)`, `ftime(3)`, `pthread_getcpuclockid(3)`, `sysconf(3)`, `timespec(3)`, `time(7)`, `time_namespaces(7)`, `vdso(7)`, `hwclock(8)`

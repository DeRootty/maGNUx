# clock_getres(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/clock_getres.2) · [Fuentes](../fuentes-man-pages.md)

**Cotejo directo por el asistente el 20-12-2026.** Traducción automática inicial del 17-12-2026. [Informe del lote](auditoria-semantica/cotejo-directo-049.md). Quedan pendientes la revisión humana y la validación en Linux 6.18.66. Pueden persistir errores. Para decisiones de autorización o ABI debe consultarse el original.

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

Macros de prueba de características que exige glibc (véase `feature_test_macros(7)`).

El requisito es común a `clock_getres()`, `clock_gettime()` y `clock_settime()`.

```


    _POSIX_C_SOURCE >= 199309L
```

## Descripción

`clock_getres()` determina la resolución (precisión) del reloj identificado por `clockid`. Si `res` es distinto de `NULL`, la guarda en la estructura `struct timespec` a la que apunta `res`. La resolución depende de la implementación y un proceso individual no puede configurarla. Si el valor temporal al que apunta el argumento `tp` de `clock_settime()` no es múltiplo de la resolución `res`, se trunca a un múltiplo de ella.

`clock_gettime()` obtiene la hora del reloj indicado por `clockid` y `clock_settime()` la establece. Los argumentos `res` y `tp` hacen referencia a estructuras `timespec(3)`.

`clockid` identifica el reloj sobre el que se desea actuar. Un reloj puede ser común a todo el sistema y visible para todos los procesos, o propio de un proceso si solo mide el tiempo dentro de él.

Todas las implementaciones admiten el reloj de tiempo real del sistema, `CLOCK_REALTIME`. Su valor representa los segundos y nanosegundos transcurridos desde el origen de la escala temporal (*Epoch*). Cambiar la hora de este reloj afecta a los temporizadores fijados para un instante absoluto, pero deja intactos los que miden un intervalo relativo.

Se pueden implementar otros relojes. No se especifica cómo interpretar sus valores temporales ni qué efecto tienen sobre los temporizadores.

Las versiones suficientemente recientes de glibc y del núcleo Linux admiten los relojes siguientes.

**`CLOCK_REALTIME`**

Reloj ajustable de todo el sistema que mide la hora civil. Para ponerlo en hora se necesitan los privilegios adecuados. Le afectan tanto los saltos en la hora del sistema (por ejemplo, un cambio manual del administrador) como los ajustes de frecuencia que realizan NTP y aplicaciones similares mediante `adjtime(3)`, `adjtimex(2)`, `clock_adjtime(2)` y `ntp_adjtime(3)`.

Normalmente cuenta los segundos transcurridos desde el 1970-01-01 a las 00:00:00 del tiempo universal coordinado (UTC) sin contar los segundos intercalares. En torno a un segundo intercalar, NTP suele ajustarlo para mantenerlo aproximadamente sincronizado con UTC.

**`CLOCK_REALTIME_ALARM`** (desde Linux 3.0, específico de Linux)

Se asemeja a `CLOCK_REALTIME`, pero solo se puede ajustar indirectamente al ajustar `CLOCK_REALTIME` y se comporta de forma distinta si el sistema está suspendido. Véase `timer_create(2)`.

**`CLOCK_REALTIME_COARSE`** (desde Linux 2.6.32, específico de Linux)

Versión más rápida y menos precisa de `CLOCK_REALTIME`. Solo se puede ajustar indirectamente al ajustar `CLOCK_REALTIME`. Es útil cuando se necesitan marcas de tiempo con mucha rapidez y basta una resolución más baja. Requiere soporte específico de la arquitectura y probablemente también que la arquitectura admita este indicador en la `vdso(7)`.

**`CLOCK_TAI`** (desde Linux 3.10, específico de Linux)

Reloj de todo el sistema derivado de la hora civil que cuenta los segundos intercalares. No experimenta los ajustes que sufre `CLOCK_REALTIME` al insertar un segundo intercalar. Cuenta los segundos desde el 1970-01-01 a las 00:00 TAI (1969-12-31 a las 23:59:50 UTC). Su origen se sitúa, por tanto, diez segundos antes que el de `CLOCK_REALTIME`. Su implementación requiere la ayuda de NTP. Si esta falta, se comporta como `CLOCK_REALTIME`.

Para las marcas de tiempo anteriores a 1972, la relación con `CLOCK_REALTIME` solo es aproximada porque el régimen de segundos intercalares se introdujo el 1972-01-01. Ante la previsión de suprimir los segundos intercalares, la página estima que, durante muchos años, su valor probablemente superará al de `CLOCK_REALTIME` en exactamente 37 segundos. Después, es probable que se ajuste el desfase mediante otro mecanismo aún sin especificar. Este reloj solo se puede ajustar indirectamente al ajustar `CLOCK_REALTIME`.

La sigla TAI procede del francés *temps atomique international*, tiempo atómico internacional.

**`CLOCK_MONOTONIC`**

Reloj de todo el sistema que no se puede poner en hora. Mide el tiempo monotónico transcurrido desde lo que POSIX denomina «un instante no especificado del pasado». En Linux indica los segundos de funcionamiento del sistema desde el arranque.

Los saltos en la hora del sistema, como un cambio manual del administrador, no afectan a `CLOCK_MONOTONIC`. Los ajustes de frecuencia sí le afectan. Excluye el tiempo durante el que el sistema permanece suspendido. Todas las variantes de `CLOCK_MONOTONIC` garantizan que el tiempo devuelto por llamadas consecutivas nunca retrocede. Según la arquitectura, dos llamadas sucesivas pueden devolver **el mismo valor**.

**`CLOCK_MONOTONIC_COARSE`** (desde Linux 2.6.32, específico de Linux)

Versión más rápida y menos precisa de `CLOCK_MONOTONIC`. Es útil cuando se necesitan marcas de tiempo con mucha rapidez y basta una resolución más baja. Requiere soporte específico de la arquitectura y probablemente también que la arquitectura admita este indicador en la `vdso(7)`.

**`CLOCK_MONOTONIC_RAW`** (desde Linux 2.6.28, específico de Linux)

Similar a `CLOCK_MONOTONIC`, pero da acceso al tiempo que mide directamente el hardware, sin ajustes de frecuencia. Excluye el tiempo de suspensión del sistema.

**`CLOCK_BOOTTIME`** (desde Linux 2.6.39, específico de Linux)

Reloj de todo el sistema que no se puede poner en hora. Es idéntico a `CLOCK_MONOTONIC` salvo que incluye el tiempo de suspensión. Las aplicaciones disponen así de un reloj monotónico que tiene en cuenta las suspensiones y evita las complicaciones de `CLOCK_REALTIME`, que puede presentar discontinuidades si se cambia la hora con `settimeofday(2)` o una operación similar.

**`CLOCK_BOOTTIME_ALARM`** (desde Linux 3.0, específico de Linux)

Como `CLOCK_BOOTTIME`, pero se comporta de forma distinta si el sistema está suspendido. Véase `timer_create(2)`.

**`CLOCK_PROCESS_CPUTIME_ID`** (desde Linux 2.6.12)

Mide el tiempo de CPU consumido por el proceso, es decir, por todos sus hilos en conjunto. En Linux no se puede modificar el valor de este reloj.

**`CLOCK_THREAD_CPUTIME_ID`** (desde Linux 2.6.12)

Mide el tiempo de CPU consumido por el hilo que realiza la llamada. En Linux no se puede modificar el valor de este reloj.

Linux también implementa las instancias de reloj dinámicas que se describen a continuación.

### Relojes dinámicos

Además de los identificadores de reloj fijos al estilo de System V descritos anteriormente, Linux admite operaciones de reloj POSIX sobre ciertos dispositivos de caracteres. Estos dispositivos se denominan relojes «dinámicos» y se admiten desde Linux 2.6.39.

Con las macros adecuadas se pueden convertir descriptores de archivo abiertos en identificadores de reloj y pasarlos a `clock_gettime()`, `clock_settime()` y `clock_adjtime(2)`. El ejemplo muestra la conversión de un descriptor en un identificador de reloj dinámico.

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

`clock_gettime()`, `clock_settime()` y `clock_getres()` devuelven 0 en caso de éxito. En caso de error devuelven `-1` y asignan a `errno` el valor que indica la causa.

## Errores

| Error | Causa |
|---|---|
| `EACCES` | `clock_settime()` carece de permiso de escritura sobre el dispositivo de reloj POSIX dinámico indicado. |
| `EFAULT` | `tp` apunta fuera del espacio de direcciones accesible. |
| `EINVAL` | El `clockid` indicado no es válido. El valor positivo fijo al estilo de System V está fuera de rango o el identificador de reloj dinámico no hace referencia a una instancia válida de un objeto de reloj. |
| `EINVAL` | En `clock_settime()`, `tp.tv_sec` es negativo o `tp.tv_nsec` queda fuera del intervalo cerrado de 0 a 999 999 999. |
| `EINVAL` | El `clockid` pasado a `clock_settime()` identifica un reloj cuyo valor no se puede modificar. |
| `EINVAL` (desde Linux 4.3) | Una llamada a `clock_settime()` con `clockid` igual a `CLOCK_REALTIME` intentó fijar una hora inferior al valor actual de `CLOCK_MONOTONIC`. |
| `ENODEV` | El dispositivo que admite conexión en caliente (por ejemplo, USB) identificado por un `clk_id` dinámico desapareció después de abrirse su dispositivo de caracteres. |
| `ENOTSUP` | El dispositivo de reloj POSIX dinámico indicado no admite la operación. |
| `EOVERFLOW` | La marca de tiempo no cabe en el intervalo representable por `time_t`. Puede ocurrir con un ejecutable que emplea un `time_t` de 32 bits sobre un núcleo de 64 bits a partir del 2038-01-19 a las 03:14:08 UTC, inclusive. En otras situaciones en que la hora del sistema quede fuera del intervalo de `time_t`, el comportamiento es indefinido. |
| `EPERM` | `clock_settime()` carece de permiso para ajustar el reloj indicado. |

## Atributos

Los términos de esta sección se explican en `attributes(7)`.

| Interfaz | Atributo | Valor |
|---|---|---|
| `clock_getres()`, `clock_gettime()`, `clock_settime()` | Seguridad entre hilos | `MT-Safe` |

## Versiones

POSIX.1 establece que ajustar `CLOCK_REALTIME` mediante `clock_settime()` no debe afectar a los hilos bloqueados en espera de un servicio de tiempo relativo basado en ese reloj, incluida la función `nanosleep()`, ni al vencimiento de los temporizadores relativos basados en él. Estos servicios deben vencer al transcurrir el intervalo relativo solicitado, con independencia de los valores anterior y nuevo del reloj.

Según POSIX.1-2001, un proceso con los «privilegios adecuados» puede ajustar `CLOCK_PROCESS_CPUTIME_ID` y `CLOCK_THREAD_CPUTIME_ID` mediante `clock_settime()`. En Linux ninguno de estos relojes admite ese ajuste, de modo que ningún proceso dispone de tales «privilegios adecuados».

### Diferencias entre la biblioteca de C y el núcleo

En algunas arquitecturas, la `vdso(7)` proporciona una implementación de `clock_gettime()`.

## Estándares

POSIX.1-2024.

## Historia

POSIX.1-1996, Linux 2.6.

En los sistemas POSIX que ofrecen estas funciones, `<unistd.h>` define el símbolo `_POSIX_TIMERS` con un valor mayor que 0. POSIX.1-2008 hizo obligatorias estas funciones.

Los símbolos `_POSIX_MONOTONIC_CLOCK`, `_POSIX_CPUTIME` y `_POSIX_THREAD_CPUTIME` indican la disponibilidad de `CLOCK_MONOTONIC`, `CLOCK_PROCESS_CPUTIME_ID` y `CLOCK_THREAD_CPUTIME_ID`, respectivamente. Véase también `sysconf(3)`.

POSIX.1-2024 hizo obligatorio `CLOCK_MONOTONIC`.

### Nota histórica sobre los sistemas SMP

Antes de que el núcleo Linux incorporara `CLOCK_PROCESS_CPUTIME_ID` y `CLOCK_THREAD_CPUTIME_ID`, glibc implementaba estos relojes en muchas plataformas mediante registros de temporización de las CPU (TSC en i386 y AR.ITC en Itanium). Los registros pueden diferir entre CPU, por lo que estos relojes pueden devolver resultados erróneos si el proceso migra a otra CPU.

Si las CPU de un sistema SMP tienen fuentes de reloj distintas, cada una funciona a una frecuencia ligeramente diferente y resulta imposible mantener una correlación entre los registros de temporización. En ese caso, `clock_getcpuclockid(0)` devuelve `ENOENT` para indicar esta circunstancia. Ambos relojes solo serán útiles si se puede garantizar que el proceso permanezca en una CPU determinada.

Los procesadores de un sistema SMP no arrancan todos exactamente al mismo tiempo, por lo que suele haber un desfase entre sus registros de temporización. Algunas arquitecturas incluyen código que intenta limitar estos desfases durante el arranque, aunque no puede garantizar un ajuste preciso. El núcleo Linux cuenta con mecanismos para tratar estos desfases de los que glibc carece. Por lo general son pequeños y sus efectos pueden ser insignificantes en la mayoría de los casos.

Desde glibc 2.4, las funciones envoltorio de las llamadas al sistema descritas en esta página evitan estos problemas utilizando las implementaciones de `CLOCK_PROCESS_CPUTIME_ID` y `CLOCK_THREAD_CPUTIME_ID` del núcleo en los sistemas que las proporcionan (Linux 2.6.12 y posteriores).

## Ejemplos

El programa siguiente muestra el uso de `clock_gettime()` y `clock_getres()` con varios relojes. Una ejecución podría producir esta salida.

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

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->

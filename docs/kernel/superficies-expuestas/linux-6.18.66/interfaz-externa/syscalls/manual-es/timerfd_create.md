# timerfd_create(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/timerfd_create.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2008, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [GPL-2.0-or-later](licencias/GPL-2.0-or-later.txt)

Fuente exacta: `man/man2/timerfd_create.2`; SHA-256 `585e8b842ff9ba52317d97e0b49a4f05ae6bcc649a6541ac871fd983c5ee0522`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 12; segmentos con conservación literal por fragmentos: 2.

## Nombre

`timerfd_create, timerfd_settime, timerfd_gettime` - temporizadores que notifican a través de descriptores de archivos

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <sys/timerfd.h>
```

```
int timerfd_create(int clockid, int flags);
```

```
int timerfd_settime(int fd, int flags,
                    const struct itimerspec *new_value,
                    struct itimerspec *_Nullable old_value);
int timerfd_gettime(int fd, struct itimerspec *curr_value);
```

## Descripción

Estas llamadas al sistema crean y operan en un temporizador que entrega notificaciones de vencimiento del temporizador a través de un descriptor de archivos. Proporcionan una alternativa al uso de `setitimer(2)` o `timer_create(2)`, con la ventaja de que el descriptor de archivos puede ser monitoreado por `select(2)`, `poll(2)`, y `epoll(7)`.

El uso de estas tres llamadas de sistema es análogo al uso de `timer_create(2)`, `timer_settime(2)`, y `timer_gettime(2)`. (No hay análogo de `timer_getoverrun(2)`, ya que esa funcionalidad es proporcionada por `read(2)`, como se describe a continuación.)

### `timerfd_create`()

`timerfd_create()` crea un nuevo objeto timer, y devuelve un descriptor de archivos que se refiere a ese temporizador. El argumento `clockid` especifica el reloj que se utiliza para marcar el progreso del temporizador, y debe ser uno de los siguientes:

`CLOCK_REALTIME`

: Un reloj de tiempo real para todo el sistema.

`CLOCK_MONOTONIC`

: Un reloj monotonicamente inestable que mide tiempo desde algún punto no especificado en el pasado que no cambia después de la puesta en marcha del sistema.

`CLOCK_BOOTTIME` (Desde Linux 3.15)

: Como `CLOCK_MONOTONIC`, este es un reloj monotonicamente creciente. Sin embargo, mientras que el reloj `CLOCK_MONOTONIC` no mide el tiempo mientras un sistema se suspende, el `CLOCK_BOOTTIME` reloj incluye el tiempo durante el cual se suspende el sistema. Esto es útil para aplicaciones que necesitan ser de suspensión-aware. `CLOCK_REALTIME` no es adecuado para tales aplicaciones, ya que ese reloj se ve afectado por cambios discontinuos al reloj del sistema.

`CLOCK_REALTIME_ALARM` (desde Linux 3.11)

: Este reloj es como `CLOCK_REALTIME`, pero despertará el sistema si está suspendido. El callador debe tener la capacidad `CAP_WAKE_ALARM` para establecer un temporizador contra este reloj.

`CLOCK_BOOTTIME_ALARM` (desde Linux 3.11)

: Este reloj es como `CLOCK_BOOTTIME`, pero despertará el sistema si está suspendido. El callador debe tener la capacidad `CAP_WAKE_ALARM` para establecer un temporizador contra este reloj.

Vea `clock_getres(2)` para más detalles sobre los relojes anteriores.

El valor actual de cada uno de estos relojes se puede recuperar utilizando `clock_gettime(2)`.

Empezando con Linux 2.6.27, los siguientes valores pueden ser combinado mediante OR bit a bit en `flags` para cambiar el comportamiento de `timerfd_create()`:

`TFD_NONBLOCK`

: Establecer el indicador de estado de archivo `O_NONBLOCK` en la descripción de archivo abierta (ver `open(2)`) a la que se refiere el nuevo descriptor de archivo. Usar esta indicador guarda llamadas adicionales a `fcntl(2)` para lograr el mismo resultado.

`TFD_CLOEXEC`

: Establece el indicador de acceso cercano a la página web (`FD_CLOEXEC`) en el nuevo descriptor de archivos. Vea la descripción de el indicador `O_CLOEXEC` en `open(2)` por razones de por qué puede ser útil.

En versiones de Linux hasta 2.6.26, `flags` debe ser especificado como cero.

### `timerfd_settime`()

`timerfd_settime()`armas (armas) o desarmas (stops) el temporizador a que se refiere el descriptor de fichero `fd`.

El argumento `new_value` especifica la caducidad inicial y el intervalo para el temporizador. La estructura `itimerspec` utilizada para este argumento se describe en `itimerspec(3type)`.

`new_value.it_value` especifica la caducidad inicial del temporizador, en segundos y nanosegundos. Configurar el campo de `new_value.it_value` a un valor no cero arma el temporizador. Configurar ambos campos de `new_value.it_value` a cero desarma el temporizador.

La configuración de uno o ambos campos de `new_value.it_interval` a valores no cero especifica el período, en segundos y nanosegundos, para las expiraciones de temporizador repetidas después de la caducidad inicial. Si ambos campos de `new_value.it_interval` son cero, el temporizador expira una vez, en el tiempo especificado por `new_value.it_value`.

Por defecto, el tiempo inicial de caducidad especificado en `new_value` se interpreta en relación con el tiempo actual en el reloj del temporizador en el momento de la llamada (es decir, `new_value.it_value` especifica un tiempo relativo al valor actual del reloj especificado por `clockid`). Se puede seleccionar un tiempo de salida absoluto a través del argumento `flags`.

El argumento `flags` es una máscara de bits que puede incluir los siguientes valores:

`TFD_TIMER_ABSTIME`

: Interpretar `new_value.it_value` como valor absoluto en el reloj del temporizador. El temporizador expirará cuando el valor del reloj del temporizador alcance el valor especificado en `new_value.it_value`.

`TFD_TIMER_CANCEL_ON_SET`

: Si esta indicador se especifica junto con `TFD_TIMER_ABSTIME` y el reloj para este temporizador es `CLOCK_REALTIME` o `CLOCK_REALTIME_ALARM`, entonces marque este temporizador como cancelable si el reloj en tiempo real sufre un cambio discontinuous (`settimeofday(2)`, `clock_settime(2)`, o similar). Cuando tales cambios ocurren, un `read(2)` actual o futuro del descriptor de archivos fallará con el error `ECANCELED`.

Si el argumento `old_value` no es `NULL`, entonces la estructura `itimerspec` que apunta a se utiliza para devolver el ajuste del temporizador que estaba vigente en el momento de la llamada; vea la descripción de `timerfd_gettime()`s siguientes.

### `timerfd_gettime`()

`timerfd_gettime()` devuelve, en `curr_value`, una estructura `itimerspec` que contiene el ajuste actual del temporizador a que se refiere el descriptor de fichero `fd`.

El campo `it_value` devuelve la cantidad de tiempo hasta que el temporizador expirará. Si ambos campos de esta estructura son cero, entonces el temporizador está actualmente desarmado. Este campo siempre contiene un valor relativo, independientemente de si el indicador `TFD_TIMER_ABSTIME` fue especificada al establecer el temporizador.

El campo `it_interval` devuelve el intervalo del temporizador. Si ambos campos de esta estructura son cero, entonces el temporizador se establece para expirar una vez, en el momento especificado por `curr_value.it_value`.

### Operando en un descriptor de archivo timer

El descriptor de archivos devuelto por `timerfd_create()` soporta las siguientes operaciones adicionales:

`read(2)`

: Si el temporizador ya ha expirado una o más veces desde que sus ajustes fueron modificados por última vez utilizando `timerfd_settime()`, o desde el último éxito `read(2)`, entonces el búfer dado a `read(2)` devuelve un integer no firmado 8-byte (`uint64_t`) conteniendo el número de vencimientos que han ocurrido. (El valor de retorno está en orden de byte host—es decir, el orden de byte nativo para los números en host.

: Si no se han producido caducidad de temporizador en el momento de la `read(2)`, la llamada se bloquea hasta la siguiente expiración del temporizador, o falla con el error `EAGAIN` si el descriptor de fichero se ha hecho sin bloqueo (a través del uso de la operación `fcntl(2)` `F_SETFL` para establecer el indicador `O_NONBLOCK`).

: A `read(2)` falla con el error `EINVAL` si el tamaño del búfer suministrado es menor que 8 bytes.

: Si el reloj asociado es `CLOCK_REALTIME` o `CLOCK_REALTIME_ALARM`, el temporizador es absoluto (`TFD_TIMER_ABSTIME`), y el indicador `TFD_TIMER_CANCEL_ON_SET` fue especificada al llamar `timerfd_settime()`, entonces `read(2)` falla con el error `ECANCELED` si el reloj en tiempo real sufre un cambio discontinua. (Esto permite que la aplicación de lectura descubra tales cambios discontinuous al reloj.)

: Si el reloj asociado es `CLOCK_REALTIME` o `CLOCK_REALTIME_ALARM`, el temporizador es absoluto (`TFD_TIMER_ABSTIME`), y el indicador `TFD_TIMER_CANCEL_ON_SET` no se especifica cuando se llama `timerfd_settime()`, entonces un cambio negativo discontinua al reloj (por ejemplo, `clock_settime(2)`) puede causar `read(2)` para desbloquear, pero devolver un valor 0 (es decir, no hay bytes leído), si el cambio de reloj ocurre después de que el tiempo expira, pero antes de que el `read(2)` en el descriptor de archivos.

`poll(2)`

`select(2)`

(y similar)

: El descriptor de archivos es legible (el argumento `select(2)` `readfds`; el indicador `poll(2)` `POLLIN`) si se han producido una o más vencimientos de temporizador.

: El descriptor de archivos también admite las otras API de multixing descriptor de archivos: `pselect(2)`, `ppoll(2)`, y `epoll(7)`.

`ioctl(2)`

: Se admite el siguiente comando timerfd-specific:

`TFD_IOC_SET_TICKS` (desde Linux 3.17)

: Ajuste el número de vencimientos del temporizador que han ocurrido. El argumento es un puntero a un no cero 8- Byte Integer (inteligente)`uint64_t`*) conteniendo el nuevo número de vencimientos. Una vez que se establece el número, cualquier camarero del temporizador se despierta. El único propósito de este comando es restaurar las vencimientos con el propósito de punto de control/restore. Esta operación está disponible sólo si el núcleo fue configurado con el `CONFIG_CHECKPOINT_RESTORE` Opción.

`close(2)`

: Cuando el descriptor de archivo ya no es necesario, debe cerrarse. Cuando todos los descriptores de archivos asociados con el mismo objeto timer han sido cerrados, el temporizador se desarma y sus recursos son liberados por el núcleo.

### `fork(2)` semantics

Después de `fork(2)`, el niño hereda una copia del descriptor de archivos creado por `timerfd_create()`. El descriptor de archivo se refiere al mismo objeto timer subyacente como el descriptor de archivo correspondiente en el padre, y `read(2)`s en el niño devolverá información sobre las vencimientos del cronómetro.

### `execve(2)` semantics

Un descriptor de archivos creado por `timerfd_create()` se conserva a través de `execve(2)`, y continúa generando expiraciones de temporizador si el temporizador estaba armado.

## Valor de retorno

En caso de éxito, `timerfd_create()` devuelve un nuevo descriptor de archivos. En caso de error, -1 es devuelto y `errno` se establece para indicar el error.

`timerfd_settime()` y `timerfd_gettime()` volver 0 en el éxito; en el error vuelven -1, y se ponen `errno` para indicar el error.

## Errores

`timerfd_create()` puede fallar con los siguientes errores:

`EINVAL`

: El `clockid` no es válido.

`EINVAL`

: `flags` es inválido; o, en Linux 2.6.26 o antes, `flags` es no cero.

`EMFILE`

: Se ha alcanzado el límite de procesamiento por número de descriptores de archivos abiertos.

`ENFILE`

: Se ha alcanzado el límite de todo el sistema en el número total de archivos abiertos.

`ENODEV`

: No podía montar (interno) dispositivo anónimo de inodo.

`ENOMEM`

: No había memoria del núcleo insuficiente para crear el temporizador.

`EPERM`

: `clockid` era `CLOCK_REALTIME_ALARM` o `CLOCK_BOOTTIME_ALARM` pero el callador no tenía la capacidad `CAP_WAKE_ALARM`.

`timerfd_settime()` y `timerfd_gettime()` pueden fallar con los siguientes errores:

`EBADF`

: `fd` no es un descriptor de archivos válido.

`EFAULT`

: `new_value`, `old_value`, o `curr_value` no es un puntero válido.

`EINVAL`

: `fd` no es un descriptor de archivo timerfd válido.

`timerfd_settime()` también puede fallar con los siguientes errores:

`ECANCELED`

: Vea `NOTES`.

`EINVAL`

: `new_value` no es debidamente inicializado (uno de los `tv_nsec`s cae fuera del rango cero a 999,999,999).

`EINVAL`

: `flags` es inválido.

## Estándares

Linux.

## Historia

Linux 2.6.25, glibc 2.8.

## Notas

Suponga el siguiente escenario para `CLOCK_REALTIME` o `CLOCK_REALTIME_ALARM` timer que fue creado con `timerfd_create()`:

(1)

: El temporizador ha sido iniciado (`timerfd_settime()`) con los indicadores `TFD_TIMER_ABSTIME` y `TFD_TIMER_CANCEL_ON_SET`;

(2)

: Posteriormente se realiza un cambio discontinua (por ejemplo, `settimeofday(2)`) al reloj `CLOCK_REALTIME`; y

(3)

: el callador una vez más llama a `timerfd_settime()` para reorganizar el temporizador (sin hacer primero un `read(2)` en el descriptor de archivos).

En este caso se producen los siguientes:

•

: El `timerfd_settime()` devuelve -1 con `errno` configurado a `ECANCELED`. (Esto permite al callador saber que el temporizador anterior fue afectado por un cambio discontinua al reloj.)

•

: El temporizador se reorganiza con éxito con la configuración proporcionada en la segunda `timerfd_settime()` llamada. (Esto fue probablemente un accidente de implementación, pero no será fijado ahora, en caso de que haya aplicaciones que dependen de este comportamiento.)

## Fallos

Actualmente, `timerfd_create()` admite menos tipos de ID de reloj que `timer_create(2)`.

## Ejemplos

El siguiente programa crea un temporizador y luego monitorea su progreso. El programa acepta hasta tres argumentos de línea de comandos. El primer argumento especifica el número de segundos para la caducidad inicial del temporizador. El segundo argumento especifica el intervalo para el temporizador, en segundos. El tercer argumento especifica el número de veces que el programa debe permitir que el temporizador caduque antes de terminar. Los argumentos segundo y tercero de línea de comando son opcionales.

La siguiente sesión de shell demuestra el uso del programa:

```
$ a.out 3 1 100
0.000:	timer started
3.000:	read: 1; total=1
4.000:	read: 1; total=2
^Z                  # type control-Z to suspend the program
[1]+  Stopped                 ./timerfd3_demo 3 1 100
$ fg                # Resume execution after a few seconds
a.out 3 1 100
9.660:	read: 5; total=7
10.000:	read: 1; total=8
11.000:	read: 1; total=9
^C                  # type control-C to suspend the program
```

### Código fuente del programa

```
#include <err.h>
#include <inttypes.h>
#include <stdio.h>
#include <stdlib.h>
#include <sys/timerfd.h>
#include <sys/types.h>
#include <time.h>
#include <unistd.h>
static void
print_elapsed_time(void)
{

    int                     secs, nsecs;

    static int              first_call = 1;

    struct timespec         curr;

    static struct timespec  start;

    if (first_call) {

        first_call = 0;

        if (clock_gettime(CLOCK_MONOTONIC, &start) == -1)

            err(EXIT_FAILURE, "clock_gettime");

    }

    if (clock_gettime(CLOCK_MONOTONIC, &curr) == -1)

        err(EXIT_FAILURE, "clock_gettime");

    secs = curr.tv_sec - start.tv_sec;

    nsecs = curr.tv_nsec - start.tv_nsec;

    if (nsecs < 0) {

        secs--;

        nsecs += 1000000000;

    }

    printf("%d.%03d:\t", secs, (nsecs + 500000) / 1000000);
}
int
main(int argc, char *argv[])
{

    int                fd;

    ssize_t            s;

    uint64_t           expir, tot_expir, max_expir;

    struct timespec    now;

    struct itimerspec  new_value;

    if (argc != 2 && argc != 4) {

        fprintf(stderr, "%s init-secs [interval-secs max-num-expir]\n",

                argv[0]);

        exit(EXIT_FAILURE);

    }

    if (clock_gettime(CLOCK_REALTIME, &now) == -1)

        err(EXIT_FAILURE, "clock_gettime");

    /* Create a CLOCK_REALTIME absolute timer with initial

       expiration and interval as specified in command line.  */

    new_value.it_value.tv_sec = now.tv_sec + atoi(argv[1]);

    new_value.it_value.tv_nsec = now.tv_nsec;

    if (argc == 2) {

        new_value.it_interval.tv_sec = 0;

        max_expir = 1;

    } else {

        new_value.it_interval.tv_sec = atoi(argv[2]);

        max_expir = atoi(argv[3]);

    }

    new_value.it_interval.tv_nsec = 0;

    fd = timerfd_create(CLOCK_REALTIME, 0);

    if (fd == -1)

        err(EXIT_FAILURE, "timerfd_create");

    if (timerfd_settime(fd, TFD_TIMER_ABSTIME, &new_value, NULL) == -1)

        err(EXIT_FAILURE, "timerfd_settime");

    print_elapsed_time();

    printf("timer started\n");

    for (tot_expir = 0; tot_expir < max_expir;) {

        s = read(fd, &expir, sizeof(uint64_t));

        if (s != sizeof(uint64_t))

            err(EXIT_FAILURE, "read");

        tot_expir += expir;

        print_elapsed_time();

        printf("read: %w64u; total=%w64u\n", expir, tot_expir);

    }

    exit(EXIT_SUCCESS);
}
```

## Véase también

`eventfd(2)`, `poll(2)`, `read(2)`, `select(2)`, `setitimer(2)`, `signalfd(2)`, `timer_create(2)`, `timer_gettime(2)`, `timer_settime(2)`, `timespec(3)`, `epoll(7)`, `time(7)`

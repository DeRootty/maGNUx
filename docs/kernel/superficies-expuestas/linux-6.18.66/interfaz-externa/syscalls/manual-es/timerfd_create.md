# timerfd_create(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/timerfd_create.2) · [Fuentes](../fuentes-man-pages.md)

**Cotejo directo completo por asistente, 22-12-2026 (CD-20261222-103). Revisión semántica humana pendiente.** Traducción inicial automática del 17-12-2026; cotejada y rectificada frente al original roff, conservando los bloques literales. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original. [Registro del cotejo](auditoria-semantica/cotejo-directo-103.md).

Autoría: Copyright 2008, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [GPL-2.0-or-later](licencias/GPL-2.0-or-later.txt)

Fuente exacta: `man/man2/timerfd_create.2`; SHA-256 `585e8b842ff9ba52317d97e0b49a4f05ae6bcc649a6541ac871fd983c5ee0522`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 12; segmentos con conservación literal por fragmentos: 2.

## Nombre

`timerfd_create, timerfd_settime, timerfd_gettime` — temporizadores que notifican mediante descriptores de archivo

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

Estas llamadas al sistema crean y operan sobre un temporizador que proporciona notificaciones de vencimiento mediante un descriptor de archivo. Constituyen una alternativa a `setitimer(2)` o `timer_create(2)`, con la ventaja de que el descriptor de archivo puede supervisarse mediante `select(2)`, `poll(2)` y `epoll(7)`.

El uso de estas tres llamadas al sistema es análogo al de `timer_create(2)`, `timer_settime(2)` y `timer_gettime(2)`. (No hay un equivalente de `timer_getoverrun(2)`, puesto que esa funcionalidad la proporciona `read(2)`, como se describe más adelante).

### `timerfd_create()`

`timerfd_create()` crea un nuevo objeto temporizador y devuelve un descriptor de archivo que hace referencia a él. El argumento `clockid` especifica el reloj que se utiliza para medir el avance del temporizador y debe ser uno de los siguientes:

`CLOCK_REALTIME`

: Reloj de tiempo real de todo el sistema que puede ajustarse.

`CLOCK_MONOTONIC`

: Reloj no ajustable y monótonamente creciente que mide el tiempo desde algún punto no especificado del pasado, que no cambia tras el arranque del sistema.

`CLOCK_BOOTTIME` (desde Linux 3.15)

: Al igual que `CLOCK_MONOTONIC`, es un reloj monótonamente creciente. Sin embargo, mientras que `CLOCK_MONOTONIC` no mide el tiempo durante el cual el sistema está suspendido, `CLOCK_BOOTTIME` sí lo incluye. Esto es útil para las aplicaciones que necesitan tener en cuenta la suspensión. `CLOCK_REALTIME` no es adecuado para tales aplicaciones, puesto que le afectan los cambios discontinuos del reloj del sistema.

`CLOCK_REALTIME_ALARM` (desde Linux 3.11)

: Este reloj es como `CLOCK_REALTIME`, pero despertará al sistema si está suspendido. El llamante debe poseer la capacidad `CAP_WAKE_ALARM` para configurar un temporizador basado en este reloj.

`CLOCK_BOOTTIME_ALARM` (desde Linux 3.11)

: Este reloj es como `CLOCK_BOOTTIME`, pero despertará al sistema si está suspendido. El llamante debe poseer la capacidad `CAP_WAKE_ALARM` para configurar un temporizador basado en este reloj.

Véase `clock_getres(2)` para más detalles sobre estos relojes.

El valor actual de cada uno de estos relojes puede obtenerse mediante `clock_gettime(2)`.

A partir de Linux 2.6.27, los siguientes valores pueden combinarse mediante OR bit a bit en `flags` para modificar el comportamiento de `timerfd_create()`:

`TFD_NONBLOCK`

: Activa el indicador de estado de archivo `O_NONBLOCK` en la descripción de archivo abierta (véase `open(2)`) a la que hace referencia el nuevo descriptor de archivo. Usar este indicador evita llamadas adicionales a `fcntl(2)` para obtener el mismo resultado.

`TFD_CLOEXEC`

: Activa el indicador de cierre al ejecutar (`FD_CLOEXEC`) en el nuevo descriptor de archivo. Véase la descripción del indicador `O_CLOEXEC` en `open(2)` para conocer las razones por las que puede resultar útil.

En las versiones de Linux hasta la 2.6.26 inclusive, debe especificarse cero en `flags`.

### `timerfd_settime()`

`timerfd_settime()` arma (inicia) o desarma (detiene) el temporizador al que hace referencia el descriptor de archivo `fd`.

El argumento `new_value` especifica el vencimiento inicial y el intervalo del temporizador. La estructura `itimerspec` utilizada para este argumento se describe en `itimerspec(3type)`.

`new_value.it_value` especifica el vencimiento inicial del temporizador, en segundos y nanosegundos. Establecer cualquiera de los dos campos de `new_value.it_value` a un valor distinto de cero arma el temporizador. Establecer ambos a cero lo desarma.

Establecer uno o ambos campos de `new_value.it_interval` a valores distintos de cero especifica el período, en segundos y nanosegundos, de los vencimientos repetidos del temporizador tras el vencimiento inicial. Si ambos campos de `new_value.it_interval` son cero, el temporizador vence una sola vez, en el instante especificado por `new_value.it_value`.

Por omisión, el instante de vencimiento inicial especificado en `new_value` se interpreta con relación al tiempo actual del reloj del temporizador en el momento de la llamada (es decir, `new_value.it_value` especifica un tiempo relativo al valor actual del reloj indicado por `clockid`). Puede seleccionarse un vencimiento absoluto mediante el argumento `flags`.

El argumento `flags` es una máscara de bits que puede incluir los siguientes valores:

`TFD_TIMER_ABSTIME`

: Interpreta `new_value.it_value` como un valor absoluto en el reloj del temporizador. El temporizador vencerá cuando el valor de su reloj alcance el especificado en `new_value.it_value`.

`TFD_TIMER_CANCEL_ON_SET`

: Si se especifica este indicador junto con `TFD_TIMER_ABSTIME` y el reloj del temporizador es `CLOCK_REALTIME` o `CLOCK_REALTIME_ALARM`, se marca el temporizador como cancelable si el reloj de tiempo real experimenta un cambio discontinuo (`settimeofday(2)`, `clock_settime(2)` o similar). Cuando se producen tales cambios, una llamada actual o futura a `read(2)` sobre el descriptor de archivo fallará con el error `ECANCELED`.

Si el argumento `old_value` no es `NULL`, la estructura `itimerspec` a la que apunta se utiliza para devolver la configuración del temporizador que estaba vigente en el momento de la llamada; véase seguidamente la descripción de `timerfd_gettime()`.

### `timerfd_gettime()`

`timerfd_gettime()` devuelve en `curr_value` una estructura `itimerspec` que contiene la configuración actual del temporizador al que hace referencia el descriptor de archivo `fd`.

El campo `it_value` devuelve el tiempo restante hasta el próximo vencimiento del temporizador. Si ambos campos de esta estructura son cero, el temporizador está actualmente desarmado. Este campo siempre contiene un valor relativo, se haya especificado o no el indicador `TFD_TIMER_ABSTIME` al configurar el temporizador.

El campo `it_interval` devuelve el intervalo del temporizador. Si ambos campos de esta estructura son cero, el temporizador está configurado para vencer una sola vez, en el tiempo indicado por `curr_value.it_value`.

### Operaciones sobre un descriptor de archivo de temporizador

El descriptor de archivo devuelto por `timerfd_create()` admite las siguientes operaciones adicionales:

`read(2)`

: Si el temporizador ha vencido una o más veces desde la última modificación de su configuración mediante `timerfd_settime()`, o desde la última llamada satisfactoria a `read(2)`, el búfer proporcionado a `read(2)` recibe un entero sin signo de 8 bytes (`uint64_t`) que contiene el número de vencimientos producidos. (El valor obtenido está en el orden de bytes del equipo anfitrión, es decir, su orden de bytes nativo para los enteros).

: Si no se ha producido ningún vencimiento en el momento de `read(2)`, la llamada se bloquea hasta el siguiente vencimiento o falla con el error `EAGAIN` si el descriptor de archivo se ha configurado como no bloqueante (mediante la operación `F_SETFL` de `fcntl(2)` para establecer el indicador `O_NONBLOCK`).

: Una llamada a `read(2)` falla con el error `EINVAL` si el tamaño del búfer proporcionado es inferior a 8 bytes.

: Si el reloj asociado es `CLOCK_REALTIME` o `CLOCK_REALTIME_ALARM`, el temporizador es absoluto (`TFD_TIMER_ABSTIME`) y se especificó el indicador `TFD_TIMER_CANCEL_ON_SET` al llamar a `timerfd_settime()`, `read(2)` falla con el error `ECANCELED` si el reloj de tiempo real experimenta un cambio discontinuo. (Esto permite a la aplicación lectora detectar tales cambios discontinuos del reloj).

: Si el reloj asociado es `CLOCK_REALTIME` o `CLOCK_REALTIME_ALARM`, el temporizador es absoluto (`TFD_TIMER_ABSTIME`) y **no** se especificó el indicador `TFD_TIMER_CANCEL_ON_SET` al llamar a `timerfd_settime()`, un cambio discontinuo hacia atrás del reloj (por ejemplo, mediante `clock_settime(2)`) puede hacer que `read(2)` se desbloquee pero devuelva 0 (es decir, no se ha leído ningún byte), si el cambio del reloj ocurre después del vencimiento, pero antes de la llamada a `read(2)` sobre el descriptor de archivo.

`poll(2)`

`select(2)`

(y similares)

: El descriptor de archivo está listo para lectura (argumento `readfds` de `select(2)`; indicador `POLLIN` de `poll(2)`) si se han producido uno o más vencimientos del temporizador.

: El descriptor de archivo admite también las demás API de multiplexación de descriptores de archivo: `pselect(2)`, `ppoll(2)` y `epoll(7)`.

`ioctl(2)`

: Se admite la siguiente orden específica de timerfd:

`TFD_IOC_SET_TICKS` (desde Linux 3.17)

: Ajusta el número de vencimientos del temporizador que se han producido. El argumento es un puntero a un entero de 8 bytes distinto de cero (`uint64_t *`) que contiene el nuevo número de vencimientos. Una vez establecido el número, se despierta a quienes estén esperando en el temporizador. La única finalidad de esta orden es restaurar los vencimientos para la operación de punto de control y restauración (checkpoint/restore). Esta operación solo está disponible si el núcleo se configuró con la opción `CONFIG_CHECKPOINT_RESTORE`.

`close(2)`

: Cuando el descriptor de archivo deje de ser necesario, debe cerrarse. Cuando se hayan cerrado todos los descriptores de archivo asociados con el mismo objeto temporizador, el temporizador se desarma y el núcleo libera sus recursos.

### Semántica de `fork(2)`

Tras un `fork(2)`, el proceso hijo hereda una copia del descriptor de archivo creado por `timerfd_create()`. El descriptor hace referencia al mismo objeto temporizador subyacente que el descriptor correspondiente en el padre, y las llamadas a `read(2)` del hijo devolverán información sobre los vencimientos del temporizador.

### Semántica de `execve(2)`

Un descriptor de archivo creado por `timerfd_create()` se conserva a través de `execve(2)` y continúa generando vencimientos si el temporizador estaba armado.

## Valor de retorno

En caso de éxito, `timerfd_create()` devuelve un nuevo descriptor de archivo. En caso de error, devuelve -1 y establece `errno` para indicar el error.

`timerfd_settime()` y `timerfd_gettime()` devuelven 0 en caso de éxito; en caso de error devuelven -1 y establecen `errno` para indicar el error.

## Errores

`timerfd_create()` puede fallar con los siguientes errores:

`EINVAL`

: `clockid` no es válido.

`EINVAL`

: `flags` no es válido; o, en Linux 2.6.26 o anteriores, `flags` es distinto de cero.

`EMFILE`

: Se ha alcanzado el límite por proceso del número de descriptores de archivo abiertos.

`ENFILE`

: Se ha alcanzado el límite de todo el sistema del número total de archivos abiertos.

`ENODEV`

: No se pudo montar el dispositivo (interno) de inodos anónimos.

`ENOMEM`

: No había suficiente memoria del núcleo para crear el temporizador.

`EPERM`

: `clockid` era `CLOCK_REALTIME_ALARM` o `CLOCK_BOOTTIME_ALARM`, pero el llamante no poseía la capacidad `CAP_WAKE_ALARM`.

`timerfd_settime()` y `timerfd_gettime()` pueden fallar con los siguientes errores:

`EBADF`

: `fd` no es un descriptor de archivo válido.

`EFAULT`

: `new_value`, `old_value` o `curr_value` no es un puntero válido.

`EINVAL`

: `fd` no es un descriptor de archivo timerfd válido.

`timerfd_settime()` también puede fallar con los siguientes errores:

`ECANCELED`

: Véase Notas.

`EINVAL`

: `new_value` no está correctamente inicializado (uno de los campos `tv_nsec` está fuera del intervalo de 0 a 999 999 999).

`EINVAL`

: `flags` no es válido.

## Estándares

Linux.

## Historia

Linux 2.6.25, glibc 2.8.

## Notas

Supóngase el siguiente escenario para un temporizador `CLOCK_REALTIME` o `CLOCK_REALTIME_ALARM` creado mediante `timerfd_create()`:

1. El temporizador se ha iniciado (`timerfd_settime()`) con los indicadores `TFD_TIMER_ABSTIME` y `TFD_TIMER_CANCEL_ON_SET`;
2. posteriormente se realiza un cambio discontinuo (por ejemplo, mediante `settimeofday(2)`) en el reloj `CLOCK_REALTIME`; y
3. el llamante vuelve a llamar a `timerfd_settime()` para rearmar el temporizador (sin realizar primero una llamada a `read(2)` sobre el descriptor de archivo).

En este caso sucede lo siguiente:

- `timerfd_settime()` devuelve -1 con `errno` establecido a `ECANCELED`. (Esto permite al llamante saber que el temporizador anterior se vio afectado por un cambio discontinuo del reloj).
- El temporizador **se rearma satisfactoriamente** con la configuración proporcionada en la segunda llamada a `timerfd_settime()`. (Probablemente esto fue un accidente de implementación, pero no se corregirá ahora por si existen aplicaciones que dependen de este comportamiento).

## Fallos

Actualmente, `timerfd_create()` admite menos tipos de identificadores de reloj que `timer_create(2)`.

## Ejemplos

El siguiente programa crea un temporizador y después supervisa su avance. El programa admite hasta tres argumentos de línea de órdenes. El primero especifica el número de segundos hasta el vencimiento inicial del temporizador. El segundo especifica el intervalo del temporizador, en segundos. El tercero especifica el número de veces que el programa debe permitir que venza el temporizador antes de terminar. El segundo y el tercer argumento son opcionales.

La siguiente sesión del intérprete de órdenes demuestra el uso del programa:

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

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->

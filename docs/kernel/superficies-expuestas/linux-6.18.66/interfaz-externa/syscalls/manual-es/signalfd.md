# signalfd(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/signalfd.2) · [Fuentes](../fuentes-man-pages.md)

**Cotejo directo completo por asistente, 21-12-2026 (CD-20261221-095). Revisión semántica humana pendiente.** Traducción inicial automática del 17-12-2026; cotejada y rectificada frente al original roff, conservando los bloques literales. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original. [Registro del cotejo](auditoria-semantica/cotejo-directo-095.md).

Autoría: Copyright 2008, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [GPL-2.0-or-later](licencias/GPL-2.0-or-later.txt)

Fuente exacta: `man/man2/signalfd.2`; SHA-256 `48187dadc19bddca815628f56ba6ec594a17ed45cc7090e20360faa47c0a41cc`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 13; segmentos con conservación literal por fragmentos: 3.

## Nombre

`signalfd` — crear un descriptor de archivo para aceptar señales

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <sys/signalfd.h>
```

```
int signalfd(int fd, const sigset_t *mask, int flags);
```

## Descripción

`signalfd()` crea un descriptor de archivo que puede utilizarse para aceptar señales dirigidas al llamante. Proporciona una alternativa al uso de un manejador de señales o de `sigwaitinfo(2)`, con la ventaja de que el descriptor de archivo puede supervisarse mediante `select(2)`, `poll(2)` y `epoll(7)`.

El argumento `mask` especifica el conjunto de señales que el llamante desea aceptar a través del descriptor de archivo. Este argumento es un conjunto de señales cuyo contenido puede inicializarse mediante las macros descritas en `sigsetops(3)`. Normalmente, el conjunto de señales que se recibirán a través del descriptor de archivo debería bloquearse mediante `sigprocmask(2)`, para impedir que las señales se manejen de acuerdo con sus disposiciones predeterminadas. No es posible recibir las señales `SIGKILL` ni `SIGSTOP` a través de un descriptor de archivo signalfd; estas señales se ignoran silenciosamente si se especifican en `mask`.

Si el argumento `fd` es -1, la llamada crea un nuevo descriptor de archivo y asocia a ese descriptor el conjunto de señales especificado en `mask`. Si `fd` no es -1, debe especificar un descriptor de archivo signalfd válido ya existente, y `mask` se utiliza para sustituir el conjunto de señales asociado a ese descriptor.

A partir de Linux 2.6.27, los valores siguientes pueden combinarse mediante una operación OR bit a bit en `flags` para modificar el comportamiento de `signalfd()`:

`SFD_NONBLOCK`

: Establece el indicador de estado del archivo `O_NONBLOCK` en la descripción de archivo abierto (véase `open(2)`) a la que hace referencia el nuevo descriptor de archivo. El uso de este indicador ahorra llamadas adicionales a `fcntl(2)` para obtener el mismo resultado.

`SFD_CLOEXEC`

: Establece el indicador de cierre al ejecutar un nuevo programa (`FD_CLOEXEC`) en el nuevo descriptor de archivo. Véase la descripción del indicador `O_CLOEXEC` en `open(2)` para conocer las razones por las que puede resultar útil.

Hasta Linux 2.6.26, el argumento `flags` no se usa y debe especificarse como cero.

`signalfd()` devuelve un descriptor de archivo que admite las siguientes operaciones:

`read(2)`

: Si hay una o más señales especificadas en `mask` pendientes para el proceso, el búfer proporcionado a `read(2)` se utiliza para devolver una o más estructuras `signalfd_siginfo` (véase más abajo) que describen las señales. `read(2)` devuelve información sobre tantas señales pendientes como quepan en el búfer proporcionado. El búfer debe tener al menos `sizeof(struct signalfd_siginfo)` bytes. El valor devuelto por `read(2)` es el número total de bytes leídos.

: Como consecuencia de `read(2)`, las señales se consumen y dejan de estar pendientes para el proceso (es decir, ni serán capturadas por los manejadores de señales ni podrán aceptarse mediante `sigwaitinfo(2)`).

: Si ninguna de las señales de `mask` está pendiente para el proceso, `read(2)` se bloquea hasta que se genere para el proceso una de las señales de `mask`, o falla con el error `EAGAIN` si el descriptor de archivo se ha configurado como no bloqueante.

`poll(2)`, `select(2)` (y similares)

: El descriptor de archivo está listo para lectura (argumento `readfds` de `select(2)`; indicador `POLLIN` de `poll(2)`) si hay una o más señales de `mask` pendientes para el proceso.

: El descriptor signalfd también admite las demás API de multiplexación de descriptores de archivo: `pselect(2)`, `ppoll(2)` y `epoll(7)`.

`close(2)`

: Se debe cerrar el descriptor de archivo cuando ya no sea necesario. Cuando se hayan cerrado todos los descriptores de archivo asociados al mismo objeto signalfd, el núcleo libera los recursos de ese objeto.

### La estructura `signalfd_siginfo`

El formato de las estructuras `signalfd_siginfo` devueltas por las llamadas a `read(2)` sobre un descriptor de archivo signalfd es el siguiente:

```
struct signalfd_siginfo {

    uint32_t ssi_signo;    /* Signal number */

    int32_t  ssi_errno;    /* Error number (unused) */

    int32_t  ssi_code;     /* Signal code */

    uint32_t ssi_pid;      /* PID of sender */

    uint32_t ssi_uid;      /* Real UID of sender */

    int32_t  ssi_fd;       /* File descriptor (SIGIO) */

    uint32_t ssi_tid;      /* Kernel timer ID (POSIX timers)

    uint32_t ssi_band;     /* Band event (SIGIO) */

    uint32_t ssi_overrun;  /* POSIX timer overrun count */

    uint32_t ssi_trapno;   /* Trap number that caused signal */

    int32_t  ssi_status;   /* Exit status or signal (SIGCHLD) */

    int32_t  ssi_int;      /* Integer sent by sigqueue(3) */

    uint64_t ssi_ptr;      /* Pointer sent by sigqueue(3) */

    uint64_t ssi_utime;    /* User CPU time consumed (SIGCHLD) */

    uint64_t ssi_stime;    /* System CPU time consumed

                              (SIGCHLD) */

    uint64_t ssi_addr;     /* Address that generated signal

                              (for hardware-generated signals) */

    uint16_t ssi_addr_lsb; /* Least significant bit of address

                              (SIGBUS; since Linux 2.6.37) */

    uint8_t  pad[X];       /* Pad size to 128 bytes (allow for

                              additional fields in the future) */
};
```

Cada campo de esta estructura es análogo al campo de nombre similar de la estructura `siginfo_t`. La estructura `siginfo_t` se describe en `sigaction(2)`. No todos los campos de la estructura `signalfd_siginfo` devuelta serán válidos para una señal concreta; el conjunto de campos válidos puede determinarse a partir del valor devuelto en el campo `ssi_code`. Este campo es análogo al campo `si_code` de `siginfo_t`; véase `sigaction(2)` para más detalles.

### Semántica de `fork(2)`

Después de un `fork(2)`, el proceso hijo hereda una copia del descriptor de archivo signalfd. Una llamada a `read(2)` sobre ese descriptor en el hijo devolverá información sobre las señales puestas en cola para el hijo.

### Semántica de la transferencia de descriptores de archivo

Como ocurre con otros descriptores de archivo, los descriptores signalfd pueden transferirse a otro proceso mediante un socket de dominio UNIX (véase `unix(7)`). En el proceso receptor, una llamada a `read(2)` sobre el descriptor recibido devolverá información sobre las señales puestas en cola para ese proceso.

### Semántica de `execve(2)`

Al igual que cualquier otro descriptor de archivo, un descriptor signalfd permanece abierto tras un `execve(2)`, salvo que se haya marcado para cerrarse al ejecutar un nuevo programa (véase `fcntl(2)`). Toda señal disponible para lectura antes de `execve(2)` sigue disponible para el programa recién cargado. (Esto es análogo a la semántica tradicional de señales: una señal bloqueada y pendiente sigue pendiente tras un `execve(2)`.)

### Semántica de los hilos

La semántica de los descriptores de archivo signalfd en un programa multihilo reproduce la semántica estándar de las señales. Es decir, cuando un hilo lee de un descriptor signalfd, lee las señales dirigidas al propio hilo y las dirigidas al proceso (esto es, al grupo de hilos en su conjunto). (Un hilo no podrá leer las señales dirigidas a otros hilos del proceso.)

### Semántica de `epoll(7)`

Si un proceso añade (mediante `epoll_ctl(2)`) un descriptor signalfd a una instancia `epoll(7)`, `epoll_wait(2)` devuelve eventos solo para las señales enviadas a ese proceso. En particular, si después utiliza `fork(2)` para crear un hijo, este podrá leer mediante `read(2)` las señales que se le envíen usando el descriptor signalfd, pero `epoll_wait(2)` no indicará que ese descriptor está listo. Una posible solución es que, después de `fork(2)`, el hijo cierre el descriptor signalfd heredado del padre, cree otro y lo añada a la instancia de epoll. Como alternativa, el padre y el hijo podrían posponer la creación de sus respectivos descriptores signalfd y su incorporación a la instancia epoll hasta después de `fork(2)`.

## Valor de retorno

En caso de éxito, `signalfd()` devuelve un descriptor de archivo signalfd: un descriptor nuevo (si `fd` era -1), o el propio `fd` si este era un descriptor signalfd válido. En caso de error se devuelve -1 y se establece `errno` para indicar el error.

## Errores

`EBADF`

: El descriptor de archivo `fd` no es un descriptor de archivo válido.

`EINVAL`

: `fd` no es un descriptor de archivo signalfd válido.

`EINVAL`

: `flags` no es válido; o, en Linux 2.6.26 o anteriores, `flags` es distinto de cero.

`EMFILE`

: Se ha alcanzado el límite por proceso del número de descriptores de archivo abiertos.

`ENFILE`

: Se ha alcanzado el límite del sistema para el número total de archivos abiertos.

`ENODEV`

: No se pudo montar el dispositivo (interno) de inodos anónimos.

`ENOMEM`

: No había memoria suficiente para crear un nuevo descriptor de archivo signalfd.

## Versiones

### Diferencias entre la biblioteca C y el núcleo

La llamada al sistema Linux subyacente requiere un argumento adicional, `size_t sizemask`, que especifica el tamaño del argumento `mask`. La función envoltorio `signalfd()` de glibc no incluye ese argumento, ya que proporciona el valor que requiere la llamada al sistema subyacente.

Hay dos llamadas al sistema Linux subyacentes: `signalfd()` y la más reciente `signalfd4()`. La primera no implementa un argumento `flags`. La segunda implementa los valores de `flags` descritos anteriormente. A partir de glibc 2.9, la función envoltorio `signalfd()` utiliza `signalfd4()` cuando está disponible.

## Estándares

Linux.

## Historia

`signalfd()`

: Linux 2.6.22, glibc 2.8.

`signalfd4()`

: Linux 2.6.27.

## Notas

Un proceso puede crear varios descriptores de archivo signalfd. Esto permite aceptar señales diferentes en distintos descriptores de archivo. (Puede ser útil si se supervisan los descriptores mediante `select(2)`, `poll(2)` o `epoll(7)`: la llegada de señales distintas hará que estén listos descriptores diferentes.) Si una señal aparece en `mask` de más de uno de los descriptores de archivo, las ocurrencias de dicha señal pueden leerse (una sola vez) desde cualquiera de ellos.

Los intentos de incluir `SIGKILL` y `SIGSTOP` en `mask` se ignoran silenciosamente.

La máscara de señales utilizada por un descriptor signalfd puede consultarse a través de la entrada correspondiente a ese descriptor de archivo en el directorio `/proc/pid/fdinfo` del proceso. Véase `proc(5)` para más detalles.

### Limitaciones

El mecanismo signalfd no puede utilizarse para recibir señales generadas de forma síncrona, como la señal `SIGSEGV` resultante de acceder a una dirección de memoria no válida o la señal `SIGFPE` resultante de un error aritmético. Estas señales solo pueden capturarse mediante un manejador de señales.

Como se ha descrito anteriormente, en el uso normal se bloquean las señales que se aceptarán mediante `signalfd()`. Si se crea un proceso hijo para ejecutar un programa auxiliar (que no necesita el descriptor signalfd), normalmente conviene desbloquear esas señales después de la llamada a `fork(2)` y antes de llamar a `execve(2)`, de modo que el programa auxiliar pueda recibir las señales que espera. Téngase en cuenta, sin embargo, que esto no será posible en el caso de un programa auxiliar creado de forma transparente por alguna función de biblioteca a la que pueda llamar el programa. En tales casos hay que recurrir a un manejador de señales tradicional que escriba en un descriptor de archivo supervisado por `select(2)`, `poll(2)` o `epoll(7)`.

## Fallos

Antes de Linux 2.6.25, los campos `ssi_ptr` y `ssi_int` no se rellenaban con los datos que acompañaban a una señal enviada mediante `sigqueue(3)`.

## Ejemplos

El programa siguiente acepta las señales `SIGINT` y `SIGQUIT` a través de un descriptor de archivo signalfd. Termina después de aceptar una señal `SIGQUIT`. La sesión de shell siguiente demuestra el uso del programa:

```
$ ./signalfd_demo
^C                   # Control-C generates SIGINT
Got SIGINT
^C
Got SIGINT
^\                    # Control-\ generates SIGQUIT
Got SIGQUIT
$
```

### Código fuente del programa

```
#include <err.h>
#include <signal.h>
#include <stdio.h>
#include <stdlib.h>
#include <sys/signalfd.h>
#include <sys/types.h>
#include <unistd.h>
int
main(void)
{

    int                      sfd;

    ssize_t                  s;

    sigset_t                 mask;

    struct signalfd_siginfo  fdsi;

    sigemptyset(&mask);

    sigaddset(&mask, SIGINT);

    sigaddset(&mask, SIGQUIT);

    /* Block signals so that they aren't handled

       according to their default dispositions.  */

    if (sigprocmask(SIG_BLOCK, &mask, NULL) == -1)

        err(EXIT_FAILURE, "sigprocmask");

    sfd = signalfd(-1, &mask, 0);

    if (sfd == -1)

        err(EXIT_FAILURE, "signalfd");

    for (;;) {

        s = read(sfd, &fdsi, sizeof(fdsi));

        if (s != sizeof(fdsi))

            err(EXIT_FAILURE, "read");

        if (fdsi.ssi_signo == SIGINT) {

            printf("Got SIGINT\n");

        } else if (fdsi.ssi_signo == SIGQUIT) {

            printf("Got SIGQUIT\n");

            exit(EXIT_SUCCESS);

        } else {

            printf("Read unexpected signal\n");

        }

    }
}
```

## Véase también

`eventfd(2)`, `poll(2)`, `read(2)`, `select(2)`, `sigaction(2)`, `sigprocmask(2)`, `sigwaitinfo(2)`, `timerfd_create(2)`, `sigsetops(3)`, `sigwait(3)`, `epoll(7)`, `signal(7)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->

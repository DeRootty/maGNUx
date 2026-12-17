# signalfd(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/signalfd.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2008, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [GPL-2.0-or-later](licencias/GPL-2.0-or-later.txt)

Fuente exacta: `man/man2/signalfd.2`; SHA-256 `48187dadc19bddca815628f56ba6ec594a17ed45cc7090e20360faa47c0a41cc`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 13; segmentos con conservación literal por fragmentos: 3.

## Nombre

`signalfd` - crear un descriptor de archivos para aceptar señales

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

`signalfd()` crea un descriptor de archivos que puede ser utilizado para aceptar señales dirigidas al callador. Esto proporciona una alternativa al uso de un manipulador de señal o `sigwaitinfo(2)`, y tiene la ventaja de que el descriptor de archivo puede ser monitoreado por `select(2)`, `poll(2)`, y `epoll(7)`.

El `mask` argumentación especifica el conjunto de señales que el callador desea aceptar a través del descriptor de archivos. Este argumento es un conjunto de señal cuyo contenido puede ser inicializado utilizando las macros descritas en `sigsetops(3)`. Normalmente, el conjunto de señales que se recibirán a través del descriptor de archivos debe ser bloqueado utilizando `sigprocmask(2)`, para evitar que las señales sean manejadas según sus disposiciones predeterminadas. No es posible recibir `SIGKILL` o `SIGSTOP` señalización mediante un descriptor de archivos de señalfd; estas señales son ignoradas silenciosamente si se especifica en `mask`.

Si el argumento `fd` es -1, entonces la llamada crea un nuevo descriptor de archivos y asocia la señal especificada en `mask` con ese descriptor de archivos. Si `fd` no es -1, entonces debe especificar un descriptor de archivo de señalfd válido, y `mask` se utiliza para reemplazar el conjunto de señal asociado con ese descriptor de archivo.

Empezando con Linux 2.6.27, los siguientes valores pueden ser combinado mediante OR bit a bit en `flags` para cambiar el comportamiento de `signalfd()`:

`SFD_NONBLOCK`

: Establecer el indicador de estado de archivo `O_NONBLOCK` en la descripción de archivo abierta (ver `open(2)`) a la que se refiere el nuevo descriptor de archivo. Usar esta indicador guarda llamadas adicionales a `fcntl(2)` para lograr el mismo resultado.

`SFD_CLOEXEC`

: Establece el indicador de acceso cercano a la página web (`FD_CLOEXEC`) en el nuevo descriptor de archivos. Vea la descripción de el indicador `O_CLOEXEC` en `open(2)` por razones de por qué puede ser útil.

Hasta Linux 2.6.26, el argumento `flags` no se utiliza, y debe ser especificado como cero.

`signalfd()` devuelve un descriptor de archivos que soporta las siguientes operaciones:

`read(2)`

: Si una o más de las señales especificadas en `mask` está pendiente para el proceso, el búfer suministrado a `read(2)` se utiliza para devolver una o más estructuras `signalfd_siginfo` (ver abajo) que describen las señales. El `read(2)` devuelve información para tantas señales que estén pendientes y se ajusten en el búfer suministrado. El búfer debe ser al menos `sizeof(struct signalfd_siginfo)` bytes. El valor de retorno del número `read(2)` es

: Como consecuencia de la `read(2)`, las señales se consumen, de modo que ya no estén pendientes para el proceso (es decir, no serán capturadas por los manipuladores de señal, y no se pueden aceptar utilizando `sigwaitinfo(2)`).

: Si ninguna de las señales en `mask` está pendiente para el proceso, entonces el `read(2)` bloquea hasta que una de las señales en `mask` se genera para el proceso, o falla con el error `EAGAIN` si el descriptor de archivo se ha hecho sin bloqueo.

`poll(2)`

`select(2)`

(y similar)

: El descriptor de archivos es legible (el argumento `select(2)` `readfds`; el indicador `poll(2)` `POLLIN`) si una o más de las señales en `mask` está pendiente para el proceso.

: El descriptor de archivos de signalfd también admite las otras API de multixing descriptor de archivos: `pselect(2)`, `ppoll(2)`, y `epoll(7)`.

`close(2)`

: Cuando el descriptor de archivo ya no es necesario, debe cerrarse. Cuando todos los descriptores de archivos asociados con el mismo objeto de señalización hayan sido cerrados, los recursos para objeto son liberados por el núcleo.

### La estructura `signalfd_siginfo`

El formato de la estructura `signalfd_siginfo`s devuelta por `read(2)`s desde un descriptor de archivo de signalfd es el siguiente:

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

Cada uno de los campos de esta estructura es análogo al campo de igual nombre en la estructura `siginfo_t`. La estructura `siginfo_t` se describe en `sigaction(2)`. No todos los campos en la estructura devuelta `signalfd_siginfo` serán válidos para una señal específica; el conjunto de campos válidos se puede determinar desde el valor de retorno en el campo `ssi_code`. Este campo es el análogo del campo `siginfo_t` `si_code`; ver `sigaction(2)` para detalles.

### `fork(2)` semantics

Después de `fork(2)`, el niño hereda una copia del descriptor de archivo de signalfd. A `read(2)` del descriptor de archivos en el niño devolverá información sobre las señales que se han registrado al niño.

### Semántica de descriptor de archivos que pasa

Como con otros descriptores de archivos, los descriptores de archivos de signalfd pueden pasar a otro proceso a través de un dominio `UNIX` socket (ver `unix(7)`). En el proceso de recepción, a `read(2)` del descriptor de archivos recibidos devolverá información sobre las señales que se han realizado a ese proceso.

### `execve(2)` semantics

Al igual que cualquier otro descriptor de archivos, un descriptor de archivos de signalfd permanece abierto a través de `execve(2)`, a menos que haya sido marcado para close-on-exec (ver `fcntl(2)`). Cualquier señal que estuviera disponible para la lectura antes de que el `execve(2)` permanezca disponible para el programa de nueva carga. (Esto es análogo a la semántica de señal tradicional, donde una señal bloqueada que está pendiente permanece pendiente a través de `execve(2)`.)

### Thread semantics

La semántica de los descriptores de archivos de signalfd en un programa multihilo refleja la semántica estándar para las señales. En otras palabras, cuando un hilo lee de un descriptor de ficheros de señalfd, leerá las señales que se dirigen al hilo mismo y las señales que se dirigen al proceso (es decir, el grupo de hilo entero). (Un hilo no será capaz de leer las señales que se dirigen a otros hilos).

### epoll(7) semantics

Si un proceso añade (via `epoll_ctl(2)`) un descriptor de fichero de señalfd a una instancia `epoll(7)`, entonces `epoll_wait(2)` devuelve eventos solamente para señales enviadas a ese proceso. En particular, si el proceso entonces utiliza `fork(2)` para crear un proceso de niño, entonces el niño será capaz de `read(2)` señales que se envían a él utilizando el descriptor de archivo de signalfd, pero `epoll_wait(2)`f En este escenario, un posible recorrido es que después de la `fork(2)`, el proceso del niño puede cerrar el descriptor de archivo de señalfd que heredó del proceso padre y luego crear otro descriptor de archivo de señalfd y añadirlo al epoll ejemplo. Alternativamente, el padre y el niño podrían retrasar la creación de sus descriptores de archivos de señalfd (separados) y agregarlos a los epoll instancia hasta después de la llamada `fork(2)`.

## Valor de retorno

En caso de éxito, `signalfd()` devuelve un descriptor de ficheros de señalfd; éste es un nuevo descriptor de archivos (si `fd` fue -1), o `fd` si `fd` fue un descriptor de archivo de señalfd válido. En caso de error, -1 es devuelto y `errno` está listo para indicar el error.

## Errores

`EBADF`

: El descriptor de archivos `fd` no es un descriptor de archivo válido.

`EINVAL`

: `fd` no es un descriptor de archivo de señalfd válido.

`EINVAL`

: `flags` es inválido; o, en Linux 2.6.26 o antes, `flags` es no cero.

`EMFILE`

: Se ha alcanzado el límite de procesamiento por número de descriptores de archivos abiertos.

`ENFILE`

: Se ha alcanzado el límite de todo el sistema en el número total de archivos abiertos.

`ENODEV`

: No podía montar (interno) dispositivo anónimo de inodo.

`ENOMEM`

: No había suficiente memoria para crear un nuevo descriptor de archivos de señalfd.

## Versiones

### Diferencias de biblioteca/canal C

La llamada al sistema Linux subyacente requiere un argumento adicional, `size_t sizemask`, que especifica el tamaño del argumento `mask`. La función glibc `signalfd()` wrapper no incluye este argumento, ya que proporciona el valor requerido para la llamada al sistema subyacente.

Hay dos llamadas subyacentes del sistema Linux: `signalfd()` y el más reciente `signalfd4()`. La llamada anterior del sistema no implementa un argumento `flags`. Esta última llamada al sistema implementa los valores `flags` descritos anteriormente. Empezando con glibc 2.9, la función `signalfd()` wrapper utilizará `signalfd4()` donde está disponible.

## Estándares

Linux.

## Historia

`signalfd()`

: Linux 2.6.22, glibc 2.8.

`signalfd4()`

: Linux 2.6.27.

## Notas

Un proceso puede crear múltiples descriptores de archivos de signalfd. Esto hace posible aceptar diferentes señales en diferentes descriptores de archivos. (Esto puede ser útil si monitoriza los descriptores de archivos utilizando `select(2)`, `poll(2)`, o `epoll(7)`: la llegada de diferentes señales hará que diferentes descriptores de archivos estén listos.) Si una señal aparece en el `mask` de más de uno de los descriptores de archivo, entonces se puede leer el archivo

Los intentos de incluir `SIGKILL` y `SIGSTOP` en `mask` son ignorados silenciosamente.

La máscara de señal empleada por un descriptor de fichero de señalfd puede ser vista a través de la entrada para el descriptor de archivo correspondiente en el proceso `/proc/`pid`/fdinfo` directorio. `proc(5)` para más detalles.

### Limitaciones

El mecanismo de señalización no puede utilizarse para recibir señales que se generan sincronizadamente, como la señal `SIGSEGV` que resulta de acceder a una dirección de memoria inválida o la señal `SIGFPE` que resulta de un error aritmético. Tales señales pueden ser capturadas sólo a través de controlador de señal.

Como se describe anteriormente, en el uso normal se bloquean las señales que serán aceptadas a través de `signalfd()`. Si se desperdicia un proceso infantil para ejecutar un programa de ayuda (que no necesita el descriptor de archivo de señalfd), entonces, después de la llamada a `fork(2)`, usted normalmente querrá desbloquear esas señales antes de llamar `execve(2)`, de modo que el programa de ayuda pueda ver cualquier señal que espera ver. Tenga en cuenta, sin embargo, que esto no será posible en el caso de un programa de ayudas difundido detrás de las escenas por cualquier función de biblioteca que el programa pueda llamar. En tales casos, uno debe caer de nuevo a utilizar un controlador de señal tradicional que escribe a un descriptor de archivos monitorizado por `select(2)`, `poll(2)`, o `epoll(7)`.

## Fallos

Antes de Linux 2.6.25, los campos `ssi_ptr` y `ssi_int` no se rellenan con los datos que acompañan una señal enviada por `sigqueue(3)`.

## Ejemplos

El programa a continuación acepta las señales `SIGINT` y `SIGQUIT` a través de un descriptor de fichero de signalfd. El programa termina después de aceptar una señal `SIGQUIT`. La siguiente sesión de shell demuestra el uso del programa:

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

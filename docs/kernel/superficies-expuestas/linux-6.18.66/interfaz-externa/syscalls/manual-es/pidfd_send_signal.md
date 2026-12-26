# pidfd_send_signal(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/pidfd_send_signal.2) · [Fuentes](../fuentes-man-pages.md)

**Cotejo directo por el asistente el 18-12-2026.** Traducción automática inicial del 17-12-2026. [Informe del lote](auditoria-semantica/cotejo-directo-035.md). Quedan pendientes la revisión humana y la validación en Linux 6.18.66. Pueden persistir errores. Para decisiones de autorización o ABI debe consultarse el original.

Autoría: Copyright 2019, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/pidfd_send_signal.2`; SHA-256 `92593c2d2aaa4c2a472e5eaa204a79dded5a2aa52c5e41b2a6abfaf87e771122`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 11; segmentos con conservación literal por fragmentos: 2.

## Nombre

`pidfd_send_signal` - enviar una señal a un proceso especificado por un descriptor de fichero

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <linux/signal.h>     /* Definition of SIG* constants */
#include <signal.h>           /* Definition of SI_* constants */
#include <sys/syscall.h>      /* Definition of SYS_* constants */
#include <unistd.h>
```

```
int syscall(SYS_pidfd_send_signal, int pidfd, int sig,
            siginfo_t *_Nullable info, unsigned int flags);
```

**Nota:** glibc no proporciona un envoltorio para `pidfd_send_signal()`, por lo que es necesario utilizar `syscall(2)`.

## Descripción

La llamada al sistema `pidfd_send_signal()` envía la señal `sig` al proceso de destino al que hace referencia `pidfd`, un descriptor de fichero de PID que identifica un proceso.

Si el argumento `info` apunta a un búfer `siginfo_t`, dicho búfer debería rellenarse como se describe en `rt_sigqueueinfo(2)`.

Si el argumento `info` es un puntero nulo, esto equivale a especificar un puntero a un búfer `siginfo_t` cuyos campos coinciden con los valores que se proporcionan implícitamente al enviar una señal mediante `kill(2)`:

- `si_signo` se fija al número de señal;
- `si_errno` se fija a 0;
- `si_code` se fija a `SI_USER`;
- `si_pid` se fija al PID del proceso invocante; y
- `si_uid` se fija al identificador de usuario real del proceso invocante.

El proceso invocante debe estar en el mismo espacio de nombres `PID` que el proceso a que se refiere `pidfd`, o estar en un ancestro de ese espacio de nombres.

El argumento `flags` permite modificar el alcance de la señal. De forma predeterminada, dicho alcance se deduce del argumento `pidfd`. Por ejemplo, si `pidfd` hace referencia a un hilo específico —es decir, se creó mediante `pidfd_open(2)` con el indicador `PIDFD_THREAD`, o mediante `clone3(2)` con el indicador `CLONE_PIDFD` junto con `CLONE_THREAD`—, pasar `pidfd` a `pidfd_send_signal(2)` y dejar el argumento `flags` a 0 hará que la señal se envíe al hilo específico al que hace referencia `pidfd`.

`PIDFD_SIGNAL_THREAD` (desde Linux 6.9)

: Garantiza que la señal se envíe al hilo específico al que hace referencia `pidfd`.

`PIDFD_SIGNAL_THREAD_GROUP` (desde Linux 6.9)

: Si `pidfd` hace referencia al líder de un grupo de hilos, garantiza que la señal se envíe al grupo de hilos, incluso si `pidfd` se creó para referirse a un hilo específico.

`PIDFD_SIGNAL_PROCESS_GROUP` (desde Linux 6.9)

: Si `pidfd` hace referencia al líder de un grupo de procesos, garantiza que la señal se envíe al grupo de procesos, incluso si `pidfd` se creó para referirse a un hilo específico o al líder de un grupo de hilos.

## Valor de retorno

En caso de éxito, `pidfd_send_signal()` devuelve 0. En caso de error, -1 es devuelto y `errno` se establece para indicar el error.

## Errores

`EBADF`

: `pidfd` no es un descriptor de fichero de PID válido.

`EINVAL`

: `sig` no es una señal válida.

`EINVAL`

: El proceso invocante no está en un espacio de nombres `PID` desde el que puede enviar una señal al proceso de destino.

`EINVAL`

: `flags` no es válido.

`EPERM`

: El proceso invocante no tiene permiso para enviar la señal al proceso de destino.

`EPERM`

: `pidfd` no se refiere al proceso invocante, y `info.si_code` es inválido (ver `rt_sigqueueinfo(2)`).

`ESRCH`

: El proceso de destino no existe (es decir, ha terminado y se ha recogido su estado de terminación mediante una espera).

## Estándares

Linux.

## Historia

Linux 5.1.

## Notas

### Descriptores de fichero de PID

El argumento `pidfd` es un descriptor de fichero de PID, es decir, un descriptor de fichero que hace referencia a un proceso. Puede obtenerse de cualquiera de las siguientes formas:

- abriendo un directorio `/proc/pid` (donde `pid` es el PID);
- mediante `pidfd_open(2)`; o
- mediante el descriptor de fichero de PID devuelto por una llamada a `clone(2)` o `clone3(2)` en la que se indique `CLONE_PIDFD`.

La llamada al sistema `pidfd_send_signal()` permite evitar las condiciones de carrera que se producen al emplear interfaces tradicionales (como `kill(2)`) para enviar una señal a un proceso. El problema es que estas interfaces indican el proceso de destino mediante un identificador de proceso (PID), de modo que el emisor puede enviar accidentalmente una señal al proceso equivocado si el proceso originalmente previsto ha terminado y su PID se ha reutilizado para otro proceso. En cambio, un descriptor de fichero de PID constituye una referencia estable a un proceso específico; si ese proceso termina, `pidfd_send_signal()` falla con el error `ESRCH`.

## Ejemplos

```
#define _GNU_SOURCE
#include <fcntl.h>
#include <limits.h>
#include <signal.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <sys/syscall.h>
#include <unistd.h>
static int
pidfd_send_signal(int pidfd, int sig, siginfo_t *info,

                  unsigned int flags)
{

    return syscall(SYS_pidfd_send_signal, pidfd, sig, info, flags);
}
int
main(int argc, char *argv[])
{

    int        pidfd, sig;

    char       path[PATH_MAX];

    siginfo_t  info;

    if (argc != 3) {

        fprintf(stderr, "Usage: %s <pid> <signal>\n", argv[0]);

        exit(EXIT_FAILURE);

    }

    sig = atoi(argv[2]);

    /* Obtain a PID file descriptor by opening the /proc/PID directory

       of the target process.  */

    snprintf(path, sizeof(path), "/proc/%s", argv[1]);

    pidfd = open(path, O_RDONLY);

    if (pidfd == -1) {

        perror("open");

        exit(EXIT_FAILURE);

    }

    /* Populate a 'siginfo_t' structure for use with

       pidfd_send_signal().  */

    memset(&info, 0, sizeof(info));

    info.si_code = SI_QUEUE;

    info.si_signo = sig;

    info.si_errno = 0;

    info.si_uid = getuid();

    info.si_pid = getpid();

    info.si_value.sival_int = 1234;

    /* Send the signal.  */

    if (pidfd_send_signal(pidfd, sig, &info, 0) == -1) {

        perror("pidfd_send_signal");

        exit(EXIT_FAILURE);

    }

    exit(EXIT_SUCCESS);
}
```

## Véase también

`clone(2)`, `kill(2)`, `pidfd_open(2)`, `rt_sigqueueinfo(2)`, `sigaction(2)`, `pid_namespaces(7)`, `signal(7)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->

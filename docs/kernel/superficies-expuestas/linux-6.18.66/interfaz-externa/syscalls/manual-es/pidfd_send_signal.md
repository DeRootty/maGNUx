# pidfd_send_signal(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/pidfd_send_signal.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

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

`Note`: glibc no proporciona envoltura para `pidfd_send_signal()`, necesitando el uso de `syscall(2)`.

## Descripción

La llamada al sistema `pidfd_send_signal()` envía la señal `sig` al proceso de destino a que se refiere `pidfd`, un descriptor de archivos `PID` que se refiere a un proceso.

Si el argumento `info` apunta a un buffer `siginfo_t`, ese buffer debe ser poblado como se describe en `rt_sigqueueinfo(2)`.

Si el argumento `info` es un puntero null, esto equivale a especificar un puntero a un búfer `siginfo_t` cuyos campos coinciden con los valores que se suministran implícitamente cuando se envía una señal utilizando `kill(2)`:

•

: `si_signo` se establece en el número de señal;

•

: `si_errno` se establece a 0;

•

: `si_code` se establece a `SI_USER`;

•

: `si_pid` se establece en el llamador `PID`; y

•

: `si_uid` se establece en el ID de usuario real del callador.

El proceso invocante debe estar en el mismo espacio de nombres `PID` que el proceso a que se refiere `pidfd`, o estar en un ancestro de ese espacio de nombres.

El `flags` el argumento permite modificar el alcance de la señal. Por defecto, el alcance de la señal se inferirá del `pidfd` por ejemplo, si `pidfd` se refiere a un hilo específico —es decir, el `pidfd` fue creado a través de `pidfd_open(2)` usando el `PIDFD_THREAD` indicador o a través de `clone3(2)` usando el `CLONE_PIDFD` indicador junto con `CLONE_THREAD` indicador, luego pasando `pidfd` a `pidfd_send_signal(2)` y dejar el `flags` argumentación `0` causará la señal que se enviará al hilo específico que hace referencia el `pidfd`.

`PIDFD_SIGNAL_THREAD` (desde Linux 6.9)

: Asegúrese de que la señal se envía al hilo específico que se hace referencia por `pidfd`.

`PIDFD_SIGNAL_THREAD_GROUP` (desde Linux 6.9)

: Si `pidfd` se refiere a un líder de grupo de hilos, asegúrese de que la señal se envía al grupo de hilos, incluso si `pidfd` fue creado para referirse a un hilo específico.

`PIDFD_SIGNAL_PROCESS_GROUP` (desde Linux 6.9)

: Si `pidfd` se refiere a un líder de grupo de proceso, asegúrese de que la señal se envía al grupo de proceso, incluso si `pidfd` fue creado para referirse a un hilo específico o a un líder de grupo de hilos.

## Valor de retorno

En caso de éxito, `pidfd_send_signal()` devuelve 0. En caso de error, -1 es devuelto y `errno` se establece para indicar el error.

## Errores

`EBADF`

: `pidfd` no es un descriptor válido de archivos `PID`.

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

: El proceso objetivo no existe (es decir, ha terminado y se ha esperado).

## Estándares

Linux.

## Historia

Linux 5.1.

## Notas

### `PID` descriptores de archivos

El argumento `pidfd` es un descriptor de archivos `PID`, un descriptor de archivos que se refiere al proceso. Tal descriptor de archivo se puede obtener de cualquiera de las siguientes maneras:

•

: abriendo un directorio `/proc/`pid;

•

: utilizando `pidfd_open(2)`; o

•

: a través del descriptor de archivos `PID` que se devuelve mediante una llamada a `clone(2)` o `clone3(2)` que especifica el indicador `CLONE_PIDFD`.

El `pidfd_send_signal()` llamada sistema permite evitar las condiciones de carrera que ocurren al utilizar interfaces tradicionales (como `kill(2)`) para indicar un proceso. El problema es que las interfaces tradicionales especifican el proceso de destino a través de un ID de proceso (`PID`), con el resultado de que el remitente puede enviar accidentalmente una señal al proceso equivocado si el proceso de destino originalmente previsto ha terminado y su `PID` ha sido reciclado para otro proceso. Por el contrario, un `PID` el descriptor de archivos es una referencia estable a un proceso específico; si ese proceso termina, `pidfd_send_signal()` falla con el error `ESRCH`.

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

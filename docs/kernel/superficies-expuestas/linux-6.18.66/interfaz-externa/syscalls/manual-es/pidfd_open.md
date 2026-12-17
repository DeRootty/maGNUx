# pidfd_open(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/pidfd_open.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2019, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/pidfd_open.2`; SHA-256 `f20481bef7a3259e57ca555d13ce0de9daf6c8c8a5b7366f4c3ce61a40e6c8d2`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 11; segmentos con conservación literal por fragmentos: 0.

## Nombre

`pidfd_open` - obtener un descriptor de archivos que se refiere a una tarea

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <sys/syscall.h>      /* Definition of SYS_* constants */
#include <unistd.h>
```

```
int syscall(SYS_pidfd_open, pid_t pid, unsigned int flags);
```

`Note`: glibc no proporciona envoltura para `pidfd_open()`, necesitando el uso de `syscall(2)`.

## Descripción

La llamada al sistema `pidfd_open()` crea un descriptor de archivos que se refiere a la tarea a la que se hace referencia `pid`. El descriptor de archivo se devuelve como resultado de la función; el indicador de close-on-exec se establece en el descriptor de archivos.

El argumento `flags` tiene el valor 0, o contiene las siguientes indicadores:

`PIDFD_NONBLOCK` (desde Linux 5.10)

: Devuelve un descriptor de archivos no bloqueantes. Si la tarea a que se refiere el descriptor de archivo aún no ha terminado, entonces un intento de esperar en el descriptor de archivo utilizando `waitid(2)` devolverá inmediatamente el error `EAGAIN` en lugar de bloquear.

`PIDFD_THREAD` (desde Linux 6.9)

: Crear un descriptor de archivos que se refiere a un hilo específico, en lugar de un proceso (el líder del grupo de lectura). Si esta indicador no está fijada, `pid` debe referirse a un proceso.

## Valor de retorno

En caso de éxito, `pidfd_open()` devuelve un descriptor de archivos (un entero no negativo). En caso de error, -1 es devuelto y `errno` se establece para indicar el error.

## Errores

`EINVAL`

: `flags` no es válido.

`EINVAL`

: `pid` no es válido.

`EMFILE`

: Se ha alcanzado el límite de procesamiento por número de descriptores de archivos abiertos (véase la descripción de `RLIMIT_NOFILE` en `getrlimit(2)`).

`ENFILE`

: Se ha alcanzado el límite de todo el sistema en el número total de archivos abiertos.

`ENODEV`

: El sistema de archivos anónimo no está disponible en este kernel.

`ENOMEM`

: La memoria del núcleo insuficiente estaba disponible.

`ESRCH`

: El proceso especificado por `pid` no existe.

## Estándares

Linux.

## Historia

Linux 5.3.

## Notas

La siguiente secuencia de código se puede utilizar para obtener un descriptor de archivos para el niño de `fork(2)`:

```
pid = fork();
if (pid > 0) {     /* If parent */

    pidfd = pidfd_open(pid, 0);

    ...
}
```

Incluso si el niño ya ha terminado por el momento de la llamada `pidfd_open()`, su `PID` no se habrá reciclado y el descriptor de archivos devueltos se referirá al proceso zombi resultante. No obstante, que esto está garantizado sólo si las siguientes condiciones son verdaderas:

•

: la disposición de `SIGCHLD` no se ha fijado explícitamente a `SIG_IGN` (ver `sigaction(2)`);

•

: el indicador `SA_NOCLDWAIT` no se especificó al establecer un manejador para `SIGCHLD` o al establecer la disposición de esa señal a `SIG_DFL` (ver `sigaction(2)`); y

•

: el proceso zombi no fue cosechado en otro lugar del programa (por ejemplo, ya sea por un manipulador de señal asincrónicamente ejecutado o por `wait(2)` o similar en otro hilo).

Si alguna de estas condiciones no se mantiene, entonces el proceso del niño (junto con un descriptor de archivo `PID` que se refiere a él) debe ser creado en lugar de usar `clone(2)` con el indicador `CLONE_PIDFD`.

### Use casos para descriptores de archivos `PID`

A `PID` descriptor de archivo devuelto por `pidfd_open()` (o por `clone(2)` con el indicador `CLONE_PID`) se puede utilizar para los siguientes propósitos:

•

: La llamada al sistema `pidfd_send_signal(2)` puede utilizarse para enviar una señal al proceso a que se refiere un descriptor de archivos `PID`.

•

: Un descriptor de archivos `PID` puede ser monitoreado usando `poll(2)`, `select(2)` y `epoll(7)`.

: Cuando la tarea que se refiere a termina y se convierte en un zombi, estas interfaces indican que el descriptor de archivos es legible (`EPOLLIN`).Cuando se reaparece la tarea, estas interfaces producen un evento de ahorcamiento (`EPOLLHUP`).

: Nota, sin embargo, que en la implementación actual, nada puede leerse desde el descriptor de archivos (`read(2)` en el descriptor de archivos falla con el error `EINVAL`).El comportamiento de votación depende de si `PIDFD_THREAD` flag fue utilizado al obtener el descriptor de archivos:

•

: Con `PIDFD_THREAD`, el descriptor de archivos se puede leer cuando la tarea sale y se convierte en un zombi, incluso si el grupo de hilos no está vacío.

•

: Sin `PIDFD_THREAD`, el descriptor de archivos se puede leer sólo cuando el último hilo en el grupo de hilo sale.

•

: Si el descriptor de archivos `PID` se refiere a un niño del proceso invocante, entonces se puede esperar utilizando `waitid(2)`.

•

: La llamada al sistema `pidfd_getfd(2)` puede utilizarse para obtener un duplicado de un descriptor de archivo de otro proceso a que se refiere un descriptor de archivos `PID`.

•

: Un descriptor de archivos `PID` puede ser utilizado como el argumento de `setns(2)` para pasar a uno o más de los mismos espacios de nombres como el proceso a que se refiere el descriptor de archivo.

•

: Un descriptor de archivos `PID` puede ser utilizado como el argumento de `process_madvise(2)` para proporcionar asesoramiento sobre los patrones de uso de la memoria del proceso a que se refiere el descriptor de archivos.

La llamada al sistema `pidfd_open()` es la forma preferida de obtener un descriptor de archivos `PID` para un proceso ya existente. La alternativa es obtener un descriptor de archivos mediante la apertura de un directorio `/proc/`pid. Sin embargo, esta última técnica es posible sólo si se monta el sistema de archivos `proc(5)`; además, el descriptor de archivos obtenido de esta manera no es polinible y no se puede esperar con `waitid(2)`.

## Ejemplos

El programa a continuación abre un descriptor de archivos `PID` para el proceso cuyo `PID` se especifica como su argumento de línea de comandos. Luego utiliza `poll(2)` para monitorear el descriptor de archivos para la salida de proceso, como se indica en un evento `EPOLLIN`.

### Código fuente del programa

```
#define _GNU_SOURCE
#include <poll.h>
#include <stdio.h>
#include <stdlib.h>
#include <sys/syscall.h>
#include <sys/types.h>
#include <unistd.h>
static int
pidfd_open(pid_t pid, unsigned int flags)
{

    return syscall(SYS_pidfd_open, pid, flags);
}
int
main(int argc, char *argv[])
{

    int            pidfd, ready;

    struct pollfd  pollfd;

    if (argc != 2) {

        fprintf(stderr, "Usage: %s <pid>\n", argv[0]);

        exit(EXIT_SUCCESS);

    }

    pidfd = pidfd_open(atoi(argv[1]), 0);

    if (pidfd == -1) {

        perror("pidfd_open");

        exit(EXIT_FAILURE);

    }

    pollfd.fd = pidfd;

    pollfd.events = POLLIN;

    ready = poll(&pollfd, 1, -1);

    if (ready == -1) {

        perror("poll");

        exit(EXIT_FAILURE);

    }

    printf("Events (%#x): POLLIN is %sset\n", pollfd.revents,

           (pollfd.revents & POLLIN) ? "" : "not ");

    close(pidfd);

    exit(EXIT_SUCCESS);
}
```

## Véase también

`clone(2)`, `kill(2)`, `pidfd_getfd(2)`, `pidfd_send_signal(2)`, `poll(2)`, `process_madvise(2)`, `select(2)`, `setns(2)`, `waitid(2)`, `epoll(7)`

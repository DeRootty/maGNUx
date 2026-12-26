# pidfd_open(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/pidfd_open.2) · [Fuentes](../fuentes-man-pages.md)

**Cotejo directo por el asistente el 19-12-2026.** Traducción automática inicial del 17-12-2026. [Informe del lote](auditoria-semantica/cotejo-directo-038.md). Quedan pendientes la revisión humana y la validación en Linux 6.18.66. Pueden persistir errores. Para decisiones de autorización o ABI debe consultarse el original.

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

**Nota.** glibc no proporciona un envoltorio para `pidfd_open()`, por lo que es necesario usar `syscall(2)`.

## Descripción

La llamada al sistema `pidfd_open()` crea un descriptor de fichero que hace referencia a la tarea identificada por `pid`. La función devuelve ese descriptor con el indicador de cierre al ejecutar un nuevo programa (*close-on-exec*) activado.

El argumento `flags` vale 0 o contiene los siguientes indicadores.

- `PIDFD_NONBLOCK` (desde Linux 5.10). Devuelve un descriptor no bloqueante. Si la tarea a la que hace referencia aún no ha terminado, un intento de esperar mediante `waitid(2)` sobre ese descriptor devolverá inmediatamente el error `EAGAIN` sin bloquearse.
- `PIDFD_THREAD` (desde Linux 6.9). Crea un descriptor que hace referencia a un hilo concreto en lugar de a un proceso (líder del grupo de hilos). Si se omite este indicador, `pid` debe identificar un proceso.

## Valor de retorno

En caso de éxito, `pidfd_open()` devuelve un descriptor de fichero (un entero no negativo). En caso de error, devuelve -1 y establece `errno` para indicar el error.

## Errores

- `EINVAL`. El valor de `flags` no es válido.
- `EINVAL`. El valor de `pid` no es válido.
- `EMFILE`. Se alcanzó el límite por proceso de descriptores de fichero abiertos (véase `RLIMIT_NOFILE` en `getrlimit(2)`).
- `ENFILE`. Se alcanzó el límite global del sistema para el número total de ficheros abiertos.
- `ENODEV`. El sistema de archivos de inodos anónimos no está disponible en este núcleo.
- `ENOMEM`. No había suficiente memoria del núcleo disponible.
- `ESRCH`. El proceso especificado por `pid` no existe.

## Estándares

Linux.

## Historia

Linux 5.3.

## Notas

La siguiente secuencia de código se puede utilizar para obtener un descriptor de archivos para el proceso hijo creado por `fork(2)`:

```
pid = fork();
if (pid > 0) {     /* If parent */

    pidfd = pidfd_open(pid, 0);

    ...
}
```

Aunque el hijo ya haya terminado al llamar a `pidfd_open()`, su PID no se habrá reutilizado y el descriptor devuelto hará referencia al proceso zombi resultante. Esta garantía exige que se cumplan las tres condiciones siguientes.

- No se ha establecido explícitamente la disposición de `SIGCHLD` en `SIG_IGN` (véase `sigaction(2)`).
- No se especificó `SA_NOCLDWAIT` al instalar un manejador para `SIGCHLD` ni al fijar la disposición de esa señal en `SIG_DFL` (véase `sigaction(2)`).
- Ninguna otra parte del programa ha recogido el estado de terminación del zombi, por ejemplo, mediante un manejador de señales ejecutado de forma asíncrona o mediante `wait(2)` u otra llamada similar en otro hilo.

Si falla alguna de estas condiciones, se recomienda crear el proceso hijo y el descriptor de fichero de PID que lo identifica en una misma llamada a `clone(2)` con el indicador `CLONE_PIDFD`.

### Usos de los descriptores de fichero de PID

Un descriptor de fichero de PID devuelto por `pidfd_open()` (o por `clone(2)` con el indicador `CLONE_PID`) permite los siguientes usos.

- Enviar una señal al proceso identificado por el descriptor mediante `pidfd_send_signal(2)`.
- Vigilar el descriptor mediante `poll(2)`, `select(2)` y `epoll(7)`. Cuando la tarea termina y pasa al estado zombi, estas interfaces indican que el descriptor está listo para lectura (`EPOLLIN`). Cuando se recoge el estado de terminación de la tarea, generan un evento de desconexión (`EPOLLHUP`). En la implementación actual no se puede leer ningún dato del descriptor. Una llamada a `read(2)` sobre él falla con `EINVAL`. La notificación de disponibilidad para lectura depende del uso de `PIDFD_THREAD` al obtener el descriptor.
  - Con `PIDFD_THREAD`, se notifica cuando la tarea termina y pasa al estado zombi, incluso si aún quedan hilos en el grupo.
  - Sin `PIDFD_THREAD`, solo se notifica cuando termina el último hilo del grupo.
- Esperar mediante `waitid(2)` si el descriptor identifica a un hijo del proceso invocante.
- Obtener mediante `pidfd_getfd(2)` un duplicado de un descriptor de fichero de otro proceso identificado por el descriptor de PID.
- Pasar el descriptor de PID como argumento a `setns(2)` para entrar en uno o varios de los espacios de nombres del proceso al que hace referencia.
- Pasar el descriptor de PID a `process_madvise(2)` para proporcionar indicaciones sobre los patrones de uso de memoria del proceso al que hace referencia.

La llamada al sistema `pidfd_open()` es el método preferido para obtener un descriptor de fichero de PID de un proceso ya existente. La alternativa consiste en abrir un directorio `/proc/pid`. Esta técnica solo es posible si está montado el sistema de archivos `proc(5)`. Además, el descriptor obtenido así no admite la supervisión mediante `poll(2)` ni la espera mediante `waitid(2)`.

## Ejemplos

El programa siguiente abre un descriptor de fichero de PID para el proceso cuyo PID se indica como argumento de la línea de órdenes. A continuación utiliza `poll(2)` para vigilar el descriptor y detectar la terminación del proceso, indicada por un evento `EPOLLIN`.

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

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->

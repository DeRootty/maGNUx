# poll(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/poll.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2006-2019, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/poll.2`; SHA-256 `5b25095965996ebe6d115af4d4086892bd1774a0dc3215fa223630359b081b57`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 13; segmentos con conservación literal por fragmentos: 0.

## Nombre

`poll, ppoll` - esperar un evento en un descriptor de archivos

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <poll.h>
```

```
int poll(struct pollfd *fds, nfds_t nfds, int timeout);
```

```
#define _GNU_SOURCE         /* See feature_test_macros(7) */
#include <poll.h>
```

```
int ppoll(struct pollfd *fds, nfds_t nfds,
          const struct timespec *_Nullable tmo_p,
          const sigset_t *_Nullable sigmask);
```

## Descripción

`poll()` realiza una tarea similar a `select(2)`: espera que uno de los descriptores de archivos esté listo para realizar I/O. El `epoll(7)` `API` ejecuta una tarea similar, pero ofrece características más allá de las que se encuentran en `poll()`.

El conjunto de descriptores de archivos que se monitorizará se especifica en el argumento `fds`, que es una variedad de estructuras del siguiente formulario:

```
struct pollfd {

    int   fd;         /* file descriptor */

    short events;     /* requested events */

    short revents;    /* returned events */
};
```

El callador debe especificar el número de elementos en el array `fds` en `nfds`.

El campo `fd` contiene un descriptor de archivos para un archivo abierto. Si este campo es negativo, entonces el campo correspondiente `events` es ignorado y el campo `revents` devuelve cero. (Esto proporciona una manera fácil de ignorar un descriptor de archivos para una sola llamada `poll()`: simplemente establecer el campo `fd` a su complemento bitwise.)

El campo `events` es un parámetro de entrada, una máscara de bits que especifica los eventos que la aplicación está interesada para el descriptor de archivos `fd`. Este campo puede ser especificado como cero, en cuyo caso los únicos eventos que pueden ser devueltos en `revents` son `POLLHUP`, `POLLERR`, y `POLLNVAL` (ver abajo).

El campo `revents` es un parámetro de salida, lleno por el núcleo con los eventos que realmente ocurrieron. Los bits devueltos en `revents` pueden incluir cualquiera de los especificados en `events`, o uno de los valores `POLLERR`, `POLLHUP`, o `POLLNVAL`. (Estos tres bits no tienen sentido en el campo `events`, y se establecerán en el campo `revents` cuando la condición correspondiente sea verdadera).

Si ninguno de los eventos solicitados (y ningún error) ha ocurrido para cualquiera de los descriptores del archivo, entonces `poll()` bloques hasta que uno de los eventos ocurre.

El argumento `timeout` especifica el número de milisegundos que `poll()` debe bloquear esperando que un descriptor de archivo se prepare. La llamada bloqueará hasta:

•

: un descriptor de archivos se hace listo;

•

: la llamada es interrumpida por un manipulador de señal; o

•

: el tiempo de salida expira.

Ser "listo" significa que la operación solicitada no bloqueará; por lo tanto, `poll()`ing archivos regulares, dispositivos de bloqueo y otros archivos sin encuesta razonable semántica siempre regresa al instante como listo para leer y escribir.

Tenga en cuenta que el intervalo `timeout` se redondeará hasta la granularidad del reloj del sistema, y los retrasos de programación del núcleo significan que el intervalo de bloqueo puede sobrecorrirse por una pequeña cantidad. Especificar un valor negativo en `timeout` significa un tiempo infinito. Especificar un `timeout` de cero causas `poll()` para regresar inmediatamente, incluso si no hay descriptores de archivos listos.

Los bits que pueden ser fijados/retornados en `events` y `revents` se definen en `<poll.h>`:

`POLLIN`

: Hay datos que leer.

`POLLPRI`

: Hay una condición excepcional en el descriptor de archivo. Posibilidades incluyen:

•

: Hay datos fuera de banda en un `TCP` socket (ver `tcp(7)`).

•

: Un maestro pseudoterminal en modo paquete ha visto un cambio de estado en el esclavo (ver `ioctl_tty(2)`).

•

: Se ha modificado un archivo `cgroup.events` (véase `cgroups(7)`).

`POLLOUT`

: La escritura es posible ahora, aunque un escribir más grande que el espacio disponible en un socket o tubería todavía bloqueará (a menos que `O_NONBLOCK` se establece).

`POLLRDHUP` (desde Linux 2.6.17)

: Stream socket conexión cerrada por pares, o cerrar la escritura de la mitad de conexión. La macro de prueba `_GNU_SOURCE` función debe definirse (antes de incluir cualquier fichero de cabecera) para obtener esta definición.

`POLLERR`

: Condición de error (sólo regresado en `revents`; ignorado en `events`). Este bit también se establece para un descriptor de archivo que se refiere al final de escritura de una tubería cuando el final de lectura ha sido cerrado.

`POLLHUP`

: Cuelga (sólo regresado en `revents`; ignorado en `events`). Tenga en cuenta que cuando la lectura de un canal como una tubería o un flujo socket, este evento simplemente indica que el par cerró su final del canal. Leído subsiguiente del canal devolverá 0 (fin de archivo) sólo después de que todos los datos pendientes en el canal se hayan consumido.

`POLLNVAL`

: Solicitud inválida: `fd` no abierta (sólo regresado en `revents`; ignorado en `events`).

Cuando se compilan con `_XOPEN_SOURCE` definido, también se dispone de lo siguiente, que no transmite más información más allá de los bits mencionados anteriormente:

`POLLRDNORM`

: Equivalente a `POLLIN`.

`POLLRDBAND`

: Los datos de banda prioritaria pueden leerse (generalmente no usarse en Linux).

`POLLWRNORM`

: Equivalente a `POLLOUT`.

`POLLWRBAND`

: Los datos prioritarios pueden ser escritos.

Linux también sabe, pero no utiliza `POLLMSG`.

### `ppoll()`

La relación entre `poll()` y `ppoll()` es análoga a la relación entre `select(2)` y `pselect(2)`: como `pselect(2)`, `ppoll()` permite una aplicación para esperar con seguridad hasta que un descriptor de archivos se prepare o hasta que se detecte una señal.

Aparte de la diferencia en la precisión del argumento `timeout`, la siguiente llamada `ppoll()`:

```
ready = ppoll(&fds, nfds, tmo_p, &sigmask);
```

es casi equivalente a `atomically` ejecutando las siguientes llamadas:

```
sigset_t origmask;
int timeout;
timeout = (tmo_p == NULL) ? -1 :

          (tmo_p->tv_sec * 1000 + tmo_p->tv_nsec / 1000000);
pthread_sigmask(SIG_SETMASK, &sigmask, &origmask);
ready = poll(&fds, nfds, timeout);
pthread_sigmask(SIG_SETMASK, &origmask, NULL);
```

El segmento de código anterior se describe como `nearly` equivalente porque mientras que un valor negativo `timeout` para `poll()` se interpreta como un tiempo infinito, un valor negativo expresado en ``tmo_p* resulta en un error de `ppoll()`.

Vea la descripción de `pselect(2)` para una explicación de por qué `ppoll()` es necesario.

Si el argumento `sigmask` se especifica como `NULL`, entonces no se realiza ninguna manipulación de máscara de señal (y por lo tanto `ppoll()` difiere de `poll()` sólo en la precisión del argumento `timeout`).

El argumento `tmo_p` especifica un límite superior en la cantidad de tiempo que `ppoll()` bloqueará. Este argumento es un puntero a una estructura `timespec(3)`.

Si `tmo_p` se especifica como `NULL`, entonces `ppoll()` puede bloquear indefinidamente.

## Valor de retorno

En caso de éxito, `poll()` devuelve un valor no negativo que es el número de elementos en el `pollfds` cuyos campos `revents` se han fijado a un valor no cero (indicando un evento o un error). Un valor de retorno de cero indica que el sistema se ha programado antes de que cualquier descriptor de archivos se haya preparado.

En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

## Errores

`EFAULT`

: `fds` puntos fuera del espacio de dirección accesible del proceso. La matriz dada como argumento no estaba contenida en el espacio de dirección del programa de llamadas.

`EINTR`

: Una señal ocurrió antes de cualquier evento solicitado; véase `signal(7)`.

`EINVAL`

: El valor `nfds` supera el valor `RLIMIT_NOFILE`.

`EINVAL`

: (`ppoll()`) El valor de tiempo de salida expresado en ``tmo_p* es inválido (negativo).

`ENOMEM`

: Incapaz de asignar memoria para estructuras de datos del núcleo.

## Versiones

En algunos otros sistemas `UNIX`, `poll()` puede fallar con el error `EAGAIN` si el sistema no asigna recursos internos del kernel, en lugar de `ENOMEM` como Linux lo hace. `POSIX` permite este comportamiento. Los programas portátiles pueden desear comprobar por `EAGAIN` y bucle, al igual que con `EINTR`.

Algunas implementaciones definen la constante no estándar `INFTIM` con el valor -1 para uso como `timeout` para `poll()`. Esta constante no se proporciona en glibc.

### Diferencias de biblioteca/canal C

La llamada al sistema Linux `ppoll()` modifica su argumento `tmo_p`. Sin embargo, la función de envoltura glibc oculta este comportamiento utilizando una variable local para el argumento de timeout que se transmite a la llamada al sistema. Por lo tanto, la función glibc `ppoll()` no modifica su argumento `tmo_p`.

La llamada al sistema cruda `ppoll()` tiene un quinto argumento, `size_t sigsetsize`, que especifica el tamaño en bytes del argumento `sigmask`. La función glibc `ppoll()` wrapper especifica este argumento como un valor fijo (igual a `sizeof(kernel_sigset_t)`). Véase `sigprocmask(2)` para una discusión sobre las diferencias entre el núcleo y la noción de libc del sigset.

## Estándares

`POSIX.1`-2024.

## Historia

`poll()`

: `POSIX.1`-2001. Linux 2.1.23.

: En núcleos antiguos que carecen de esta llamada al sistema, la función glibc `poll()` wrapper proporciona emulación utilizando `select(2)`.

`ppoll()`

: `POSIX.1`-2024. Linux 2.6.16, glibc 2.4.

## Notas

La operación de `poll()` y `ppoll()` no se ve afectada por el indicador `O_NONBLOCK`.

Para una discusión de lo que puede suceder si un descriptor de archivo que está siendo monitorizado por `poll()` está cerrado en otro hilo, vea `select(2)`.

## Fallos

Vea el debate de notificaciones de preparación espuriosas bajo la sección `BUGS` de `select(2)`.

## Ejemplos

El programa a continuación abre cada uno de los archivos nombrados en sus argumentos de línea de comandos y monitorea los descriptores de archivo resultantes para la preparación para leer (`POLLIN`). El programa se enrolla, utilizando repetidamente `poll()` para monitorear los descriptores de archivos, imprimiendo el número de descriptores de archivos listos a su regreso.

•

: muestra el campo devuelto `revents` en forma legible por humanos;

•

: si el descriptor de archivos es legible, lee algunos datos de él, y muestra que los datos sobre la salida estándar; y

•

: si el descriptor de archivos no era legible, pero algún otro evento ocurrió (presumiblemente `POLLHUP`), cierra el descriptor de archivo.

Supongamos que ejecutamos el programa en una terminal, pidiéndole que abra una `FIFO`:

```
$ mkfifo myfifo;
$ ./poll_input myfifo;
```

En una segunda ventana terminal, abrimos la `FIFO` para escribir, le escribimos algunos datos, y cerramos la `FIFO`:

```
$ echo aaaaabbbbbccccc > myfifo;
```

En el terminal donde estamos ejecutando el programa, entonces veríamos:

```
Opened "myfifo" on fd 3
About to poll()
Ready: 1

  fd=3; events: POLLIN POLLHUP

    read 10 bytes: aaaaabbbbb
About to poll()
Ready: 1

  fd=3; events: POLLIN POLLHUP

    read 6 bytes: ccccc
About to poll()
Ready: 1

  fd=3; events: POLLHUP

    closing fd 3
All file descriptors closed.  Bye.
```

En la salida anterior, vemos que `poll()` regresó tres veces:

•

: En el primer retorno, los bits devueltos en el campo `revents` fueron `POLLIN`, indicando que el descriptor de archivos es legible, y `POLLHUP`, indicando que el otro extremo de la `FIFO` ha sido cerrado. El programa entonces consumió algunas de las entradas disponibles.

•

: El segundo retorno de `poll()` también indicó `POLLIN` y `POLLHUP`; el programa consumió el último de la entrada disponible.

•

: En el retorno final, `poll()` indicó sólo `POLLHUP` en el `FIFO`, en cuyo punto se cerró el descriptor de archivo y el programa terminó.

### Código fuente del programa

```
/* poll_input.c

   Licensed under GNU General Public License v2 or later.
*/
#include <err.h>
#include <fcntl.h>
#include <poll.h>
#include <stdio.h>
#include <stdlib.h>
#include <sys/types.h>
#include <unistd.h>
int
main(int argc, char *argv[])
{

    int            ready;

    char           buf[10];

    nfds_t         num_open_fds, nfds;

    ssize_t        s;

    struct pollfd  *pfds;

    if (argc < 2) {

       fprintf(stderr, "Usage: %s file...\n", argv[0]);

       exit(EXIT_FAILURE);

    }

    num_open_fds = nfds = argc - 1;

    pfds = calloc(nfds, sizeof(struct pollfd));

    if (pfds == NULL)

        err(EXIT_FAILURE, "malloc");

    /* Open each file on command line, and add it to 'pfds' array.  */

    for (nfds_t j = 0; j < nfds; j++) {

        pfds[j].fd = open(argv[j + 1], O_RDONLY);

        if (pfds[j].fd == -1)

            err(EXIT_FAILURE, "open");

        printf("Opened \"%s\" on fd %d\n", argv[j + 1], pfds[j].fd);

        pfds[j].events = POLLIN;

    }

    /* Keep calling poll() as long as at least one file descriptor is

       open.  */

    while (num_open_fds > 0) {

        printf("About to poll()\n");

        ready = poll(pfds, nfds, -1);

        if (ready == -1)

            err(EXIT_FAILURE, "poll");

        printf("Ready: %d\n", ready);

        /* Deal with array returned by poll().  */

        for (nfds_t j = 0; j < nfds; j++) {

            if (pfds[j].revents != 0) {

                printf("  fd=%d; events: %s%s%s\n", pfds[j].fd,

                       (pfds[j].revents & POLLIN)  ? "POLLIN "  : "",

                       (pfds[j].revents & POLLHUP) ? "POLLHUP " : "",

                       (pfds[j].revents & POLLERR) ? "POLLERR " : "");

                if (pfds[j].revents & POLLIN) {

                    s = read(pfds[j].fd, buf, sizeof(buf));

                    if (s == -1)

                        err(EXIT_FAILURE, "read");

                    printf("    read %zd bytes: %.*s\n",

                           s, (int) s, buf);

                } else {                /* POLLERR | POLLHUP */

                    printf("    closing fd %d\n", pfds[j].fd);

                    if (close(pfds[j].fd) == -1)

                        err(EXIT_FAILURE, "close");

                    num_open_fds--;

                }

            }

        }

    }

    printf("All file descriptors closed.  Bye.\n");

    exit(EXIT_SUCCESS);
}
```

## Véase también

`restart_syscall(2)`, `select(2)`, `select_tut(2)`, `timespec(3)`, `epoll(7)`, `time(7)`

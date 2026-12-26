# poll(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/poll.2) · [Fuentes](../fuentes-man-pages.md)

**Cotejo directo por el asistente el 21-12-2026.** Traducción automática inicial del 17-12-2026. [Informe del lote](auditoria-semantica/cotejo-directo-078.md). Quedan pendientes la revisión humana y la validación en Linux 6.18.66. Para decisiones de autorización o ABI deben consultarse el original y la interfaz del núcleo.

Autoría: Copyright 2006-2019, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/poll.2`; SHA-256 `5b25095965996ebe6d115af4d4086892bd1774a0dc3215fa223630359b081b57`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 13; segmentos con conservación literal por fragmentos: 0.

## Nombre

`poll, ppoll` - esperar un evento en un descriptor de archivo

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

`poll()` realiza una tarea similar a `select(2)`: espera a que uno de un conjunto de descriptores de archivo esté preparado para realizar operaciones de E/S. La API `epoll(7)`, específica de Linux, realiza una tarea similar, pero ofrece prestaciones adicionales a las de `poll()`.

El conjunto de descriptores de archivo que se va a supervisar se especifica en el argumento `fds`, que es un array de estructuras de la siguiente forma.

```
struct pollfd {
    int   fd;         /* file descriptor */
    short events;     /* requested events */
    short revents;    /* returned events */
};
```

El invocante debe especificar en `nfds` el número de elementos del array `fds`.

El campo `fd` contiene un descriptor de un archivo abierto. Si este campo es negativo, se ignora el campo `events` correspondiente y el campo `revents` devuelve cero. (Esto facilita ignorar un descriptor de archivo durante una sola llamada a `poll()`: basta con asignar al campo `fd` su complemento bit a bit.)

El campo `events` es un parámetro de entrada, una máscara de bits que especifica los eventos que interesan a la aplicación para el descriptor de archivo `fd`. Este campo puede especificarse como cero, en cuyo caso los únicos eventos que pueden devolverse en `revents` son `POLLHUP`, `POLLERR` y `POLLNVAL` (véase más adelante).

El campo `revents` es un parámetro de salida que el núcleo rellena con los eventos que realmente se produjeron. Entre los bits devueltos en `revents` pueden estar cualesquiera de los especificados en `events` o alguno de los valores `POLLERR`, `POLLHUP` o `POLLNVAL`. (Estos tres bits carecen de significado en el campo `events` y se activarán en `revents` siempre que se cumpla la condición correspondiente.)

Si no se ha producido ninguno de los eventos solicitados (ni ningún error) para ninguno de los descriptores de archivo, `poll()` se bloquea hasta que se produzca uno de los eventos.

El argumento `timeout` especifica el número de milisegundos durante los que `poll()` debe permanecer bloqueada esperando a que un descriptor de archivo esté preparado. La llamada se bloqueará hasta que ocurra alguna de las siguientes condiciones.

- Un descriptor de archivo está preparado.
- Un manejador de señales interrumpe la llamada.
- Expira el tiempo de espera.

Estar «preparado» significa que la operación solicitada no se bloqueará. Por tanto, al llamar a `poll()` para archivos regulares, dispositivos de bloques u otros archivos sin una semántica razonable de sondeo, la llamada siempre retorna inmediatamente, indicando que están preparados para lectura y escritura.

El intervalo `timeout` se redondeará hacia arriba a la granularidad del reloj del sistema. Los retrasos de planificación del núcleo pueden hacer que el intervalo de bloqueo se prolongue ligeramente. Un valor negativo de `timeout` significa un tiempo de espera infinito. Si `timeout` es cero, `poll()` retorna inmediatamente, incluso si ningún descriptor de archivo está preparado.

Los bits que pueden activarse o devolverse en `events` y `revents` se definen en `<poll.h>`.

`POLLIN`

: Hay datos que leer.

`POLLPRI`

: Existe alguna condición excepcional en el descriptor de archivo. Entre las posibilidades están las siguientes.

- Hay datos fuera de banda en un socket TCP (véase `tcp(7)`).
- El extremo maestro de un pseudoterminal en modo de paquetes ha detectado un cambio de estado en el extremo esclavo (véase `ioctl_tty(2)`).
- Se ha modificado un archivo `cgroup.events` (véase `cgroups(7)`).

`POLLOUT`

: Ahora es posible escribir, aunque una escritura mayor que el espacio disponible en un socket o una tubería seguirá bloqueándose (salvo que esté activado `O_NONBLOCK`).

`POLLRDHUP` (desde Linux 2.6.17)

: El extremo remoto de un socket de flujo ha cerrado la conexión o ha cerrado su mitad de escritura. Para obtener esta definición debe definirse la macro de prueba de características `_GNU_SOURCE` antes de incluir cualquier archivo de cabecera.

`POLLERR`

: Condición de error (solo se devuelve en `revents` y se ignora en `events`). Este bit también se activa para un descriptor que hace referencia al extremo de escritura de una tubería cuando se ha cerrado su extremo de lectura.

`POLLHUP`

: Desconexión (solo se devuelve en `revents` y se ignora en `events`). Al leer de un canal como una tubería o un socket de flujo, este evento indica únicamente que el otro extremo ha cerrado su extremo del canal. Las lecturas posteriores del canal devolverán 0 (fin de archivo) solo después de consumir todos los datos pendientes en el canal.

`POLLNVAL`

: Solicitud no válida: `fd` no está abierto (solo se devuelve en `revents` y se ignora en `events`).

Al compilar con `_XOPEN_SOURCE` definido, también se dispone de los bits siguientes, que no aportan información adicional a la de los anteriores.

`POLLRDNORM`

: Equivalente a `POLLIN`.

`POLLRDBAND`

: Se pueden leer datos de banda de prioridad (generalmente no se utiliza en Linux).

`POLLWRNORM`

: Equivalente a `POLLOUT`.

`POLLWRBAND`

: Se pueden escribir datos prioritarios.

Linux también reconoce `POLLMSG`, aunque no lo utiliza.

### `ppoll()`

La relación entre `poll()` y `ppoll()` es análoga a la relación entre `select(2)` y `pselect(2)`. Al igual que `pselect(2)`, `ppoll()` permite a una aplicación esperar de forma segura hasta que un descriptor de archivo esté preparado o hasta que se capture una señal.

Aparte de la diferencia de precisión del argumento `timeout`, la siguiente llamada a `ppoll()`

```
ready = ppoll(&fds, nfds, tmo_p, &sigmask);
```

es casi equivalente a ejecutar de forma atómica las siguientes llamadas.

```
sigset_t origmask;
int timeout;

timeout = (tmo_p == NULL) ? -1 :
          (tmo_p->tv_sec * 1000 + tmo_p->tv_nsec / 1000000);
pthread_sigmask(SIG_SETMASK, &sigmask, &origmask);
ready = poll(&fds, nfds, timeout);
pthread_sigmask(SIG_SETMASK, &origmask, NULL);
```

El fragmento de código anterior se considera *casi* equivalente porque, mientras que un valor negativo de `timeout` para `poll()` se interpreta como una espera infinita, un valor negativo expresado en `*tmo_p` produce un error de `ppoll()`.

Véase la descripción de `pselect(2)` para entender por qué es necesaria `ppoll()`.

Si se especifica `NULL` como argumento `sigmask`, no se realiza ninguna modificación de la máscara de señales (y, por tanto, `ppoll()` solo difiere de `poll()` en la precisión del argumento de tiempo de espera).

El argumento `tmo_p` especifica un límite superior para el tiempo durante el que `ppoll()` permanecerá bloqueada. Este argumento es un puntero a una estructura `timespec(3)`.

Si se especifica `NULL` como `tmo_p`, `ppoll()` puede bloquearse indefinidamente.

## Valor de retorno

En caso de éxito, `poll()` devuelve un valor no negativo que representa el número de elementos del array de descriptores (denominado `pollfds` en este apartado del original) cuyos campos `revents` tienen un valor distinto de cero (lo que indica un evento o un error). Un valor de retorno de cero indica que expiró el tiempo de espera de la llamada al sistema antes de que algún descriptor de archivo estuviera preparado.

En caso de error se devuelve -1 y se establece `errno` para indicar el error.

## Errores

`EFAULT`

: `fds` apunta fuera del espacio de direcciones accesible del proceso. El array pasado como argumento no estaba contenido en el espacio de direcciones del programa invocante.

`EINTR`

: Se produjo una señal antes de que ocurriera alguno de los eventos solicitados. Véase `signal(7)`.

`EINVAL`

: El valor de `nfds` supera el valor de `RLIMIT_NOFILE`.

`EINVAL`

: (`ppoll()`) El valor del tiempo de espera expresado en `*tmo_p` no es válido (es negativo).

`ENOMEM`

: No se pudo asignar memoria para las estructuras de datos del núcleo.

## Versiones

En algunos otros sistemas UNIX, `poll()` puede fallar con el error `EAGAIN` si el sistema no logra asignar recursos internos del núcleo, en vez de devolver `ENOMEM`, como hace Linux. POSIX permite este comportamiento. Los programas portables pueden optar por comprobar si se produce `EAGAIN` y volver a intentarlo en un bucle, igual que con `EINTR`.

Algunas implementaciones definen la constante no estándar `INFTIM` con el valor -1 para utilizarla como `timeout` de `poll()`. glibc no proporciona esta constante.

### Diferencias entre la biblioteca C y el núcleo

La llamada al sistema `ppoll()` de Linux modifica su argumento `tmo_p`. Sin embargo, la función envoltorio de glibc oculta este comportamiento utilizando una variable local para el argumento de tiempo de espera que pasa a la llamada al sistema. Por tanto, la función `ppoll()` de glibc no modifica su argumento `tmo_p`.

La llamada al sistema directa `ppoll()` tiene un quinto argumento, `size_t sigsetsize`, que especifica el tamaño en bytes del argumento `sigmask`. La función envoltorio `ppoll()` de glibc especifica este argumento como un valor fijo (igual a `sizeof(kernel_sigset_t)`). Véase `sigprocmask(2)` para una explicación de las diferencias entre la noción de conjunto de señales del núcleo y la de libc.

## Estándares

POSIX.1-2024.

## Historia

`poll()`

: POSIX.1-2001. Linux 2.1.23.

: En núcleos antiguos que carecen de esta llamada al sistema, la función envoltorio `poll()` de glibc proporciona una emulación mediante `select(2)`.

`ppoll()`

: POSIX.1-2024. Linux 2.6.16, glibc 2.4.

## Notas

El funcionamiento de `poll()` y `ppoll()` no se ve afectado por el indicador `O_NONBLOCK`.

Para una explicación de lo que puede suceder si se cierra en otro hilo un descriptor de archivo que `poll()` está supervisando, véase `select(2)`.

## Fallos

Véase el análisis de las notificaciones espurias de disponibilidad en el apartado BUGS de `select(2)`.

## Ejemplos

El programa siguiente abre cada uno de los archivos especificados en sus argumentos de la línea de órdenes y supervisa si los descriptores de archivo resultantes están preparados para lectura (`POLLIN`). El programa ejecuta un bucle y utiliza repetidamente `poll()` para supervisar los descriptores de archivo, mostrando al retornar el número de descriptores preparados. Para cada descriptor de archivo preparado, el programa realiza estas acciones.

- Muestra el campo `revents` devuelto en un formato legible para las personas.
- Si se puede leer del descriptor de archivo, lee algunos datos de él y los muestra en la salida estándar.
- Si no se puede leer del descriptor, pero se produjo algún otro evento (presumiblemente `POLLHUP`), cierra el descriptor de archivo.

Supongamos que ejecutamos el programa en una terminal y le pedimos que abra una FIFO.

```
$ mkfifo myfifo;
$ ./poll_input myfifo;
```

En la ventana de una segunda terminal, abrimos la FIFO para escritura, escribimos en ella algunos datos y cerramos la FIFO.

```
$ echo aaaaabbbbbccccc > myfifo;
```

En la terminal donde estamos ejecutando el programa, veríamos lo siguiente.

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

En la salida anterior vemos que `poll()` retornó tres veces.

- En el primer retorno, los bits devueltos en `revents` fueron `POLLIN`, que indica que se puede leer del descriptor de archivo, y `POLLHUP`, que indica que se ha cerrado el otro extremo de la FIFO. A continuación, el programa consumió parte de los datos de entrada disponibles.
- El segundo retorno de `poll()` también indicó `POLLIN` y `POLLHUP`. A continuación, el programa consumió el resto de los datos de entrada disponibles.
- En el último retorno, `poll()` indicó únicamente `POLLHUP` en la FIFO, momento en que se cerró el descriptor de archivo y terminó el programa.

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

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->

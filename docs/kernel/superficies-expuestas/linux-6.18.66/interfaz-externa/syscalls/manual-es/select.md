# select(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/select.2) · [Fuentes](../fuentes-man-pages.md)

**Cotejo directo por el asistente el 21-12-2026.** Traducción automática inicial del 17-12-2026. [Informe del lote](auditoria-semantica/cotejo-directo-084.md). Quedan pendientes la revisión humana y la validación en Linux 6.18.66. Para decisiones de autorización o ABI deben consultarse el original y la interfaz del núcleo.

Autoría: Copyright 1992, Drew Eckhardt <drew@cs.colorado.edu>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/select.2`; SHA-256 `df79b108d6d8d02b36a2eea013f73f1488f5c7efb20ed2d682c687ea91041673`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 13; segmentos con conservación literal por fragmentos: 1.

## Nombre

`select, pselect, FD_CLR, FD_ISSET, FD_SET, FD_ZERO, fd_set` - multiplexación síncrona de E/S

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <sys/select.h>
```

```
typedef /* ... */ fd_set;
```

```
int select(int nfds, fd_set *_Nullable restrict readfds,
           fd_set *_Nullable restrict writefds,
           fd_set *_Nullable restrict exceptfds,
           struct timeval *_Nullable restrict timeout);
```

```
void FD_CLR(int fd, fd_set *set);
int  FD_ISSET(int fd, const fd_set *set);
void FD_SET(int fd, fd_set *set);
void FD_ZERO(fd_set *set);
```

```
int pselect(int nfds, fd_set *_Nullable restrict readfds,
           fd_set *_Nullable restrict writefds,
           fd_set *_Nullable restrict exceptfds,
           const struct timespec *_Nullable restrict timeout,
           const sigset_t *_Nullable restrict sigmask);
```

Requisitos de macros de prueba de características para glibc (véase `feature_test_macros(7)`):

`pselect()`:

```


    _POSIX_C_SOURCE >= 200112L
```

## Descripción

**Advertencia:** `select()` únicamente puede supervisar descriptores de archivo cuyo número sea menor que `FD_SETSIZE` (1024) —un límite injustificadamente bajo para muchas aplicaciones modernas— y esta limitación no cambiará. En su lugar, todas las aplicaciones modernas deberían utilizar `poll(2)` o `epoll(7)`, que no tienen esta limitación.

`select()` permite que un programa supervise varios descriptores de archivo, esperando hasta que uno o más de ellos estén «listos» para alguna clase de operación de E/S (p. ej., entrada posible). Se considera que un descriptor de archivo está listo si es posible realizar una operación de E/S correspondiente (p. ej., `read(2)` o un `write(2)` suficientemente pequeño) sin bloquearse.

### `fd_set`

Tipo de estructura que puede representar un conjunto de descriptores de archivo. Según POSIX, el número máximo de descriptores de archivo en una estructura `fd_set` es el valor de la macro `FD_SETSIZE`.

### Conjuntos de descriptores de archivo

Los argumentos principales de `select()` son tres «conjuntos» de descriptores de archivo (declarados con el tipo `fd_set`), que permiten al invocante esperar tres clases de sucesos sobre el conjunto especificado de descriptores de archivo. Cada uno de los argumentos `fd_set` puede especificarse como NULL si no se ha de supervisar ningún descriptor de archivo en la clase de sucesos correspondiente.

**Obsérvese bien:** al retornar, cada conjunto de descriptores de archivo se modifica in situ para indicar qué descriptores de archivo están actualmente «listos». Por tanto, si se utiliza `select()` dentro de un bucle, los conjuntos *deben reinicializarse* antes de cada llamada.

El contenido de un conjunto de descriptores de archivo puede manipularse mediante las siguientes macros:

`FD_ZERO()`

: Esta macro vacía `set` (elimina de él todos los descriptores de archivo). Debe utilizarse como primer paso de la inicialización de un conjunto de descriptores de archivo.

`FD_SET()`

: Esta macro añade el descriptor de archivo `fd` a `set`. Añadir un descriptor de archivo que ya esté presente en el conjunto no tiene efecto y no produce un error.

`FD_CLR()`

: Esta macro elimina el descriptor de archivo `fd` de `set`. Eliminar un descriptor de archivo que no esté presente en el conjunto no tiene efecto y no produce un error.

`FD_ISSET()`

: `select()` modifica el contenido de los conjuntos según las reglas descritas más adelante. Después de llamar a `select()`, puede utilizarse la macro `FD_ISSET()` para comprobar si un descriptor de archivo sigue presente en un conjunto. `FD_ISSET()` devuelve un valor distinto de cero si el descriptor de archivo `fd` está presente en `set`, y cero si no lo está.

### Argumentos

Los argumentos de `select()` son los siguientes:

`readfds`

: Se supervisan los descriptores de archivo de este conjunto para comprobar si están listos para lectura. Un descriptor de archivo está listo para lectura si una operación de lectura no se bloqueará; en particular, un descriptor de archivo también está listo al alcanzar el final del archivo.

: Después de que `select()` retorne, se eliminarán de `readfds` todos los descriptores de archivo salvo los que estén listos para lectura.

`writefds`

: Se supervisan los descriptores de archivo de este conjunto para comprobar si están listos para escritura. Un descriptor de archivo está listo para escritura si una operación de escritura no se bloqueará. Sin embargo, aunque un descriptor de archivo indique que admite escritura, una escritura grande podría bloquearse.

: Después de que `select()` retorne, se eliminarán de `writefds` todos los descriptores de archivo salvo los que estén listos para escritura.

`exceptfds`

: Se supervisan los descriptores de archivo de este conjunto en busca de «condiciones excepcionales». Para ejemplos de algunas condiciones excepcionales, véase la explicación de `POLLPRI` en `poll(2)`.

: Después de que `select()` retorne, se eliminarán de `exceptfds` todos los descriptores de archivo salvo aquellos en los que se haya producido una condición excepcional.

`nfds`

: Este argumento debe establecerse al número más alto de descriptor de archivo de cualquiera de los tres conjuntos, más 1. Se comprueban los descriptores de archivo indicados en cada conjunto hasta ese límite (pero véase «Fallos»).

`timeout`

: El argumento `timeout` es una estructura `timeval` (que se muestra más adelante) que especifica el intervalo durante el que `select()` debe bloquearse esperando a que un descriptor de archivo esté listo. La llamada se bloqueará hasta que ocurra alguna de las siguientes circunstancias:

  - un descriptor de archivo está listo;
  - un manejador de señal interrumpe la llamada; o
  - expira el tiempo de espera.

: Obsérvese que el intervalo `timeout` se redondeará hacia arriba a la granularidad del reloj del sistema, y los retrasos de planificación del núcleo pueden hacer que el intervalo de bloqueo se exceda en una pequeña cantidad.

: Si ambos campos de la estructura `timeval` son cero, `select()` retorna inmediatamente. (Esto es útil para el sondeo.)

: Si `timeout` se especifica como NULL, `select()` se bloquea indefinidamente esperando a que un descriptor de archivo esté listo.

### `pselect()`

La llamada al sistema `pselect()` permite que una aplicación espere de forma segura hasta que un descriptor de archivo esté listo o se capture una señal.

El funcionamiento de `select()` y `pselect()` es idéntico, salvo por estas tres diferencias:

- `select()` utiliza un tiempo de espera de tipo `struct timeval` (con segundos y microsegundos), mientras que `pselect()` utiliza un `struct timespec` (con segundos y nanosegundos).
- `select()` puede actualizar el argumento `timeout` para indicar cuánto tiempo quedaba. `pselect()` no modifica este argumento.
- `select()` no tiene argumento `sigmask` y se comporta como `pselect()` cuando se llama con `sigmask` igual a NULL.

`sigmask` es un puntero a una máscara de señales (véase `sigprocmask(2)`); si no es NULL, `pselect()` sustituye primero la máscara de señales actual por aquella a la que apunta `sigmask`, después realiza la operación «select» y, finalmente, restaura la máscara de señales original. (Si `sigmask` es NULL, la máscara de señales no se modifica durante la llamada a `pselect()`.)

Aparte de la diferencia de precisión del argumento `timeout`, la siguiente llamada a `pselect()`:

```
ready = pselect(nfds, &readfds, &writefds, &exceptfds,

                timeout, &sigmask);
```

equivale a ejecutar *atómicamente* las siguientes llamadas:

```
sigset_t origmask;
pthread_sigmask(SIG_SETMASK, &sigmask, &origmask);
ready = select(nfds, &readfds, &writefds, &exceptfds, timeout);
pthread_sigmask(SIG_SETMASK, &origmask, NULL);
```

Se necesita `pselect()` porque, si se quiere esperar a que llegue una señal o a que un descriptor de archivo esté listo, se necesita una comprobación atómica para evitar condiciones de carrera. (Supóngase que el manejador de señales establece un indicador global y retorna. Una comprobación posterior de ese indicador global seguida de una llamada a `select()` podría quedar bloqueada indefinidamente si la señal llegase justo después de la comprobación, pero justo antes de la llamada. En cambio, `pselect()` permite bloquear primero las señales, procesar las señales que hayan llegado y después llamar a `pselect()` con la `sigmask` deseada, evitando la condición de carrera.)

### El tiempo de espera

El argumento `timeout` de `select()` es una estructura del siguiente tipo:

```
struct timeval {

    time_t      tv_sec;         /* seconds */

    suseconds_t tv_usec;        /* microseconds */
};
```

El argumento correspondiente de `pselect()` es una estructura `timespec(3)`.

En Linux, `select()` modifica `timeout` para reflejar la cantidad de tiempo durante la que no se ha dormido (el tiempo de espera restante); la mayoría de las demás implementaciones no lo hacen. (POSIX.1 permite cualquiera de los dos comportamientos.) Esto causa problemas tanto cuando se porta a otros sistemas operativos código de Linux que lee `timeout` como cuando se porta a Linux código que reutiliza un `struct timeval` en varias llamadas a `select()` dentro de un bucle sin reinicializarlo. Considérese `timeout` indefinido después de que `select()` retorne.

## Valor de retorno

En caso de éxito, `select()` y `pselect()` devuelven el número de descriptores de archivo contenidos en los tres conjuntos de descriptores devueltos (es decir, el número total de bits establecidos en `readfds`, `writefds` y `exceptfds`). El valor de retorno puede ser cero si el tiempo de espera expiró antes de que algún descriptor de archivo estuviera listo.

En caso de error se devuelve -1 y se establece `errno` para indicar el error; los conjuntos de descriptores de archivo no se modifican, y `timeout` queda indefinido.

## Errores

`EBADF`

: Se especificó un descriptor de archivo no válido en alguno de los conjuntos. (Quizá un descriptor de archivo que ya estaba cerrado o uno en el que se ha producido un error.) Sin embargo, véase «Fallos».

`EINTR`

: Se capturó una señal; véase `signal(7)`.

`EINVAL`

: `nfds` es negativo o supera el límite de recursos `RLIMIT_NOFILE` (véase `getrlimit(2)`).

`EINVAL`

: El valor contenido en `timeout` no es válido.

`ENOMEM`

: No ha sido posible reservar memoria para las tablas internas.

## Versiones

En algunos otros sistemas UNIX, `select()` puede fallar con el error `EAGAIN` si el sistema no consigue reservar recursos internos del núcleo, en lugar de devolver `ENOMEM`, como hace Linux. POSIX especifica este error para `poll(2)`, pero no para `select()`. Los programas portables podrían comprobar si se produce `EAGAIN` y repetir la llamada en un bucle, al igual que con `EINTR`.

## Estándares

POSIX.1-2024.

## Historia

`select()`

: POSIX.1-2001, 4.4BSD (apareció por primera vez en 4.2BSD).

: Generalmente puede portarse desde y hacia sistemas que no sean BSD pero que admitan clones de la capa de sockets de BSD (incluidas las variantes de System V). Obsérvese, sin embargo, que la variante de System V suele establecer la variable del tiempo de espera antes de retornar, pero la variante de BSD no lo hace.

`pselect()`

: Linux 2.6.16. POSIX.1g, POSIX.1-2001.

: Antes de ello, se emulaba en glibc (pero véase «Fallos»).

`fd_set`

: POSIX.1-2001.

## Notas

El siguiente archivo de cabecera también proporciona el tipo `fd_set`: `<sys/time.h>`.

Un `fd_set` es un búfer de tamaño fijo. Ejecutar `FD_CLR()` o `FD_SET()` con un valor de `fd` negativo, igual o mayor que `FD_SETSIZE`, provoca un comportamiento indefinido. Además, POSIX requiere que `fd` sea un descriptor de archivo válido.

El funcionamiento de `select()` y `pselect()` no se ve afectado por el indicador `O_NONBLOCK`.

### La técnica de la autotubería (self-pipe trick)

En los sistemas que carecen de `pselect()`, puede lograrse una captura fiable de señales (y más portable) mediante la técnica de la autotubería. En esta técnica, un manejador de señales escribe un byte en una tubería cuyo otro extremo supervisa `select()` en el programa principal. (Para evitar un posible bloqueo al escribir en una tubería que puede estar llena, o al leer de una tubería que puede estar vacía, se utiliza E/S no bloqueante al leer de la tubería y escribir en ella.)

### Emulación de `usleep(3)`

Antes de la aparición de `usleep(3)`, había código que utilizaba una llamada a `select()` con los tres conjuntos vacíos, `nfds` igual a cero y `timeout` distinto de NULL como una forma bastante portable de dormir con precisión inferior a un segundo.

### Correspondencia entre las notificaciones de `select()` y `poll()`

En el código fuente del núcleo Linux se encuentran las siguientes definiciones, que muestran la correspondencia entre las notificaciones de lectura posible, escritura posible y condición excepcional de `select()` y las notificaciones de sucesos proporcionadas por `poll(2)` y `epoll(7)`:

```
#define POLLIN_SET  (EPOLLRDNORM | EPOLLRDBAND | EPOLLIN |

                     EPOLLHUP | EPOLLERR)

                   /* Ready for reading */
#define POLLOUT_SET (EPOLLWRBAND | EPOLLWRNORM | EPOLLOUT |

                     EPOLLERR)

                   /* Ready for writing */
#define POLLEX_SET  (EPOLLPRI)

                   /* Exceptional condition */
```

### Aplicaciones multihilo

Si se cierra en otro hilo un descriptor de archivo que está supervisando `select()`, el resultado no está especificado. En algunos sistemas UNIX, `select()` se desbloquea y retorna indicando que el descriptor de archivo está listo (una operación de E/S posterior probablemente fallará con un error, salvo que otro proceso reabra el descriptor de archivo entre el momento en que `select()` retornó y el momento en que se realiza la operación de E/S). En Linux (y algunos otros sistemas), cerrar el descriptor de archivo en otro hilo no tiene efecto sobre `select()`. En resumen, cualquier aplicación que dependa de un comportamiento concreto en este supuesto debe considerarse defectuosa.

### Diferencias entre la biblioteca C y el núcleo

El núcleo Linux permite conjuntos de descriptores de archivo de tamaño arbitrario y determina la longitud de los conjuntos que se van a comprobar a partir del valor de `nfds`. Sin embargo, en la implementación de glibc, el tipo `fd_set` tiene un tamaño fijo. Véase también «Fallos».

La interfaz `pselect()` descrita en esta página está implementada por glibc. La llamada al sistema Linux subyacente se denomina `pselect6()`. Esta llamada al sistema tiene un comportamiento algo distinto del de la función envoltorio de glibc.

La llamada al sistema Linux `pselect6()` modifica su argumento `timeout`. Sin embargo, la función envoltorio de glibc oculta este comportamiento utilizando una variable local como argumento de tiempo de espera que se pasa a la llamada al sistema. Por tanto, la función `pselect()` de glibc no modifica su argumento `timeout`; este es el comportamiento que exige POSIX.1-2001.

El último argumento de la llamada al sistema `pselect6()` no es un puntero `sigset_t *`, sino una estructura de la siguiente forma:

```
struct {

    const kernel_sigset_t *ss;   /* Pointer to signal set */

    size_t ss_len;               /* Size (in bytes) of object

                                    pointed to by 'ss' */
};
```

Esto permite que la llamada al sistema obtenga tanto un puntero al conjunto de señales como su tamaño, teniendo en cuenta que la mayoría de las arquitecturas admiten como máximo seis argumentos en una llamada al sistema. Véase `sigprocmask(2)` para conocer la diferencia entre el concepto de conjunto de señales del núcleo y el de libc.

### Detalles históricos de glibc

glibc 2.0 proporcionaba una versión incorrecta de `pselect()` que no aceptaba un argumento `sigmask`.

Desde glibc 2.1 hasta glibc 2.2.1, es necesario definir `_GNU_SOURCE` para obtener la declaración de `pselect()` de `<sys/select.h>`.

## Fallos

POSIX permite que una implementación defina un límite superior, anunciado mediante la constante `FD_SETSIZE`, para el intervalo de descriptores de archivo que pueden especificarse en un conjunto de descriptores de archivo. El núcleo Linux no impone un límite fijo, pero la implementación de glibc hace que `fd_set` sea un tipo de tamaño fijo, con `FD_SETSIZE` definido como 1024 y las macros `FD_*()` operando conforme a ese límite. Para supervisar descriptores de archivo mayores que 1023, utilícese `poll(2)` o `epoll(7)` en su lugar.

La implementación de los argumentos `fd_set` como argumentos de entrada y salida (value-result) es un error de diseño que se evita en `poll(2)` y `epoll(7)`.

Según POSIX, `select()` debe comprobar todos los descriptores de archivo especificados en los tres conjuntos de descriptores de archivo, hasta el límite `nfds-1`. Sin embargo, la implementación actual ignora cualquier descriptor de archivo de dichos conjuntos cuyo número sea mayor que el máximo número de descriptor de archivo que el proceso tenga abierto en ese momento. Según POSIX, cualquiera de esos descriptores de archivo que se especifique en alguno de los conjuntos debería provocar el error `EBADF`.

A partir de glibc 2.1, glibc proporcionaba una emulación de `pselect()` implementada mediante `sigprocmask(2)` y `select()`. Esa implementación seguía siendo vulnerable precisamente a la condición de carrera que `pselect()` se diseñó para impedir. Las versiones modernas de glibc utilizan la llamada al sistema `pselect()` (sin esa condición de carrera) en los núcleos que la proporcionan.

En Linux, `select()` puede indicar que un descriptor de archivo de socket está «listo para lectura», aunque una lectura posterior se bloquee. Esto puede suceder, por ejemplo, cuando han llegado datos, pero al examinarlos se comprueba que tienen una suma de comprobación incorrecta y se descartan. Puede haber otras circunstancias en las que se indique erróneamente que un descriptor de archivo está listo. Por tanto, puede ser más seguro utilizar `O_NONBLOCK` en los sockets que no deban bloquearse.

En Linux, `select()` también modifica `timeout` si un manejador de señales interrumpe la llamada (es decir, cuando retorna con el error `EINTR`). POSIX.1 no permite esto. La llamada al sistema Linux `pselect()` tiene el mismo comportamiento, pero el envoltorio de glibc lo oculta copiando internamente `timeout` a una variable local y pasando esa variable a la llamada al sistema.

## Ejemplos

```
#include <stdio.h>
#include <stdlib.h>
#include <sys/select.h>
#include <sys/time.h>
int
main(void)
{

    int             retval;

    fd_set          rfds;

    struct timeval  tv;

    /* Watch stdin (fd 0) to see when it has input.  */

    FD_ZERO(&rfds);

    FD_SET(0, &rfds);

    /* Wait up to five seconds.  */

    tv.tv_sec = 5;

    tv.tv_usec = 0;

    retval = select(1, &rfds, NULL, NULL, &tv);

    /* Don't rely on the value of tv now! */

    if (retval == -1)

        perror("select()");

    else if (retval)

        printf("Data is available now.\n");

        /* FD_ISSET(0, &rfds) will be true.  */

    else

        printf("No data within five seconds.\n");

    exit(EXIT_SUCCESS);
}
```

## Véase también

`accept(2)`, `connect(2)`, `poll(2)`, `read(2)`, `recv(2)`, `restart_syscall(2)`, `send(2)`, `sigprocmask(2)`, `write(2)`, `timespec(3)`, `epoll(7)`, `time(7)`

Para un tutorial con explicaciones y ejemplos, véase `select_tut(2)`.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->

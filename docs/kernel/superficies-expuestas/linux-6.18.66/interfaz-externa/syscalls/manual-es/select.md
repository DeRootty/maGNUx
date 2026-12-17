# select(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/select.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 1992, Drew Eckhardt <drew@cs.colorado.edu>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/select.2`; SHA-256 `df79b108d6d8d02b36a2eea013f73f1488f5c7efb20ed2d682c687ea91041673`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 13; segmentos con conservación literal por fragmentos: 1.

## Nombre

`select, pselect, FD_CLR, FD_ISSET, FD_SET, FD_ZERO, fd_set` - multixing I/O sincronizado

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

Requisitos para el análisis de imágenes para el macro (ver `feature_test_macros(7)`):

`pselect()`:

```


    _POSIX_C_SOURCE >= 200112L
```

## Descripción

`WARNING`: `select()` puede monitorizar solamente los números descriptores de ficheros que son inferiores a `FD_SETSIZE` (1024)—un límite injustificado para muchas aplicaciones modernas—y esta limitación no cambiará. Todas las aplicaciones modernas deben usar `poll(2)` o `epoll(7)`, que no sufren esta limitación.

`select()` permite un programa para monitorear múltiples descriptores de archivos, esperando hasta que uno o más de los descriptores de archivos se vuelvan "listos" para alguna clase de operación I/O (por ejemplo, entrada posible). Un descriptor de archivos se considera listo si es posible realizar una operación I/O correspondiente (por ejemplo, `read(2)`, o un `write(2)` suficientemente pequeño) sin bloqueo.

### `fd_set`

Un tipo de estructura que puede representar un conjunto de descriptores de archivos. Según `POSIX`, el número máximo de descriptores de archivos en una estructura `fd_set` es el valor de la macro `FD_SETSIZE`.

### Juego de descriptor de archivos

Los principales argumentos de `select()` son tres "sets" de descriptores de archivos (declarados con el tipo `fd_set`), que permiten al callador esperar tres clases de eventos en el conjunto especificado de descriptores de archivos. Cada uno de los argumentos `fd_set` puede ser especificado como `NULL` si no hay descriptores de archivo que se deben observar para la clase correspondiente de eventos.

Nota bien: A su regreso, cada uno de los conjuntos descriptor de archivos se modifica en su lugar para indicar qué descriptores de archivo están actualmente "listos". Por lo tanto, si se utiliza `select()` dentro de un bucle, los conjuntos deben ser reinicializados antes de cada llamada.

El contenido de un conjunto descriptor de archivos se puede manipular utilizando los siguientes macros:

`FD_ZERO()`

: Esta macro se aclara (remove todos los descriptores de archivos de) `set`. Debe ser empleado como el primer paso en la inicialización de un conjunto descriptor de archivos.

`FD_SET()`

: Esta macro añade el descriptor de archivos `fd` a `set`. Añadiendo un descriptor de archivos que ya está presente en el conjunto es un no-op, y no produce un error.

`FD_CLR()`

: Esta macro elimina el descriptor de archivos `fd` de `set`. La eliminación de un descriptor de archivos que no está presente en el conjunto es un no-op, y no produce un error.

`FD_ISSET()`

: `select()` modifica el contenido de los sets según las reglas descritas a continuación. Después de llamar a `select()`, el macro `FD_ISSET()` puede ser utilizado para probar si un descriptor de archivos sigue presente en un conjunto. `FD_ISSET()` devuelve nozero si el descriptor de archivos `fd` está presente en `set`, y cero si no lo es.

### Argumentos

Los argumentos de `select()` son los siguientes:

`readfds`

: Los descriptores de archivo en este conjunto se observan para ver si están listos para leer. Un descriptor de archivos está listo para leer si una operación de lectura no bloqueará; en particular, un descriptor de archivos también está listo en el extremo del archivo.

: Después de que `select()` haya regresado, `readfds` será desbloqueado de todos los descriptores de archivos excepto para aquellos que estén listos para leer.

`writefds`

: Los descriptores de archivo en este conjunto se observan para ver si están listos para escribir. Un descriptor de archivos está listo para escribir si una operación de escritura no bloqueará. Sin embargo, incluso si un descriptor de archivo indica como writable, un gran escrito puede todavía bloquear.

: Después de que `select()` haya regresado, `writefds` será despejado de todos los descriptores de archivos excepto para aquellos que estén listos para escribir.

`exceptfds`

: Los descriptores de archivo en este conjunto se observan para "condiciones excepcionales". Para ejemplos de algunas condiciones excepcionales, vea la discusión de `POLLPRI` en `poll(2)`.

: Después de que `select()` haya regresado, `exceptfds` será despejado de todos los descriptores de archivos excepto aquellos para los cuales se ha producido una condición excepcional.

`nfds`

: Este argumento debe ser fijado al descriptor de ficheros más numerado en cualquiera de los tres sets, más 1. Los descriptores de fichero indicados en cada conjunto son revisados, hasta este límite (pero véase `BUGS`).

`timeout`

: El argumento `timeout` es una estructura `timeval` (mostrada abajo) que especifica el intervalo que `select()` debe bloquear esperando que un descriptor de archivo se prepare. La llamada bloqueará hasta:

•

: un descriptor de archivos se hace listo;

•

: la llamada es interrumpida por un manipulador de señal; o

•

: el tiempo de salida expira.

: Tenga en cuenta que el intervalo `timeout` se redondeará hasta la granularidad del reloj del sistema, y los retrasos de programación del núcleo significan que el intervalo de bloqueo puede sobrecorrirse por una pequeña cantidad.

: Si ambos campos de la estructura `timeval` son cero, entonces `select()` regresa inmediatamente. (Esto es útil para la votación.)

: Si `timeout` se especifica como `NULL`, `select()` bloques esperando indefinidamente un descriptor de archivos para estar listo.

### `pselect()`

La llamada al sistema `pselect()` permite una aplicación para esperar con seguridad hasta que un descriptor de archivos se prepare o hasta que se detecte una señal.

La operación de `select()` y `pselect()` es idéntica, aparte de estas tres diferencias:

•

: `select()` utiliza un timeout que es un timeval de struct (con segundos y microsegundos), mientras que `pselect()` utiliza una especie de tiempo de struct (con segundos y nanosegundos).

•

: `select()` puede actualizar el argumento `timeout` para indicar cuánto tiempo se quedó. `pselect()` no cambia este argumento.

•

: `select()` no tiene argumento `sigmask`, y se comporta como `pselect()` llamado con `NULL` `sigmask`.

`sigmask` es un puntero a una máscara de señal (ver `sigprocmask(2)`); si no es `NULL`, entonces `pselect()` reemplaza primero la máscara de señal actual por el apuntado por `sigmask`, entonces hace la función "seleccionar" y luego restaura la máscara de señal original. (Si `sigmask` es `NULL`, la máscara de señal no se modifica durante la llamada `pselect()`.)

Aparte de la diferencia en la precisión del argumento `timeout`, la siguiente llamada `pselect()`:

```
ready = pselect(nfds, &readfds, &writefds, &exceptfds,

                timeout, &sigmask);
```

es equivalente a `atomically` ejecutando las siguientes llamadas:

```
sigset_t origmask;
pthread_sigmask(SIG_SETMASK, &sigmask, &origmask);
ready = select(nfds, &readfds, &writefds, &exceptfds, timeout);
pthread_sigmask(SIG_SETMASK, &origmask, NULL);
```

La razón por la que se necesita `pselect()` es que si se quiere esperar una señal o un descriptor de archivos para estar listo, entonces se necesita una prueba atómica para prevenir las condiciones de carrera. (Suponga que el manipulador de la señal establece un indicador global y devuelve. Luego una prueba de esta indicador global seguido de una llamada de `select()` podría colgar indefinidamente si la señal llegó justo después de la prueba, pero justo antes de la llamada. Por el contrario, `pselect()` permite una a las primeras señales de bloque, manejar las señales que han llegado, luego llamar `pselect()` con el `sigmask` deseado, evitando la carrera.)

### El tiempo fuera

El argumento `timeout` para `select()` es una estructura del siguiente tipo:

```
struct timeval {

    time_t      tv_sec;         /* seconds */

    suseconds_t tv_usec;        /* microseconds */
};
```

El argumento correspondiente para `pselect()` es una estructura `timespec(3)`.

En Linux, `select()` Modifica `timeout` para reflejar la cantidad de tiempo que no durmió; la mayoría de las demás implementaciones no hacen esto. (`POSIX.1` permite o bien comportamiento.) Esto causa problemas tanto cuando el código Linux que lee `timeout` se porta a otros sistemas operativos, y cuando el código se porta a Linux que reutiliza un timeval de struct para múltiples `select()`s en un bucle sin reinicializarlo. Considerar `timeout` para ser indefinido después `select()` regresa.

## Valor de retorno

En caso de éxito, `select()` y `pselect()` devuelven el número de descriptores de ficheros contenidos en los tres conjuntos descriptores devueltos (es decir, el número total de bits que se establecen en `readfds`, `writefds`, `exceptfds`).El valor de retorno puede ser cero si el tiempo de salida expirado antes de que cualquier descriptor de archivo se haya preparado.

En caso de error, -1 es devuelto, y `errno` se establece para indicar el error; los conjuntos descriptores de archivos no están modificados, y `timeout` se convierte en undefinido.

## Errores

`EBADF`

: Un descriptor de archivos inválido fue dado en uno de los conjuntos. (Quizás un descriptor de archivo que ya estaba cerrado, o uno en el que se ha producido un error.) Sin embargo, vea `BUGS`.

`EINTR`

: Una señal fue captada; ver `signal(7)`.

`EINVAL`

: `nfds` es negativa o supera el límite de recursos `RLIMIT_NOFILE` (ver `getrlimit(2)`).

`EINVAL`

: El valor contenido en `timeout` es inválido.

`ENOMEM`

: Incapaz de asignar memoria para tablas internas.

## Versiones

En algunos otros sistemas `UNIX`, `select()` puede fallar con el error `EAGAIN` si el sistema no asigna recursos internos del kernel, en lugar de `ENOMEM` como Linux. `POSIX` especifica este error para `poll(2)`, pero no para `select()`. Los programas portátiles pueden desear comprobar para `EAGAIN` y bucle, al igual que con `EINTR`.

## Estándares

`POSIX.1`-2024.

## Historia

`select()`

: `POSIX.1`-2001, 4.4BSD (primero aparecido en 4.2BSD).

: Generalmente portátil a / desde sistemas no-`BSD` que apoyan clones de la capa `BSD` socket (incluyendo variantes del sistema V). Sin embargo, tenga en cuenta que la variante del sistema V normalmente establece la variable de tiempo antes de regresar, pero la variante `BSD` no lo hace.

`pselect()`

: Linux 2.6.16. `POSIX`.1g, `POSIX.1`-2001.

: Antes de esto, fue emulado en glibc (pero ver `BUGS`).

`fd_set`

: `POSIX.1`-2001.

## Notas

El encabezado siguiente también proporciona el tipo `fd_set`: `<sys/time.h>`.

Un `fd_set` es un buffer de tamaño fijo. Ejecutar `FD_CLR()` o `FD_SET()` con un valor de `fd` que es negativo o es igual o mayor a `FD_SETSIZE` resultará en un comportamiento indefinido. Además, `POSIX` requiere `fd` ser un descriptor de archivos válido.

La operación de `select()` y `pselect()` no se ve afectada por el indicador `O_NONBLOCK`.

### El truco de auto-pipa

En sistemas que carecen de `pselect()`, confiable (y más portátil) se puede conseguir el atraque de señal utilizando el truco de auto-pipe. En esta técnica, un manipulador de señal escribe un byte a una tubería cuyo otro extremo es monitoreado por `select()` en el programa principal. (Para evitar posiblemente bloquear al escribir a una tubería que puede estar llena o leer desde una tubería que puede ser vacía, no se bloquea I/O se utiliza al leer y escribir la tubería).

### Emular `usleep(3)`

Antes de la llegada de `usleep(3)`, algún código empleaba una llamada a `select()` con los tres sets vacíos, `nfds` cero, y un no-`NULL` `timeout` como una manera bastante portátil de dormir con precisión de subsegundo.

### Correspondencia entre las notificaciones `select()` y `poll()`

Dentro de la fuente del núcleo Linux, encontramos las siguientes definiciones que muestran la correspondencia entre las notificaciones legibles, de carácter obligatorio y de condiciones excepcionales de `select()` y las notificaciones de eventos proporcionadas por `poll(2)` y `epoll(7)`:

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

### Aplicaciones multiteadas

Si un descriptor de archivo que está siendo monitorizado por `select()` está cerrado en otro hilo, el resultado no es especificado. En algunos sistemas `UNIX`, `select()` desbloquea y devuelve, con una indicación de que el descriptor de archivo está listo (una operación posterior I/O probablemente fallará con un error, a menos que otro proceso vuelva a abrir el descriptor de archivo entre el tiempo `select()` devuelto y la operación I/O se realiza). En Linux (y algunos otros sistemas), cerrar el descriptor de archivos en otro hilo no tiene efecto en `select()`. En resumen, cualquier aplicación que se base en un comportamiento particular en este escenario debe ser considerada buggy.

### Diferencias de biblioteca/canal C

El kernel de Linux permite conjuntos descriptores de archivos de tamaño arbitrario, determinando la longitud de los conjuntos a ser verificados desde el valor de `nfds`. Sin embargo, en la implementación de glibc, el tipo `fd_set` se fija en tamaño. Vea también `BUGS`.

La interfaz `pselect()` descrita en esta página se implementa por glibc. La llamada al sistema Linux subyacente se llama `pselect6()`. Esta llamada al sistema tiene un comportamiento algo diferente de la función de envoltura glibc.

La llamada al sistema Linux `pselect6()` modifica su argumento `timeout`. Sin embargo, la función de envoltura glibc oculta este comportamiento utilizando una variable local para el argumento de timeout que se transmite a la llamada al sistema. Por lo tanto, la función glibc `pselect()` no modifica su argumento `timeout`; este es el comportamiento requerido por `POSIX.1`-2001.

El argumento final de la llamada al sistema `pselect6()` no es un *`sigset_t` ** puntero, sino que es en cambio una estructura de la forma:

```
struct {

    const kernel_sigset_t *ss;   /* Pointer to signal set */

    size_t ss_len;               /* Size (in bytes) of object

                                    pointed to by 'ss' */
};
```

Esto permite que el sistema llame para obtener tanto un puntero al conjunto de señales y su tamaño, al tiempo que permite que la mayoría de las arquitecturas apoyen un máximo de 6 argumentos a una llamada al sistema. Vea `sigprocmask(2)` para una discusión de la diferencia entre el núcleo y la noción de libc del conjunto de señales.

### Detalles históricos de glibc

glibc 2.0 proporcionó una versión incorrecta de `pselect()` que no tomó un argumento `sigmask`.

Desde glibc 2.1 hasta glibc 2.2.1, se debe definir `_GNU_SOURCE` para obtener la declaración de `pselect()` desde `<sys/select.h>`.

## Fallos

`POSIX` permite una implementación para definir un límite superior, anunciado a través de la constante `FD_SETSIZE`, en la gama de descriptores de archivos que se pueden especificar en un conjunto descriptor de archivos. El kernel de Linux no impone límite fijo, pero la implementación glibc hace `fd_set` un tipo de tamaño fijo, con `FD_SETSIZE` definido como 1024, y los macros `FD_`*() que operan de acuerdo a ese límite. Para monitorear descriptores de archivos más grande que 1023, utilice `poll(2)` o `epoll(7)` en lugar.

La implementación de los argumentos `fd_set` como argumentos de valor-result es un error de diseño que se evita en `poll(2)` y `epoll(7)`.

Según `POSIX`, `select()` debe comprobar todos los descriptores de archivos especificados en los tres conjuntos descriptores de archivos, hasta el límite `nfds-1`. Sin embargo, la implementación actual ignora cualquier descriptor de fichero en estos conjuntos que sea mayor que el número máximo de descriptor de archivo que el proceso actual tiene abierto. Según `POSIX`, cualquier descriptor de archivo especificado en uno de los conjuntos debe resultar en el error `EBADF`.

Comenzando con glibc 2.1, glibc proporcionó una emulación de `pselect()` que se implementó utilizando `sigprocmask(2)` y `select()`. Esta implementación permaneció vulnerable a la condición de la raza misma que `pselect()` fue diseñado para prevenir. Las versiones modernas de glibc usan la llamada (gratis de raza) `pselect()` sistema en los núcleos donde se proporciona.

En Linux, `select()` puede reportar un descriptor de archivos socket como "listo para leer", mientras que sin embargo, un bloque de lectura posterior. Esto podría ocurrir por ejemplo cuando los datos han llegado pero al examinar tiene la suma de comprobación incorrecta y se descarta. Puede haber otras circunstancias en las que un descriptor de archivos se informa espuriosamente como listo. Por lo tanto, puede ser más seguro utilizar `O_NONBLOCK` en sockets que no debe bloquear.

En Linux, `select()` también modifica `timeout` si la llamada es interrumpida por un manipulador de señal (es decir, la devolución de error `EINTR`). Esto no está permitido por `POSIX.1`. La llamada al sistema Linux `pselect()` tiene el mismo comportamiento, pero el envoltorio glibc oculta este comportamiento copiando internamente el `timeout` a una variable local y pasando esa variable a la llamada al sistema.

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

Para un tutorial con discusión y ejemplos, vea `select_tut(2)`.

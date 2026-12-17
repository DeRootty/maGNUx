# epoll_wait(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/epoll_wait.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2003, Davide Libenzi <davidel@xmailserver.org>; Copyright 2007-2018, Michael Kerrisk <tk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [GPL-2.0-or-later](licencias/GPL-2.0-or-later.txt)

Fuente exacta: `man/man2/epoll_wait.2`; SHA-256 `60f3ef8c85a711c54667f0ed21acfc5e00c1595588db966ce7b279aef4ccb95e`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 11; segmentos con conservación literal por fragmentos: 0.

## Nombre

epoll_wait, epoll_pwait, epoll_pwait2 - esperar un evento I/O en un descriptor de archivos epoll

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <sys/epoll.h>
```

```
int epoll_wait(int n;
               int epfd, struct epoll_event events[n], int n,
               int timeout);
int epoll_pwait(int n;
               int epfd, struct epoll_event events[n], int n,
               int timeout,
               const sigset_t *_Nullable sigmask);
int epoll_pwait2(int n;
               int epfd, struct epoll_event events[n], int n,
               const struct timespec *_Nullable timeout,
               const sigset_t *_Nullable sigmask);
```

## Descripción

La llamada al sistema `epoll_wait()` espera a eventos en la instancia `epoll(7)` a que se refiere el descriptor de ficheros `epfd`. El buffer apuntado por `events` se utiliza para devolver información de la lista lista lista de descriptores de ficheros en la lista de interés que tienen algunos eventos disponibles. Hasta `n` son devueltos por `epoll_wait()`. El argumento `n` debe ser mayor que cero.

El argumento `timeout` especifica el número de milisegundos que `epoll_wait()` bloqueará. El tiempo se mide contra el reloj `CLOCK_MONOTONIC`.

Una llamada a `epoll_wait()` bloqueará hasta que:

•

: un descriptor de archivos entrega un evento;

•

: la llamada es interrumpida por un manipulador de señal; o

•

: el tiempo de salida expira.

Tenga en cuenta que el intervalo `timeout` se redondeará hasta la granularidad del reloj del sistema, y los retrasos de programación del núcleo significan que el intervalo de bloqueo puede sobrecorrirse por una pequeña cantidad. Especificar a `timeout` de -1 causa `epoll_wait()` bloquear indefinidamente, mientras que especificar un `timeout` igual a cero causas `epoll_wait()` para volver inmediatamente, incluso si no hay eventos disponibles.

El `struct epoll_event` se describe en `epoll_event(3type)`.

El campo `data` de cada estructura devuelta `epoll_event` contiene los mismos datos que se especificaron en la llamada más reciente a `epoll_ctl(2)` (`EPOLL_CTL_ADD`, `EPOLL_CTL_MOD`) para el correspondiente descriptor de fichero abierto.

El campo `events` es una máscara de bits que indica los eventos que han ocurrido para la descripción correspondiente del archivo abierto. Vea `epoll_ctl(2)` para una lista de los bits que pueden aparecer en esta máscara.

### epoll`_pwait()`

La relación entre `epoll_wait()` y `epoll_pwait()` es análoga a la relación entre `select(2)` y `pselect(2)`: como `pselect(2)`, `epoll_pwait()` permite una aplicación para esperar con seguridad hasta que un descriptor de archivos se prepare o hasta que se detecte una señal.

La siguiente llamada `epoll_pwait()`:

```
ready = epoll_pwait(epfd, &events, n, timeout, &sigmask);
```

es equivalente a `atomically` ejecutando las siguientes llamadas:

```
sigset_t origmask;
pthread_sigmask(SIG_SETMASK, &sigmask, &origmask);
ready = epoll_wait(epfd, &events, n, timeout);
pthread_sigmask(SIG_SETMASK, &origmask, NULL);
```

El argumento `sigmask` puede ser especificado como `NULL`, en cuyo caso `epoll_pwait()` es equivalente a `epoll_wait()`.

### epoll`_pwait2()`

La llamada al sistema `epoll_pwait2()` es equivalente a `epoll_pwait()` excepto por el argumento `timeout`. Se toma un argumento de tipo `timespec` para poder especificar tiempo de resolución nanosegundo. Este argumento funciona igual que en `pselect(2)` y `ppoll(2)`. Si `timeout` es `NULL`, entonces `epoll_pwait2()` puede bloquear indefinidamente.

## Valor de retorno

En caso de éxito, `epoll_wait()` devuelve el número de descriptores de archivos listos para la operación I/O solicitada, o cero si ningún descriptor de archivo se ha preparado durante el pedido `timeout` milliseconds. En el fallo, `epoll_wait()` devuelve -1 y `errno` se establece para indicar el error.

## Errores

`EBADF`

: `epfd` no es un descriptor de archivos válido.

`EFAULT`

: La zona de memoria señalada por `events` no es accesible con permisos de escritura.

`EINTR`

: La llamada fue interrumpida por un manipulador de señal antes de o bien (1) o cualquiera de los eventos solicitados o (2) el `timeout` vencido; véase `signal(7)`.

`EINVAL`

: `epfd` no es un descriptor de archivos `epoll`, o `n` es menos o igual a cero.

## Estándares

Linux.

## Historia

`epoll_wait()`

: Linux 2.6, glibc 2.3.2.

`epoll_pwait()`

: Linux 2.6.19, glibc 2.6.

`epoll_pwait2()`

: Linux 5.11.

## Notas

Mientras que un hilo está bloqueado en una llamada a `epoll_wait()`, es posible que otro hilo agregue un descriptor de archivos a la instancia esperada-upon `epoll`. Si el nuevo descriptor de archivos se hace listo, causará la llamada `epoll_wait()` para desbloquear.

Si más de `n` descriptores de archivos están listos cuando se llama `epoll_wait()`, entonces sucesivos `epoll_wait()` llamadas redondearán el robin a través del conjunto de descriptores de archivos listos. Este comportamiento ayuda a evitar escenarios de inanición, donde un proceso no nota que los descriptores de archivos adicionales están listos porque se centra en un conjunto de de descriptores de archivos que ya se sabe que están listos.

Tenga en cuenta que es posible llamar a `epoll_wait()` en una instancia `epoll` cuya lista de interés está actualmente vacía (o cuya lista de interés se vacía porque los descriptores de archivos están cerrados o eliminados del interés en otro hilo). La llamada bloqueará hasta que un descriptor de archivos se añada más tarde a la lista de intereses (en otro hilo) y que el descriptor de archivos se hace listo.

### Diferencias de biblioteca/canal C

Las llamadas al sistema `epoll_pwait()` y `epoll_pwait2()` tienen un sexto argumento, `size_t sigsetsize`, que especifica el tamaño en bytes del argumento `sigmask`. La función glibc `epoll_pwait()` wrapper especifica este argumento como un valor fijo (igual a `sizeof(sigset_t)`).

## Fallos

Antes de Linux 2.6.37, a `timeout` valor mayor que aproximadamente `LONG_MAX / HZ` milliseconds es tratado como -1 (es decir, infinity). Por ejemplo, en un sistema en el que `sizeof(long)` es 4 y el kernel `HZ` valor es 1000, esto significa que los plazos superiores a 35.79 minutos se tratan como infinity.

## Véase también

`epoll_create(2)`, `epoll_ctl(2)`, `epoll(7)`

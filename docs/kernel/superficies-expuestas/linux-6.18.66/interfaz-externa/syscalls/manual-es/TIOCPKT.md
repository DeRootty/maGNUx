# TIOCPKT(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/TIOCPKT.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2002, Walter Harms <walter.harms@informatik.uni-oldenburg.de>; Copyright 2002, Andries E. Brouwer <aeb@cwi.nl>; Copyright, the authors of the Linux man-pages project. Licencia original: [GPL-1.0-or-later](licencias/GPL-1.0-or-later.txt)

Fuente exacta: `man/man2const/TIOCPKT.2const`; SHA-256 `2df6abf7ca9a78ffa17a5f8e08af667257f2671cae5669956e4aad64f6f9410e`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 8; segmentos con conservación literal por fragmentos: 1.

## Nombre

`TIOCPKT, TIOCGPKT, TIOCSPTLCK, TIOCGPTLCK, TIOCGPTPEER` - operaciones ioctl de pseudoterminales

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <asm/termbits.h>  /* Definition of TIOC* constants */
#include <sys/ioctl.h>
```

```
int ioctl(int fd, TIOCPKT, const int *mode);
int ioctl(int fd, TIOCPKT, int *mode);
```

```
int ioctl(int fd, TIOCSPTLCK, const int *lock);
int ioctl(int fd, TIOCGPTLCK, int *lock);
```

```
int ioctl(int fd, TIOCGPTPEER, int flags);
```

## Descripción

**`TIOCPKT`**

Activa el modo de paquetes cuando `*mode` no es cero y lo desactiva cuando es cero. Solo puede aplicarse al extremo maestro de una pseudoterminal (en caso contrario devuelve el error `ENOTTY`). En este modo, cada llamada posterior a `read(2)` devuelve un paquete que contiene un único byte de control distinto de cero, o bien un byte cero (`\0`) seguido de los datos escritos en el extremo esclavo de la pseudoterminal. Si el primer byte no es `TIOCPKT_DATA` (0), es el OR bit a bit de uno o más de los siguientes indicadores:

| Indicador | Significado |
| --- | --- |
| `TIOCPKT_FLUSHREAD` | Se vacía la cola de lectura del terminal. |
| `TIOCPKT_FLUSHWRITE` | Se vacía la cola de escritura del terminal. |
| `TIOCPKT_STOP` | Se detiene la salida hacia el terminal. |
| `TIOCPKT_START` | Se reanuda la salida hacia el terminal. |
| `TIOCPKT_DOSTOP` | Los caracteres de inicio y parada son `^S`/`^Q`, según el orden del original. |
| `TIOCPKT_NOSTOP` | Los caracteres de inicio y parada no son `^S`/`^Q`, según el orden del original. |

Mientras esté activo el modo de paquetes, la presencia de información de estado de control disponible para lectura en el extremo maestro puede detectarse mediante `select(2)` para condiciones excepcionales o mediante `poll(2)` para el evento `POLLPRI`.

`rlogin(1)` y `rlogind(8)` utilizan este modo para implementar un inicio de sesión remoto con eco remoto y control de flujo local mediante `^S`/`^Q`.

**`TIOCGPKT`**

Devuelve la configuración actual del modo de paquetes en el entero apuntado por `mode`.

**`TIOCSPTLCK`**

Establece el bloqueo del dispositivo esclavo de la pseudoterminal si `*lock` es distinto de cero, o lo elimina si `*lock` es cero. Véase también `unlockpt(3)`.

**`TIOCGPTLCK`**

Deposita el estado de bloqueo actual del dispositivo esclavo de la pseudoterminal en la posición apuntada por `lock`.

**`TIOCGPTPEER`**

Dado un descriptor `fd` correspondiente al maestro de una pseudoterminal, abre el dispositivo esclavo correspondiente (con los indicadores `flags` del tipo usado por `open(2)`) y devuelve un nuevo descriptor de archivo que lo identifica. Puede realizarse independientemente de que la ruta del dispositivo esclavo sea accesible desde el espacio de nombres de montajes del proceso invocante.

Los programas que interactúan con espacios de nombres y buscan mayor seguridad pueden preferir esta operación a `open(2)` con la ruta devuelta por `ptsname(3)` u otras funciones de biblioteca de API insegura. (Por ejemplo, puede producirse confusión en algunos casos al utilizar `ptsname(3)` con una ruta en la que se haya montado un sistema de archivos devpts dentro de otro espacio de nombres de montajes.)

## Valor de retorno

El original indica que, en caso de éxito, se devuelve 0; en caso de error se devuelve -1 y se establece `errno` para indicar el error.

> **Reserva de cotejo:** esa afirmación general no concuerda con la descripción de `TIOCGPTPEER`, que devuelve un descriptor nuevo. Además, la sinopsis fija `TIOCPKT` dos veces, pese a que la descripción incluye `TIOCGPKT`. Se reproducen las declaraciones originales sin modificarlas; debe contrastarse la correspondencia con las interfaces de Linux antes de utilizarlas.

## Errores

`ENOTTY`

## Historia

`TIOCGPKT`

: Linux 3.8.

`TIOCGPTLCK`

: Linux 3.8.

`TIOCGPTPEER`

: Linux 4.13.

No se han implementado los `BSD` ioctls `TIOCSTOP`, `TIOCSTART`, `TIOCUCNTL` y `TIOCREMOTE` bajo Linux.

## Véase también

`ioctl(2)`, `ioctl_tty(2)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->

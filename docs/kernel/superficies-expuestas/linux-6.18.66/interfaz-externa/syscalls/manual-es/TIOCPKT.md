# TIOCPKT(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/TIOCPKT.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2002, Walter Harms <walter.harms@informatik.uni-oldenburg.de>; Copyright 2002, Andries E. Brouwer <aeb@cwi.nl>; Copyright, the authors of the Linux man-pages project. Licencia original: [GPL-1.0-or-later](licencias/GPL-1.0-or-later.txt)

Fuente exacta: `man/man2const/TIOCPKT.2const`; SHA-256 `2df6abf7ca9a78ffa17a5f8e08af667257f2671cae5669956e4aad64f6f9410e`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 8; segmentos con conservación literal por fragmentos: 1.

## Nombre

`TIOCPKT, TIOCGPKT, TIOCSPTLCK, TIOCGPTLCK, TIOCGPTPEER` - pseudoterminal ioctls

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

`TIOCPKT`

: Activar (cuando **mode* es nozero) o modo de paquete deshabilitado. Se puede aplicar al lado principal de un pseudoterminal solamente (y volverá `ENOTTY` de otro modo). En modo paquete, cada `read(2)` posterior devolverá un paquete que contiene un solo byte de control no cero, o tiene un solo byte que contiene cero ('\0') seguido de datos escritos en el lado esclavo del pseudoterminal. Si el primer byte no es `TIOCPKT_DATA` (0), es un OR de uno o más de los siguientes bits:

: | | | | --- | --- | | `TIOCPKT_FLUSHREAD` TEN La cola de lectura para el terminal está desbordada. TEN ANTE `TIOCPKT_FLUSHWRITE` TEN La cola de escritura para el terminal está desbordada. TEN ANTE `TIOCPKT_STOP` TENCIÓN A LA FINALIDAD Se detiene. TENIDO TENIDO `TIOCPKT_START` TENCIÓN A LA FINALIDAD DE LA PLANTA DE LA PLANTA `TIOCPKT_DOSTOP` TENIDO Los caracteres de inicio y de parada son ^S / ^Q . TEN TEN ANTE `TIOCPKT_NOSTOP` ANTERIOR Los caracteres de inicio y de parada no son ^S / ^Q . 

: Mientras el modo de paquete está en uso, la presencia de información de estado de control que se lea desde el lado principal puede ser detectada por `select(2)` para condiciones excepcionales o `poll(2)` para el evento `POLLPRI`.

: Este modo es utilizado por `rlogin(1)` y `rlogind(8)` para implementar un acceso remoto, localmente `^S`/`^Q` accionado a distancia.

`TIOCGPKT`

: Devuelve el modo de paquete actual en el entero apuntado por `mode`.

`TIOCSPTLCK`

: Set (si ``lock es nonzero) o eliminar (si `lock` es cero) la bloqueo en el dispositivo de esclavo pseudoterminal. (Ver también `unlockpt(3)`.)

`TIOCGPTLCK`

: Coloque el estado actual de bloqueo del dispositivo de esclavo pseudoterminal en la ubicación apuntada por `lock`.

`TIOCGPTPEER`

: Dado un descriptor de archivos en `fd` que se refiere a un maestro pseudoterminal, abierto (con el dado `open(2)`-style `flags`) y devolver un nuevo descriptor de archivos que se refiere al dispositivo de esclavo pseudoterminal par. Esta operación se puede realizar independientemente de si el nombre de ruta del dispositivo esclavo es accesible a través del espacio de nombres del proceso invocante.

: Los programas conscientes de seguridad que interactúan con los espacios de nombres pueden desear utilizar esta operación en lugar de `open(2)` con el nombre de ruta devuelto por `ptsname(3)`, y funciones de biblioteca similares que tienen API inseguras. (Por ejemplo, la confusión puede ocurrir en algunos casos utilizando `ptsname(3)` con un nombre de ruta donde se ha montado un sistema de archivos devpts en un espacio de nombre diferente montaje.)

## Valor de retorno

En caso de éxito, 0 es devuelto. En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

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

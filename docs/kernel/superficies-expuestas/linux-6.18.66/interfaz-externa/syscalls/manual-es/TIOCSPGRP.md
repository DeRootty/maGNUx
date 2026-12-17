# TIOCSPGRP(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/TIOCSPGRP.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2002, Walter Harms <walter.harms@informatik.uni-oldenburg.de>; Copyright 2002, Andries E. Brouwer <aeb@cwi.nl>; Copyright, the authors of the Linux man-pages project. Licencia original: [GPL-1.0-or-later](licencias/GPL-1.0-or-later.txt)

Fuente exacta: `man/man2const/TIOCSPGRP.2const`; SHA-256 `b09f83c05001d373bb0d1a71ac091c8bf095d750d4d935fc8981c69eb54fc6b9`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 7; segmentos con conservación literal por fragmentos: 0.

## Nombre

`TIOCGPGRP, TIOCSPGRP, TIOCGSID` - grupo de proceso y ID de sesión

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <asm/termbits.h>  /* Definition of TIOC* constants */
#include <sys/ioctl.h>
```

```
int ioctl(int fd, TIOCGPGRP, pid_t *argp);
int ioctl(int fd, TIOCSPGRP, const pid_t *argp);
int ioctl(int fd, TIOCGSID, pid_t *argp);
```

## Descripción

`TIOCGPGRP`

: Cuando tenga éxito, equivalente a ``argp = tcgetpgrp(fd)*.

: Obtener el grupo de proceso ID del grupo de proceso de primer plano en esta terminal.

`TIOCSPGRP`

: Equivalente a `tcsetpgrp(fd, `argp)*.

: Establecer el grupo de proceso de primer plano ID de esta terminal.

`TIOCGSID`

: Cuando tenga éxito, equivalente a ``argp = tcgetsid(fd)*.

: Obtener el ID de sesión de la terminal dada. Esto falla con el error `ENOTTY` si el terminal no es un pseudoterminal maestro y no nuestra terminal controladora. Extraño.

## Valor de retorno

En caso de éxito, 0 es devuelto. En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

## Errores

`ENOTTY`

: El terminal no es un pseudoterminal maestro y no nuestro terminal controlador.

`EPERM`

: Un permiso insuficiente.

## Véase también

`ioctl(2)`, `ioctl_tty(2)`, `tcgetpgrp(3)`, `tcsetpgrp(3)`, `tcgetsid(3)`

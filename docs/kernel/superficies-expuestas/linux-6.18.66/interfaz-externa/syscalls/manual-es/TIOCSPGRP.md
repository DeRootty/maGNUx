# TIOCSPGRP(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/TIOCSPGRP.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2002, Walter Harms <walter.harms@informatik.uni-oldenburg.de>; Copyright 2002, Andries E. Brouwer <aeb@cwi.nl>; Copyright, the authors of the Linux man-pages project. Licencia original: [GPL-1.0-or-later](licencias/GPL-1.0-or-later.txt)

Fuente exacta: `man/man2const/TIOCSPGRP.2const`; SHA-256 `b09f83c05001d373bb0d1a71ac091c8bf095d750d4d935fc8981c69eb54fc6b9`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 7; segmentos con conservación literal por fragmentos: 0.

## Nombre

`TIOCGPGRP, TIOCSPGRP, TIOCGSID` - grupo de procesos e identificador de sesión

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

: En caso de éxito, equivale a `*argp = tcgetpgrp(fd)`.

: Obtiene el identificador del grupo de procesos en primer plano de esta terminal.

`TIOCSPGRP`

: Equivale a `tcsetpgrp(fd, *argp)`.

: Establece el identificador del grupo de procesos en primer plano de esta terminal.

`TIOCGSID`

: En caso de éxito, equivale a `*argp = tcgetsid(fd)`.

: Obtiene el identificador de sesión de la terminal dada. Falla con el error `ENOTTY` si la terminal no es una pseudoterminal maestra ni la terminal de control del invocante. Extraño (observación del original).

## Valor de retorno

En caso de éxito se devuelve 0. En caso de error se devuelve -1 y se establece `errno` para indicar el error.

## Errores

`ENOTTY`

: La terminal no es una pseudoterminal maestra ni nuestra terminal de control.

`EPERM`

: Permisos insuficientes.

## Véase también

`ioctl(2)`, `ioctl_tty(2)`, `tcgetpgrp(3)`, `tcsetpgrp(3)`, `tcgetsid(3)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->

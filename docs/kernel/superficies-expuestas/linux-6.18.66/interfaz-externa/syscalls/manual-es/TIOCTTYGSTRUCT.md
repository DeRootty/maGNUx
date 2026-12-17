# TIOCTTYGSTRUCT(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/TIOCTTYGSTRUCT.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2002, Walter Harms <walter.harms@informatik.uni-oldenburg.de>; Copyright 2002, Andries E. Brouwer <aeb@cwi.nl>; Copyright, the authors of the Linux man-pages project. Licencia original: [GPL-1.0-or-later](licencias/GPL-1.0-or-later.txt)

Fuente exacta: `man/man2const/TIOCTTYGSTRUCT.2const`; SHA-256 `c3345f54ed99931c709a344272d1a282a9e1a1cbbb0cc6cd78af1a1b20924063`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 7; segmentos con conservación literal por fragmentos: 0.

## Nombre

`TIOCTTYGSTRUCT` - depuración del núcleo

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <sys/ioctl.h>
```

```
int ioctl(int fd, TIOCTTYGSTRUCT, struct tty_struct *argp);
```

```
#include <linux/tty.h>
```

```
struct tty_struct;
```

## Descripción

Obtener el `tty_struct` correspondiente a `fd`.

## Valor de retorno

En caso de éxito, 0 es devuelto. En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

## Historia

Esta operación fue eliminada en Linux 2.5.67.

## Véase también

`ioctl(2)`, `ioctl_tty(2)`

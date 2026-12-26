# TIOCEXCL(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/TIOCEXCL.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2002, Walter Harms <walter.harms@informatik.uni-oldenburg.de>; Copyright 2002, Andries E. Brouwer <aeb@cwi.nl>; Copyright, the authors of the Linux man-pages project. Licencia original: [GPL-1.0-or-later](licencias/GPL-1.0-or-later.txt)

Fuente exacta: `man/man2const/TIOCEXCL.2const`; SHA-256 `020f61c2a7aff3b326dbf4cf4d2cab2ac7428610a4de0f4d491191a57512a593`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 7; segmentos con conservación literal por fragmentos: 0.

## Nombre

`TIOCEXCL, TIOCGEXCL, TIOCNXCL` - modo exclusivo

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <asm/termbits.h>  /* Definition of TIOC*XCL constants */
#include <sys/ioctl.h>
```

```
int ioctl(int fd, TIOCEXCL);
int ioctl(int fd, TIOCGEXCL, int *argp);
int ioctl(int fd, TIOCNXCL);
```

## Descripción

`TIOCEXCL`

: Pone el terminal en modo exclusivo. No se permiten más operaciones `open(2)` sobre el terminal (fallan con `EBUSY`, salvo si el proceso posee la capacidad `CAP_SYS_ADMIN`).

`TIOCGEXCL`

: Si el terminal está actualmente en modo exclusivo, coloca un valor distinto de cero en la posición de memoria apuntada por `argp`; en caso contrario, coloca cero en `*argp`.

`TIOCNXCL`

: Deshabilita el modo exclusivo.

## Valor de retorno

En caso de éxito se devuelve 0. En caso de error se devuelve -1 y se establece `errno` para indicar el error.

## Historia

`TIOCGEXCL`

: Linux 3.8.

## Véase también

`ioctl(2)`, `ioctl_tty(2)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->

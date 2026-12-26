# TIOCCONS(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/TIOCCONS.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2002, Walter Harms <walter.harms@informatik.uni-oldenburg.de>; Copyright 2002, Andries E. Brouwer <aeb@cwi.nl>; Copyright, the authors of the Linux man-pages project. Licencia original: [GPL-1.0-or-later](licencias/GPL-1.0-or-later.txt)

Fuente exacta: `man/man2const/TIOCCONS.2const`; SHA-256 `b50f24cbf17af813a95abdb7b8ff2facb537c6b4bb24d1f6e3c2da3aa00b42ef`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 8; segmentos con conservación literal por fragmentos: 0.

## Nombre

`TIOCCONS` - redirección de salida de consola

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <asm/termbits.h>  /* Definition of TIOCCONS */
#include <sys/ioctl.h>
```

```
int ioctl(int fd, TIOCCONS);
```

## Descripción

Redirige al terminal indicado la salida que habría ido a `/dev/console` o `/dev/tty0`. Si el terminal indicado es el maestro de un pseudoterminal, envía la salida al esclavo.

Sólo un proceso con la capacidad `CAP_SYS_ADMIN` puede hacer esto.

Si la salida ya estaba redirigida, se devuelve `EBUSY`, pero puede detenerse la redirección utilizando este ioctl con `fd` referido a `/dev/console` o `/dev/tty0`.

## Valor de retorno

En caso de éxito se devuelve 0. En caso de error se devuelve -1 y se establece `errno` para indicar el error.

## Errores

`EBUSY`

: La salida ya fue redirigida.

`EPERM`

: Permisos insuficientes.

## Historia

Antes de Linux 2.6.10, cualquiera podía hacerlo siempre que la salida aún no estuviera redirigida; no era necesaria la capacidad `CAP_SYS_ADMIN`.

## Véase también

`ioctl(2)`, `ioctl_tty(2)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->

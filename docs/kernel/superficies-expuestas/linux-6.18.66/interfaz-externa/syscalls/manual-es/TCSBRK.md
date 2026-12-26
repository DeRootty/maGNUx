# TCSBRK(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/TCSBRK.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2002, Walter Harms <walter.harms@informatik.uni-oldenburg.de>; Copyright 2002, Andries E. Brouwer <aeb@cwi.nl>; Copyright, the authors of the Linux man-pages project. Licencia original: [GPL-1.0-or-later](licencias/GPL-1.0-or-later.txt)

Fuente exacta: `man/man2const/TCSBRK.2const`; SHA-256 `e91f097e019410ddf913af281038dfe53ce37acb04438f34e1d715f8bcb9aae1`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 6; segmentos con conservación literal por fragmentos: 1.

## Nombre

`TCSBRK, TCSBRKP, TIOCSBRK, TIOCCBRK` - enviar una señal de corte (break)

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <asm/termbits.h>  /* Definition of T*BRK* constants */
#include <sys/ioctl.h>
```

```
int ioctl(int fd, TCSBRK, int arg);
int ioctl(int fd, TCSBRKP, int arg);
int ioctl(int fd, TIOCSBRK);
int ioctl(int fd, TIOCCBRK);
```

## Descripción

`TCSBRK`

: Equivalente a `tcsendbreak(fd, arg)`.

: Si el terminal utiliza transmisión asíncrona de datos en serie y `arg` vale cero, envía una señal de corte (un flujo de bits a cero) durante entre 0,25 y 0,5 segundos. Si el terminal no utiliza transmisión asíncrona de datos en serie, se envía una señal de corte o la función retorna sin hacer nada. Cuando `arg` es distinto de cero, no existe un comportamiento general definido.

: (SVr4, UnixWare, Solaris y Linux tratan `tcsendbreak(fd,arg)` con `arg` distinto de cero como `tcdrain(fd)`. SunOS trata `arg` como un multiplicador y envía un flujo de bits durante `arg` veces el tiempo utilizado con `arg` igual a cero. DG/UX y `AIX` tratan `arg` (cuando no es cero) como un intervalo medido en milisegundos. HP-UX ignora `arg`.)

`TCSBRKP`

: La denominada «versión `POSIX`» de `TCSBRK`. Interpreta `arg` distinto de cero como un intervalo de tiempo medido en decisegundos y no hace nada cuando el controlador no admite señales de corte.

`TIOCSBRK`

: Activa la señal de corte, es decir, comienza a enviar bits a cero.

`TIOCCBRK`

: Desactiva la señal de corte, es decir, deja de enviar bits a cero.

## Valor de retorno

En caso de éxito se devuelve 0. En caso de error se devuelve -1 y se establece `errno` para indicar el error.

## Véase también

`ioctl(2)`, `ioctl_tty(2)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->

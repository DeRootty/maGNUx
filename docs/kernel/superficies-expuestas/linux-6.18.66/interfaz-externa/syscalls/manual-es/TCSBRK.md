# TCSBRK(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/TCSBRK.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2002, Walter Harms <walter.harms@informatik.uni-oldenburg.de>; Copyright 2002, Andries E. Brouwer <aeb@cwi.nl>; Copyright, the authors of the Linux man-pages project. Licencia original: [GPL-1.0-or-later](licencias/GPL-1.0-or-later.txt)

Fuente exacta: `man/man2const/TCSBRK.2const`; SHA-256 `e91f097e019410ddf913af281038dfe53ce37acb04438f34e1d715f8bcb9aae1`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 6; segmentos con conservación literal por fragmentos: 1.

## Nombre

`TCSBRK, TCSBRKP, TIOCSBRK, TIOCCBRK` - enviar un descanso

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

: Equivalente a tcsendbreak(fd, arg).

: Si el terminal está utilizando la transmisión de datos serie asincrónicos, y `arg` es cero, entonces envía un descanso (una corriente de cero bits) para entre 0.25 y 0.5 segundos. Si el terminal no está utilizando la transmisión de datos serie asincrónicos, entonces se envía un descanso, o la función vuelve sin hacer nada. Cuando `arg` es nonzero, nadie sabe qué sucederá.

: (SVr4, UnixWare, Solaris y Linux tratan `tcsendbreak(fd,arg)` con no cero `arg` como `tcdrain(fd)`. Tratamientos SunOS `arg` como multiplicador, y envía un flujo de bits `arg` tiempos como se hace por cero `arg`DG/UX y `AIX` tratado `arg` (cuando no cero) como intervalo de tiempo medido en milisegundos. HP-UX ignora `arg`.)

`TCSBRKP`

: Así se llama "`POSIX` version" de `TCSBRK`. Trata nozero `arg` como intervalo de tiempo medido en deciseconds, y no hace nada cuando el conductor no soporta las interrupciones.

`TIOCSBRK`

: Enciende el descanso, es decir, empieza a enviar cero bits.

`TIOCCBRK`

: Apaga el descanso, es decir, deja de enviar cero bits.

## Valor de retorno

En caso de éxito, 0 es devuelto. En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

## Véase también

`ioctl(2)`, `ioctl_tty(2)`

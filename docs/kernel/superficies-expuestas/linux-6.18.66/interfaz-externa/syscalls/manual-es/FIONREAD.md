# FIONREAD(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/FIONREAD.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2002, Walter Harms <walter.harms@informatik.uni-oldenburg.de>; Copyright 2002, Andries E. Brouwer <aeb@cwi.nl>; Copyright, the authors of the Linux man-pages project. Licencia original: [GPL-1.0-or-later](licencias/GPL-1.0-or-later.txt)

Fuente exacta: `man/man2const/FIONREAD.2const`; SHA-256 `a03d6be452632463cebb7c339f62d58cdecff33cdca28e8e8b9f99acaf69a37f`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 6; segmentos con conservación literal por fragmentos: 0.

## Nombre

`FIONREAD, TIOCINQ, TIOCOUTQ, TCFLSH, TIOCSERGETLSR` - conteo de amortiguadores y rebobinado

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <asm/termbits.h>  /* Definition of constants */
#include <sys/ioctl.h>
```

```
int ioctl(int fd, FIONREAD, int *argp);
int ioctl(int fd, TIOCINQ, int *argp);
int ioctl(int fd, TIOCOUTQ, int *argp);
int ioctl(int fd, TCFLSH, int arg);
int ioctl(int fd, TIOCSERGETLSR, int *argp);
```

## Descripción

`FIONREAD`

: Obtenga el número de bytes en el búfer de entrada.

`TIOCINQ`

: Igual que `FIONREAD`.

`TIOCOUTQ`

: Obtenga el número de bytes en el búfer de salida.

`TCFLSH`

: Equivalente a tcflush(fd, arg).

: Vea `tcflush(3)` para los valores de argumento `TCIFLUSH`, `TCOFLUSH`, `TCIOFLUSH`.

`TIOCSERGETLSR`

: Registro de estado de línea. Registro de estado tiene `TIOCSER_TEMT` bit set cuando el buffer de salida está vacío y también el transmisor de hardware está físicamente vacío.

: No tiene que ser apoyado por todos los controladores de tty serie.

: `tcdrain(3)` no espera y regresa inmediatamente cuando se establece `TIOCSER_TEMT` bit.

## Valor de retorno

En caso de éxito, 0 es devuelto. En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

## Véase también

`ioctl(2)`, `ioctl_tty(2)`, `tcflush(3)`, `termios(7)`

# TIOCSWINSZ(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/TIOCSWINSZ.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2002, Walter Harms <walter.harms@informatik.uni-oldenburg.de>; Copyright 2002, Andries E. Brouwer <aeb@cwi.nl>; Copyright, the authors of the Linux man-pages project. Licencia original: [GPL-1.0-or-later](licencias/GPL-1.0-or-later.txt)

Fuente exacta: `man/man2const/TIOCSWINSZ.2const`; SHA-256 `6af20b4aeb422855fcf6721dcbe03367eb0263d4e473d6c47f0bae1aee0b30fd`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 6; segmentos con conservación literal por fragmentos: 0.

## Nombre

`TIOCGWINSZ, TIOCSWINSZ` - conseguir y establecer el tamaño de la ventana

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <asm/termbits.h>  /* Definition of TIOC*WINSZ constants */
#include <sys/ioctl.h>
```

```
int ioctl(int fd, TIOCGWINSZ, struct winsize *argp);
int ioctl(int fd, TIOCSWINSZ, const struct winsize *argp);
```

```
#include <asm/termios.h>
```

```
struct winsize {
    unsigned short ws_row;
    unsigned short ws_col;
    unsigned short ws_xpixel;  /* unused */
    unsigned short ws_ypixel;  /* unused */
};
```

## Descripción

Los tamaños de ventana se guardan en el núcleo, pero no se utilizan por el núcleo (excepto en el caso de las consolas virtuales, donde el núcleo actualizará el tamaño de la ventana cuando el tamaño de la consola virtual cambie, por ejemplo, mediante la carga de una nueva fuente).

`TIOCGWINSZ`

: Consigue el tamaño de la ventana.

`TIOCSWINSZ`

: Establece el tamaño de la ventana.

Cuando el tamaño de la ventana cambia, se envía una señal `SIGWINCH` al grupo de proceso de primer plano.

## Valor de retorno

En caso de éxito, 0 es devuelto. En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

## Véase también

`ioctl(2)`, `ioctl_tty(2const)`

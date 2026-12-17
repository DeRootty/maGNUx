# TIOCSSOFTCAR(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/TIOCSSOFTCAR.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2002, Walter Harms <walter.harms@informatik.uni-oldenburg.de>; Copyright 2002, Andries E. Brouwer <aeb@cwi.nl>; Copyright, the authors of the Linux man-pages project. Licencia original: [GPL-1.0-or-later](licencias/GPL-1.0-or-later.txt)

Fuente exacta: `man/man2const/TIOCSSOFTCAR.2const`; SHA-256 `ff0e1388fdf73d2087617cb6ff0ccfec9724f25c015f6957ca923a45ea98b61f`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 6; segmentos con conservación literal por fragmentos: 0.

## Nombre

`TIOCGSOFTCAR, TIOCSSOFTCAR` - marcando una línea como local

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <asm/termbits.h>  /* Definition of TIOC*SOFTCAR constants */
#include <sys/ioctl.h>
```

```
int ioctl(int fd, TIOCGSOFTCAR, int *argp);
int ioctl(int fd, TIOCSSOFTCAR, const int *argp);
```

## Descripción

`TIOCGSOFTCAR`

: ("Obtenga indicador de portador de software") Obtenga el estado de el indicador `CLOCAL` en el campo `c_cflag` de la estructura `termios`.

`TIOCSSOFTCAR`

: ("Set software flag") Establecer el indicador `CLOCAL` en la estructura `termios` cuando **argp* es nozero, y despejarlo de otra manera.

Si el indicador `CLOCAL` para una línea está apagada, la señal del portaherraje detecta (`DCD`) es significativa, y una `open(2)` de la terminal correspondiente bloqueará hasta que se asevere `DCD`, a menos que se dé el indicador `O_NONBLOCK`. Si se establece `CLOCAL`, la línea se comporta como si `DCD` siempre se asienta.

## Valor de retorno

En caso de éxito, 0 es devuelto. En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

## Véase también

`ioctl(2)`, `ioctl_tty(2)`

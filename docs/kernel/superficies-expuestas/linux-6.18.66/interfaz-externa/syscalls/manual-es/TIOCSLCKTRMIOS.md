# TIOCSLCKTRMIOS(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/TIOCSLCKTRMIOS.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2002, Walter Harms <walter.harms@informatik.uni-oldenburg.de>; Copyright 2002, Andries E. Brouwer <aeb@cwi.nl>; Copyright, the authors of the Linux man-pages project. Licencia original: [GPL-1.0-or-later](licencias/GPL-1.0-or-later.txt)

Fuente exacta: `man/man2const/TIOCSLCKTRMIOS.2const`; SHA-256 `226ac01e319802e5e02012230415e5124d222abb2cb49feb97c3afc481479bd4`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 8; segmentos con conservación literal por fragmentos: 0.

## Nombre

`TIOCGLCKTRMIOS, TIOCSLCKTRMIOS` - bloqueo de la termios structre

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <asm/termbits.h>  /* Definition of TIOC*CLKTRMIOS constants */
#include <sys/ioctl.h>
```

```
int ioctl(int fd, TIOCGLCKTRMIOS, struct termios *argp);
int ioctl(int fd, TIOCSLCKTRMIOS, const struct termios *argp);
```

```
#include <asm/termbits.h>
```

```
struct termios;
```

## Descripción

La estructura `termios` de una terminal se puede bloquear. La bloqueo es en sí misma una estructura `termios`, con bits no cero o campos indicando un valor bloqueado.

`TIOCGLCKTRMIOS`

: Consigue el estado de bloqueo de la estructura `termios` de la terminal.

`TIOCSLCKTRMIOS`

: Establece el estado de bloqueo de la estructura `termios` de la terminal. Sólo un proceso con la capacidad `CAP_SYS_ADMIN` puede hacer esto.

## Valor de retorno

En caso de éxito, 0 es devuelto. En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

## Errores

`EPERM`

: Un permiso insuficiente.

## Advertencias

Tenga en cuenta que struct termios de `<asm/termbits.h>` es diferente e incompatible con struct termios de `<termios.h>`. Estas llamadas ioctl requieren struct termios de `<asm/termbits.h>`.

## Véase también

`ioctl(2)`, `ioctl_tty(2)`, `TCSETS(2const)`

# TIOCSTI(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/TIOCSTI.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2002, Walter Harms <walter.harms@informatik.uni-oldenburg.de>; Copyright 2002, Andries E. Brouwer <aeb@cwi.nl>; Copyright, the authors of the Linux man-pages project. Licencia original: [GPL-1.0-or-later](licencias/GPL-1.0-or-later.txt)

Fuente exacta: `man/man2const/TIOCSTI.2const`; SHA-256 `fac0bd035d879d655e0010c8e29039d96edb4db174a856c9a0f3ddcefe21237e`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 7; segmentos con conservación literal por fragmentos: 0.

## Nombre

`TIOCSTI` - entrada de faking

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <asm/termbits.h>  /* Definition of TIOCSTI */
#include <sys/ioctl.h>
```

```
int ioctl(int fd, TIOCSTI, const char *argp);
```

## Descripción

Inserte el byte dado en la cola de entrada.

Desde Linux 6.2, esta operación puede requerir la capacidad `CAP_SYS_ADMIN` (si la variable `dev.tty.legacy_tiocsti` sysctl está establecida para falsear).

## Valor de retorno

En caso de éxito, 0 es devuelto. En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

## Errores

`EPERM`

: Un permiso insuficiente.

## Véase también

`ioctl(2)`, `ioctl_tty(2)`

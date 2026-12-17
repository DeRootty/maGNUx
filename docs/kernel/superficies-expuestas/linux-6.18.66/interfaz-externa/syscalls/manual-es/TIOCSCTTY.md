# TIOCSCTTY(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/TIOCSCTTY.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2002, Walter Harms <walter.harms@informatik.uni-oldenburg.de>; Copyright 2002, Andries E. Brouwer <aeb@cwi.nl>; Copyright, the authors of the Linux man-pages project. Licencia original: [GPL-1.0-or-later](licencias/GPL-1.0-or-later.txt)

Fuente exacta: `man/man2const/TIOCSCTTY.2const`; SHA-256 `1ac562ca1e9139cecdd0008b9311634fb73bd779c13b6443a7a5ced37bc5b51a`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 7; segmentos con conservación literal por fragmentos: 0.

## Nombre

`TIOCSCTTY, TIOCNOTTY` - control de la terminal

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <asm/termbits.h>  /* Definition of TIOC*TTY constants */
#include <sys/ioctl.h>
```

```
int ioctl(int fd, TIOCSCTTY, int arg);
int ioctl(int fd, TIOCNOTTY);
```

## Descripción

`TIOCSCTTY`

: Haga el terminal dado el terminal controlador del proceso invocante. El proceso invocante debe ser un líder de sesión y no tener una terminal controladora ya. Para este caso, `arg` debe ser especificado como cero.

: Si esta terminal ya es la terminal controladora de un grupo de sesión diferente, entonces el ioctl falla con `EPERM`, a menos que el callador tenga la capacidad `CAP_SYS_ADMIN` y `arg` iguala 1, en cuyo caso el terminal es robado, y todos los procesos que lo tenían como terminal controlador lo pierden.

`TIOCNOTTY`

: Si el terminal dado era el terminal controlador del proceso invocante, descúbrase de este terminal controlador. Si el proceso era líder de sesión, envíe `SIGHUP` y `SIGCONT` al grupo de proceso de primer plano y todos los procesos en la sesión actual pierden su terminal controlador.

## Valor de retorno

En caso de éxito, 0 es devuelto. En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

## Errores

`EPERM`

: Un permiso insuficiente.

## Véase también

`ioctl(2)`, `ioctl_tty(2)`

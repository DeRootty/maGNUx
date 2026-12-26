# TIOCSCTTY(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/TIOCSCTTY.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2002, Walter Harms <walter.harms@informatik.uni-oldenburg.de>; Copyright 2002, Andries E. Brouwer <aeb@cwi.nl>; Copyright, the authors of the Linux man-pages project. Licencia original: [GPL-1.0-or-later](licencias/GPL-1.0-or-later.txt)

Fuente exacta: `man/man2const/TIOCSCTTY.2const`; SHA-256 `1ac562ca1e9139cecdd0008b9311634fb73bd779c13b6443a7a5ced37bc5b51a`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 7; segmentos con conservación literal por fragmentos: 0.

## Nombre

`TIOCSCTTY, TIOCNOTTY` - controlar el terminal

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

: Convierte el terminal indicado en el terminal de control del proceso llamante. El proceso llamante debe ser líder de sesión y no tener ya un terminal de control. En ese caso debe especificarse cero en `arg`.

: Si este terminal ya es el terminal de control de otro grupo de sesión, la operación ioctl falla con `EPERM`, salvo que el llamante tenga la capacidad `CAP_SYS_ADMIN` y `arg` sea igual a 1. En ese caso se toma posesión del terminal y todos los procesos que lo tenían como terminal de control lo pierden.

`TIOCNOTTY`

: Si el terminal indicado era el terminal de control del proceso llamante, renuncia a él. Si el proceso era líder de sesión, se envían `SIGHUP` y `SIGCONT` al grupo de procesos en primer plano y todos los procesos de la sesión actual pierden su terminal de control.

## Valor de retorno

En caso de éxito se devuelve 0. En caso de error se devuelve -1 y se establece `errno` para indicar el error.

## Errores

`EPERM`

: Permisos insuficientes.

## Véase también

`ioctl(2)`, `ioctl_tty(2)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->

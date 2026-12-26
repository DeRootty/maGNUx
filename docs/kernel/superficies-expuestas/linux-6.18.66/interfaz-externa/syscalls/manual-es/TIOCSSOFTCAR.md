# TIOCSSOFTCAR(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/TIOCSSOFTCAR.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2002, Walter Harms <walter.harms@informatik.uni-oldenburg.de>; Copyright 2002, Andries E. Brouwer <aeb@cwi.nl>; Copyright, the authors of the Linux man-pages project. Licencia original: [GPL-1.0-or-later](licencias/GPL-1.0-or-later.txt)

Fuente exacta: `man/man2const/TIOCSSOFTCAR.2const`; SHA-256 `ff0e1388fdf73d2087617cb6ff0ccfec9724f25c015f6957ca923a45ea98b61f`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 6; segmentos con conservación literal por fragmentos: 0.

## Nombre

`TIOCGSOFTCAR, TIOCSSOFTCAR` - marcar una línea como local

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

: («Obtener el indicador de portadora por software»). Obtiene el estado del indicador `CLOCAL` en el campo `c_cflag` de la estructura `termios`.

`TIOCSSOFTCAR`

: («Establecer el indicador de portadora por software»). Activa el indicador `CLOCAL` de la estructura `termios` cuando `*argp` es distinto de cero, y lo desactiva en caso contrario.

Si el indicador `CLOCAL` de una línea está desactivado, la señal de detección de portadora por hardware (`DCD`) es significativa y una llamada a `open(2)` del terminal correspondiente se bloqueará hasta que se active `DCD`, salvo que se especifique `O_NONBLOCK`. Si se activa `CLOCAL`, la línea se comporta como si `DCD` estuviera siempre activa. El indicador de portadora por software suele estar activado para dispositivos locales y desactivado para líneas con módems.

## Valor de retorno

Si la operación tiene éxito se devuelve 0; en caso de error se devuelve -1 y se establece `errno` para indicar el error.

## Véase también

`ioctl(2)`, `ioctl_tty(2)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->

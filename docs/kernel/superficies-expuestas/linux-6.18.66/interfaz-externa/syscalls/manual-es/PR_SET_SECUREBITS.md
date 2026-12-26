# PR_SET_SECUREBITS(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/PR_SET_SECUREBITS.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2008-2015, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/PR_SET_SECUREBITS.2const`; SHA-256 `e4ac32b6688c904e341663c5a4919db797c49fe4d4f756092217182ded8230c8`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 9; segmentos con conservación literal por fragmentos: 0.

## Nombre

`PR_SET_SECUREBITS` - establecer los indicadores «securebits» del hilo llamante

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <linux/prctl.h>  /* Definition of PR_* constants */
#include <sys/prctl.h>
```

```
int prctl(PR_SET_SECUREBITS, unsigned long flags);
```

## Descripción

Establece los indicadores «securebits» del hilo llamante al valor proporcionado en `flags`. Véase `capabilities(7)`.

## Valor de retorno

En caso de éxito se devuelve 0. En caso de error se devuelve -1 y se establece `errno` para indicar el error.

## Errores

`EINVAL`

: `flags` no es un valor válido.

`EPERM`

: El llamante no dispone de la capacidad `CAP_SETPCAP`, intentó desactivar un indicador «bloqueado», o intentó activar un indicador cuyo indicador de bloqueo correspondiente estaba activado (véase `capabilities(7)`).

## Estándares

Linux.

## Historia

Linux 2.6.26.

## Véase también

`prctl(2)`, `PR_GET_SECUREBITS(2const)`, `capabilities(7)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->

# PR_GET_PDEATHSIG(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/PR_GET_PDEATHSIG.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 1998-1999, Andries E. Brouwer <aeb@cwi.nl>; Copyright 2002-2015, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/PR_GET_PDEATHSIG.2const`; SHA-256 `046d700c814ff24affd12cfe0b3b742f8e57f9341ce0a3438725761385804237`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 9; segmentos con conservación literal por fragmentos: 0.

## Nombre

`PR_GET_PDEATHSIG` - obtener el número de señal de muerte de padres del proceso invocante

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <linux/prctl.h>  /* Definition of PR_* constants */
#include <sys/prctl.h>
```

```
int prctl(PR_GET_PDEATHSIG, int *sig);
```

## Descripción

Devuelve el número de señal de muerte de los padres del proceso invocante, en la ubicación señalada por `sig`.

## Valor de retorno

En caso de éxito, 0 es devuelto. En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

## Errores

`EFAULT`

: `sig` es una dirección inválida.

## Estándares

Linux.

## Historia

Linux 2.3.15.

## Véase también

`signal(2)`, `PR_SET_PDEATHSIG(2const)`

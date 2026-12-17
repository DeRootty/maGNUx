# PR_SET_SECUREBITS(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/PR_SET_SECUREBITS.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2008-2015, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/PR_SET_SECUREBITS.2const`; SHA-256 `e4ac32b6688c904e341663c5a4919db797c49fe4d4f756092217182ded8230c8`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 9; segmentos con conservación literal por fragmentos: 0.

## Nombre

`PR_SET_SECUREBITS` - establecer los indicadores "securebits" del hilo invocante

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

Establezca los indicadores "seguras" del hilo invocante al valor suministrado en `flags`. Ver `capabilities(7)`.

## Valor de retorno

En caso de éxito, 0 es devuelto. En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

## Errores

`EINVAL`

: `flags` no es un valor válido.

`EPERM`

: El callador no tiene la capacidad `CAP_SETPCAP`, o trató de desactivar un indicador "bloqueada", o trató de establecer un indicador cuya indicador cerrada correspondiente fue establecida (ver `capabilities(7)`).

## Estándares

Linux.

## Historia

Linux 2.6.26.

## Véase también

`prctl(2)`, `PR_GET_SECUREBITS(2const)`, `capabilities(7)`

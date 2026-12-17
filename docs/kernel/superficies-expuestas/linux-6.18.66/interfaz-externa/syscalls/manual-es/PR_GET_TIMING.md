# PR_GET_TIMING(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/PR_GET_TIMING.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright, Guillem Jover <guillem@hadrons.org>; Copyright 2006-2015, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/PR_GET_TIMING.2const`; SHA-256 `f817269eb026d90103e3461e0a6089b71c00a09ae5755e4bfb41d50d2bfe2dee`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 8; segmentos con conservación literal por fragmentos: 0.

## Nombre

`PR_GET_TIMING` - obtener el modo de tiempo de proceso

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <linux/prctl.h>  /* Definition of PR_* constants */
#include <sys/prctl.h>
```

```
int prctl(PR_GET_TIMING);
```

## Descripción

Devuelve qué método de tiempo de proceso está actualmente en uso.

## Valor de retorno

En caso de éxito, `PR_GET_TIMING` devuelve el valor no negativo descrito anteriormente. En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

## Estándares

Linux.

## Historia

Linux 2.6.0.

## Véase también

`prctl(2)`, `PR_SET_TIMING(2const)`

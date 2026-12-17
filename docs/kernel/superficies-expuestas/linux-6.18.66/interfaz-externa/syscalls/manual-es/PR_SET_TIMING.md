# PR_SET_TIMING(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/PR_SET_TIMING.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright, Guillem Jover <guillem@hadrons.org>; Copyright 2006-2015, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/PR_SET_TIMING.2const`; SHA-256 `cb78761b475d6a8f06cd8a9138e273d5454d18e0cec1f6807984c5245b4a10d9`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 10; segmentos con conservación literal por fragmentos: 0.

## Nombre

`PR_SET_TIMING` - establecer el modo de tiempo de proceso

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <linux/prctl.h>  /* Definition of PR_* constants */
#include <sys/prctl.h>
```

```
int prctl(PR_SET_TIMING, long mode);
```

## Descripción

Establecer el tiempo de proceso estadístico (normal, tradicional) o el tiempo preciso de proceso basado en la timetamp, pasando `PR_TIMING_STATISTICAL` o `PR_TIMING_TIMESTAMP` a `mode`.

## Valor de retorno

En caso de éxito, 0 es devuelto. En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

## Errores

`EINVAL`

: `mode` no es `PR_TIMING_STATISTICAL`.

## Estándares

Linux.

## Historia

Linux 2.6.0.

## Advertencias

`PR_TIMING_TIMESTAMP` no se implementa actualmente (a intentar configurar este modo se producirá el error `EINVAL`).

## Véase también

`prctl(2)`, `PR_GET_TIMING(2const)`

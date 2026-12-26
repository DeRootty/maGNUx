# PR_SET_TIMING(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/PR_SET_TIMING.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright, Guillem Jover <guillem@hadrons.org>; Copyright 2006-2015, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/PR_SET_TIMING.2const`; SHA-256 `cb78761b475d6a8f06cd8a9138e273d5454d18e0cec1f6807984c5245b4a10d9`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 10; segmentos con conservación literal por fragmentos: 0.

## Nombre

`PR_SET_TIMING` - establecer el modo de contabilización del tiempo del proceso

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

Establece si se emplea la contabilización estadística (normal, tradicional) del tiempo del proceso o la contabilización precisa basada en marcas de tiempo, pasando `PR_TIMING_STATISTICAL` o `PR_TIMING_TIMESTAMP` en `mode`.

## Valor de retorno

En caso de éxito se devuelve 0. En caso de error se devuelve -1 y se establece `errno` para indicar el error.

## Errores

`EINVAL`

: `mode` no es `PR_TIMING_STATISTICAL`.

## Estándares

Linux.

## Historia

Linux 2.6.0.

## Advertencias

`PR_TIMING_TIMESTAMP` no está implementado actualmente (intentar establecer este modo produce el error `EINVAL`).

## Véase también

`prctl(2)`, `PR_GET_TIMING(2const)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->

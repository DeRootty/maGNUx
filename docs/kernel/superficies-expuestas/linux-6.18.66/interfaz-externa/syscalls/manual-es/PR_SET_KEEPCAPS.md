# PR_SET_KEEPCAPS(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/PR_SET_KEEPCAPS.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2002-2015, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/PR_SET_KEEPCAPS.2const`; SHA-256 `beac755b1c27add85d601ca7abff7dceee6c00d1ad17f741dce5d076b0050d62`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 9; segmentos con conservación literal por fragmentos: 0.

## Nombre

`PR_SET_KEEPCAPS` - establecer el estado de el indicador "propulsión de mantenimiento"

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <linux/prctl.h>  /* Definition of PR_* constants */
#include <sys/prctl.h>
```

```
int prctl(PR_SET_KEEPCAPS, long state);
```

## Descripción

Establece el estado de el indicador de "capacidades de mantenimiento" del hilo invocante. El efecto de esta indicador se describe en `capabilities(7)`. `state` debe ser ya sea `0L` (limpieza el indicador) o `1L` (ajuste el indicador). El valor de "capacidades de mantenimiento" se restablecerá a 0 en llamadas posteriores a `execve(2)`.

## Valor de retorno

En caso de éxito, 0 es devuelto. En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

## Errores

`EINVAL`

: `state` no es un valor válido.

`EPERM`

: La indicador `SECBIT_KEEP_CAPS_LOCKED` del callador se establece (ver `capabilities(7)`).

## Estándares

Linux.

## Historia

Linux 2.2.18.

## Véase también

`prctl(2)`, `PR_GET_KEEPCAPS(2const)`

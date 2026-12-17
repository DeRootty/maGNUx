# PR_SET_MM_AUXV(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/PR_SET_MM_AUXV.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2012, Cyrill Gorcunov <gorcunov@gmail.com>; Copyright 2012-2015, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/PR_SET_MM_AUXV.2const`; SHA-256 `d1944823089dcf022ee97c46ac61202298ad42ce101adfc1b6b795c7093e8f6f`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 9; segmentos con conservación literal por fragmentos: 0.

## Nombre

`PR_SET_MM_AUXV` - establecer un nuevo vector auxiliar

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <linux/prctl.h>  /* Definition of PR_* constants */
#include <sys/prctl.h>
```

```
int prctl(PR_SET_MM, PR_SET_MM_AUXV,
          unsigned long addr, unsigned long size, 0L);
```

## Descripción

Establece un nuevo vector auxiliar.

`addr` debe proporcionar la dirección del vector. `size` es el tamaño del vector.

## Valor de retorno

En caso de éxito, 0 es devuelto. En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

## Errores

`EINVAL`

: `addr` es mayor que `TASK_SIZE` (el límite en el tamaño del espacio de dirección de usuario para esta arquitectura).

## Estándares

Linux.

## Historia

Linux 3.5.

## Véase también

`prctl(2)`, `PR_SET_MM(2const)`

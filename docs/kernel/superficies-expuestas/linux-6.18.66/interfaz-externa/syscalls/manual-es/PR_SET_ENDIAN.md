# PR_SET_ENDIAN(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/PR_SET_ENDIAN.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2006-2015, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/PR_SET_ENDIAN.2const`; SHA-256 `e4aa1967d0ace19d4a6304ff19ed07b8656607c294bf03ee3aa4dbb6d3d9abdb`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 9; segmentos con conservación literal por fragmentos: 0.

## Nombre

`PR_SET_ENDIAN` - establecer el orden de bytes (endianness) del proceso llamante

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <linux/prctl.h>  /* Definition of PR_* constants */
#include <sys/prctl.h>
```

```
int prctl(PR_SET_ENDIAN, long endianness);
```

## Descripción

Establece el orden de bytes del proceso llamante al valor indicado en `endianness`, que debe ser uno de los siguientes: `PR_ENDIAN_BIG`, `PR_ENDIAN_LITTLE` o `PR_ENDIAN_PPC_LITTLE` (modo pseudo little-endian de PowerPC).

## Valor de retorno

En caso de éxito se devuelve 0. En caso de error se devuelve -1 y se establece `errno` para indicar el error.

## Errores

`EINVAL`

: `endianness` no es un valor válido.

## Estándares

Linux. PowerPC solamente.

## Historia

Linux 2.6.18 (PowerPC).

## Véase también

`prctl(2)`, `PR_GET_ENDIAN(2const)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->

# PR_GET_THP_DISABLE(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/PR_GET_THP_DISABLE.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2014-2015, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/PR_GET_THP_DISABLE.2const`; SHA-256 `fc132362e3cf8a5fefd1e01aa8e32b3c3595c9df7da722cb857968f0ea72954e`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 8; segmentos con conservación literal por fragmentos: 0.

## Nombre

`PR_GET_THP_DISABLE` - obtener el estado de los indicadores de deshabilitación de `THP` del hilo llamante

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <linux/prctl.h>  /* Definition of PR_* constants */
#include <sys/prctl.h>
```

```
int prctl(PR_GET_THP_DISABLE, 0L, 0L, 0L, 0L);
```

## Descripción

Devuelve un valor cuyos bits indican cómo está configurada la deshabilitación de `THP` para el hilo llamante. El valor de retorno se interpreta como sigue:

`0b00`

: No se ha especificado ningún comportamiento de deshabilitación de `THP`.

`0b01`

: `THP` está completamente deshabilitado para este proceso.

`0b11`

: Está establecido para este proceso el modo `THP` salvo cuando se solicite explícitamente (THP-except-advised).

## Valor de retorno

En caso de éxito, `PR_GET_THP_DISABLE` devuelve el valor descrito anteriormente. En caso de error se devuelve -1 y se establece `errno` para indicar el error.

## Estándares

Linux.

## Historia

Linux 3.15.

## Véase también

`prctl(2)`, `PR_SET_THP_DISABLE(2const)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->

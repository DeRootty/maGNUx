# PR_SET_THP_DISABLE(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/PR_SET_THP_DISABLE.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2014-2015, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/PR_SET_THP_DISABLE.2const`; SHA-256 `828f203ee6d0dfc1ead7ac11f8aab1da54e065fb3a0c1e63dc1230bf7ea04c3f`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 8; segmentos con conservación literal por fragmentos: 0.

## Nombre

`PR_SET_THP_DISABLE` - establecer el estado de los indicadores "`THP` deshabilitado" para el hilo invocante

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <linux/prctl.h>  /* Definition of PR_* constants */
#include <sys/prctl.h>
```

```
int prctl(PR_SET_THP_DISABLE, long thp_disable, unsigned long flags,
          0L, 0L);
```

## Descripción

Establece el estado de los indicadores "`THP` deshabilitado" para el hilo invocante. Si `thp_disable` tiene un valor no cero, el indicador desactivación `THP` se establece de acuerdo con el valor de `flags`, de lo contrario se aclara.

Esta `prctl(2)` proporciona un método para desactivar páginas enormes transparentes para trabajos donde el código no puede ser modificado, y utilizar un gancho `malloc(3)` con `madvise(2)` no es una opción (es decir, datos asignados estadísticamente).El establecimiento de los indicadores "`THP` deshabilitado" es heredado por un niño creado a través de `fork(2)` y se conserva a través de `execve(2)`.

El comportamiento depende del valor de `flags`:

`0`

: La llamada `prctl(2)` desactivará los THPs completamente para el proceso, independientemente de los controles `THP` globales o `MADV_COLLAPSE`.

`PR_THP_DISABLE_EXCEPT_ADVISED`

: La llamada `prctl(2)` desactivará las THPs para el proceso excepto cuando se aconseja el uso de THPs. Por consiguiente, las THPs sólo se utilizarán cuando:

•

: Los controles globales `THP` se establecen a "siempre" o "madvise" y `madvise(..., MADV_HUGEPAGE)` o `madvise(..., MADV_COLLAPSE)` se utiliza.

•

: Los controles globales `THP` se establecen para "nunca" y `madvise(..., MADV_COLLAPSE)` se utiliza. Este es el mismo comportamiento que si los THP no se deshabilitan a nivel de proceso.

## Valor de retorno

En caso de éxito, 0 es devuelto. En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

## Estándares

Linux.

## Historia

Linux 3.15.

## Véase también

`prctl(2)`, `PR_GET_THP_DISABLE(2const)`

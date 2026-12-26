# PR_SET_THP_DISABLE(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/PR_SET_THP_DISABLE.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2014-2015, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/PR_SET_THP_DISABLE.2const`; SHA-256 `828f203ee6d0dfc1ead7ac11f8aab1da54e065fb3a0c1e63dc1230bf7ea04c3f`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 8; segmentos con conservación literal por fragmentos: 0.

## Nombre

`PR_SET_THP_DISABLE` - establecer el estado de los indicadores de desactivación de THP del hilo invocante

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

Establece el estado de los indicadores de desactivación de THP del hilo invocante. Si `thp_disable` tiene un valor distinto de cero, el indicador de desactivación de THP se establece según el valor de `flags`; de lo contrario se borra.

Esta llamada a `prctl(2)` permite desactivar las páginas enormes transparentes (THP) para tareas cuyo código no puede modificarse y para las que no resulta posible utilizar un gancho de `malloc(3)` con `madvise(2)` (por ejemplo, datos asignados estáticamente). La configuración de los indicadores de desactivación de THP se hereda en el proceso hijo creado mediante `fork(2)` y se conserva al ejecutar `execve(2)`.

El comportamiento depende del valor de `flags`:

`0`

: La llamada `prctl(2)` desactivará los THPs completamente para el proceso, independientemente de los controles `THP` globales o `MADV_COLLAPSE`.

`PR_THP_DISABLE_EXCEPT_ADVISED`

: La llamada a `prctl(2)` desactiva las THP para el proceso salvo cuando se recomienda su uso. Por tanto, solo se utilizarán THP cuando:

- Los controles globales de THP están configurados en `always` o `madvise` y se usa `madvise(..., MADV_HUGEPAGE)` o `madvise(..., MADV_COLLAPSE)`.
- Los controles globales de THP están configurados en `never` y se usa `madvise(..., MADV_COLLAPSE)`. Es el mismo comportamiento que si las THP no estuvieran desactivadas a nivel de proceso.

## Valor de retorno

En caso de éxito se devuelve 0. En caso de error se devuelve -1 y se establece `errno` para indicar el error.

## Estándares

Linux.

## Historia

Linux 3.15.

## Véase también

`prctl(2)`, `PR_GET_THP_DISABLE(2const)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->

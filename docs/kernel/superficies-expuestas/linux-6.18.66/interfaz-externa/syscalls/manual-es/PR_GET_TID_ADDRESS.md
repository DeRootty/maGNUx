# PR_GET_TID_ADDRESS(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/PR_GET_TID_ADDRESS.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2013-2015, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/PR_GET_TID_ADDRESS.2const`; SHA-256 `f5179662f10cb5eb0ef44f2b4c5503183e7edb57b0e1662e2de736f64e710116`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 10; segmentos con conservación literal por fragmentos: 0.

## Nombre

`PR_GET_TID_ADDRESS` - obtener la dirección `clear_child_tid`

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <linux/prctl.h>  /* Definition of PR_* constants */
#include <sys/prctl.h>
```

```
int prctl(PR_GET_TID_ADDRESS, int **addrp);
```

## Descripción

Devuelve la dirección `clear_child_tid` establecida por `set_tid_address(2)` y por el indicador `CLONE_CHILD_CLEARTID` de `clone(2)`, en la posición de memoria apuntada por `addrp`.

Esta función está disponible sólo si el núcleo está construido con la opción `CONFIG_CHECKPOINT_RESTORE` habilitada.

## Valor de retorno

En caso de éxito se devuelve 0. En caso de error se devuelve -1 y se establece `errno` para indicar el error.

## Errores

`EFAULT`

: `addrp` es una dirección inválida.

## Estándares

Linux.

## Historia

Linux 3.5.

## Advertencias

Tenga en cuenta que dado que la llamada `prctl()` carece de una implementación de compatibilidad para las ABI `AMD64` x32 y `MIPS` n32 y el kernel escribe un puntero con el tamaño de puntero del propio kernel, esta operación espera en esas ABI un búfer de espacio de usuario de 8 bytes (no de 4).

## Véase también

`prctl(2)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->

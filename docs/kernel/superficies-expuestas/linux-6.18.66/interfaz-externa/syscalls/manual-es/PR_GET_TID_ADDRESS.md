# PR_GET_TID_ADDRESS(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/PR_GET_TID_ADDRESS.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2013-2015, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/PR_GET_TID_ADDRESS.2const`; SHA-256 `f5179662f10cb5eb0ef44f2b4c5503183e7edb57b0e1662e2de736f64e710116`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 10; segmentos con conservación literal por fragmentos: 0.

## Nombre

`PR_GET_TID_ADDRESS` - conseguir la dirección `clear_child_tid`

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

Regrese la dirección `clear_child_tid` configurada por `set_tid_address(2)` y el indicador `clone(2)``CLONE_CHILD_CLEARTID`, en la ubicación señalada por `addrp`.

Esta función está disponible sólo si el núcleo está construido con la opción `CONFIG_CHECKPOINT_RESTORE` habilitada.

## Valor de retorno

En caso de éxito, 0 es devuelto. En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

## Errores

`EFAULT`

: `addrp` es una dirección inválida.

## Estándares

Linux.

## Historia

Linux 3.5.

## Advertencias

Tenga en cuenta que dado que la llamada `prctl()` no tiene una implementación de computación para los ABIs `AMD64` x32 y `MIPS` n32, y el kernel escribe un puntero con el tamaño del puntero del núcleo, esta operación espera un búfer de espacio-usuario de 8 (no 4) bytes en estos ABIs.

## Véase también

`prctl(2)`

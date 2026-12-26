# PR_SET_MM_START_BRK(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/PR_SET_MM_START_BRK.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2012, Cyrill Gorcunov <gorcunov@gmail.com>; Copyright 2012-2015, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/PR_SET_MM_START_BRK.2const`; SHA-256 `f91048dad8da2b5007055623896490d81b92573ede5f04a4bfc838452c318741`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 9; segmentos con conservación literal por fragmentos: 0.

## Nombre

`PR_SET_MM_START_BRK` - modificar campos del descriptor del mapa de memoria del kernel

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <linux/prctl.h>  /* Definition of PR_* constants */
#include <sys/prctl.h>
```

```
int prctl(PR_SET_MM, PR_SET_MM_START_BRK, unsigned long addr, 0L, 0L);
```

## Descripción

Establece la dirección por encima de la cual puede ampliarse el montón (heap) del programa mediante una llamada a `brk(2)`.

La dirección debe ser mayor que la dirección final del segmento de datos actual del programa. Además, el tamaño combinado del montón resultante y del segmento de datos no puede superar el límite de recursos `RLIMIT_DATA` (véase `setrlimit(2)`).

## Valor de retorno

En caso de éxito se devuelve 0. En caso de error se devuelve -1 y se establece `errno` para indicar el error.

## Errores

`EINVAL`

: `addr` es mayor que `TASK_SIZE` (el límite del tamaño del espacio de direcciones de usuario para esta arquitectura).

`EINVAL`

: `addr` es menor o igual que la dirección final del segmento de datos o indica un valor que haría superar el límite de recursos `RLIMIT_DATA`.

## Estándares

Linux.

## Historia

Linux 3.3.

## Véase también

`prctl(2)`, `PR_SET_MM(2const)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->

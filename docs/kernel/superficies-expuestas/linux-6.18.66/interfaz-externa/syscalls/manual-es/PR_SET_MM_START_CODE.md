# PR_SET_MM_START_CODE(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/PR_SET_MM_START_CODE.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2012, Cyrill Gorcunov <gorcunov@gmail.com>; Copyright 2012-2015, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/PR_SET_MM_START_CODE.2const`; SHA-256 `5dc313d4058c7723282105b0cfc5f41433633030fc00c3a61d36fb41ded065fd`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 9; segmentos con conservación literal por fragmentos: 0.

## Nombre

`PR_SET_MM_START_CODE, PR_SET_MM_END_CODE` - modificar campos del descriptor del mapa de memoria del kernel

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <linux/prctl.h>  /* Definition of PR_* constants */
#include <sys/prctl.h>
```

```
int prctl(PR_SET_MM, PR_SET_MM_START_CODE, unsigned long addr, 0L, 0L);
int prctl(PR_SET_MM, PR_SET_MM_END_CODE, unsigned long addr, 0L, 0L);
```

## Descripción

`PR_SET_MM_START_CODE`

: Establece la dirección por encima de la cual puede ejecutarse el código del programa. El área de memoria correspondiente debe permitir lectura y ejecución, pero no escritura ni compartición (véanse `mprotect(2)` y `mmap(2)` para más información).

`PR_SET_MM_END_CODE`

: Establece la dirección por debajo de la cual puede ejecutarse el código del programa. El área de memoria correspondiente debe permitir lectura y ejecución, pero no escritura ni compartición.

## Valor de retorno

En caso de éxito se devuelve 0. En caso de error se devuelve -1 y se establece `errno` para indicar el error.

## Errores

`EINVAL`

: `addr` es mayor que `TASK_SIZE` (el límite del tamaño del espacio de direcciones de usuario para esta arquitectura).

`EINVAL`

: El área de memoria correspondiente no tiene los permisos exigidos.

## Estándares

Linux.

## Historia

Linux 3.3.

## Véase también

`prctl(2)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->

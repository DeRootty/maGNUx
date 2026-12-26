# PR_SET_MM(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/PR_SET_MM.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2012, Cyrill Gorcunov <gorcunov@gmail.com>; Copyright 2012-2015, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/PR_SET_MM.2const`; SHA-256 `a61d96825885de1c96e776aa718cd9cd94b3636102d66e4cffd684ba7b7aeb9c`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 9; segmentos con conservación literal por fragmentos: 0.

## Nombre

`PR_SET_MM` - modificar campos del descriptor del mapa de memoria del núcleo

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <linux/prctl.h>  /* Definition of PR_* constants */
#include <sys/prctl.h>
```

```
int prctl(PR_SET_MM, long op, ...);
```

## Descripción

Modifica determinados campos del descriptor que mantiene el núcleo para el mapa de memoria del proceso invocante. Normalmente los establece el núcleo y el cargador dinámico (véase `ld.so(8)` para más información), y una aplicación ordinaria no debería utilizar esta función. Sin embargo, en algunos casos, como los programas que se modifican a sí mismos, puede resultar útil modificar el propio mapa de memoria.

El proceso invocante debe tener la capacidad `CAP_SYS_RESOURCE`. El valor en `op` es una de las opciones a continuación.

`PR_SET_MM_START_CODE`

`PR_SET_MM_END_CODE`

`PR_SET_MM_START_DATA`

`PR_SET_MM_END_DATA`

`PR_SET_MM_START_STACK`

`PR_SET_MM_START_BRK`

`PR_SET_MM_BRK`

`PR_SET_MM_ARG_START`

`PR_SET_MM_ARG_END`

`PR_SET_MM_ENV_START`

`PR_SET_MM_ENV_END`

`PR_SET_MM_AUXV`

`PR_SET_MM_EXE_FILE`

`PR_SET_MM_MAP`

`PR_SET_MM_MAP_SIZE`

## Valor de retorno

En caso de éxito se devuelve 0. En caso de error se devuelve -1 y se establece `errno` para indicar el error.

## Errores

`EINVAL`

: `op` no es un valor válido.

`EPERM`

: El invocante no tiene la capacidad `CAP_SYS_RESOURCE`.

## Estándares

Linux.

## Historia

Linux 3.3.

Antes de Linux 3.10, esta función solo estaba disponible si el núcleo se había compilado con la opción `CONFIG_CHECKPOINT_RESTORE` habilitada.

## Véase también

`prctl(2)`, `PR_SET_MM_START_CODE(2const)`, `PR_SET_MM_END_CODE(2const)`, `PR_SET_MM_START_DATA(2const)`, `PR_SET_MM_END_DATA(2const)`, `PR_SET_MM_START_STACK(2const)`, `PR_SET_MM_START_BRK(2const)`, `PR_SET_MM_BRK(2const)`, `PR_SET_MM_ARG_START(2const)`, `PR_SET_MM_ARG_END(2const)`, `PR_SET_MM_ENV_START(2const)`, `PR_SET_MM_ENV_END(2const)`, `PR_SET_MM_EXE_FILE(2const)`, `PR_SET_MM_MAP(2const)`, `PR_SET_MM_MAP_SIZE(2const)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->

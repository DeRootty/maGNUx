# PR_SET_MM_MAP(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/PR_SET_MM_MAP.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2012, Cyrill Gorcunov <gorcunov@gmail.com>; Copyright 2012-2015, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/PR_SET_MM_MAP.2const`; SHA-256 `e23eced5b6bf7c8c2432d4354be0f5ce4651fceab990140685902bd3e7408c20`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 9; segmentos con conservación literal por fragmentos: 0.

## Nombre

`PR_SET_MM_MAP, PR_SET_MM_MAP_SIZE` - modificar campos del descriptor del mapa de memoria del kernel

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <linux/prctl.h>  /* Definition of PR_* constants */
#include <sys/prctl.h>
```

```
int prctl(PR_SET_MM, PR_SET_MM_MAP,
          struct prctl_mm_map *map, unsigned long size, 0L);
int prctl(PR_SET_MM, PR_SET_MM_MAP_SIZE, unsigned int *size, 0L, 0L);
```

## Descripción

`PR_SET_MM_MAP`

: Proporciona acceso en una sola operación a todas las direcciones modificables mediante `PR_SET_MM(2const)`, pasando una `struct prctl_mm_map` (definida en `<linux/prctl.h>`). El argumento `size` debe indicar el tamaño de la estructura.

`PR_SET_MM_MAP_SIZE`

: Devuelve (mediante el argumento `size`) el tamaño de la `struct prctl_mm_map` que espera el kernel. Esto permite que el espacio de usuario encuentre una estructura compatible.

Estas características están disponibles solamente si el núcleo se construye con la opción `CONFIG_CHECKPOINT_RESTORE` habilitada.

## Valor de retorno

En caso de éxito se devuelve 0. En caso de error se devuelve -1 y se establece `errno` para indicar el error.

## Errores

`EINVAL`

: El tercer argumento es una dirección inválida.

## Estándares

Linux.

## Historia

Linux 3.18.

## Véase también

`prctl(2)`, `PR_SET_MM(2const)`, `PR_SET_MM_START_CODE(2const)`, `PR_SET_MM_END_CODE(2const)`, `PR_SET_MM_START_DATA(2const)`, `PR_SET_MM_END_DATA(2const)`, `PR_SET_MM_START_STACK(2const)`, `PR_SET_MM_START_BRK(2const)`, `PR_SET_MM_BRK(2const)`, `PR_SET_MM_ARG_START(2const)`, `PR_SET_MM_ARG_END(2const)`, `PR_SET_MM_ENV_START(2const)`, `PR_SET_MM_ENV_END(2const)`, `PR_SET_MM_EXE_FILE(2const)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->

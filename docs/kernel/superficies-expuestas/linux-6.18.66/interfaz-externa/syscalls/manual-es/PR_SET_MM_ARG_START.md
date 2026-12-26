# PR_SET_MM_ARG_START(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/PR_SET_MM_ARG_START.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2012, Cyrill Gorcunov <gorcunov@gmail.com>; Copyright 2012-2015, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/PR_SET_MM_ARG_START.2const`; SHA-256 `3bf8e5cf6568667db6b66a7147d88e58a784135aa9b0a4c9d7bdf94f9c3c65af`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 9; segmentos con conservación literal por fragmentos: 0.

## Nombre

`PR_SET_MM_ARG_START, PR_SET_MM_ARG_END, PR_SET_MM_ENV_START, PR_SET_MM_ENV_END` - modificar campos del descriptor del mapa de memoria del kernel

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <linux/prctl.h>  /* Definition of PR_* constants */
#include <sys/prctl.h>
```

```
int prctl(PR_SET_MM, PR_SET_MM_ARG_START, unsigned long addr, 0L, 0L);
int prctl(PR_SET_MM, PR_SET_MM_ARG_END, unsigned long addr, 0L, 0L);
int prctl(PR_SET_MM, PR_SET_MM_ENV_START, unsigned long addr, 0L, 0L);
int prctl(PR_SET_MM, PR_SET_MM_ENV_END, unsigned long addr, 0L, 0L);
```

## Descripción

`PR_SET_MM_ARG_START`

: Establecer la dirección por encima de la cual se coloca la línea de comando del programa.

`PR_SET_MM_ARG_END`

: Establece la dirección por debajo de la cual se encuentra la línea de órdenes del programa.

`PR_SET_MM_ENV_START`

: Establece la dirección por encima de la cual se encuentra el entorno del programa.

`PR_SET_MM_ENV_END`

: Establece la dirección por debajo de la cual se encuentra el entorno del programa.

La dirección pasada con estas llamadas debería pertenecer a un área de la pila del proceso. Por tanto, el área de memoria correspondiente debe permitir lectura y escritura y, según la configuración del kernel, tener establecido el atributo `MAP_GROWSDOWN` (véase `mmap(2)`).

## Valor de retorno

En caso de éxito se devuelve 0. En caso de error se devuelve -1 y se establece `errno` para indicar el error.

## Errores

`EINVAL`

: `addr` es mayor que `TASK_SIZE` (el límite en el tamaño del espacio de direcciones de usuario para esta arquitectura).

## Estándares

Linux.

## Historia

Linux 3.5.

## Véase también

`prctl(2)`, `PR_SET_MM(2const)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->

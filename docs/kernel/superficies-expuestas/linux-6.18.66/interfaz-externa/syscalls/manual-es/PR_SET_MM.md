# PR_SET_MM(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/PR_SET_MM.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2012, Cyrill Gorcunov <gorcunov@gmail.com>; Copyright 2012-2015, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/PR_SET_MM.2const`; SHA-256 `a61d96825885de1c96e776aa718cd9cd94b3636102d66e4cffd684ba7b7aeb9c`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 9; segmentos con conservación literal por fragmentos: 0.

## Nombre

`PR_SET_MM` - modificar los campos descriptor de memoria del núcleo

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

Modificar ciertos campos descriptores de mapa de memoria del núcleo del proceso invocante. Normalmente estos campos son fijados por el núcleo y el cargador dinámico (ver `ld.so(8)` para más información) y una aplicación regular no debe utilizar esta característica. Sin embargo, hay casos, como programas de automodificación, donde un programa podría encontrar útil para cambiar su propio mapa de memoria.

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

En caso de éxito, 0 es devuelto. En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

## Errores

`EINVAL`

: `op` no es un valor válido.

`EPERM`

: El callador no tiene la capacidad `CAP_SYS_RESOURCE`.

## Estándares

Linux.

## Historia

Linux 3.3.

Antes de Linux 3.10, esta función está disponible sólo si el núcleo está construido con la opción `CONFIG_CHECKPOINT_RESTORE` habilitada.

## Véase también

`prctl(2)`, `PR_SET_MM_START_CODE(2const)`, `PR_SET_MM_END_CODE(2const)`, `PR_SET_MM_START_DATA(2const)`, `PR_SET_MM_END_DATA(2const)`, `PR_SET_MM_START_STACK(2const)`, `PR_SET_MM_START_BRK(2const)`, `PR_SET_MM_BRK(2const)`, `PR_SET_MM_ARG_START(2const)`, `PR_SET_MM_ARG_END(2const)`, `PR_SET_MM_ENV_START(2const)`, `PR_SET_MM_ENV_END(2const)`, `PR_SET_MM_EXE_FILE(2const)`, `PR_SET_MM_MAP(2const)`, `PR_SET_MM_MAP_SIZE(2const)`

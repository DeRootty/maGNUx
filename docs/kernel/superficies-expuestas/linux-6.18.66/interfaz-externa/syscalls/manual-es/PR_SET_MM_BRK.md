# PR_SET_MM_BRK(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/PR_SET_MM_BRK.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2012, Cyrill Gorcunov <gorcunov@gmail.com>; Copyright 2012-2015, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/PR_SET_MM_BRK.2const`; SHA-256 `d958ff6f554588eaadba2f502fa9d461d241724c45a9e0e28c9ca8f0f0ec46b9`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 9; segmentos con conservación literal por fragmentos: 0.

## Nombre

`PR_SET_MM_BRK` - modificar los campos descriptor de memoria del núcleo

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <linux/prctl.h>  /* Definition of PR_* constants */
#include <sys/prctl.h>
```

```
int prctl(PR_SET_MM, PR_SET_MM_BRK, unsigned long addr, 0L, 0L);
```

## Descripción

Establecer el valor actual `brk(2)`.

Los requisitos para la dirección son los mismos que para la opción `PR_SET_MM_START_BRK`.

## Valor de retorno

En caso de éxito, 0 es devuelto. En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

## Errores

`EINVAL`

: `addr` es mayor que `TASK_SIZE` (el límite en el tamaño del espacio de dirección de usuario para esta arquitectura).

`EINVAL`

: `addr` es menos o igual al final del segmento de datos o especifica un valor que haría que el límite de recursos `RLIMIT_DATA` sea excedido.

## Estándares

Linux.

## Historia

Linux 3.3.

## Véase también

`prctl(2)`, `PR_SET_MM(2const)`, `PR_SET_MM_START_BRK(2const)`

# PR_SET_MM_START_CODE(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/PR_SET_MM_START_CODE.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2012, Cyrill Gorcunov <gorcunov@gmail.com>; Copyright 2012-2015, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/PR_SET_MM_START_CODE.2const`; SHA-256 `5dc313d4058c7723282105b0cfc5f41433633030fc00c3a61d36fb41ded065fd`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 9; segmentos con conservación literal por fragmentos: 0.

## Nombre

`PR_SET_MM_START_CODE, PR_SET_MM_END_CODE` - modificar los campos descriptor de memoria del núcleo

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

: Establezca la dirección anterior que puede ejecutar el texto del programa. El área de memoria correspondiente debe ser legible y ejecutable, pero no es ambiguable o accionable (ver `mprotect(2)` y `mmap(2)` para más información).

`PR_SET_MM_END_CODE`

: Establezca la dirección a continuación que puede ejecutar el texto del programa. El área de memoria correspondiente debe ser legible y ejecutable, pero no es de carácter obligatorio o compartido.

## Valor de retorno

En caso de éxito, 0 es devuelto. En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

## Errores

`EINVAL`

: `addr` es mayor que `TASK_SIZE` (el límite en el tamaño del espacio de dirección de usuario para esta arquitectura).

`EINVAL`

: Los permisos del área de memoria correspondiente no son como se requiere.

## Estándares

Linux.

## Historia

Linux 3.3.

## Véase también

`prctl(2)`

# PR_CAP_AMBIENT(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/PR_CAP_AMBIENT.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2015, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/PR_CAP_AMBIENT.2const`; SHA-256 `bf4a0bcbf9e00078e1de5b1947d7e74507dbceba50ccebba9216ce06b5af4fd4`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 10; segmentos con conservación literal por fragmentos: 0.

## Nombre

`PR_CAP_AMBIENT` - leer o cambiar el conjunto de capacidad ambiente del hilo invocante

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <linux/prctl.h>  /* Definition of PR_* constants */
#include <sys/prctl.h>
```

```
int prctl(PR_CAP_AMBIENT, long op, ...);
```

## Descripción

Lee o cambia el conjunto de capacidad ambiente del hilo invocante, según el valor de `op`, que debe ser uno de los siguientes:

`PR_CAP_AMBIENT_RAISE`

`PR_CAP_AMBIENT_LOWER`

`PR_CAP_AMBIENT_IS_SET`

`PR_CAP_AMBIENT_CLEAR_ALL`

## Valor de retorno

En caso de éxito, se devuelve un valor no negativo. En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

## Errores

`EINVAL`

: `op` no es un valor válido.

## Versiones

Las interfaces de alto nivel que se encuentran en la parte superior de las operaciones anteriores se proporcionan en la biblioteca `libcap(3)` en forma de `cap_get_ambient(3)`, `cap_set_ambient(3)`, y `cap_reset_ambient(3)`.

## Estándares

Linux.

## Historia

Linux 4.3.

## Véase también

`prctl(2)`, `PR_CAP_AMBIENT_RAISE(2const)`, `PR_CAP_AMBIENT_LOWER(2const)`, `PR_CAP_AMBIENT_IS_SET(2const)`, `PR_CAP_AMBIENT_CLEAR_ALL(2const)`, `libcap(3)`, `cap_get_ambient(3)`, `cap_set_ambient(3)`, `cap_reset_ambient(3)`

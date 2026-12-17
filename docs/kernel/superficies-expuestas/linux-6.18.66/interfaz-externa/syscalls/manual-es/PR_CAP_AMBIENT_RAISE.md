# PR_CAP_AMBIENT_RAISE(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/PR_CAP_AMBIENT_RAISE.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2015, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/PR_CAP_AMBIENT_RAISE.2const`; SHA-256 `63fcaf470da99b78b9b27b9278043e91758d8ce9916ee3ff2e030e19a48b972a`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 10; segmentos con conservación literal por fragmentos: 0.

## Nombre

`PR_CAP_AMBIENT_RAISE` - añadir al conjunto de capacidades ambientales del hilo invocante

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <linux/prctl.h>  /* Definition of PR_* constants */
#include <sys/prctl.h>
```

```
int prctl(PR_CAP_AMBIENT, PR_CAP_AMBIENT_RAISE, long cap, 0L, 0L);
```

## Descripción

La capacidad especificada en `cap` se añade al conjunto de capacidades ambientales. La capacidad especificada ya debe estar presente tanto en los conjuntos permitidos como en los hereditarios del proceso. Esta operación no está permitida si se establece el control `SECBIT_NO_CAP_AMBIENT_RAISE`.

## Valor de retorno

En caso de éxito, 0 es devuelto. En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

## Errores

`EINVAL`

: `cap` no especifica una capacidad válida.

`EPERM`

: o la capacidad especificada en `cap` no está presente en los conjuntos de capacidades permitidos y hereditarios del proceso, o se ha establecido el `PR_CAP_AMBIENT_LOWER` securebit.

## Versiones

Vea `PR_CAP_AMBIENT(2const)`.

## Estándares

Linux.

## Historia

Linux 4.3.

## Véase también

`prctl(2)`, `PR_CAP_AMBIENT(2const)`, `libcap(3)`

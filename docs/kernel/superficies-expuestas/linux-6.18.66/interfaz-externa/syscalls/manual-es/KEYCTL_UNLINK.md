# KEYCTL_UNLINK(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/KEYCTL_UNLINK.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2016, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright 2016, Eugene Syromyatnikov <evgsyr@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/KEYCTL_UNLINK.2const`; SHA-256 `13c88e6931f42f8758acf1828896292d4da64f035f1b71e12c8116f3bea87a26`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 10; segmentos con conservación literal por fragmentos: 0.

## Nombre

`KEYCTL_UNLINK` - unlink a key de un llavero

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <linux/keyctl.h>  /* Definition of KEY* constants */
#include <sys/syscall.h>   /* Definition of SYS_* constants */
#include <unistd.h>
```

```
long syscall(SYS_keyctl, KEYCTL_UNLINK, key_serial_t key,
             key_serial_t keyring);
```

## Descripción

Desvincular una llave de un llavero.

El ID de la clave que se debe desvincular se especifica en `key`; el ID de la llave desde la que se debe desvincular se especifica en `keyring`.

Si la clave no está actualmente vinculada a la llave, un error resulta.

El callador debe tener permiso `write` en el llavero desde el cual se retira la llave.

Si se elimina el último enlace a una clave, entonces esa clave estará programada para la destrucción.

## Valor de retorno

En caso de éxito, 0 es devuelto.

En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

## Errores

`ENOENT`

: La clave para estar sin conexión no está vinculada con el llavero.

## Versiones

En la biblioteca `libkeyutils` se proporciona un envoltorio: `keyctl_unlink(3)`.

## Estándares

Linux.

## Historia

Linux 2.6.10.

## Véase también

`keyctl(2)`, `keyctl_unlink(3)`, `KEYCTL_LINK(2const)`

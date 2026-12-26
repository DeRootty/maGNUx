# KEYCTL_UNLINK(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/KEYCTL_UNLINK.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2016, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright 2016, Eugene Syromyatnikov <evgsyr@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/KEYCTL_UNLINK.2const`; SHA-256 `13c88e6931f42f8758acf1828896292d4da64f035f1b71e12c8116f3bea87a26`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 10; segmentos con conservación literal por fragmentos: 0.

## Nombre

`KEYCTL_UNLINK` - desvincular una clave de un llavero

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

Desvincula una clave de un llavero.

El identificador de la clave que se desvinculará se indica en `key`; el identificador del llavero del que se desvinculará se indica en `keyring`.

Si la clave no está vinculada actualmente al llavero, se produce un error.

El llamante debe disponer del permiso `write` sobre el llavero del que se retira la clave.

Si se elimina el último enlace a una clave, se programa su destrucción.

## Valor de retorno

En caso de éxito se devuelve 0.

En caso de error se devuelve -1 y se establece `errno` para indicar el error.

## Errores

`ENOENT`

: La clave que se desea desvincular no está vinculada al llavero.

## Versiones

En la biblioteca `libkeyutils` se proporciona un envoltorio: `keyctl_unlink(3)`.

## Estándares

Linux.

## Historia

Linux 2.6.10.

## Véase también

`keyctl(2)`, `keyctl_unlink(3)`, `KEYCTL_LINK(2const)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->

# KEYCTL_INVALIDATE(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/KEYCTL_INVALIDATE.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2016, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright 2016, Eugene Syromyatnikov <evgsyr@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/KEYCTL_INVALIDATE.2const`; SHA-256 `232c81e850fe25f3e3d6346b9f6dc223d0d38471aba4dd9711ef953eeaad7516`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 9; segmentos con conservación literal por fragmentos: 0.

## Nombre

`KEYCTL_INVALIDATE` - invalidar una clave

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <linux/keyctl.h>  /* Definition of KEY* constants */
#include <sys/syscall.h>   /* Definition of SYS_* constants */
#include <unistd.h>
```

```
long syscall(SYS_keyctl, KEYCTL_INVALIDATE, key_serial_t key);
```

## Descripción

Marca una llave como inválida.

El ID de la clave que se anula se especifica en `key`.

Para invalidar una llave, el callador debe tener permiso `search` en la llave.

Esta operación marca la clave como inválida y programa la recogida inmediata de basura. El recolector de basura elimina la clave invalidada de todas las claves y elimina la clave cuando su cuenta de referencia alcanza cero. Después de esta operación, la clave será ignorada por todas las búsquedas, incluso si aún no se elimina.

Las claves que se marcan inválidas se vuelven invisibles a las operaciones normales de teclas inmediatamente, aunque todavía son visibles en `/proc/keys` (marcadas con un indicador 'i) hasta que se eliminan realmente.

## Valor de retorno

En caso de éxito, 0 es devuelto.

En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

## Versiones

En la biblioteca `libkeyutils` se proporciona un envoltorio: `keyctl_invalidate(3)`.

## Estándares

Linux.

## Historia

Linux 3.5.

## Véase también

`keyctl(2)`, `keyctl_invalidate(3)`

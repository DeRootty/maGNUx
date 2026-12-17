# KEYCTL_LINK(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/KEYCTL_LINK.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2016, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright 2016, Eugene Syromyatnikov <evgsyr@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/KEYCTL_LINK.2const`; SHA-256 `e14848cbd9087697792dc94a67d7d71845871c892c228467e362a663cdcb5776`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 10; segmentos con conservación literal por fragmentos: 0.

## Nombre

`KEYCTL_LINK` - enlace de una llave a una llave

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <linux/keyctl.h>  /* Definition of KEY* constants */
#include <sys/syscall.h>   /* Definition of SYS_* constants */
#include <unistd.h>
```

```
long syscall(SYS_keyctl, KEYCTL_LINK, key_serial_t key,
             key_serial_t keyring);
```

## Descripción

Cree un enlace desde una llave hasta una llave.

La clave a vincular se especifica en `key`; la llave se especifica en `keyring`.

Si una clave con el mismo tipo y descripción ya está vinculada en el llavero, entonces esa clave se desplaza de la llave.

Antes de crear el enlace, el núcleo revisa el anidamiento de los llaveros y devuelve errores apropiados si el enlace produciría un ciclo o si el anidamiento de llaveros sería demasiado profundo (El límite en el anidamiento de llaveros se determina por la constante del núcleo `KEYRING_SEARCH_MAX_DEPTH`, definida con el valor 6, y es necesario evitar los desbordamientos en la pila del núcleo cuando se buscan con frecuencia llaveros).

El callador debe tener permiso `link` en la clave que se añade y permiso `write` en la llave.

## Valor de retorno

En caso de éxito, 0 es devuelto.

En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

## Errores

`EDEADLK`

: El enlace solicitado daría lugar a un ciclo.

`ELOOP`

: El enlace solicitado haría que se superara la profundidad máxima de anidación para los llaveros.

`ENFILE` (antes Linux 3.13)

: El llavero está lleno. (Antes de Linux 3.13, el espacio disponible para almacenar enlaces de llavero se limitó a una sola página de memoria; ya que Linux 3.13, no hay límite fijo.)

## Versiones

En la biblioteca `libkeyutils` se proporciona un envoltorio: `keyctl_link(3)`.

## Estándares

Linux.

## Historia

Linux 2.6.10.

## Véase también

`keyctl(2)`, `keyctl_link(3)`, `KEYCTL_UNLINK(2const)`

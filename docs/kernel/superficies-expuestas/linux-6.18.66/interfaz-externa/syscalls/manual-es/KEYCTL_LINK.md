# KEYCTL_LINK(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/KEYCTL_LINK.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2016, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright 2016, Eugene Syromyatnikov <evgsyr@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/KEYCTL_LINK.2const`; SHA-256 `e14848cbd9087697792dc94a67d7d71845871c892c228467e362a663cdcb5776`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 10; segmentos con conservación literal por fragmentos: 0.

## Nombre

`KEYCTL_LINK` - enlazar una clave a un llavero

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

Crea un enlace desde un llavero a una clave.

La clave que se enlaza se especifica en `key`; el llavero, en `keyring`.

Si una clave con el mismo tipo y descripción ya está vinculada en el llavero, se desplaza esa clave del llavero.

Antes de crear el enlace, el kernel comprueba el anidamiento de los llaveros y devuelve los errores correspondientes si el enlace produciría un ciclo o un anidamiento demasiado profundo. (El límite está determinado por la constante del kernel `KEYRING_SEARCH_MAX_DEPTH`, definida con valor 6, y es necesario para evitar desbordamientos de la pila del kernel al recorrer recursivamente los llaveros).

El invocante debe tener permiso `link` sobre la clave que añade y permiso `write` sobre el llavero.

## Valor de retorno

En caso de éxito se devuelve 0.

En caso de error se devuelve -1 y se establece `errno` para indicar el error.

## Errores

`EDEADLK`

: El enlace solicitado daría lugar a un ciclo.

`ELOOP`

: El enlace solicitado haría que se superara la profundidad máxima de anidación para los llaveros.

`ENFILE` (antes de Linux 3.13)

: El llavero está lleno. (Antes de Linux 3.13, el espacio disponible para almacenar enlaces de llavero se limitó a una sola página de memoria; desde Linux 3.13 no hay límite fijo.)

## Versiones

En la biblioteca `libkeyutils` se proporciona un envoltorio: `keyctl_link(3)`.

## Estándares

Linux.

## Historia

Linux 2.6.10.

## Véase también

`keyctl(2)`, `keyctl_link(3)`, `KEYCTL_UNLINK(2const)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->

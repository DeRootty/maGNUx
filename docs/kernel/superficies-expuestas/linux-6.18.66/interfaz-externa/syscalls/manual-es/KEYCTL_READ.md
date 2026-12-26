# KEYCTL_READ(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/KEYCTL_READ.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2016, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright 2016, Eugene Syromyatnikov <evgsyr@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/KEYCTL_READ.2const`; SHA-256 `010c78deeb26fb872cb86899922ab8c72a5e6c1e62f4b6b94c8bdfbc560213db`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 10; segmentos con conservación literal por fragmentos: 0.

## Nombre

`KEYCTL_READ` - leer una clave

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <linux/keyctl.h>  /* Definition of KEY* constants */
#include <sys/syscall.h>   /* Definition of SYS_* constants */
#include <unistd.h>
```

```
long syscall(size_t size;
             SYS_keyctl, KEYCTL_READ, key_serial_t key,
             char buf[_Nullable size], size_t size);
```

## Descripción

Lee los datos de carga útil de una clave.

En `key` se especifica el identificador de la clave cuya carga útil se desea leer. Puede ser el de una clave existente o cualquiera de los identificadores especiales enumerados para `KEYCTL_GET_KEYRING_ID(2const)`.

La carga útil se deposita en el búfer apuntado por `buf`; su tamaño debe especificarse en `size`.

Los datos devueltos se preparan para su presentación según el tipo de clave. Por ejemplo, un llavero devuelve un array de entradas `key_serial_t` que representan los identificadores de todas las claves enlazadas a él. El tipo de clave `user` devuelve sus datos tal cual.

Si `buf` no es `NULL`, se copia al búfer tanta carga útil como quepa. Si la operación tiene éxito, el valor devuelto es siempre el tamaño total de la carga útil. Para saber si el búfer era suficiente, compruébese que dicho valor es menor o igual que el valor suministrado en `size`.

La clave debe conceder al invocante el permiso `read`, o bien concederle el permiso `search` al buscarla desde los llaveros del proceso (es decir, la clave está en su posesión).

## Valor de retorno

En caso de éxito se devuelve la cantidad de datos disponibles en la clave, independientemente del tamaño del búfer proporcionado.

En caso de error se devuelve -1 y se establece `errno` para indicar el error.

## Errores

`EOPNOTSUPP`

: El tipo de clave no admite la lectura (por ejemplo, el tipo es `"login"`).

## Versiones

En la biblioteca `libkeyutils` se proporciona un envoltorio: `keyctl_read(3)`.

## Estándares

Linux.

## Historia

Linux 2.6.10.

## Véase también

`keyctl(2)`, `keyctl_read(3)`, `keyctl_read_alloc(3)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->

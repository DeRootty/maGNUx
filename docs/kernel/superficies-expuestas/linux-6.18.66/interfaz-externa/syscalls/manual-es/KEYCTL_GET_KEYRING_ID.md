# KEYCTL_GET_KEYRING_ID(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/KEYCTL_GET_KEYRING_ID.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2016, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright 2016, Eugene Syromyatnikov <evgsyr@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/KEYCTL_GET_KEYRING_ID.2const`; SHA-256 `689dbfc535c5eccf531cc2ea24b15a403fd1682b2e18f654fe02e333168dfc60`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 10; segmentos con conservación literal por fragmentos: 3.

## Nombre

`KEYCTL_GET_KEYRING_ID` - asociar un identificador de clave especial con un identificador de clave real para este proceso

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <linux/keyctl.h>  /* Definition of KEY* constants */
#include <sys/syscall.h>   /* Definition of SYS_* constants */
#include <unistd.h>
```

```
long syscall(SYS_keyctl, KEYCTL_GET_KEYRING_ID, key_serial_t key,
             int arg3);
```

## Descripción

Asocia un identificador de clave especial con un identificador de clave real para este proceso.

Esta operación busca la clave especial cuyo ID se proporciona en `key`. Si se encuentra la clave especial, se devuelve el ID de la clave real correspondiente como resultado de la función. Los siguientes valores pueden especificarse en `key`:

`KEY_SPEC_THREAD_KEYRING`

: Esto especifica el llavero específico del hilo invocante. Vea `thread-keyring(7)`.

`KEY_SPEC_PROCESS_KEYRING`

: Especifica el llavero propio del proceso invocante. Véase `process-keyring(7)`.

`KEY_SPEC_SESSION_KEYRING`

: Especifica el llavero de sesión del invocante. Véase `session-keyring(7)`.

`KEY_SPEC_USER_KEYRING`

: Especifica el llavero propio del UID del invocante. Véase `user-keyring(7)`.

`KEY_SPEC_USER_SESSION_KEYRING`

: Especifica el llavero de sesión del UID del invocante. Véase `user-session-keyring(7)`.

`KEY_SPEC_REQKEY_AUTH_KEY` (desde Linux 2.6.16)

: Especifica la clave de autorización creada por `request_key(2)` y entregada al proceso que dicha llamada crea para generar una clave. Solo está disponible en un programa del tipo `request-key(8)` al que el núcleo haya entregado una clave de autorización, y deja de estar disponible cuando se instancia la clave solicitada; véase `request_key(2)`.

`KEY_SPEC_REQUESTOR_KEYRING` (desde Linux 2.6.29)

: Especifica el identificador de clave del llavero de destino de `request_key(2)`. Este llavero solo está disponible en programas del tipo `request-key(8)` a los que el kernel ha suministrado una clave de autorización, y deja de estar disponible una vez instanciada la clave solicitada; véase `request_key(2)`.

Si la clave especificada en `key` no existe, el comportamiento depende de `arg3`. Si `arg3` es distinto de cero, entonces, cuando procede hacerlo (por ejemplo, al buscar una clave de usuario, de sesión de usuario o de sesión), se crea una nueva clave y se devuelve su identificador real como resultado de la función. De lo contrario, la operación falla con `ENOKEY`.

Si se especifica un identificador de clave válido en `key` y la clave existe, la operación simplemente devuelve dicho identificador. Si la clave no existe, la llamada falla con `ENOKEY`.

El invocante debe tener permiso de búsqueda (`search`) sobre un llavero para poder encontrarlo.

## Valor de retorno

En caso de éxito, el identificador del llavero solicitado.

En caso de error se devuelve -1 y se establece `errno` para indicar el error.

## Errores

`ENOKEY`

: La clave especificada en `key` no existía, y `arg3` era cero (lo que significa no crear la clave si no existiera).

## Versiones

En la biblioteca `libkeyutils` se proporciona un envoltorio: `keyctl_get_keyring_ID(3)`.

## Estándares

Linux.

## Historia

Linux 2.6.10.

## Véase también

`keyctl(2)`, `keyctl_get_keyring_ID(3)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->

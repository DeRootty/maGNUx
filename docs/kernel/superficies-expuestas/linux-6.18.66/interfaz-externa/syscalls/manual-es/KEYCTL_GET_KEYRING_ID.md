# KEYCTL_GET_KEYRING_ID(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/KEYCTL_GET_KEYRING_ID.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2016, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright 2016, Eugene Syromyatnikov <evgsyr@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/KEYCTL_GET_KEYRING_ID.2const`; SHA-256 `689dbfc535c5eccf531cc2ea24b15a403fd1682b2e18f654fe02e333168dfc60`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 10; segmentos con conservación literal por fragmentos: 3.

## Nombre

`KEYCTL_GET_KEYRING_ID` - map a special key ID to a real key ID for this process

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

Mape un ID clave especial a un ID clave real para este proceso.

Esta operación busca la clave especial cuyo ID se proporciona en `key`. Si se encuentra la clave especial, se devuelve el ID de la clave real correspondiente como resultado de la función. Los siguientes valores pueden especificarse en `key`:

`KEY_SPEC_THREAD_KEYRING`

: Esto especifica el llavero específico del hilo invocante. Vea `thread-keyring(7)`.

`KEY_SPEC_PROCESS_KEYRING`

: Esto especifica el llavero de proceso específico del callador. Ver `process-keyring(7)`.

`KEY_SPEC_SESSION_KEYRING`

: Esto especifica el llavero específico de sesión del callador. `session-keyring(7)`.

`KEY_SPEC_USER_KEYRING`

: Esto especifica el callador `UID`- llavero específico. `user-keyring(7)`.

`KEY_SPEC_USER_SESSION_KEYRING`

: Esto especifica el callador `UID`- llave de sesión. `user-session-keyring(7)`.

`KEY_SPEC_REQKEY_AUTH_KEY` (desde Linux 2.6.16)

: Esto especifica la clave de autorización creada por `request_key(2)` y aprobada al proceso que se despertó para generar una clave. Esta clave está disponible sólo en un programa de estilo `request-key(8)` que fue aprobado una clave de autorización por el núcleo y deja de estar disponible una vez que se haya instantáneado la clave solicitada; véase `request_key(2)`.

`KEY_SPEC_REQUESTOR_KEYRING` (desde Linux 2.6.29)

: Esto especifica el ID clave para el llavero de destino `request_key(2)`. Este llavero está disponible sólo en un programa de estilo `request-key(8)` que fue aprobado una clave de autorización por el núcleo y deja de estar disponible una vez que la clave solicitada ha sido instantánea; véase `request_key(2)`.

El comportamiento si la clave especificada en `key` no existe depende del valor de `arg3`. Si `arg3` contiene un valor no cero, entonces —si es apropiado hacerlo (por ejemplo, al buscar al usuario, sesión de usuario o clave de sesión)— se crea una nueva clave y su ID clave real devuelto como resultado de la función. De lo contrario, la operación falla con el error `ENOKEY`.

Si se especifica un ID clave válido en `key`, y la clave existe, esta operación simplemente devuelve el ID clave. Si la clave no existe, la llamada falla con error `ENOKEY`.

El callador debe tener permiso `search` en un llavero para que se encuentre.

## Valor de retorno

En cuanto al éxito, la identificación de la llave solicitada.

En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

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

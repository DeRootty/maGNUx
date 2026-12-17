# KEYCTL_SETPERM(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/KEYCTL_SETPERM.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2016, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright 2016, Eugene Syromyatnikov <evgsyr@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/KEYCTL_SETPERM.2const`; SHA-256 `31c84de345bac7aff4e7a4b0a4b4b9e6a3f88b1d816e0ad6a3c0ff40c7b379cc`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 10; segmentos con conservación literal por fragmentos: 0.

## Nombre

`KEYCTL_SETPERM` - cambiar la máscara de permisos en una llave

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <linux/keyctl.h>  /* Definition of KEY* constants */
#include <sys/syscall.h>   /* Definition of SYS_* constants */
#include <unistd.h>
```

```
long syscall(SYS_keyctl, KEYCTL_SETPERM, key_serial_t key,
             key_perm_t perms);
```

## Descripción

Cambie los permisos de la clave con el ID proporcionado en el argumento `key` a los permisos proporcionados en el argumento `perms`.

Si el callador no tiene la capacidad `CAP_SYS_ADMIN`, puede cambiar permisos sólo para las teclas que posee. (Más precisamente: el sistema de archivos `UID` debe coincidir con el `UID` de la llave.)

La clave debe conceder permiso `setattr` al callador `regardless` de las capacidades del callador.

Los permisos en `perms` especifican máscaras de operaciones disponibles para cada una de las siguientes categorías de usuarios:

`possessor` (desde Linux 2.6.14)

: Este es el permiso otorgado a un proceso que posee la clave (ha adjuntado búsqueda a uno de los llaveros del proceso); véase `keyrings(7)`.

`user`

: Este es el permiso otorgado a un proceso cuyo sistema de archivos `UID` coincide con el `UID` de la clave.

`group`

: Este es el permiso otorgado a un proceso cuyo sistema de archivos `GID` o cualquiera de sus GIDs complementarios coincide con el `GID` de la clave.

`other`

: Este es el permiso otorgado a otros procesos que no coinciden con las categorías `user` y `group`.

Las categorías `user`, `group` y `other` son exclusivas: si un proceso coincide con la categoría `user`, no recibirá permisos otorgados en la categoría `group`; si un proceso coincide con la categoría `user` o `group`, entonces no recibirá permisos otorgados en la categoría `other`.

La categoría `possessor` otorga permisos que son acumulativos con las subvenciones de la categoría `user`, `group`, o `other`.

Cada máscara de permiso es de ocho bits de tamaño, con sólo seis bits actualmente utilizados. Los permisos disponibles son:

`view`

: Este permiso permite leer atributos de una clave.

: Este permiso es necesario para la operación `KEYCTL_DESCRIBE(2const)`.

Los bits de permiso para cada categoría son:

`KEY_POS_VIEW`

`KEY_USR_VIEW`

`KEY_GRP_VIEW`

`KEY_OTH_VIEW`

`read`

: Este permiso permite leer la carga útil de una llave.

: Este permiso es necesario para la operación `KEYCTL_READ(2const)`.

: Los bits de permiso para cada categoría son

`KEY_POS_READ`

`KEY_USR_READ`

`KEY_GRP_READ`

`KEY_OTH_READ`

`write`

: Este permiso permite actualizar o instantáneamente la carga útil de una llave. Para un llavero, permite que las teclas estén conectadas y no estén conectadas desde el llavero,

: Este permiso es necesario para las operaciones `KEYCTL_UPDATE(2const)`, `KEYCTL_REVOKE(2const)`, `KEYCTL_CLEAR(2const)`, `KEYCTL_LINK(2const)` y `KEYCTL_UNLINK(2const)`.

: Los bits de permiso para cada categoría son:

`KEY_POS_WRITE`

`KEY_USR_WRITE`

`KEY_GRP_WRITE`

`KEY_OTH_WRITE`

`search`

: Este permiso permite buscar llaveros y encontrar llaves. Las búsquedas pueden repetirse únicamente en llaveros anidados que tienen un conjunto de permiso `search`.

: Este permiso es necesario para las operaciones `KEYCTL_GET_KEYRING_ID(2const)`, `KEYCTL_JOIN_SESSION_KEYRING(2const)`, `KEYCTL_SEARCH(2const)` y `KEYCTL_INVALIDATE (2const)`.

: Los bits de permiso para cada categoría son:

`KEY_POS_SEARCH`

`KEY_USR_SEARCH`

`KEY_GRP_SEARCH`

`KEY_OTH_SEARCH`

`link`

: Este permiso permite que una llave o llavero esté vinculada.

: Este permiso es necesario para las operaciones `KEYCTL_LINK(2const)` y `KEYCTL_SESSION_TO_PARENT(2const)`.

: Los bits de permiso para cada categoría son:

`KEY_POS_LINK`

`KEY_USR_LINK`

`KEY_GRP_LINK`

`KEY_OTH_LINK`

`setattr` (desde Linux 2.6.15)

: Este permiso permite que se cambie una tecla `UID`, `GID` y permisos.

: Este permiso es necesario para las operaciones `KEYCTL_REVOKE(2const)`, `KEYCTL_CHOWN(2const)` y `KEYCTL_SETPERM (2const)`.

: Los bits de permiso para cada categoría son:

`KEY_POS_SETATTR`

`KEY_USR_SETATTR`

`KEY_GRP_SETATTR`

`KEY_OTH_SETATTR`

Como conveniencia, las siguientes macros se definen como máscaras para todos los bits de permiso en cada una de las categorías de usuarios:

`KEY_POS_ALL`

`KEY_USR_ALL`

`KEY_GRP_ALL`

`KEY_OTH_ALL`

## Valor de retorno

En caso de éxito, 0 es devuelto.

En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

## Errores

`EINVAL`

: `operation` fue `KEYCTL_SETPERM` y se especificó un bit de permiso inválido en `perms`.

## Versiones

En la biblioteca `libkeyutils` se proporciona un envoltorio: `keyctl_setperm(3)`.

## Estándares

Linux.

## Historia

Linux 2.6.10.

## Véase también

`keyctl(2)`, `keyctl_setperm(3)`

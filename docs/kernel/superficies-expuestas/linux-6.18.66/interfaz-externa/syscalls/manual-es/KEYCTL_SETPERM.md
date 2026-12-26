# KEYCTL_SETPERM(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/KEYCTL_SETPERM.2const) · [Fuentes](../fuentes-man-pages.md)

**Cotejo directo completo por asistente, 22-12-2026 (CD-20261222-109). Revisión semántica humana pendiente.** Traducción inicial automática del 17-12-2026; cotejada y rectificada frente al original roff, conservando los bloques literales. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original. [Registro del cotejo](auditoria-semantica/cotejo-directo-109.md).

Autoría: Copyright 2016, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright 2016, Eugene Syromyatnikov <evgsyr@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/KEYCTL_SETPERM.2const`; SHA-256 `31c84de345bac7aff4e7a4b0a4b4b9e6a3f88b1d816e0ad6a3c0ff40c7b379cc`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 10; segmentos con conservación literal por fragmentos: 0.

## Nombre

`KEYCTL_SETPERM` — cambiar la máscara de permisos de una clave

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

Cambia los permisos de la clave cuyo identificador se proporciona en el argumento `key` a los permisos proporcionados en el argumento `perms`.

Si el llamante no posee la capacidad `CAP_SYS_ADMIN`, solo puede cambiar los permisos de las claves de las que es propietario. (Más precisamente: el UID de sistema de archivos del llamante debe coincidir con el UID de la clave).

La clave debe conceder al llamante el permiso `setattr`, **independientemente** de las capacidades del llamante.

Los permisos de `perms` especifican máscaras de las operaciones disponibles para cada una de las siguientes categorías de usuarios:

`possessor` (desde Linux 2.6.14)

: Es el permiso concedido a un proceso que posee la clave (la tiene vinculada de forma que sea localizable mediante búsqueda en uno de los llaveros del proceso); véase `keyrings(7)`.

`user`

: Es el permiso concedido a un proceso cuyo UID de sistema de archivos coincide con el UID de la clave.

`group`

: Es el permiso concedido a un proceso cuyo GID de sistema de archivos o cualquiera de sus GID suplementarios coincide con el GID de la clave.

`other`

: Es el permiso concedido a otros procesos que no encajan en las categorías `user` y `group`.

Las categorías `user`, `group` y `other` son excluyentes: si un proceso encaja en la categoría `user`, no recibirá los permisos concedidos en la categoría `group`; si un proceso encaja en la categoría `user` o `group`, no recibirá los permisos concedidos en la categoría `other`.

La categoría `possessor` concede permisos que se acumulan con los concedidos por la categoría `user`, `group` u `other`.

Cada máscara de permisos tiene ocho bits, de los que actualmente solo se utilizan seis. Los permisos disponibles son:

`view`

: Este permiso permite leer los atributos de una clave.

: Es necesario para la operación `KEYCTL_DESCRIBE(2const)`.

Los bits de permiso para cada categoría son:

`KEY_POS_VIEW`

`KEY_USR_VIEW`

`KEY_GRP_VIEW`

`KEY_OTH_VIEW`

`read`

: Este permiso permite leer la carga útil de una clave.

: Es necesario para la operación `KEYCTL_READ(2const)`.

: Los bits de permiso para cada categoría son:

`KEY_POS_READ`

`KEY_USR_READ`

`KEY_GRP_READ`

`KEY_OTH_READ`

`write`

: Este permiso permite actualizar o instanciar la carga útil de una clave. En un llavero, permite enlazar claves al llavero y desenlazarlas de él.

: Es necesario para las operaciones `KEYCTL_UPDATE(2const)`, `KEYCTL_REVOKE(2const)`, `KEYCTL_CLEAR(2const)`, `KEYCTL_LINK(2const)` y `KEYCTL_UNLINK(2const)`.

: Los bits de permiso para cada categoría son:

`KEY_POS_WRITE`

`KEY_USR_WRITE`

`KEY_GRP_WRITE`

`KEY_OTH_WRITE`

`search`

: Este permiso permite realizar búsquedas en llaveros y encontrar claves. Las búsquedas solo pueden recorrer recursivamente llaveros anidados que tengan establecido el permiso `search`.

: Es necesario para las operaciones `KEYCTL_GET_KEYRING_ID(2const)`, `KEYCTL_JOIN_SESSION_KEYRING(2const)`, `KEYCTL_SEARCH(2const)` y `KEYCTL_INVALIDATE(2const)`.

: Los bits de permiso para cada categoría son:

`KEY_POS_SEARCH`

`KEY_USR_SEARCH`

`KEY_GRP_SEARCH`

`KEY_OTH_SEARCH`

`link`

: Este permiso permite establecer un enlace a una clave o llavero.

: Es necesario para las operaciones `KEYCTL_LINK(2const)` y `KEYCTL_SESSION_TO_PARENT(2const)`.

: Los bits de permiso para cada categoría son:

`KEY_POS_LINK`

`KEY_USR_LINK`

`KEY_GRP_LINK`

`KEY_OTH_LINK`

`setattr` (desde Linux 2.6.15)

: Este permiso permite modificar el UID, el GID y la máscara de permisos de una clave.

: Es necesario para las operaciones `KEYCTL_REVOKE(2const)`, `KEYCTL_CHOWN(2const)` y `KEYCTL_SETPERM(2const)`.

: Los bits de permiso para cada categoría son:

`KEY_POS_SETATTR`

`KEY_USR_SETATTR`

`KEY_GRP_SETATTR`

`KEY_OTH_SETATTR`

Por comodidad, se definen las siguientes macros como máscaras para todos los bits de permiso de cada una de las categorías de usuarios:

`KEY_POS_ALL`

`KEY_USR_ALL`

`KEY_GRP_ALL`

`KEY_OTH_ALL`

## Valor de retorno

En caso de éxito se devuelve 0.

En caso de error se devuelve -1 y se establece `errno` para indicar el error.

## Errores

`EINVAL`

: `operation` era `KEYCTL_SETPERM` y se especificó un bit de permiso no válido en `perms`.

## Versiones

En la biblioteca `libkeyutils` se proporciona un envoltorio: `keyctl_setperm(3)`.

## Estándares

Linux.

## Historia

Linux 2.6.10.

## Véase también

`keyctl(2)`, `keyctl_setperm(3)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->

# KEYCTL_GET_PERSISTENT(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/KEYCTL_GET_PERSISTENT.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2016, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright 2016, Eugene Syromyatnikov <evgsyr@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/KEYCTL_GET_PERSISTENT.2const`; SHA-256 `b3e2aa72b29ab0b4f1d92ab805e9cdcb9b2d17f7dd00e0317d571e1455dde159`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 10; segmentos con conservación literal por fragmentos: 0.

## Nombre

`KEYCTL_GET_PERSISTENT` - conseguir el llavero persistente para un usuario

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <linux/keyctl.h>  /* Definition of KEY* constants */
#include <sys/syscall.h>   /* Definition of SYS_* constants */
#include <unistd.h>
```

```
long syscall(SYS_keyctl, KEYCTL_GET_PERSISTENT, uid_t uid,
             key_serial_t keyring);
```

## Descripción

Obtener el llavero persistente (`persistent-keyring(7)`) para un usuario especificado y vincularlo a un llavero especificado.

El ID de usuario se especifica en `uid`. Si se especifica el valor -1, se utiliza el ID de usuario real del destinatario. El ID del llavero de destino se especifica en `keyring`.

El callador debe tener la capacidad `CAP_SETUID` en su espacio de nombres de usuario para buscar el llavero persistente para un ID de usuario que no coincida con el ID de usuario real o efectivo del callador.

Si la llamada tiene éxito, se añade un enlace a la llave persistente a la llavera cuyo ID se especificó en `keyring`.

El callador debe tener permiso `write` en el llavero.

El núcleo persistente será creado por el núcleo si aún no existe.

Cada vez que se realiza la operación `KEYCTL_GET_PERSISTENT`, el llavero persistente tendrá su reajuste de tiempo de expiración al valor en:

```
/proc/sys/kernel/keys/persistent_keyring_expiry
```

Si se llega el tiempo, se eliminará el llavero persistente y todo lo que se pins puede ser recogido basura.

Se agregaron llaveros persistentes en Linux 3.13.

## Valor de retorno

En cuanto al éxito, el ID de la llave persistente.

En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

## Errores

`EPERM`

: `uid` especificó un `UID` aparte del real o efectivo del hilo invocante `UID`, y el callador no tenía la capacidad `CAP_SETUID`.

## Versiones

En la biblioteca `libkeyutils` se proporciona un envoltorio: `keyctl_get_persistent(3)`.

## Estándares

Linux.

## Historia

Linux 3.13.

## Véase también

`keyctl(2)`, `keyctl_get_persistent(3)`

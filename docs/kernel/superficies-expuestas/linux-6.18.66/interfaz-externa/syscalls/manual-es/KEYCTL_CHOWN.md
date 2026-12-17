# KEYCTL_CHOWN(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/KEYCTL_CHOWN.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2016, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright 2016, Eugene Syromyatnikov <evgsyr@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/KEYCTL_CHOWN.2const`; SHA-256 `46e898b74022de96aa3596dc1e58e40df7ae02fe1cf1b0845507480b956714dc`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 9; segmentos con conservación literal por fragmentos: 0.

## Nombre

`KEYCTL_CHOWN` - cambiar la propiedad de una clave

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <linux/keyctl.h>  /* Definition of KEY* constants */
#include <sys/syscall.h>   /* Definition of SYS_* constants */
#include <unistd.h>
```

```
long syscall(SYS_keyctl, KEYCTL_CHOWN, key_serial_t key,
             uid_t uid, gid_t gid);
```

## Descripción

Cambie la propiedad (identidad de usuario y grupo) de una clave.

`key` contiene el ID clave. `uid` contiene el nuevo ID de usuario (o -1 en caso de que no se cambie el ID de usuario). `gid` contiene el nuevo ID de grupo (o -1 en caso de que no se cambie el ID de grupo).

La clave debe conceder el permiso de llamada `setattr`.

Para que el `UID` sea cambiado, o para que el `GID` sea cambiado a un grupo el callador no es miembro, el callador debe tener la capacidad `CAP_SYS_ADMIN` (ver `capabilities(7)`).

Si se va a cambiar el `UID`, el nuevo usuario debe tener cuota suficiente para aceptar la clave. La deducción de cuotas se eliminará del viejo usuario al nuevo usuario si se cambia el `UID`.

## Valor de retorno

En caso de éxito, 0 es devuelto.

En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

## Versiones

En la biblioteca `libkeyutils` se proporciona un envoltorio: `keyctl_chown(3)`.

## Estándares

Linux.

## Historia

Linux 2.6.10.

## Véase también

`keyctl(2)`, `keyctl_chown(3)`

# KEYCTL_CHOWN(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/KEYCTL_CHOWN.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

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

Cambia la propiedad (identificadores de usuario y de grupo) de una clave.

`key` contiene el identificador de la clave. `uid` contiene el nuevo ID de usuario (o -1 en caso de que no se cambie el ID de usuario). `gid` contiene el nuevo ID de grupo (o -1 en caso de que no se cambie el ID de grupo).

La clave debe conceder al llamante el permiso `setattr`.

Para cambiar el `UID`, o cambiar el `GID` a un grupo al que no pertenece el llamante, este debe disponer de la capacidad `CAP_SYS_ADMIN` (véase `capabilities(7)`).

Si se va a cambiar el `UID`, el nuevo usuario debe tener cuota suficiente para aceptar la clave. Si se cambia el `UID`, el cargo de cuota se transfiere del usuario anterior al nuevo usuario.

## Valor de retorno

En caso de éxito se devuelve 0.

En caso de error se devuelve -1 y se establece `errno` para indicar el error.

## Versiones

En la biblioteca `libkeyutils` se proporciona un envoltorio: `keyctl_chown(3)`.

## Estándares

Linux.

## Historia

Linux 2.6.10.

## Véase también

`keyctl(2)`, `keyctl_chown(3)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->

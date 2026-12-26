# KEYCTL_JOIN_SESSION_KEYRING(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/KEYCTL_JOIN_SESSION_KEYRING.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2016, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright 2016, Eugene Syromyatnikov <evgsyr@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/KEYCTL_JOIN_SESSION_KEYRING.2const`; SHA-256 `478014da1dcd15d91b77adb4abf422cacee093026afa0b206fb76e63e09b0e8d`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 9; segmentos con conservación literal por fragmentos: 0.

## Nombre

`KEYCTL_JOIN_SESSION_KEYRING` - reemplazar el llavero de sesión al que está suscrito el proceso por otro

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <linux/keyctl.h>  /* Definition of KEY* constants */
#include <sys/syscall.h>   /* Definition of SYS_* constants */
#include <unistd.h>
```

```
long syscall(SYS_keyctl, KEYCTL_JOIN_SESSION_KEYRING,
             char *_Nullable desc);
```

## Descripción

Sustituye el llavero de sesión del proceso por un nuevo llavero de sesión.

Si `desc` es `NULL`, se crea un llavero anónimo con la descripción "_ses" y el proceso se suscribe a él como llavero de sesión, desplazando al anterior.

De lo contrario, `desc` se interpreta como la descripción (nombre) de un llavero y:

- Si existe un llavero cuya descripción coincide, el proceso intenta suscribirse a él como llavero de sesión, si es posible; en caso contrario se devuelve un error. El invocante debe tener permiso `search` sobre el llavero para suscribirse.
- Si no existe un llavero con esa descripción, se crea uno con la descripción especificada y el proceso se suscribe a él como llavero de sesión.

## Valor de retorno

En caso de éxito se devuelve el identificador del llavero de sesión al que se ha suscrito.

En caso de error se devuelve -1 y se establece `errno` para indicar el error.

## Versiones

En la biblioteca `libkeyutils` se proporciona un envoltorio: `keyctl_join_session_keyring(3)`.

## Estándares

Linux.

## Historia

Linux 2.6.10.

## Véase también

`keyctl(2)`, `keyctl_join_session_keyring(3)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->

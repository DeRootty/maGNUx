# KEYCTL_JOIN_SESSION_KEYRING(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/KEYCTL_JOIN_SESSION_KEYRING.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2016, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright 2016, Eugene Syromyatnikov <evgsyr@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/KEYCTL_JOIN_SESSION_KEYRING.2const`; SHA-256 `478014da1dcd15d91b77adb4abf422cacee093026afa0b206fb76e63e09b0e8d`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 9; segmentos con conservación literal por fragmentos: 0.

## Nombre

`KEYCTL_JOIN_SESSION_KEYRING` - reemplazar la sesión clave de este proceso se suscribe con una nueva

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

Sustitúyase el período de sesiones que clave este proceso por un nuevo llavero de sesión.

Si `desc` es `NULL`, se crea un llavero anónimo con la descripción "_ses" y el proceso se suscribe a ese llavero como llavero de sesión, desplazando el llavero de sesión anterior.

De lo contrario, `desc` es tratado como la descripción (nombre) de un llavero, y el comportamiento es el siguiente:

•

: Si existe un llavero con una descripción coincidente, el proceso intentará suscribirse a ese llavero como su sesión clave si es posible; si eso no es posible, se devuelve un error. Para suscribirse al llavero, el callador debe tener permiso `search` en el llavero.

•

: Si no existe un llavero con una descripción que coincida, se crea un nuevo llavero con la descripción especificada, y el proceso se suscribe a ese llavero como llavero de sesión.

## Valor de retorno

En cuanto al éxito, el ID de la llave de sesión unida.

En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

## Versiones

En la biblioteca `libkeyutils` se proporciona un envoltorio: `keyctl_join_session_keyring(3)`.

## Estándares

Linux.

## Historia

Linux 2.6.10.

## Véase también

`keyctl(2)`, `keyctl_join_session_keyring(3)`

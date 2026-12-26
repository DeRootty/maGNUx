# KEYCTL_GET_PERSISTENT(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/KEYCTL_GET_PERSISTENT.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2016, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright 2016, Eugene Syromyatnikov <evgsyr@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/KEYCTL_GET_PERSISTENT.2const`; SHA-256 `b3e2aa72b29ab0b4f1d92ab805e9cdcb9b2d17f7dd00e0317d571e1455dde159`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 10; segmentos con conservación literal por fragmentos: 0.

## Nombre

`KEYCTL_GET_PERSISTENT` - obtener el llavero persistente de un usuario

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

El ID de usuario se especifica en `uid`. Si se especifica -1, se usa el identificador real de usuario del invocante. El ID del llavero de destino se especifica en `keyring`.

El invocante debe poseer la capacidad `CAP_SETUID` en su espacio de nombres de usuario para obtener el llavero persistente de un identificador de usuario que no coincida ni con su UID real ni con su UID efectivo.

Si la llamada tiene éxito, se añade al llavero identificado en `keyring` un enlace al llavero persistente.

El invocante debe tener permiso `write` sobre el llavero.

El kernel crea el llavero persistente si no existe todavía.

Cada vez que se ejecuta `KEYCTL_GET_PERSISTENT`, se restablece el plazo de caducidad del llavero persistente al valor que figura en:

```
/proc/sys/kernel/keys/persistent_keyring_expiry
```

Cuando vence el plazo, se elimina el llavero persistente y todos los objetos que mantiene referenciados pueden ser reclamados por el recolector de objetos sin uso.

Se agregaron llaveros persistentes en Linux 3.13.

## Valor de retorno

En caso de éxito se devuelve el identificador del llavero persistente.

En caso de error se devuelve -1 y se establece `errno` para indicar el error.

## Errores

`EPERM`

: `uid` especificó un UID distinto tanto del real como del efectivo del hilo invocante, y este carecía de la capacidad `CAP_SETUID`.

## Versiones

En la biblioteca `libkeyutils` se proporciona un envoltorio: `keyctl_get_persistent(3)`.

## Estándares

Linux.

## Historia

Linux 3.13.

## Véase también

`keyctl(2)`, `keyctl_get_persistent(3)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->

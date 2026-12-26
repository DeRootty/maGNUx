# KEYCTL_SESSION_TO_PARENT(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/KEYCTL_SESSION_TO_PARENT.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2016, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright 2016, Eugene Syromyatnikov <evgsyr@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/KEYCTL_SESSION_TO_PARENT.2const`; SHA-256 `a6737a50e11b5f54ec5be31fc451ede4d722c56e92aa9bbf7781fd3c8810cc8c`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 10; segmentos con conservación literal por fragmentos: 1.

## Nombre

`KEYCTL_SESSION_TO_PARENT` - establecer el llavero de sesión del proceso padre

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <linux/keyctl.h>  /* Definition of KEY* constants */
#include <sys/syscall.h>   /* Definition of SYS_* constants */
#include <unistd.h>
```

```
long syscall(SYS_keyctl, KEYCTL_SESSION_TO_PARENT);
```

## Descripción

Sustituye el llavero de sesión al que está suscrito el padre del proceso invocante por el llavero de sesión del proceso invocante.

El llavero se sustituirá en el proceso padre la próxima vez que este pase del espacio del kernel al espacio de usuario.

El llavero debe existir y conceder al invocante permiso `link`. El proceso padre debe tener un solo hilo, la misma titularidad efectiva que el proceso invocante, y no debe ser set-user-ID ni set-group-ID. Tanto el UID del llavero de sesión existente del padre (si lo tiene) como el UID del llavero de sesión del invocante deben coincidir con el UID efectivo del invocante.

Que la operación afecte al proceso padre permite, por ejemplo, que un intérprete de órdenes inicie un proceso hijo que use esta operación para cambiar el llavero de sesión del intérprete. (Es lo que hace la orden `new_session` de `keyctl(1)`).

## Valor de retorno

En caso de éxito se devuelve 0.

En caso de error se devuelve -1 y se establece `errno` para indicar el error.

## Errores

`EPERM`

: No todos los UID (GID) del proceso padre coinciden con el UID (GID) efectivo del proceso invocante.

`EPERM`

: El UID del llavero de sesión existente del padre o el UID del llavero de sesión del invocante no coincide con el UID efectivo del invocante.

`EPERM`

: El proceso padre no tiene un solo hilo.

`EPERM`

: El proceso padre es `init(1)` o un hilo de núcleo.

## Versiones

En la biblioteca `libkeyutils` se proporciona un envoltorio: `keyctl_session_to_parent(3)`.

## Estándares

Linux.

## Historia

Linux 2.6.32.

## Véase también

`keyctl(2)`, `keyctl_session_to_parent(3)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->

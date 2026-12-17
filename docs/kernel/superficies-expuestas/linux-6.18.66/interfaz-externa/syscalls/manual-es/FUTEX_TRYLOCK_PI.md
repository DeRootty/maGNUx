# FUTEX_TRYLOCK_PI(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/FUTEX_TRYLOCK_PI.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright, the authors of the Linux man-pages project. Licencia original: Permiso literal FREELY_REDISTRIBUTABLE (original adjunto: modificación y redistribución libres; sin SPDX declarado).

Fuente exacta: `man/man2const/FUTEX_TRYLOCK_PI.2const`; SHA-256 `0dd10ae709fed54c2c8fdc7e26271acd634240b0e598389f549e084913018549`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 9; segmentos con conservación literal por fragmentos: 0.

## Nombre

`FUTEX_TRYLOCK_PI` - tratar de bloquear una herencia prioritaria futex

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <linux/futex.h>  /* Definition of FUTEX_* constants */
#include <sys/syscall.h>  /* Definition of SYS_* constants */
#include <unistd.h>
```

```
long syscall(SYS_futex, uint32_t *uaddr, FUTEX_TRYLOCK_PI);
```

## Descripción

Esta operación intenta adquirir la bloqueo en `uaddr`. Se invoca cuando una adquisición atómica de espacio-usuario no tuvo éxito porque la palabra futex no era 0.

Debido a que el núcleo tiene acceso a más información estatal que el espacio de usuario, la adquisición de la bloqueo podría tener éxito si se realiza por el núcleo en casos en que la palabra futex (es decir, la información estatal accesible al espacio de uso) contiene estado de estancamiento (`FUTEX_WAITERS` y/o `FUTEX_OWNER_DIED`). Esto puede ocurrir cuando el propietario de la futex murió. El espacio de usuario no puede manejar esta condición de manera libre de raza, pero el kernel puede fijar la futex

## Valor de retorno

En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

En caso de éxito, `FUTEX_TRYLOCK_PI` Returns 0 si el futex fue bloqueado con éxito.

## Errores

Vea `futex(2)`.

`EAGAIN`

: El ID de hilo futex propietario de `uaddr` está a punto de salir, pero aún no ha manejado la limpieza del estado interno. Inténtalo de nuevo.

`EDEADLK`

: La palabra futex en `uaddr` ya está bloqueada por el callador.

`EINVAL`

: El núcleo detectó una incoherencia entre el estado usuario-espacio a `uaddr` y el estado del núcleo. Esto indica la corrupción del estado o que el núcleo encontró un camarero en `uaddr` que está esperando a través de `FUTEX_WAIT(2const)` o `FUTEX_WAIT_BITSET(2const)`.

`ENOMEM`

: El núcleo no pudo asignar la memoria para mantener la información del estado.

`ENOSYS`

: Un cheque de tiempo de ejecución determinó que la operación no está disponible. Las operaciones PI-futex no se implementan en todas las arquitecturas y no se apoyan en algunas variantes `CPU`.

`EPERM`

: No se permite que el callador se adjunte a futex a `uaddr`. (Esto puede ser causado por una corrupción estatal en el espacio de usuario.)

`ESRCH`

: El ID de hilo en la palabra futex en `uaddr` no existe.

## Estándares

Linux.

## Historia

Linux 2.6.18.

## Véase también

`futex(2)`

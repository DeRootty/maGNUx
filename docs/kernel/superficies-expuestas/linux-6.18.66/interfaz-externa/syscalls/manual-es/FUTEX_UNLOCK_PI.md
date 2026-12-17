# FUTEX_UNLOCK_PI(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/FUTEX_UNLOCK_PI.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright, the authors of the Linux man-pages project. Licencia original: Permiso literal FREELY_REDISTRIBUTABLE (original adjunto: modificación y redistribución libres; sin SPDX declarado).

Fuente exacta: `man/man2const/FUTEX_UNLOCK_PI.2const`; SHA-256 `d8600375f0b0ee8b1fd76af842dfdc3ff260b5de7b66eb0c13dfb4f3799bd971`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 9; segmentos con conservación literal por fragmentos: 0.

## Nombre

`FUTEX_UNLOCK_PI` - desbloquear una prioridad-herencia futex

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <linux/futex.h>  /* Definition of FUTEX_* constants */
#include <sys/syscall.h>  /* Definition of SYS_* constants */
#include <unistd.h>
```

```
long syscall(SYS_futex, uint32_t *uaddr, FUTEX_UNLOCK_PI);
```

## Descripción

Esta operación despierta al camarero de máxima prioridad que está esperando en `FUTEX_LOCK_PI(2const)` o `FUTEX_LOCK_PI2(2const)` en la dirección futex proporcionada por el argumento `uaddr`.

Esto se llama cuando el valor de usuario-espacio en `uaddr` no puede ser cambiado atómico desde un `TID` (del propietario) a 0.

## Valor de retorno

En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

En caso de éxito, `FUTEX_UNLOCK_PI` regresa 0 si el futex fue desbloqueado con éxito.

## Errores

Vea `futex(2)`.

`EINVAL`

: El núcleo detectó una incoherencia entre el estado usuario-espacio a `uaddr` y el estado del núcleo. Esto indica la corrupción del estado o que el núcleo encontró un camarero en `uaddr` que está esperando a través de `FUTEX_WAIT(2const)` o `FUTEX_WAIT_BITSET(2const)`.

`ENOSYS`

: Un cheque de tiempo de ejecución determinó que la operación no está disponible. Las operaciones PI-futex no se implementan en todas las arquitecturas y no se apoyan en algunas variantes `CPU`.

`EPERM`

: El callador no posee la bloqueo representada por la palabra futex.

## Estándares

Linux.

## Historia

Linux 2.6.18.

## Véase también

`futex(2)`

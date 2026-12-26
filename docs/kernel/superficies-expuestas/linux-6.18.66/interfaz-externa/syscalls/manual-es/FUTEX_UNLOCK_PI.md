# FUTEX_UNLOCK_PI(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/FUTEX_UNLOCK_PI.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright, the authors of the Linux man-pages project. Licencia original: Permiso literal FREELY_REDISTRIBUTABLE (original adjunto: modificación y redistribución libres; sin SPDX declarado).

Fuente exacta: `man/man2const/FUTEX_UNLOCK_PI.2const`; SHA-256 `d8600375f0b0ee8b1fd76af842dfdc3ff260b5de7b66eb0c13dfb4f3799bd971`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 9; segmentos con conservación literal por fragmentos: 0.

## Nombre

`FUTEX_UNLOCK_PI` - desbloquear un futex con herencia de prioridad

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

Esta operación despierta al hilo en espera de mayor prioridad que está bloqueado en `FUTEX_LOCK_PI(2const)` o `FUTEX_LOCK_PI2(2const)` sobre la dirección de futex proporcionada por `uaddr`.

Se invoca cuando el valor del espacio de usuario en `uaddr` no puede cambiarse atómicamente de un `TID` (el del propietario) a 0.

## Valor de retorno

En caso de error se devuelve -1 y se establece `errno` para indicar el error.

En caso de éxito, `FUTEX_UNLOCK_PI` devuelve 0 si se ha desbloqueado el futex.

## Errores

Véase `futex(2)`.

`EINVAL`

: El kernel detectó una incoherencia entre el estado del espacio de usuario en `uaddr` y el estado del kernel. Esto indica corrupción del estado o que el kernel encontró en `uaddr` un hilo en espera mediante `FUTEX_WAIT(2const)` o `FUTEX_WAIT_BITSET(2const)`.

`ENOSYS`

: Una comprobación en tiempo de ejecución determinó que la operación no está disponible. Las operaciones de futex con herencia de prioridad no se implementan en todas las arquitecturas y no se admiten en algunas variantes de CPU.

`EPERM`

: El invocante no es propietario del bloqueo representado por la palabra futex.

## Estándares

Linux.

## Historia

Linux 2.6.18.

## Véase también

`futex(2)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->

# FUTEX_TRYLOCK_PI(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/FUTEX_TRYLOCK_PI.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright, the authors of the Linux man-pages project. Licencia original: Permiso literal FREELY_REDISTRIBUTABLE (original adjunto: modificación y redistribución libres; sin SPDX declarado).

Fuente exacta: `man/man2const/FUTEX_TRYLOCK_PI.2const`; SHA-256 `0dd10ae709fed54c2c8fdc7e26271acd634240b0e598389f549e084913018549`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 9; segmentos con conservación literal por fragmentos: 0.

## Nombre

`FUTEX_TRYLOCK_PI` - intentar adquirir un futex con herencia de prioridad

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

Intenta adquirir el bloqueo situado en `uaddr`. Se invoca cuando falló la adquisición atómica en espacio de usuario porque la palabra futex no era 0.

Como el kernel puede acceder a más información de estado que el espacio de usuario, la adquisición del bloqueo puede tener éxito en el kernel cuando la palabra futex (estado accesible desde espacio de usuario) contiene información de estado obsoleta (`FUTEX_WAITERS` y/o `FUTEX_OWNER_DIED`). Puede ocurrir si ha terminado el propietario del futex. El espacio de usuario no puede resolverlo sin condiciones de carrera, pero el kernel puede corregirlo y adquirir el futex.

## Valor de retorno

En caso de error se devuelve -1 y se establece `errno` para indicar el error.

En caso de éxito, `FUTEX_TRYLOCK_PI` devuelve 0 si logró adquirir el futex.

## Errores

Vea `futex(2)`.

`EAGAIN`

: El hilo propietario del futex de `uaddr` está a punto de terminar pero aún no ha limpiado su estado interno. Reinténtese.

`EDEADLK`

: La palabra futex en `uaddr` ya está bloqueada por el invocante.

`EINVAL`

: El kernel detectó una incoherencia entre el estado del espacio de usuario en `uaddr` y su propio estado. Indica corrupción del estado o que encontró un hilo en espera en `uaddr` mediante `FUTEX_WAIT(2const)` o `FUTEX_WAIT_BITSET(2const)`.

`ENOMEM`

: El núcleo no pudo asignar la memoria para mantener la información del estado.

`ENOSYS`

: Una comprobación en tiempo de ejecución determinó que la operación no está disponible. Las operaciones de futex con PI no están implementadas en todas las arquitecturas y no se admiten en algunas variantes de CPU.

`EPERM`

: No se permite al invocante asociarse al futex de `uaddr`. (Puede deberse a una corrupción del estado en espacio de usuario).

`ESRCH`

: El ID de hilo en la palabra futex en `uaddr` no existe.

## Estándares

Linux.

## Historia

Linux 2.6.18.

## Véase también

`futex(2)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->

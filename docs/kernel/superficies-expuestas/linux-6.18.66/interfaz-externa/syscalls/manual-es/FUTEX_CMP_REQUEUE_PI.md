# FUTEX_CMP_REQUEUE_PI(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/FUTEX_CMP_REQUEUE_PI.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright, the authors of the Linux man-pages project. Licencia original: Permiso literal FREELY_REDISTRIBUTABLE (original adjunto: modificación y redistribución libres; sin SPDX declarado).

Fuente exacta: `man/man2const/FUTEX_CMP_REQUEUE_PI.2const`; SHA-256 `a865bca3ce021301c26533d7d5e57bcd5f64df18714f95f9824cef214358e5cf`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 9; segmentos con conservación literal por fragmentos: 0.

## Nombre

`FUTEX_CMP_REQUEUE_PI` - comparar una prioridad-herencia futex, despertar un camarero, y recuuenar a otros

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <linux/futex.h>  /* Definition of FUTEX_* constants */
#include <sys/syscall.h>  /* Definition of SYS_* constants */
#include <unistd.h>
```

```
long syscall(SYS_futex, uint32_t *uaddr, FUTEX_CMP_REQUEUE_PI, 1,
             uint32_t val2, uint32_t *uaddr2,
             uint32_t val3);
```

## Descripción

Esta operación es una variante de PI-aware de `FUTEX_CMP_REQUEUE(2const)`. Requeues camareros que se bloquean vía `FUTEX_WAIT_REQUEUE_PI(2const)` en `uaddr` desde una fuente no-PI futex (`uaddr`) a un objetivo de PI futex (`uaddr2`).

A diferencia de `FUTEX_CMP_REQUEUE(2const)`, esta operación despierta un máximo de 1 camarero que está esperando en el futex `uaddr` (ya que el punto principal es evitar un rebaño de truenos).Los camareros restantes son eliminados de la cola de espera de la fuente futex a `uaddr` y añadido a la cola de espera del objetivo futex a `uaddr2`.

Los argumentos `val2` y `val3` sirven los mismos propósitos que para `FUTEX_CMP_REQUEUE(2const)`.

## Valor de retorno

En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

En caso de éxito, `FUTEX_CMP_REQUEUE_PI` Devuelve el número total de camareros que fueron despertados o recueued a la futex para la palabra futex a `uaddr2`. Si este valor es mayor que 1, entonces la diferencia es el número de camareros recueued a la futex para la palabra futex a `uaddr2`.

## Errores

Vea `futex(2)`.

`EAGAIN`

: El valor apuntado por `uaddr` no es igual al valor esperado `val3`.

`EAGAIN`

: El ID de hilo futex propietario de `uaddr2` está a punto de salir, pero aún no ha manejado la limpieza del estado interno. Inténtalo de nuevo.

`EDEADLK`

: La palabra futex en `uaddr` ya está bloqueada por el callador.

`EDEADLK`

: Mientras recuueba un camarero a la PI futex para la palabra futex en `uaddr2`, el núcleo detectó un punto muerto.

`EFAULT`

: `uaddr2` no apuntaba a una dirección de usuario-espacio válida.

`EINVAL`

: `uaddr2` no apunta a un objeto válido, es decir, la dirección no es de cuatro bytes.

`EINVAL`

: `uaddr` iguala `uaddr2` (es decir, se intentó requeuer a la misma futex).

`EINVAL`

: El núcleo detectó una incoherencia entre el estado usuario-espacio a `uaddr2` y el estado del núcleo; es decir, el núcleo detectó un camarero que espera a través de `FUTEX_WAIT(2const)` o `FUTEX_WAIT_BITSET(2const)` en `uaddr2`.

`EINVAL`

: El núcleo detectó una incoherencia entre el estado usuario-espacio a `uaddr` y el estado del núcleo; es decir, el núcleo detectó un camarero que espera a través de `FUTEX_WAIT(2const)` o `FUTEX_WAIT_BITSET(2const)` en `uaddr`.

`EINVAL`

: El núcleo detectó una incoherencia entre el estado usuario-espacio a `uaddr` y el estado del núcleo; es decir, el núcleo detectó un camarero que espera a `uaddr` vía `FUTEX_LOCK_PI(2const)` o `FUTEX_LOCK_PI2(2const)` (en lugar de `FUTEX_WAIT_REQUEUE_PI`).

`EINVAL`

: Se intentó requeue un camarero a una futex aparte de la especificada por la llamada `FUTEX_WAIT_REQUEUE_PI` para ese camarero.

`EINVAL`

: El cuarto argumento no es 1.

`ENOMEM`

: El núcleo no pudo asignar la memoria para mantener la información del estado.

`ENOSYS`

: Un cheque de tiempo de ejecución determinó que la operación no está disponible. Las operaciones PI-futex no se implementan en todas las arquitecturas y no se apoyan en algunas variantes `CPU`.

`EPERM`

: No se permite que el callador se adjunte a futex a `uaddr2`. (Esto puede ser causado por una corrupción estatal en el espacio de usuario.)

`ESRCH`

: El ID de hilo en la palabra futex en `uaddr` no existe.

`ESRCH`

: El ID de hilo en la palabra futex en `uaddr2` no existe.

## Estándares

Linux.

## Historia

Linux 2.6.31.

## Véase también

`futex(2)`

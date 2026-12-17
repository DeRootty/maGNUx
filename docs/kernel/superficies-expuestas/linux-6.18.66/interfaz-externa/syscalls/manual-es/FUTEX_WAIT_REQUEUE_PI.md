# FUTEX_WAIT_REQUEUE_PI(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/FUTEX_WAIT_REQUEUE_PI.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright, the authors of the Linux man-pages project. Licencia original: Permiso literal FREELY_REDISTRIBUTABLE (original adjunto: modificación y redistribución libres; sin SPDX declarado).

Fuente exacta: `man/man2const/FUTEX_WAIT_REQUEUE_PI.2const`; SHA-256 `b5fa4c7718a681c2360ac75232a87ed29caaab84aa8fe0a030e696f87941df70`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 9; segmentos con conservación literal por fragmentos: 0.

## Nombre

`FUTEX_WAIT_REQUEUE_PI` - esperar a un no-PI futex, y potencialmente ser requeued a un PI futex

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <linux/futex.h>  /* Definition of FUTEX_* constants */
#include <sys/syscall.h>  /* Definition of SYS_* constants */
#include <unistd.h>
```

```
long syscall(SYS_futex, uint32_t *uaddr, FUTEX_WAIT_REQUEUE_PI,
             uint32_t val,
             const struct timespec *timeout,
             uint32_t *uaddr2);
```

## Descripción

Espere a que no-PI futex a `uaddr` y potencialmente se recueued (a través de una operación `FUTEX_CMP_REQUEUE_PI(2const)` en otra tarea) a un PI futex a `uaddr2`. La operación de espera en `uaddr` es la misma que para `FUTEX_WAIT(2const)`.

El camarero puede ser eliminado de la espera en `uaddr` sin requeuear en `uaddr2` vía una operación `FUTEX_WAKE(2const)` en otra tarea. En este caso, la operación `FUTEX_WAIT_REQUEUE_PI` falla con el error `EAGAIN`.

Si `timeout` no es `NULL`, la estructura apunta a especificar un tiempo absoluto para la operación de espera. Si `timeout` es `NULL`, la operación puede bloquear indefinidamente.

## Valor de retorno

En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

En caso de éxito, `FUTEX_WAIT_REQUEUE_PI` vuelve 0 si el callador fue reelaborado con éxito a la futex para la palabra futex a `uaddr2`.

## Errores

Vea `futex(2)`.

`EAGAIN` o `EWOULDBLOCK`

: El valor apuntado por `uaddr` no era igual al valor esperado `val` en el momento de la llamada.

`EFAULT`

: `uaddr2` o `timeout` no apuntaron a una dirección de usuario-espacio válida.

`EINVAL`

: El argumento `timeout` suministrado fue inválido (`tv_sec` era menos de cero, o `tv_nsec` no era menos que 1,000,000,000).

`EINVAL`

: `uaddr2` no apunta a un objeto válido, es decir, la dirección no es de cuatro bytes.

`ENOSYS`

: Un cheque de tiempo de ejecución determinó que la operación no está disponible. Las operaciones PI-futex no se implementan en todas las arquitecturas y no se apoyan en algunas variantes `CPU`.

`ETIMEDOUT`

: El tiempo de salida caducó antes de que la operación se completara.

## Estándares

Linux.

## Historia

Linux 2.6.31.

## Véase también

`futex(2)`

# FUTEX_WAIT_REQUEUE_PI(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/FUTEX_WAIT_REQUEUE_PI.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright, the authors of the Linux man-pages project. Licencia original: Permiso literal FREELY_REDISTRIBUTABLE (original adjunto: modificación y redistribución libres; sin SPDX declarado).

Fuente exacta: `man/man2const/FUTEX_WAIT_REQUEUE_PI.2const`; SHA-256 `b5fa4c7718a681c2360ac75232a87ed29caaab84aa8fe0a030e696f87941df70`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 9; segmentos con conservación literal por fragmentos: 0.

## Nombre

`FUTEX_WAIT_REQUEUE_PI` - esperar en un futex sin herencia de prioridad (PI) y, posiblemente, ser encolado de nuevo en un futex con PI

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

Espera en el futex sin PI situado en `uaddr`, con la posibilidad de ser encolado de nuevo (mediante una operación `FUTEX_CMP_REQUEUE_PI(2const)` en otra tarea) en el futex con PI situado en `uaddr2`. La espera en `uaddr` es igual que en `FUTEX_WAIT(2const)`.

El hilo en espera puede retirarse de la cola de `uaddr` sin encolarse de nuevo en `uaddr2` mediante `FUTEX_WAKE(2const)` en otra tarea. En este caso, la operación `FUTEX_WAIT_REQUEUE_PI` falla con el error `EAGAIN`.

Si `timeout` no es `NULL`, la estructura a la que apunta especifica el plazo absoluto de la espera. Si `timeout` es `NULL`, la operación puede bloquear indefinidamente.

## Valor de retorno

En caso de error se devuelve -1 y se establece `errno` para indicar el error.

En caso de éxito, `FUTEX_WAIT_REQUEUE_PI` devuelve 0 si el invocante fue trasladado correctamente a la cola de espera del futex correspondiente a la palabra situada en `uaddr2`.

## Errores

Vea `futex(2)`.

`EAGAIN` o `EWOULDBLOCK`

: El valor apuntado por `uaddr` no era igual al valor esperado `val` en el momento de la llamada.

`EFAULT`

: `uaddr2` o `timeout` no apuntaron a una dirección válida del espacio de usuario.

`EINVAL`

: El argumento `timeout` suministrado no era válido (`tv_sec` era menor que cero, o `tv_nsec` no era menor que 1 000 000 000).

`EINVAL`

: `uaddr2` no apunta a un objeto válido, es decir, la dirección no está alineada a cuatro bytes.

`ENOSYS`

: Una comprobación en tiempo de ejecución determinó que la operación no está disponible. Las operaciones de futex con PI no están implementadas en todas las arquitecturas y no se admiten en algunas variantes de CPU.

`ETIMEDOUT`

: El plazo venció antes de que la operación se completara.

## Estándares

Linux.

## Historia

Linux 2.6.31.

## Véase también

`futex(2)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->

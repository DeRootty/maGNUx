# FUTEX_CMP_REQUEUE_PI(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/FUTEX_CMP_REQUEUE_PI.2const) · [Fuentes](../fuentes-man-pages.md)

**Cotejo directo por el asistente el 18-12-2026.** Traducción automática inicial del 17-12-2026. [Informe del lote](auditoria-semantica/cotejo-directo-032.md). Quedan pendientes la revisión humana y la validación en Linux 6.18.66. Pueden persistir errores. Para decisiones de autorización o ABI debe consultarse el original.

Autoría: Copyright, the authors of the Linux man-pages project. Licencia original: Permiso literal FREELY_REDISTRIBUTABLE (original adjunto: modificación y redistribución libres; sin SPDX declarado).

Fuente exacta: `man/man2const/FUTEX_CMP_REQUEUE_PI.2const`; SHA-256 `a865bca3ce021301c26533d7d5e57bcd5f64df18714f95f9824cef214358e5cf`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 9; segmentos con conservación literal por fragmentos: 0.

## Nombre

`FUTEX_CMP_REQUEUE_PI` — comparar el valor de un futex, despertar a un hilo y trasladar otros a un futex con herencia de prioridad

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

Esta variante de `FUTEX_CMP_REQUEUE(2const)` tiene en cuenta la herencia de prioridad (PI). Traslada los hilos bloqueados mediante `FUTEX_WAIT_REQUEUE_PI(2const)` en `uaddr` desde un futex de origen sin PI (`uaddr`) a un futex de destino con PI (`uaddr2`).

A diferencia de `FUTEX_CMP_REQUEUE(2const)`, esta operación despierta como máximo a un hilo de los que esperan en el futex de `uaddr`. El objetivo es evitar que muchos hilos se despierten a la vez y compitan por el mismo recurso. Los demás salen de la cola de espera del futex de origen en `uaddr` y pasan a la del futex de destino en `uaddr2`.

Los argumentos `val2` y `val3` cumplen las mismas funciones que en `FUTEX_CMP_REQUEUE(2const)`.

## Valor de retorno

En caso de error se devuelve -1 y se establece `errno` para indicar el error.

En caso de éxito, `FUTEX_CMP_REQUEUE_PI` devuelve el número total de hilos despertados o trasladados a la cola del futex de `uaddr2`. Si el resultado es mayor que 1, al restarle 1 se obtiene el número de hilos trasladados a esa cola.

## Errores

Véase `futex(2)`.

- `EAGAIN`. El valor al que apunta `uaddr` difiere del valor esperado `val3`.
- `EAGAIN`. El hilo propietario del futex de `uaddr2` está a punto de terminar y aún no ha limpiado su estado interno. Debe repetirse el intento.
- `EDEADLK`. El hilo que llama ya posee el bloqueo del futex de `uaddr`.
- `EDEADLK`. El núcleo detectó un interbloqueo al trasladar un hilo a la cola del futex con PI de `uaddr2`.
- `EFAULT`. `uaddr2` no apuntaba a una dirección válida del espacio de usuario.
- `EINVAL`. `uaddr2` no apunta a un objeto válido porque la dirección no está alineada a un múltiplo de cuatro bytes.
- `EINVAL`. `uaddr` y `uaddr2` son iguales. Se intentó trasladar un hilo a la cola del mismo futex.
- `EINVAL`. El estado en el espacio de usuario en `uaddr2` es incompatible con el estado del núcleo. El núcleo detectó un hilo que espera en `uaddr2` mediante `FUTEX_WAIT(2const)` o `FUTEX_WAIT_BITSET(2const)`.
- `EINVAL`. El estado en el espacio de usuario en `uaddr` es incompatible con el estado del núcleo. El núcleo detectó un hilo que espera en `uaddr` mediante `FUTEX_WAIT(2const)` o `FUTEX_WAIT_BITSET(2const)`.
- `EINVAL`. El núcleo detectó una incoherencia con el estado del espacio de usuario en `uaddr`. Un hilo espera allí mediante `FUTEX_LOCK_PI(2const)` o `FUTEX_LOCK_PI2(2const)` en lugar de `FUTEX_WAIT_REQUEUE_PI`.
- `EINVAL`. Se intentó trasladar un hilo a un futex distinto del indicado en su llamada correspondiente a `FUTEX_WAIT_REQUEUE_PI`.
- `EINVAL`. El cuarto argumento de `syscall()` es distinto de 1.
- `ENOMEM`. El núcleo no pudo reservar memoria para la información de estado.
- `ENOSYS`. Una comprobación en tiempo de ejecución determinó que la operación no está disponible. Las operaciones de futex con PI no están implementadas en todas las arquitecturas y algunas variantes de CPU no las admiten.
- `EPERM`. El hilo que llama no tiene permiso para asociarse al futex de `uaddr2`. Puede deberse a que el estado en el espacio de usuario esté dañado.
- `ESRCH`. No existe el hilo cuyo identificador figura en la palabra del futex de `uaddr`.
- `ESRCH`. No existe el hilo cuyo identificador figura en la palabra del futex de `uaddr2`.

## Estándares

Linux.

## Historia

Linux 2.6.31.

## Véase también

`futex(2)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->

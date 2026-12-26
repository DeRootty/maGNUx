# FUTEX_CMP_REQUEUE(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/FUTEX_CMP_REQUEUE.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright, the authors of the Linux man-pages project. Licencia original: Permiso literal FREELY_REDISTRIBUTABLE (original adjunto: modificación y redistribución libres; sin SPDX declarado).

Fuente exacta: `man/man2const/FUTEX_CMP_REQUEUE.2const`; SHA-256 `cf6b57f957be2b5aa75cfc2bb8fb7b6fd9124f0dbd095dd227aabe90058fc3b8`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 9; segmentos con conservación literal por fragmentos: 1.

## Nombre

`FUTEX_CMP_REQUEUE` - comparar un futex, despertar a algunos hilos en espera y volver a encolar a otros

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <linux/futex.h>  /* Definition of FUTEX_* constants */
#include <sys/syscall.h>  /* Definition of SYS_* constants */
#include <unistd.h>
```

```
long syscall(SYS_futex, uint32_t *uaddr, FUTEX_CMP_REQUEUE,
             uint32_t val, uint32_t val2, uint32_t *uaddr2,
             uint32_t val3);
```

## Descripción

Comprueba primero si la ubicación `uaddr` aún contiene `val3`. Si no coincide, falla con `EAGAIN`. De lo contrario, despierta como máximo a `val` hilos que esperan en el futex de `uaddr`. Si hay más de `val` hilos, los restantes se retiran de la cola de espera del futex de origen (`uaddr`) y se añaden a la cola del futex de destino (`uaddr2`). El argumento `val2` establece el límite superior de hilos que se trasladan a la cola de `uaddr2`.

La carga desde `uaddr` es un acceso atómico a memoria (mediante las instrucciones de máquina atómicas de la arquitectura correspondiente). Esta carga, la comparación con `val3` y el traslado de los hilos a la otra cola se realizan de forma atómica y con orden total respecto a las demás operaciones sobre la misma palabra futex.

Los valores habituales de `val` son 0 o 1. (Especificar `INT_MAX` para `val` no resulta útil, porque haría que `FUTEX_CMP_REQUEUE` fuese equivalente a `FUTEX_WAKE(2const)`). El límite indicado por `val2` suele ser 1 o `INT_MAX`. (Indicar 0 en `val2` tampoco resulta útil por la misma equivalencia).

La operación `FUTEX_CMP_REQUEUE` se agregó como un reemplazo para el anterior `FUTEX_REQUEUE(2const)`. La diferencia es que la comprobación del valor de `uaddr` permite asegurar que el traslado a otra cola solo ocurra bajo determinadas condiciones, evitando así condiciones de carrera en ciertos casos de uso.

Tanto `FUTEX_REQUEUE(2const)` como `FUTEX_CMP_REQUEUE` permiten evitar el despertar masivo de hilos (problema de la estampida, thundering herd) que podría producirse con `FUTEX_WAKE(2const)` cuando todos los hilos despertados necesitan adquirir otro futex. Considérese este escenario, donde varios hilos esperan en B, una cola de espera implementada mediante un futex:

```
lock(A)
while (!check_value(V)) {

    unlock(A);

    block_on(B);

    lock(A);
};
unlock(A);
```

Si el hilo que despierta a los demás utilizara `FUTEX_WAKE(2const)`, se despertarían todos los hilos que esperan en B y todos intentarían adquirir el bloqueo A. Despertarlos así sería inútil porque todos salvo uno volverían a bloquearse inmediatamente al intentar adquirir A. En cambio, una operación de traslado a otra cola despierta a un único hilo y traslada a los demás a la cola del bloqueo A. Cuando el hilo despertado libera A, puede continuar el siguiente.

## Valor de retorno

En caso de error se devuelve -1 y se establece `errno` para indicar el error.

En caso de éxito, `FUTEX_CMP_REQUEUE` devuelve el total de hilos despertados o trasladados a la cola del futex correspondiente a la palabra de `uaddr2`. Si es mayor que `val`, la diferencia es el número de hilos trasladados a la cola del futex de `uaddr2`.

## Errores

Vea `futex(2)`.

`EAGAIN`

: El valor apuntado por `uaddr` no es igual al valor esperado `val3`.

`EFAULT`

: `uaddr2` no apuntaba a una dirección válida del espacio de usuario.

`EINVAL`

: `uaddr2` no apunta a un objeto válido, es decir, la dirección no está alineada a cuatro bytes.

`EINVAL`

: El kernel detectó una incoherencia entre el estado del espacio de usuario en `uaddr` y el estado del kernel; concretamente, detectó un hilo que espera en `uaddr` mediante `FUTEX_LOCK_PI(2const)` o `FUTEX_LOCK_PI2(2const)`.

## Estándares

Linux.

## Historia

Linux 2.6.7.

## Véase también

`futex(2)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->

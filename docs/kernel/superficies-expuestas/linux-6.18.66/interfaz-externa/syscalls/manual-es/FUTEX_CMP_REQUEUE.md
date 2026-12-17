# FUTEX_CMP_REQUEUE(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/FUTEX_CMP_REQUEUE.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright, the authors of the Linux man-pages project. Licencia original: Permiso literal FREELY_REDISTRIBUTABLE (original adjunto: modificación y redistribución libres; sin SPDX declarado).

Fuente exacta: `man/man2const/FUTEX_CMP_REQUEUE.2const`; SHA-256 `cf6b57f957be2b5aa75cfc2bb8fb7b6fd9124f0dbd095dd227aabe90058fc3b8`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 9; segmentos con conservación literal por fragmentos: 1.

## Nombre

`FUTEX_CMP_REQUEUE` - comparar a futex, despertar algunos camareros, y requeue otros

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

Esta operación verifica primero si la ubicación `uaddr` todavía contiene el valor `val3`. Si no, la operación falla con el error `EAGAIN`. De lo contrario, la operación despierta un máximo de `val`s camareros que están esperando en el futex a `uaddr`. Si hay más que `val`s camareros, los camareros restantes se retiran de la cola de espera de la fuente futex a `uaddr` y se añaden a la cola de espera del objetivo futex a `uaddr2`. El argumento `val2` especifica un límite superior en el número de camareros que se recuestren a la futex a `uaddr2`.

La carga de `uaddr` es un acceso a memoria atómico (es decir, usando instrucciones de máquina atómica de la arquitectura respectiva). Esta carga, la comparación con `val3`, y la requeueización de cualquier camarero se realizan atómica y totalmente ordenada con respecto a otras operaciones en la misma palabra futex.

Valores típicos para especificar `val` son 0 o 1(Hablando `val` como `INT_MAX` no es útil, porque haría el `FUTEX_CMP_REQUEUE` operación equivalente a `FUTEX_WAKE(2const)`.) El valor límite especificado a través de `val2` es típicamente 1 o `INT_MAX`(Hablando `val2` como 0 no es útil, porque haría el `FUTEX_CMP_REQUEUE` operación equivalente a `FUTEX_WAKE(2const)`.)

La operación `FUTEX_CMP_REQUEUE` se agregó como un reemplazo para el anterior `FUTEX_REQUEUE(2const)`. La diferencia es que el cheque del valor a `uaddr` se puede utilizar para asegurar que la requeuedo sólo ocurre en ciertas condiciones, lo que permite evitar las condiciones de carrera en ciertos casos de uso.

Tanto `FUTEX_REQUEUE(2const)` como `FUTEX_CMP_REQUEUE` pueden utilizarse para evitar despertar "debajo de la manada" que podrían ocurrir cuando se utiliza `FUTEX_WAKE(2const)` en casos en los que todos los camareros que se despertan necesitan adquirir otro futex. Considere el siguiente escenario, donde múltiples hilos de camarero están esperando en B, una cola de espera implementada utilizando un futex:

```
lock(A)
while (!check_value(V)) {

    unlock(A);

    block_on(B);

    lock(A);
};
unlock(A);
```

Si un hilo de vela utilizado `FUTEX_WAKE(2const)`, entonces todos los camareros esperando en B serían despertados, y todos ellos intentarían adquirir bloqueo A. Sin embargo, despertar todos los hilos de esta manera sería inútil porque todos excepto uno de los hilos bloquearía inmediatamente en el bloqueo A de nuevo. Por el contrario, una operación de requeo despierta sólo un camarero y mueve los otros camareros para bloquear A, y cuando el camarero despertador siguiente puede abrir.

## Valor de retorno

En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

En caso de éxito, `FUTEX_CMP_REQUEUE` devuelve el número total de camareros que fueron despertados o recueued a la futex para la palabra futex `uaddr2`. Si este valor es mayor que `val`, entonces la diferencia es el número de camareros recueued a la futex para la palabra futex en `uaddr2`.

## Errores

Vea `futex(2)`.

`EAGAIN`

: El valor apuntado por `uaddr` no es igual al valor esperado `val3`.

`EFAULT`

: `uaddr2` no apuntaba a una dirección de usuario-espacio válida.

`EINVAL`

: `uaddr2` no apunta a un objeto válido, es decir, la dirección no es de cuatro bytes.

`EINVAL`

: El núcleo detectó una incoherencia entre el estado usuario-espacio a `uaddr` y el estado del núcleo, es decir, detectó un camarero que espera en `FUTEX_LOCK_PI(2const)` o `FUTEX_LOCK_PI2(2const)` en `uaddr`.

## Estándares

Linux.

## Historia

Linux 2.6.7.

## Véase también

`futex(2)`

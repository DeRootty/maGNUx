# FUTEX_WAKE_OP(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/FUTEX_WAKE_OP.2const) · [Fuentes](../fuentes-man-pages.md)

**Cotejo directo por el asistente el 18-12-2026.** Traducción automática inicial del 17-12-2026. [Informe del lote](auditoria-semantica/cotejo-directo-033.md). Quedan pendientes la revisión humana y la validación en Linux 6.18.66. Pueden persistir errores. Para decisiones de autorización o ABI debe consultarse el original.

Autoría: Copyright, the authors of the Linux man-pages project. Licencia original: Permiso literal FREELY_REDISTRIBUTABLE (original adjunto: modificación y redistribución libres; sin SPDX declarado).

Fuente exacta: `man/man2const/FUTEX_WAKE_OP.2const`; SHA-256 `946d70b1e9059b427029c6961c08a7979f1fa4538098f5c387cbd7878caf348a`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 9; segmentos con conservación literal por fragmentos: 1.

## Nombre

`FUTEX_WAKE_OP` — bloqueo rápido en el espacio de usuario

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <linux/futex.h>  /* Definition of FUTEX_* constants */
#include <sys/syscall.h>  /* Definition of SYS_* constants */
#include <unistd.h>
```

```
long syscall(SYS_futex, uint32_t *uaddr, FUTEX_WAKE_OP, uint32_t val,
             uint32_t val2, uint32_t *uaddr2,
             uint32_t val3);
```

## Descripción

Esta operación se incorporó para los casos en que el código en espacio de usuario debe manejar varios futex a la vez. El ejemplo más destacado es la implementación de `pthread_cond_signal(3)`. Necesita operar sobre dos futex, uno para el mutex y otro para la cola de espera asociada a la variable de condición. `FUTEX_WAKE_OP` permite hacerlo sin generar una contención elevada ni cambios de contexto frecuentes.

`FUTEX_WAKE_OP` equivale a ejecutar el siguiente pseudocódigo de forma atómica y con un orden total respecto a las demás operaciones sobre cualquiera de las dos palabras de futex indicadas.

```
uint32_t oldval = *(uint32_t *) uaddr2;
*(uint32_t *) uaddr2 = oldval op oparg;
futex(uaddr, FUTEX_WAKE, val, 0, 0, 0);
if (oldval cmp cmparg)

    futex(uaddr2, FUTEX_WAKE, val2, 0, 0, 0);
```

La operación realiza estos pasos.

1. Guarda el valor original de la palabra del futex en `uaddr2` y modifica su valor mediante un acceso atómico de lectura, modificación y escritura. Para ello utiliza las instrucciones atómicas de la arquitectura correspondiente.
2. Despierta como máximo a `val` hilos que esperan en el futex de `uaddr`.
3. Según el resultado de comparar el valor **original** de la palabra en `uaddr2`, despierta como máximo a `val2` hilos que esperan en el futex de `uaddr2`.

Los bits del argumento `val3` codifican la operación y la comparación con la siguiente distribución.

```
+---+---+-----------+-----------+
|op |cmp|   oparg   |  cmparg   |
+---+---+-----------+-----------+

  4   4       12          12    <== # of bits
```

La macro siguiente expresa esa codificación en C.

```
#define FUTEX_OP(op, oparg, cmp, cmparg) \
                (((op & 0xf) << 28) | \
                ((cmp & 0xf) << 24) | \
                ((oparg & 0xfff) << 12) | \
                (cmparg & 0xfff))
```

Los campos `op` y `cmp` toman los códigos que se enumeran a continuación. `oparg` y `cmparg` son valores numéricos literales, salvo la excepción indicada más adelante.

Valores de `op` y su efecto sobre la palabra de `uaddr2`.

- `FUTEX_OP_SET` (0). `uaddr2 = oparg;`
- `FUTEX_OP_ADD` (1). `uaddr2 += oparg;`
- `FUTEX_OP_OR` (2). `uaddr2 |= oparg;`
- `FUTEX_OP_ANDN` (3). `uaddr2 &= ~oparg;`
- `FUTEX_OP_XOR` (4). `uaddr2 ^= oparg;`

Al combinar el siguiente valor con `op` mediante OR bit a bit, se utiliza `(1 << oparg)` como operando.

```
FUTEX_OP_ARG_SHIFT  8  /* Use (1 << oparg) as operand */
```

El campo `cmp` admite las siguientes comparaciones.

```
FUTEX_OP_CMP_EQ     0  /* if (oldval == cmparg) wake */
FUTEX_OP_CMP_NE     1  /* if (oldval != cmparg) wake */
FUTEX_OP_CMP_LT     2  /* if (oldval < cmparg) wake */
FUTEX_OP_CMP_LE     3  /* if (oldval <= cmparg) wake */
FUTEX_OP_CMP_GT     4  /* if (oldval > cmparg) wake */
FUTEX_OP_CMP_GE     5  /* if (oldval >= cmparg) wake */
```

`FUTEX_WAKE_OP` devuelve la suma de los hilos despertados en `uaddr` y en `uaddr2`.

## Valor de retorno

En caso de error se devuelve -1 y se establece `errno` para indicar el error.

En caso de éxito, `FUTEX_WAKE_OP` devuelve el número total de hilos despertados, sumando los de los futex situados en `uaddr` y `uaddr2`.

## Errores

Véase `futex(2)`.

- `EFAULT`. `uaddr2` no apuntaba a una dirección válida del espacio de usuario.
- `EINVAL`. `uaddr2` no apunta a un objeto válido porque la dirección no está alineada a un múltiplo de cuatro bytes.
- `EINVAL`. El núcleo detectó una incoherencia entre el estado en el espacio de usuario en `uaddr` y su propio estado. Había un hilo esperando en `uaddr` mediante `FUTEX_LOCK_PI(2const)` o `FUTEX_LOCK_PI2(2const)`.

## Estándares

Linux.

## Historia

Linux 2.6.14.

## Véase también

`futex(2)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->

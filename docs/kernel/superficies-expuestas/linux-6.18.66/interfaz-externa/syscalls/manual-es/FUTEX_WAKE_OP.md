# FUTEX_WAKE_OP(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/FUTEX_WAKE_OP.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright, the authors of the Linux man-pages project. Licencia original: Permiso literal FREELY_REDISTRIBUTABLE (original adjunto: modificación y redistribución libres; sin SPDX declarado).

Fuente exacta: `man/man2const/FUTEX_WAKE_OP.2const`; SHA-256 `946d70b1e9059b427029c6961c08a7979f1fa4538098f5c387cbd7878caf348a`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 9; segmentos con conservación literal por fragmentos: 1.

## Nombre

`FUTEX_WAKE_OP` - bloqueo rápido del espacio-usuario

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

Esta operación se agregó para apoyar algunos casos de uso de espacio-usuario donde se debe manejar más de una futex al mismo tiempo. El ejemplo más notable es la implementación de `pthread_cond_signal(3)`, que requiere operaciones en dos futexes, la que se utiliza para implementar el mutex y la que se utiliza en la implementación de la cola de espera asociada con la variable condición. `FUTEX_WAKE_OP` permite que estos casos se implementen sin dar lugar a altas tasas de contención y conmutación de contexto.

La operación `FUTEX_WAKE_OP` es equivalente a ejecutar el siguiente código atómico y totalmente ordenado con respecto a otras operaciones futex en cualquiera de las dos fuentes suministradas futex palabras:

```
uint32_t oldval = *(uint32_t *) uaddr2;
*(uint32_t *) uaddr2 = oldval op oparg;
futex(uaddr, FUTEX_WAKE, val, 0, 0, 0);
if (oldval cmp cmparg)

    futex(uaddr2, FUTEX_WAKE, val2, 0, 0, 0);
```

En otras palabras, `FUTEX_WAKE_OP` hace lo siguiente:

•

: guarda el valor original de la palabra futex en `uaddr2` y realiza una operación para modificar el valor de la futex en `uaddr2`; este es un acceso a memoria atómico de lectura-modificación-escritura (es decir, usando instrucciones de máquina atómica de la arquitectura respectiva)

•

: despierta un máximo de `val`s camareros en el futex para la palabra futex en `uaddr`; y

•

: depende de los resultados de una prueba del valor original del futex palabra `uaddr2`, despierta un máximo de `val2` camareros en los futex para el futex palabra `uaddr2`.

La operación y comparación que se van a realizar se codifican en los bits del argumento `val3`. Pictorially, el codificación es:

```
+---+---+-----------+-----------+
|op |cmp|   oparg   |  cmparg   |
+---+---+-----------+-----------+

  4   4       12          12    <== # of bits
```

Expresado en código, la codificación es:

```
#define FUTEX_OP(op, oparg, cmp, cmparg) \

                (((op & 0xf) << 28) | \

                ((cmp & 0xf) << 24) | \

                ((oparg & 0xfff) << 12) | \

                (cmparg & 0xfff))
```

En lo anterior, `op` y `cmp` son cada uno de los códigos enumerados a continuación. Los componentes `oparg` y `cmparg` son valores numéricos literales, excepto como se indica a continuación.

El componente `op` tiene uno de los siguientes valores:

|  |  |  |
| --- | --- | --- |
| `FUTEX_OP_SET` | 0 | /` uaddr2 = oparg; `/ |
| `FUTEX_OP_ADD` | 1 | /` uaddr2 += oparg; `/ |
| `FUTEX_OP_OR` | 2 | /* uaddr2 | = oparg; */ |
| `FUTEX_OP_ANDN` | 3 | /` uaddr2 &= ~oparg; `/ |
| `FUTEX_OP_XOR` | 4 | /` uaddr2 ^= oparg; `/ |

Además, bitwise ORing el siguiente valor en `op` hace que `(1 << oparg)` sea utilizado como el operando:

```
FUTEX_OP_ARG_SHIFT  8  /* Use (1 << oparg) as operand */
```

El campo `cmp` es uno de los siguientes:

```
FUTEX_OP_CMP_EQ     0  /* if (oldval == cmparg) wake */
FUTEX_OP_CMP_NE     1  /* if (oldval != cmparg) wake */
FUTEX_OP_CMP_LT     2  /* if (oldval < cmparg) wake */
FUTEX_OP_CMP_LE     3  /* if (oldval <= cmparg) wake */
FUTEX_OP_CMP_GT     4  /* if (oldval > cmparg) wake */
FUTEX_OP_CMP_GE     5  /* if (oldval >= cmparg) wake */
```

El valor de retorno de `FUTEX_WAKE_OP` es la suma del número de camareros despertados en el futex `uaddr` más el número de camareros despertados en el futex `uaddr2`.

## Valor de retorno

En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

En caso de éxito, `FUTEX_WAKE_OP` Devuelve el número total de camareros que fueron despertados. Esta es la suma de los camareros despertados en los dos futexes para las palabras futex `uaddr` y `uaddr2`.

## Errores

Vea `futex(2)`.

`EFAULT`

: `uaddr2` no apuntaba a una dirección de usuario-espacio válida.

`EINVAL`

: `uaddr2` no apunta a un objeto válido, es decir, la dirección no es de cuatro bytes.

`EINVAL`

: El núcleo detectó una incoherencia entre el estado usuario-espacio a `uaddr` y el estado del núcleo, es decir, detectó un camarero que espera en `FUTEX_LOCK_PI(2const)` o `FUTEX_LOCK_PI2(2const)` en `uaddr`.

## Estándares

Linux.

## Historia

Linux 2.6.14.

## Véase también

`futex(2)`

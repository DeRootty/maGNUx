# FUTEX_WAIT_BITSET(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/FUTEX_WAIT_BITSET.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright, the authors of the Linux man-pages project. Licencia original: Permiso literal FREELY_REDISTRIBUTABLE (original adjunto: modificación y redistribución libres; sin SPDX declarado).

Fuente exacta: `man/man2const/FUTEX_WAIT_BITSET.2const`; SHA-256 `a1acdfd773ac71bb61c70819482912f621f9bef01f36a83883391e5533508d32`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 9; segmentos con conservación literal por fragmentos: 2.

## Nombre

`FUTEX_WAIT_BITSET, FUTEX_WAKE_BITSET` - selective futex waiting and waking

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <linux/futex.h>  /* Definition of FUTEX_* constants */
#include <sys/syscall.h>  /* Definition of SYS_* constants */
#include <unistd.h>
```

```
long syscall(SYS_futex, uint32_t *uaddr, FUTEX_WAIT_BITSET, uint32_t val,
             const struct timespec *timeout, NULL,
             uint32_t val3);
```

```
long syscall(SYS_futex, uint32_t *uaddr, FUTEX_WAKE_BITSET, uint32_t val,
             NULL, NULL,
             uint32_t val3);
```

## Descripción

`FUTEX_WAIT_BITSET`

: Esta operación es como `FUTEX_WAIT(2const)` excepto que `val3` se utiliza para proporcionar una máscara 32-bit bit al núcleo. Esta máscara bit, en la que se debe configurar al menos un bit, se almacena en el estado del camarero del núcleo-internal. Vea la descripción de `FUTEX_WAKE_BITSET` para más detalles.

: Si `timeout` no es `NULL`, la estructura apunta a especificar un tiempo absoluto para la operación de espera. Si `timeout` es `NULL`, la operación puede bloquear indefinidamente.

`FUTEX_WAKE_BITSET`

: Esta operación es la misma que `FUTEX_WAKE(2const)` excepto que el argumento `val3` se utiliza para proporcionar una máscara de bit 32-bit al núcleo. Esta máscara de bit, en la que se debe configurar al menos un bit, se utiliza para seleccionar qué camareros deben despertarse. La selección se realiza por un bitwise `AND` de la máscara de bits "wake" (es decir, el valor en `val3`) y la máscara de bits que se almacena en el estado interno del núcleo del camarero (la máscara de bit "wait" que se establece utilizando `FUTEX_WAIT_BITSET`). Todos los camareros para los que el resultado de `AND` es nozero se despiertan; los camareros restantes se quedan.

: El efecto de `FUTEX_WAIT_BITSET` y `FUTEX_WAKE_BITSET` es permitir despertar selectivo entre múltiples camareros que están bloqueados en el mismo futex. Sin embargo, note que, dependiendo del caso de uso, empleando esta característica de multiplexación de bits en una futex puede ser menos eficiente que simplemente usar múltiples futexes, porque el uso de la masa de bits multiplexing requiere que el kernel revise todos los camareros en un futex, incluyendo aquellos que no están interesados en ser despertados (es decir, ellos sí no tienen el bit correspondiente fijado en su "espera" máscara bit.

: La constante `FUTEX_BITSET_MATCH_ANY`, que corresponde a todos 32 bits fijados en la mascarilla de bits, se puede utilizar como la `val3` argumentación `FUTEX_WAIT_BITSET` y `FUTEX_WAKE_BITSET`. Aparte de las diferencias en el manejo de la `timeout` argumentación, el `FUTEX_WAIT(2const)` operación equivale a `FUTEX_WAIT_BITSET` con `val3` especificado `FUTEX_BITSET_MATCH_ANY`; es decir, permitir un despertar por cualquier velocista. `FUTEX_WAKE(2const)` operación equivale a `FUTEX_WAKE_BITSET` con `val3` especificado `FUTEX_BITSET_MATCH_ANY`; es decir, despierta cualquier camarero.

## Valor de retorno

En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

El valor de retorno del éxito depende de la operación, como se describe en la siguiente lista:

`FUTEX_WAIT_BITSET`

: Devuelve 0 si el callador fue despertado. Vea `FUTEX_WAIT(2const)` para cómo interpretar esto correctamente en la práctica.

`FUTEX_WAKE_BITSET`

: Devuelve el número de camareros que se despertaron.

## Errores

Vea `futex(2)`.

`EAGAIN` o `EWOULDBLOCK`

: (`FUTEX_WAIT_BITSET`) El valor señalado por `uaddr` no era igual al valor esperado `val` en el momento de la llamada.

`EFAULT`

: `timeout` no apuntaba a una dirección de usuario-espacio válida.

`EINTR`

: Una operación `FUTEX_WAIT_BITSET` fue interrumpida por una señal (ver `signal(7)`). Antes de Linux 2.6.22, este error también podría ser devuelto para una despertar espuriosa; ya que Linux 2.6.22, esto ya no sucede.

`EINVAL`

: El argumento `timeout` suministrado fue inválido (`tv_sec` era menos de cero, o `tv_nsec` no era menos que 1,000,000,000).

`EINVAL`

: `uaddr2` no apunta a un objeto válido, es decir, la dirección no es de cuatro bytes.

`EINVAL`

: La máscara de bits suministrada en `val3` es cero.

`EINVAL`

: (`FUTEX_WAKE_BITSET`) El núcleo detectó una incoherencia entre el estado usuario-espacio a `uaddr` y el estado del núcleo, es decir, detectó un camarero que espera en `FUTEX_LOCK_PI(2const)` o `FUTEX_LOCK_PI2(2const)` en `uaddr`.

`ETIMEDOUT`

: El tiempo de salida caducó antes de que la operación se completara.

## Estándares

Linux.

## Historia

Linux 2.6.25.

## Véase también

`futex(2)`

# FUTEX_WAIT(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/FUTEX_WAIT.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright, the authors of the Linux man-pages project. Licencia original: Permiso literal FREELY_REDISTRIBUTABLE (original adjunto: modificación y redistribución libres; sin SPDX declarado).

Fuente exacta: `man/man2const/FUTEX_WAIT.2const`; SHA-256 `b7a5e589391f754b34e0726c9827fe09b8ebe368ee1d52d4925c59205f198fd4`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 10; segmentos con conservación literal por fragmentos: 0.

## Nombre

`FUTEX_WAIT` - sueño esperando una operación `FUTEX_WAKE`

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <linux/futex.h>  /* Definition of FUTEX_* constants */
#include <sys/syscall.h>  /* Definition of SYS_* constants */
#include <unistd.h>
```

```
long syscall(SYS_futex, uint32_t *uaddr, FUTEX_WAIT, uint32_t val,
             const struct timespec *_Nullable timeout);
```

## Descripción

Esta operación prueba que el valor de la palabra futex apuntada por la dirección `uaddr` todavía contiene el valor esperado `val`, y si es así, entonces duerme esperando una operación `FUTEX_WAKE(2const)` en la palabra futex.

La carga del valor de la palabra futex es un acceso a memoria atómico (es decir, usando instrucciones de máquina atómica de la arquitectura respectiva). Esta carga, la comparación con el valor esperado, y empezar a dormir se realizan atómica y totalmente ordenadas con respecto a otras operaciones futex en la misma palabra futex.

Si el hilo comienza a dormir, se considera un camarero en esta palabra futex. Si el valor futex no coincide con `val`, entonces la llamada falla inmediatamente con el error `EAGAIN`.

El propósito de la comparación con el valor esperado es prevenir las despertares perdidos. Si otro hilo cambió el valor de la palabra futex después de que el hilo invocante decidió bloquear basado en el valor anterior, y si el otro hilo ejecutó una operación `FUTEX_WAKE(2const)` (o similar despertar) después del cambio de valor y antes de esta operación `FUTEX_WAIT`, entonces el hilo invocante observará el cambio de valor y no comenzará a dormir.

Si el `timeout` no es `NULL`, la estructura apunta a especificar un tiempo de espera. (Este intervalo se completará hasta la granularidad del reloj del sistema, y está garantizado que no expirará temprano.) Si `timeout` es `NULL`, la llamada bloquea indefinidamente.

## Valor de retorno

En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

En caso de éxito, `FUTEX_WAIT` devuelve 0 si el callador fue despertado. Tenga en cuenta que un despertar también puede ser causado por patrones comunes de uso futex en código no relacionado que sucedió que anteriormente han utilizado la ubicación de memoria de futex palabra (por ejemplo, las implementaciones típicas futex de pthreads mutexes pueden causar esto en algunas condiciones). Por lo tanto, los usuarios siempre deben asumir conservadoramente que un valor de retorno de 0 puede significar un despertar espurioso, y utilizar el valor de futex palabra (es decir, el esquema de sincronización del espacio-usuario) para decidir si seguir bloqueando o no.

## Errores

Vea `futex(2)`.

`EAGAIN` o `EWOULDBLOCK`

: El valor apuntado por `uaddr` no era igual al valor esperado `val` en el momento de la llamada.

`EFAULT`

: `timeout` no apuntaba a una dirección de usuario-espacio válida.

`EINTR`

: La operación fue interrumpida por una señal (ver `signal(7)`). Antes de Linux 2.6.22, este error también podría ser devuelto para una despertar espuriosa; ya que Linux 2.6.22, esto ya no sucede.

`EINVAL`

: El argumento `timeout` suministrado fue inválido (`tv_sec` era menos de cero, o `tv_nsec` no era menos que 1,000,000,000).

`ETIMEDOUT`

: El tiempo de salida caducó antes de que la operación se completara.

## Estándares

Linux.

## Historia

Linux 2.6.0.

## Advertencias

`timeout` se interpreta como un valor `relative`. Esto difiere de otras operaciones futex, donde `timeout` se interpreta como un valor absoluto. Para obtener el equivalente de `FUTEX_WAIT` con un tiempo absoluto, emplee `FUTEX_WAIT_BITSET(2const)` con `val3` especificado como `FUTEX_BITSET_MATCH_ANY`.

## Véase también

`futex(2)`

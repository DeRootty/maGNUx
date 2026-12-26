# FUTEX_WAIT(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/FUTEX_WAIT.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright, the authors of the Linux man-pages project. Licencia original: Permiso literal FREELY_REDISTRIBUTABLE (original adjunto: modificación y redistribución libres; sin SPDX declarado).

Fuente exacta: `man/man2const/FUTEX_WAIT.2const`; SHA-256 `b7a5e589391f754b34e0726c9827fe09b8ebe368ee1d52d4925c59205f198fd4`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 10; segmentos con conservación literal por fragmentos: 0.

## Nombre

`FUTEX_WAIT` - dormir a la espera de una operación `FUTEX_WAKE`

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

Comprueba que la palabra futex a la que apunta la dirección `uaddr` aún contiene el valor esperado `val`. Si coincide, el hilo duerme a la espera de una operación `FUTEX_WAKE(2const)` sobre dicha palabra futex.

La carga de la palabra futex es un acceso atómico a memoria (mediante instrucciones atómicas de la arquitectura correspondiente). La carga, la comparación con el valor esperado y el inicio de la espera se realizan de forma atómica y totalmente ordenada con respecto a las demás operaciones sobre esa misma palabra futex.

Si el hilo comienza a dormir, se considera un hilo en espera sobre dicha palabra futex. Si el valor del futex no coincide con `val`, la llamada falla inmediatamente con `EAGAIN`.

La comparación con el valor esperado tiene por objeto evitar que se pierdan notificaciones de despertar. Si otro hilo cambió el valor de la palabra futex después de que el hilo invocante decidiera bloquearse basándose en el valor anterior, y ejecutó una operación `FUTEX_WAKE(2const)` (o similar) después de cambiarlo y antes de esta operación `FUTEX_WAIT`, el hilo invocante observará el cambio y no empezará a dormir.

Si `timeout` no es `NULL`, la estructura apuntada especifica un plazo para la espera. (Este intervalo se redondea hacia arriba a la granularidad del reloj del sistema y se garantiza que no vencerá antes del plazo). Si `timeout` es `NULL`, la llamada se bloquea indefinidamente.

## Valor de retorno

En caso de error se devuelve -1 y se establece `errno` para indicar el error.

En caso de éxito, `FUTEX_WAIT` devuelve 0 si se despertó al invocante. Un despertar también puede deberse a patrones habituales de uso de futex en código no relacionado que anteriormente haya utilizado la misma ubicación de memoria de la palabra futex (por ejemplo, las implementaciones de mutexes de Pthreads basadas en futex pueden ocasionarlo en ciertas condiciones). Así pues, el invocante debe asumir prudentemente que un retorno de 0 puede significar un despertar espurio y usar el valor de la palabra futex (el esquema de sincronización del espacio de usuario) para decidir si debe seguir bloqueado.

## Errores

Vea `futex(2)`.

`EAGAIN` o `EWOULDBLOCK`

: El valor apuntado por `uaddr` no era igual al valor esperado `val` en el momento de la llamada.

`EFAULT`

: `timeout` no apuntaba a una dirección válida del espacio de usuario.

`EINTR`

: La operación fue interrumpida por una señal (ver `signal(7)`). Antes de Linux 2.6.22 también podía devolverse para un despertar espurio; desde Linux 2.6.22 esto ya no sucede.

`EINVAL`

: El argumento `timeout` suministrado no era válido (`tv_sec` era menor que cero, o `tv_nsec` no era menor que 1 000 000 000).

`ETIMEDOUT`

: El plazo venció antes de que la operación se completara.

## Estándares

Linux.

## Historia

Linux 2.6.0.

## Advertencias

`timeout` se interpreta como un valor relativo. Esto difiere de otras operaciones futex, donde `timeout` se interpreta como un valor absoluto. Para obtener el equivalente de `FUTEX_WAIT` con un tiempo absoluto, emplee `FUTEX_WAIT_BITSET(2const)` con `val3` especificado como `FUTEX_BITSET_MATCH_ANY`.

## Véase también

`futex(2)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->

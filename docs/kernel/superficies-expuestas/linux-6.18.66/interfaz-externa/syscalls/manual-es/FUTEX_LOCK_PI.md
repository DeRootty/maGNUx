# FUTEX_LOCK_PI(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/FUTEX_LOCK_PI.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright, the authors of the Linux man-pages project. Licencia original: Permiso literal FREELY_REDISTRIBUTABLE (original adjunto: modificación y redistribución libres; sin SPDX declarado).

Fuente exacta: `man/man2const/FUTEX_LOCK_PI.2const`; SHA-256 `443c0af1731c20b30b31fe444baafe31e30b7e5f2a2577228b20432ecfad351b`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 10; segmentos con conservación literal por fragmentos: 2.

## Nombre

`FUTEX_LOCK_PI` - bloquear una herencia prioritaria futex

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <linux/futex.h>  /* Definition of FUTEX_* constants */
#include <sys/syscall.h>  /* Definition of SYS_* constants */
#include <unistd.h>
```

```
long syscall(SYS_futex, uint32_t *uaddr, FUTEX_LOCK_PI, 0,
             const struct timespec *timeout);
```

## Descripción

Esta operación se utiliza después de un intento de adquirir la bloqueo mediante una instrucción atómica de movimiento de usuarios falló porque la palabra futex tiene un valor no cero, específicamente, porque contenía la (`PID`-nombre espacio-específica) `TID` del propietario de la bloqueo.

La operación verifica el valor del futex palabra en la dirección `uaddr`. Si el valor es 0, entonces el núcleo intenta fijar atómico el futex valor a la llamada del `TID`Si el futex el valor de la palabra es no cero, el núcleo fija atómico `FUTEX_WAITERS` bit, que indica el futex propietario que no puede desbloquear futex en el espacio de usuario atómico mediante el ajuste de futex valor a 0. Después de eso, el núcleo:

(1)

: Intenta encontrar el hilo que está asociado con el propietario `TID`.

(2)

: Crea o reutiliza el estado del kernel en nombre del propietario. (Si es el primer camarero, no hay estado del kernel para este futex, por lo que el estado del kernel se crea bloqueando el RT-mutex y el propietario futex se hace el propietario del RT-mutex. Si hay camareros existentes, entonces el estado existente se reutiliza.)

(3)

: Adjunta el camarero a la futex (es decir, el camarero está encuuado en la lista de camareros RT-mutex).

Si existe más de un camarero, el aprehendido del camarero está en orden de prioridad descendente. (Para información sobre el orden de prioridad, vea la discusión de la `SCHED_DEADLINE`, `SCHED_FIFO`, y `SCHED_RR` políticas de programación en `sched(7)`.) El dueño hereda o el camarero `CPU` ancho de banda (si el camarero está programado bajo el `SCHED_DEADLINE` política) o la prioridad del camarero (si el camarero está programado bajo el `SCHED_RR` o `SCHED_FIFO` política). Esta herencia sigue la cadena de bloqueo en el caso de bloqueo anidado y realiza la detección de bloqueo.

El argumento `timeout` proporciona un tiempo de salida para el intento de bloqueo. Si `timeout` no es `NULL`, la estructura que apunta a especificar un tiempo de espera absoluto. Si `timeout` es `NULL`, la operación bloqueará indefinidamente.

## Valor de retorno

En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

En caso de éxito, `FUTEX_LOCK_PI` regresa 0 si el futex fue bloqueado con éxito.

## Errores

Vea `futex(2)`.

`EAGAIN`

: El ID de hilo futex propietario de `uaddr` está a punto de salir, pero aún no ha manejado la limpieza del estado interno. Inténtalo de nuevo.

`EDEADLK`

: La palabra futex en `uaddr` ya está bloqueada por el callador.

`EFAULT`

: `timeout` no apuntaba a una dirección de usuario-espacio válida.

`EINVAL`

: El argumento `timeout` suministrado fue inválido (`tv_sec` era menos de cero, o `tv_nsec` no era menos que 1,000,000,000).

`EINVAL`

: El núcleo detectó una incoherencia entre el estado usuario-espacio a `uaddr` y el estado del núcleo. Esto indica la corrupción del estado o que el núcleo encontró un camarero en `uaddr` que está esperando a través de `FUTEX_WAIT(2const)` o `FUTEX_WAIT_BITSET(2const)`.

`ENOMEM`

: El núcleo no pudo asignar la memoria para mantener la información del estado.

`ENOSYS`

: Un cheque de tiempo de ejecución determinó que la operación no está disponible. Las operaciones PI-futex no se implementan en todas las arquitecturas y no se apoyan en algunas variantes `CPU`.

`EPERM`

: No se permite que el callador se adjunte a futex a `uaddr`. (Esto puede ser causado por una corrupción estatal en el espacio de usuario.)

`ESRCH`

: El ID de hilo en la palabra futex en `uaddr` no existe.

`ETIMEDOUT`

: El tiempo de salida caducó antes de que la operación se completara.

## Estándares

Linux.

## Historia

Linux 2.6.18.

## Advertencias

A diferencia de otras operaciones `futex(2)`, el tiempo de salida se mide contra el reloj `CLOCK_REALTIME`.

## Véase también

`futex(2)`

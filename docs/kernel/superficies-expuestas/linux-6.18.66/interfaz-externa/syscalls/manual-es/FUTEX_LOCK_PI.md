# FUTEX_LOCK_PI(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/FUTEX_LOCK_PI.2const) · [Fuentes](../fuentes-man-pages.md)

**Cotejo directo por el asistente el 18-12-2026.** Traducción automática inicial del 17-12-2026. [Informe del lote](auditoria-semantica/cotejo-directo-029.md). Quedan pendientes la revisión humana y la validación en Linux 6.18.66. Pueden persistir errores. Para decisiones de autorización o ABI debe consultarse el original.

Autoría: Copyright, the authors of the Linux man-pages project. Licencia original: Permiso literal FREELY_REDISTRIBUTABLE (original adjunto: modificación y redistribución libres; sin SPDX declarado).

Fuente exacta: `man/man2const/FUTEX_LOCK_PI.2const`; SHA-256 `443c0af1731c20b30b31fe444baafe31e30b7e5f2a2577228b20432ecfad351b`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 10; segmentos con conservación literal por fragmentos: 2.

## Nombre

`FUTEX_LOCK_PI` — adquirir el bloqueo de un futex con herencia de prioridad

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

Esta operación se utiliza cuando falla el intento de adquirir el bloqueo mediante una instrucción atómica en modo usuario porque la palabra del futex tiene un valor distinto de cero. En concreto, contenía el identificador de hilo (TID) del propietario del bloqueo, específico del espacio de nombres de PID correspondiente.

La operación comprueba el valor de la palabra del futex en la dirección `uaddr`. Si vale 0, el núcleo intenta asignarle de forma atómica el TID del hilo que llama. Si el valor es distinto de cero, el núcleo activa de forma atómica el bit `FUTEX_WAITERS`. Este bit indica al propietario que ya no puede liberar el futex desde el espacio de usuario con la simple operación atómica de poner su valor a 0.

A continuación, el núcleo realiza estos pasos.

1. Intenta localizar el hilo correspondiente al TID del propietario.
2. Crea o reutiliza el estado interno del núcleo en nombre del propietario. Cuando llega el primer hilo en espera, aún no hay estado para este futex. El núcleo lo crea al bloquear el mutex de tiempo real (RT-mutex) y asigna la propiedad de ese mutex al propietario del futex. Si ya hay hilos en espera, reutiliza el estado existente.
3. Asocia el hilo en espera al futex incorporándolo a la cola de espera del RT-mutex.

Si hay varios hilos en espera, se insertan en la cola por orden decreciente de prioridad. Para conocer el orden de prioridad, véase la descripción de las políticas de planificación `SCHED_DEADLINE`, `SCHED_FIFO` y `SCHED_RR` en `sched(7)`.

Lo que hereda el propietario depende de la política de planificación del hilo en espera.

- Con `SCHED_DEADLINE`, hereda el ancho de banda de CPU del hilo en espera.
- Con `SCHED_RR` o `SCHED_FIFO`, hereda la prioridad del hilo en espera.

Cuando hay bloqueos anidados, la herencia se propaga por la cadena de bloqueos y el mecanismo detecta interbloqueos.

El argumento `timeout` fija el plazo para adquirir el bloqueo. Si es distinto de `NULL`, la estructura a la que apunta especifica el instante límite absoluto. Si es `NULL`, la espera no tiene límite de tiempo.

## Valor de retorno

En caso de error se devuelve -1 y se establece `errno` para indicar el error.

`FUTEX_LOCK_PI` devuelve 0 si se adquiere el bloqueo del futex.

## Errores

Véase `futex(2)`.

- `EAGAIN`. El hilo propietario del futex situado en `uaddr` está a punto de terminar, pero aún no ha limpiado su estado interno. Debe volver a intentarse la operación.
- `EDEADLK`. El hilo que llama ya posee el bloqueo del futex en `uaddr`.
- `EFAULT`. `timeout` no apuntaba a una dirección válida del espacio de usuario.
- `EINVAL`. El valor de `timeout` no era válido porque `tv_sec` era negativo o `tv_nsec` era mayor o igual que 1 000 000 000.
- `EINVAL`. El núcleo detectó una incoherencia entre el estado en el espacio de usuario en `uaddr` y su propio estado. Esto indica que el estado está dañado o que el núcleo encontró un hilo que espera en `uaddr` mediante `FUTEX_WAIT(2const)` o `FUTEX_WAIT_BITSET(2const)`.
- `ENOMEM`. El núcleo no pudo reservar memoria para almacenar la información de estado.
- `ENOSYS`. Una comprobación en tiempo de ejecución determinó que la operación no está disponible. Las operaciones de futex con herencia de prioridad no están implementadas en todas las arquitecturas y algunas variantes de CPU no las admiten.
- `EPERM`. El hilo que llama no tiene permiso para asociarse al futex situado en `uaddr`. Puede deberse a que el estado en el espacio de usuario esté dañado.
- `ESRCH`. No existe ningún hilo con el identificador que contiene la palabra del futex en `uaddr`.
- `ETIMEDOUT`. El plazo venció antes de que terminara la operación.

## Estándares

Linux.

## Historia

Linux 2.6.18.

## Advertencias

En esta operación de `futex(2)`, a diferencia de otras, el plazo se mide con el reloj `CLOCK_REALTIME`.

## Véase también

`futex(2)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->

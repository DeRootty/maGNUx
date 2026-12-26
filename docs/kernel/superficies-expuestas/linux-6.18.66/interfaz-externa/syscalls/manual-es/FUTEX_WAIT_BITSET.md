# FUTEX_WAIT_BITSET(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/FUTEX_WAIT_BITSET.2const) · [Fuentes](../fuentes-man-pages.md)

**Cotejo directo por el asistente el 18-12-2026.** Traducción automática inicial del 17-12-2026. [Informe del lote](auditoria-semantica/cotejo-directo-027.md). Quedan pendientes la revisión humana y la validación en Linux 6.18.66. Pueden persistir errores. Para decisiones de autorización o ABI debe consultarse el original.

Autoría: Copyright, the authors of the Linux man-pages project. Licencia original: Permiso literal FREELY_REDISTRIBUTABLE (original adjunto: modificación y redistribución libres; sin SPDX declarado).

Fuente exacta: `man/man2const/FUTEX_WAIT_BITSET.2const`; SHA-256 `a1acdfd773ac71bb61c70819482912f621f9bef01f36a83883391e5533508d32`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 9; segmentos con conservación literal por fragmentos: 2.

## Nombre

`FUTEX_WAIT_BITSET`, `FUTEX_WAKE_BITSET` — espera y despertar selectivos en un futex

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

### FUTEX_WAIT_BITSET

Funciona como `FUTEX_WAIT(2const)`, con la particularidad de que `val3` proporciona al núcleo una máscara de 32 bits. Al menos un bit debe valer 1. El núcleo guarda la máscara en el estado interno del hilo en espera. Véase la descripción de `FUTEX_WAKE_BITSET`.

Si `timeout` es distinto de `NULL`, la estructura a la que apunta especifica el instante límite absoluto de la espera. Si es `NULL`, la operación puede quedar bloqueada indefinidamente.

### FUTEX_WAKE_BITSET

Funciona como `FUTEX_WAKE(2const)`, con la particularidad de que `val3` proporciona al núcleo una máscara de 32 bits para seleccionar los hilos que se deben despertar. Al menos un bit debe valer 1. El núcleo aplica una operación AND bit a bit entre la máscara de activación (`val3`) y la máscara de espera que guardó para cada hilo al ejecutar `FUTEX_WAIT_BITSET`. Se despiertan los hilos para los que el resultado es distinto de cero. Los demás siguen bloqueados.

Estas dos operaciones permiten despertar de forma selectiva a los hilos bloqueados en un mismo futex. Según el caso, multiplexar mediante máscaras puede resultar menos eficiente que utilizar varios futexes. El núcleo tiene que examinar todos los hilos en espera en ese futex, incluso aquellos cuya máscara de espera carece del bit pertinente y que, por tanto, no esperan esa activación.

En ambas operaciones se puede pasar como `val3` la constante `FUTEX_BITSET_MATCH_ANY`, con los 32 bits a 1.

- Salvo por el tratamiento de `timeout`, `FUTEX_WAIT(2const)` equivale a `FUTEX_WAIT_BITSET` con esa constante. Cualquier hilo que efectúe el despertar puede activar al que espera.
- `FUTEX_WAKE(2const)` equivale a `FUTEX_WAKE_BITSET` con esa constante. Cualquier hilo en espera puede ser despertado.

## Valor de retorno

En caso de error se devuelve -1 y se establece `errno` para indicar el error. En caso de éxito, el resultado depende de la operación.

- `FUTEX_WAIT_BITSET` devuelve 0 si se despertó al hilo que hizo la llamada. Véase `FUTEX_WAIT(2const)` para interpretar correctamente este resultado en la práctica.
- `FUTEX_WAKE_BITSET` devuelve el número de hilos despertados.

## Errores

Véase `futex(2)`.

- `EAGAIN` o `EWOULDBLOCK` (`FUTEX_WAIT_BITSET`). En el momento de la llamada, el valor al que apuntaba `uaddr` difería del valor esperado `val`.
- `EFAULT`. `timeout` no apuntaba a una dirección válida del espacio de usuario.
- `EINTR`. Una señal interrumpió `FUTEX_WAIT_BITSET` (véase `signal(7)`). Antes de Linux 2.6.22 también podía producirse este error por un despertar espurio. Desde Linux 2.6.22 ya no ocurre.
- `EINVAL`. El argumento `timeout` no era válido porque `tv_sec` era negativo o `tv_nsec` era mayor o igual que 1 000 000 000.
- `EINVAL`. `uaddr2` no apunta a un objeto válido porque la dirección no está alineada a un múltiplo de cuatro bytes.
- `EINVAL`. La máscara de `val3` es cero.
- `EINVAL` (`FUTEX_WAKE_BITSET`). El núcleo detectó una incoherencia entre el estado en el espacio de usuario en `uaddr` y su propio estado. Había un hilo esperando en esa dirección mediante `FUTEX_LOCK_PI(2const)` o `FUTEX_LOCK_PI2(2const)`.
- `ETIMEDOUT`. El plazo venció antes de que terminara la operación.

## Estándares

Linux.

## Historia

Linux 2.6.25.

## Véase también

`futex(2)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->

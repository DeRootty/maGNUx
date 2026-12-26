# FUTEX_WAKE(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/FUTEX_WAKE.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright, the authors of the Linux man-pages project. Licencia original: Permiso literal FREELY_REDISTRIBUTABLE (original adjunto: modificación y redistribución libres; sin SPDX declarado).

Fuente exacta: `man/man2const/FUTEX_WAKE.2const`; SHA-256 `e73819b784c912fd03523bffad3513e34e9c4619f24b2b703472bc0ef52badaf`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 9; segmentos con conservación literal por fragmentos: 0.

## Nombre

`FUTEX_WAKE` - despertar a los hilos que esperan en `FUTEX_WAIT`

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <linux/futex.h>  /* Definition of FUTEX_* constants */
#include <sys/syscall.h>  /* Definition of SYS_* constants */
#include <unistd.h>
```

```
long syscall(SYS_futex, uint32_t *uaddr, FUTEX_WAKE, uint32_t val);
```

## Descripción

Esta operación despierta como máximo a `val` de los hilos que esperan (por ejemplo, dentro de `FUTEX_WAIT(2const)`) sobre la palabra futex situada en la dirección `uaddr`.

Lo más habitual es especificar `val` como 1 (despertar a un solo hilo en espera) o `INT_MAX` (despertar a todos los hilos en espera).

No se garantiza qué hilos en espera se despertarán (por ejemplo, no se garantiza que un hilo con prioridad de planificación mayor se despierte antes que otro con prioridad menor).

## Valor de retorno

En caso de error se devuelve -1 y se establece `errno` para indicar el error.

En caso de éxito, `FUTEX_WAKE` devuelve el número de hilos en espera que fueron despertados.

## Errores

Vea `futex(2)`.

`EINVAL`

: El kernel detectó una incoherencia entre el estado en espacio de usuario en `uaddr` y el estado del kernel; es decir, detectó un hilo que espera en `FUTEX_LOCK_PI(2const)` o `FUTEX_LOCK_PI2(2const)` sobre `uaddr`.

## Estándares

Linux.

## Historia

Linux 2.6.0.

## Véase también

`futex(2)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->

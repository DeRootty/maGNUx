# FUTEX_LOCK_PI2(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/FUTEX_LOCK_PI2.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright, the authors of the Linux man-pages project. Licencia original: Permiso literal FREELY_REDISTRIBUTABLE (original adjunto: modificación y redistribución libres; sin SPDX declarado).

Fuente exacta: `man/man2const/FUTEX_LOCK_PI2.2const`; SHA-256 `d088e6a9fde3b3dbdd6e0408ae42a56d072d2b6aefb0953f62c03eeb6095ffd6`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 9; segmentos con conservación literal por fragmentos: 0.

## Nombre

`FUTEX_LOCK_PI2` - bloquear un futex con herencia de prioridad

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <linux/futex.h>  /* Definition of FUTEX_* constants */
#include <sys/syscall.h>  /* Definition of SYS_* constants */
#include <unistd.h>
```

```
long syscall(SYS_futex, uint32_t *uaddr, FUTEX_LOCK_PI2, 0,
             const struct timespec *timeout);
```

## Descripción

Esta operación es la misma que `FUTEX_LOCK_PI(2const)`, salvo que se puede seleccionar el reloj con respecto al cual se mide `timeout`.

De forma predeterminada, el tiempo límite absoluto especificado en `timeout` se mide con respecto al reloj `CLOCK_MONOTONIC`.

## Valor de retorno

Vea `FUTEX_LOCK_PI(2const)`.

## Errores

Vea `FUTEX_LOCK_PI(2const)`.

## Estándares

Linux.

## Historia

Linux 5.14.

## Véase también

`futex(2)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->

# FUTEX_WAKE(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/FUTEX_WAKE.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright, the authors of the Linux man-pages project. Licencia original: Permiso literal FREELY_REDISTRIBUTABLE (original adjunto: modificación y redistribución libres; sin SPDX declarado).

Fuente exacta: `man/man2const/FUTEX_WAKE.2const`; SHA-256 `e73819b784c912fd03523bffad3513e34e9c4619f24b2b703472bc0ef52badaf`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 9; segmentos con conservación literal por fragmentos: 0.

## Nombre

`FUTEX_WAKE` - camareros de vela que están dentro `FUTEX_WAIT`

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

Esta operación se despierta a la mayoría de `val` de los camareros que están esperando (por ejemplo, dentro `FUTEX_WAIT(2const)`) en la palabra futex en la dirección `uaddr`.

Más comúnmente, `val` se especifica como 1 (despertando un solo camarero) o `INT_MAX` (despertando todos los camareros).

No se garantiza ninguna garantía sobre qué camareros se desperdician (por ejemplo, no se garantiza que un camarero con una prioridad más alta de programación se desperte en preferencia a un camarero con una prioridad menor).

## Valor de retorno

En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

En caso de éxito, `FUTEX_WAKE` devuelve el número de camareros que fueron despertados.

## Errores

Vea `futex(2)`.

`EINVAL`

: El núcleo detectó una incoherencia entre el estado usuario-espacio a `uaddr` y el estado del núcleo, es decir, detectó un camarero que espera en `FUTEX_LOCK_PI(2const)` o `FUTEX_LOCK_PI2(2const)` en `uaddr`.

## Estándares

Linux.

## Historia

Linux 2.6.0.

## Véase también

`futex(2)`

# FUTEX_REQUEUE(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/FUTEX_REQUEUE.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright, the authors of the Linux man-pages project. Licencia original: Permiso literal FREELY_REDISTRIBUTABLE (original adjunto: modificación y redistribución libres; sin SPDX declarado).

Fuente exacta: `man/man2const/FUTEX_REQUEUE.2const`; SHA-256 `bb5a8c193aa3ff6781121ca8f1c63bef966e62fc4093ae57164eaa89e28e046c`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 9; segmentos con conservación literal por fragmentos: 0.

## Nombre

`FUTEX_REQUEUE` - Desperta algunos camareros, y recuueve otros

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <linux/futex.h>  /* Definition of FUTEX_* constants */
#include <sys/syscall.h>  /* Definition of SYS_* constants */
#include <unistd.h>
```

```
long syscall(SYS_futex, uint32_t *uaddr, FUTEX_REQUEUE,
             uint32_t val, uint32_t val2, uint32_t *uaddr2);
```

## Descripción

Esta operación realiza la misma tarea que `FUTEX_CMP_REQUEUE(2const)`, excepto que la palabra futex no se compara.

## Valor de retorno

En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

En caso de éxito, `FUTEX_REQUEUE` devuelve el número de camareros que fueron despertados.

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

Linux 2.6.0.

## Véase también

`futex(2)`

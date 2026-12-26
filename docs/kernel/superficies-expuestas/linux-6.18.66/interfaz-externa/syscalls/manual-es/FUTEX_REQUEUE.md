# FUTEX_REQUEUE(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/FUTEX_REQUEUE.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright, the authors of the Linux man-pages project. Licencia original: Permiso literal FREELY_REDISTRIBUTABLE (original adjunto: modificación y redistribución libres; sin SPDX declarado).

Fuente exacta: `man/man2const/FUTEX_REQUEUE.2const`; SHA-256 `bb5a8c193aa3ff6781121ca8f1c63bef966e62fc4093ae57164eaa89e28e046c`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 9; segmentos con conservación literal por fragmentos: 0.

## Nombre

`FUTEX_REQUEUE` - despertar a algunos hilos en espera y volver a encolar a otros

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

En caso de error se devuelve -1 y se establece `errno` para indicar el error.

En caso de éxito, `FUTEX_REQUEUE` devuelve el número de hilos en espera que fueron despertados.

## Errores

Véase `futex(2)`.

`EFAULT`

: `uaddr2` no apuntaba a una dirección válida del espacio de usuario.

`EINVAL`

: `uaddr2` no apunta a un objeto válido, es decir, la dirección no está alineada a cuatro bytes.

`EINVAL`

: El kernel detectó una incoherencia entre el estado del espacio de usuario en `uaddr` y el estado del kernel; concretamente, detectó un hilo en espera en `FUTEX_LOCK_PI(2const)` o `FUTEX_LOCK_PI2(2const)` en `uaddr`.

## Estándares

Linux.

## Historia

Linux 2.6.0.

## Véase también

`futex(2)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->

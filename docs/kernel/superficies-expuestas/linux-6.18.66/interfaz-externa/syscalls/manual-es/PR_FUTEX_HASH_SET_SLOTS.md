# PR_FUTEX_HASH_SET_SLOTS(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/PR_FUTEX_HASH_SET_SLOTS.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/PR_FUTEX_HASH_SET_SLOTS.2const`; SHA-256 `c09c4889706ea9e7e8887f2b9476894dcbb837c3c77507bc660f4fc8c86873f7`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 9; segmentos con conservación literal por fragmentos: 0.

## Nombre

`PR_FUTEX_HASH_SET_SLOTS` - establecer el tamaño del hash privado

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <linux/prctl.h>  /* Definition of PR_* constants */
#include <sys/prctl.h>
```

```
int prctl(PR_FUTEX_HASH, PR_FUTEX_HASH_SET_SLOTS,
          unsigned long size, unsigned long flags);
```

## Descripción

Establece el número de entradas que se utilizan para la tabla hash privada.

`size`

: Especifica el tamaño de la tabla hash privada que debe asignarse.

`0`

: Usa la tabla hash global. Este es el comportamiento utilizado antes de Linux 6.17.

`>0`

: Especifica el número de entradas que se asignarán. El valor debe ser una potencia de dos; el mínimo posible es 2. El límite superior depende de la memoria disponible en el sistema. Cada entrada requiere 64 bytes de memoria. Los kernels compilados con `CONFIG_PROVE_LOCKING` consumirán más memoria.

`flags`

El argumento debe ser 0.

## Valor de retorno

En caso de éxito se devuelve 0. En caso de error se devuelve -1 y se establece `errno` para indicar el error.

## Errores

`EINVAL`

: Un argumento es inválido.

`ENOMEM`

: No se puede asignar la memoria.

`EBUSY`

: La tabla hash global está en uso y no puede cambiarse.

## Estándares

Linux.

## Historia

Linux 6.17.

## Véase también

`prctl(2)`, `PR_FUTEX_HASH(2const)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->

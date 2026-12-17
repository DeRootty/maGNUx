# PR_FUTEX_HASH_SET_SLOTS(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/PR_FUTEX_HASH_SET_SLOTS.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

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

Establece el número de ranuras para utilizar para el hah privado.

`size`

: Especifique el tamaño de la hachilla privada para asignar.

`0`

: Usa el hash global. Este es el comportamiento utilizado antes de Linux 6.17.

`>0`

: Especifique el número de ranuras para asignar. El valor debe ser potencia de dos, y el valor más bajo posible es 2. El límite superior depende de la memoria disponible en el sistema. Cada ranura requiere 64 bytes de memoria. Kernels compilados con `CONFIG_PROVE_LOCKING` consumirá más que eso.

`flags`

El argumento debe ser 0.

## Valor de retorno

En caso de éxito, 0 es devuelto. En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

## Errores

`EINVAL`

: Un argumento es inválido.

`ENOMEM`

: No se puede asignar la memoria.

`EBUSY`

: El hash global está en uso y no puede ser cambiado.

## Estándares

Linux.

## Historia

Linux 6.17.

## Véase también

`prctl(2)`, `PR_FUTEX_HASH(2const)`

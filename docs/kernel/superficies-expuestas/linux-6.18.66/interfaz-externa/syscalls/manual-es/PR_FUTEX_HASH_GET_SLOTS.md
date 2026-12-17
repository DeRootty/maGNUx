# PR_FUTEX_HASH_GET_SLOTS(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/PR_FUTEX_HASH_GET_SLOTS.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/PR_FUTEX_HASH_GET_SLOTS.2const`; SHA-256 `6118d0fc84fe2198e6405fd6fcab35d5449cc71aedb606e7b6242eccc5d6f353`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 8; segmentos con conservación literal por fragmentos: 0.

## Nombre

`PR_FUTEX_HASH_GET_SLOTS` - devolver el tamaño de la hah privada

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <linux/prctl.h>  /* Definition of PR_* constants */
#include <sys/prctl.h>
```

```
int prctl(PR_FUTEX_HASH, PR_FUTEX_HASH_GET_SLOTS);
```

## Descripción

Devuelve el tamaño actual de la hachilla privada.

## Valor de retorno

Un valor de 0 significa que no se ha asignado un hash privado y el hash global está en uso.

Un valor √0 especifica el tamaño del hash privado.

En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

## Estándares

Linux.

## Historia

Linux 6.17.

## Véase también

`prctl(2)`, `PR_FUTEX_HASH(2const)`

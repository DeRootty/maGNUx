# PR_CAP_AMBIENT_RAISE(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/PR_CAP_AMBIENT_RAISE.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2015, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/PR_CAP_AMBIENT_RAISE.2const`; SHA-256 `63fcaf470da99b78b9b27b9278043e91758d8ce9916ee3ff2e030e19a48b972a`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 10; segmentos con conservación literal por fragmentos: 0.

## Nombre

`PR_CAP_AMBIENT_RAISE` - añadir al conjunto de capacidades ambientales del hilo llamante

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <linux/prctl.h>  /* Definition of PR_* constants */
#include <sys/prctl.h>
```

```
int prctl(PR_CAP_AMBIENT, PR_CAP_AMBIENT_RAISE, long cap, 0L, 0L);
```

## Descripción

La capacidad especificada en `cap` se añade al conjunto de capacidades ambientales. La capacidad indicada debe estar ya presente tanto en el conjunto permitido como en el conjunto heredable del proceso. Esta operación no se permite si está activado el securebit `SECBIT_NO_CAP_AMBIENT_RAISE`.

## Valor de retorno

En caso de éxito se devuelve 0. En caso de error se devuelve -1 y se establece `errno` para indicar el error.

## Errores

`EINVAL`

: `cap` no especifica una capacidad válida.

`EPERM`

: La capacidad indicada en `cap` no está presente en los conjuntos de capacidades permitido y heredable del proceso, o está activado el securebit `PR_CAP_AMBIENT_LOWER`.

Nota de cotejo: el original menciona `SECBIT_NO_CAP_AMBIENT_RAISE` en Descripción, pero `PR_CAP_AMBIENT_LOWER` en el error `EPERM`. Se conserva esta discrepancia y no se presume equivalencia entre ambos identificadores.

## Versiones

Vea `PR_CAP_AMBIENT(2const)`.

## Estándares

Linux.

## Historia

Linux 4.3.

## Véase también

`prctl(2)`, `PR_CAP_AMBIENT(2const)`, `libcap(3)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->

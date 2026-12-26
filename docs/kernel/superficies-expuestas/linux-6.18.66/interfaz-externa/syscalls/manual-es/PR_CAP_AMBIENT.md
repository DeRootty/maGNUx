# PR_CAP_AMBIENT(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/PR_CAP_AMBIENT.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2015, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/PR_CAP_AMBIENT.2const`; SHA-256 `bf4a0bcbf9e00078e1de5b1947d7e74507dbceba50ccebba9216ce06b5af4fd4`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 10; segmentos con conservación literal por fragmentos: 0.

## Nombre

`PR_CAP_AMBIENT` - consultar o modificar el conjunto de capacidades ambientales del hilo llamante

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <linux/prctl.h>  /* Definition of PR_* constants */
#include <sys/prctl.h>
```

```
int prctl(PR_CAP_AMBIENT, long op, ...);
```

## Descripción

Consulta o modifica el conjunto de capacidades ambientales del hilo llamante, según el valor de `op`, que debe ser uno de los siguientes:

`PR_CAP_AMBIENT_RAISE`

`PR_CAP_AMBIENT_LOWER`

`PR_CAP_AMBIENT_IS_SET`

`PR_CAP_AMBIENT_CLEAR_ALL`

## Valor de retorno

En caso de éxito, se devuelve un valor no negativo. En caso de error se devuelve -1 y se establece `errno` para indicar el error.

## Errores

`EINVAL`

: `op` no es un valor válido.

## Versiones

La biblioteca `libcap(3)` proporciona interfaces de nivel superior basadas en las operaciones anteriores, mediante `cap_get_ambient(3)`, `cap_set_ambient(3)`, y `cap_reset_ambient(3)`.

## Estándares

Linux.

## Historia

Linux 4.3.

## Véase también

`prctl(2)`, `PR_CAP_AMBIENT_RAISE(2const)`, `PR_CAP_AMBIENT_LOWER(2const)`, `PR_CAP_AMBIENT_IS_SET(2const)`, `PR_CAP_AMBIENT_CLEAR_ALL(2const)`, `libcap(3)`, `cap_get_ambient(3)`, `cap_set_ambient(3)`, `cap_reset_ambient(3)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->

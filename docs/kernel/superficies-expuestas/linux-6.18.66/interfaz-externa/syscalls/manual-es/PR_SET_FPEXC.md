# PR_SET_FPEXC(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/PR_SET_FPEXC.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright, Guillem Jover <guillem@hadrons.org>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/PR_SET_FPEXC.2const`; SHA-256 `6163de080cfef6cdf15316fd1297b6fd35792ae6d0140ac423ca0386a5f11d27`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 9; segmentos con conservación literal por fragmentos: 0.

## Nombre

`PR_SET_FPEXC` - establecer el modo de excepciones de coma flotante

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <linux/prctl.h>  /* Definition of PR_* constants */
#include <sys/prctl.h>
```

```
int prctl(PR_SET_FPEXC, unsigned long mode);
```

## Descripción

Establece el modo de excepciones de coma flotante a `mode`, que puede ser uno de los valores siguientes.

`PR_FP_EXC_SW_ENABLE`

: Utiliza `FPEXC` para la habilitación de excepciones de coma flotante.

`PR_FP_EXC_DIV`

: Utiliza `FPEXC` para la división por cero en coma flotante.

`PR_FP_EXC_OVF`

: Utiliza `FPEXC` para el desbordamiento de coma flotante (overflow).

`PR_FP_EXC_UND`

: Utiliza `FPEXC` para el subdesbordamiento de coma flotante (underflow).

`PR_FP_EXC_RES`

: Utiliza `FPEXC` para el resultado inexacto de coma flotante.

`PR_FP_EXC_INV`

: Utiliza `FPEXC` para la operación no válida de coma flotante.

`PR_FP_EXC_DISABLED`

: Utiliza `FPEXC` para las excepciones de coma flotante deshabilitadas.

`PR_FP_EXC_NONRECOV`

: Utiliza `FPEXC` para el modo de excepciones asíncronas no recuperables.

`PR_FP_EXC_ASYNC`

: Utiliza `FPEXC` para el modo de excepciones asíncronas recuperables.

`PR_FP_EXC_PRECISE`

: Utiliza `FPEXC` para el modo de excepciones precisas.

## Valor de retorno

En caso de éxito se devuelve 0. En caso de error se devuelve -1 y se establece `errno` para indicar el error.

## Errores

`EINVAL`

: `mode` no es un valor válido.

## Estándares

Linux. PowerPC solamente.

## Historia

Linux 2.4.21, 2.5.32. (PowerPC)

## Véase también

`prctl(2)`, `PR_GET_FPEXC(2const)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->

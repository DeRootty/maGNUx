# PR_SET_FPEXC(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/PR_SET_FPEXC.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright, Guillem Jover <guillem@hadrons.org>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/PR_SET_FPEXC.2const`; SHA-256 `6163de080cfef6cdf15316fd1297b6fd35792ae6d0140ac423ca0386a5f11d27`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 9; segmentos con conservación literal por fragmentos: 0.

## Nombre

`PR_SET_FPEXC` - establecer el modo de excepción de punto flotante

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

Establecer el modo de excepción de punto flotante a `mode`, que puede ser uno de los siguientes valores.

`PR_FP_EXC_SW_ENABLE`

: Utilizar `FPEXC` para la excepción FP permite.

`PR_FP_EXC_DIV`

: Utilice `FPEXC` para dividir punto flotante por cero.

`PR_FP_EXC_OVF`

: Utilice `FPEXC` para el flujo desbordamiento de punto flotante.

`PR_FP_EXC_UND`

: Utilice `FPEXC` para el flujo de punto flotante.

`PR_FP_EXC_RES`

: Utilice `FPEXC` para el resultado de inexacto de punto flotante.

`PR_FP_EXC_INV`

: Utilice `FPEXC` para el funcionamiento inválido de punto flotante.

`PR_FP_EXC_DISABLED`

: Utilice `FPEXC` para excepciones FP deshabilitadas.

`PR_FP_EXC_NONRECOV`

: Utilice `FPEXC` para el modo de excepción no recuperable async.

`PR_FP_EXC_ASYNC`

: Utilice `FPEXC` para el modo de excepción recuperable async.

`PR_FP_EXC_PRECISE`

: Utilice `FPEXC` para el modo de excepción preciso.

## Valor de retorno

En caso de éxito, 0 es devuelto. En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

## Errores

`EINVAL`

: `mode` no es un valor válido.

## Estándares

Linux. PowerPC solamente.

## Historia

Linux 2.4.21, 2.5.32. (PowerPC)

## Véase también

`prctl(2)`, `PR_GET_FPEXC(2const)`

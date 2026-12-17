# PR_SET_UNALIGN(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/PR_SET_UNALIGN.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright, Guillem Jover <guillem@hadrons.org>; Copyright 2006-2015, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/PR_SET_UNALIGN.2const`; SHA-256 `498f0d7b4262490c2438683f8596af88de73b9a717d2a732ba1fa3c532ca8589`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 9; segmentos con conservación literal por fragmentos: 0.

## Nombre

`PR_SET_UNALIGN` - conjunto de bits de control de acceso no deseado

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <linux/prctl.h>  /* Definition of PR_* constants */
#include <sys/prctl.h>
```

```
int prctl(PR_SET_UNALIGN, unsigned long flag);
```

## Descripción

Establecer bits de control de acceso no deseados a `arg2`.

Pase `PR_UNALIGN_NOPRINT` para corregir silenciosamente los accesos de usuario no deseados, o `PR_UNALIGN_SIGBUS` para generar `SIGBUS` en acceso de usuario no deseado.

Alpha también soporta un indicador adicional con el valor de 4 y ninguna constante llamada correspondiente, que instruye al kernel a no fijar accesos no alineados (es análogo a proporcionar el indicador `UAC_NOFIX` en `SSI_NVPAIRS` operación de la llamada sistema `setsysinfo()` en Tru64).

## Valor de retorno

En caso de éxito, 0 es devuelto. En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

## Errores

`EINVAL`

: `flag` no es un valor válido.

## Estándares

Linux.

## Historia

Sólo en:

•

: ia64, desde Linux 2.3.48

•

: parisc, desde Linux 2.6.15

•

: PowerPC, desde Linux 2.6.18

•

: Alpha, desde Linux 2.6.22

•

: sh, desde Linux 2.6.34

•

: ficha, desde Linux 3.12

## Véase también

`prctl(2)`, `PR_GET_UNALIGN(2const)`

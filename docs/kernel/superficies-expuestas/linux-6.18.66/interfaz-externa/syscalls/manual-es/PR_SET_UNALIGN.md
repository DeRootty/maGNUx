# PR_SET_UNALIGN(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/PR_SET_UNALIGN.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright, Guillem Jover <guillem@hadrons.org>; Copyright 2006-2015, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/PR_SET_UNALIGN.2const`; SHA-256 `498f0d7b4262490c2438683f8596af88de73b9a717d2a732ba1fa3c532ca8589`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 9; segmentos con conservación literal por fragmentos: 0.

## Nombre

`PR_SET_UNALIGN` - establecer bits de control del acceso no alineado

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

Establece los bits de control de acceso no alineado al valor de `arg2` (argumento `flag` en la sinopsis).

Pásese `PR_UNALIGN_NOPRINT` para corregir sin aviso los accesos no alineados en espacio de usuario, o `PR_UNALIGN_SIGBUS` para generar `SIGBUS` cuando se produzca un acceso no alineado en espacio de usuario.

Alpha también admite un indicador adicional de valor 4 sin constante nominal correspondiente, que ordena al kernel no corregir los accesos no alineados (es análogo a proporcionar `UAC_NOFIX` en la operación `SSI_NVPAIRS` de la llamada al sistema `setsysinfo()` de Tru64).

## Valor de retorno

En caso de éxito se devuelve 0. En caso de error se devuelve -1 y se establece `errno` para indicar el error.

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

: tile, desde Linux 3.12

## Véase también

`prctl(2)`, `PR_GET_UNALIGN(2const)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->

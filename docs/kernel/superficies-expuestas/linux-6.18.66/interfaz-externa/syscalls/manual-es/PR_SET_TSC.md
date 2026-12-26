# PR_SET_TSC(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/PR_SET_TSC.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2008, Erik Bosman <ejbosman@cs.vu.nl>; Copyright 2008-2015, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/PR_SET_TSC.2const`; SHA-256 `b91ca6b702e3fd58fde5c75568cf1e8d8935a2fda298d9f365dff7f63fa8518a`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 9; segmentos con conservación literal por fragmentos: 0.

## Nombre

`PR_SET_TSC` - cambiar si el proceso puede leer el contador de marcas de tiempo

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <linux/prctl.h>  /* Definition of PR_* constants */
#include <sys/prctl.h>
```

```
int prctl(PR_SET_TSC, long flag);
```

## Descripción

Establece el estado del indicador que determina si el proceso puede leer el contador de marcas de tiempo (TSC). Pase `PR_TSC_ENABLE` en `flag` para permitir su lectura, o `PR_TSC_SIGSEGV` para generar una señal `SIGSEGV` cuando el proceso intente leer el contador.

## Valor de retorno

En caso de éxito se devuelve 0. En caso de error se devuelve -1 y se establece `errno` para indicar el error.

## Errores

`EINVAL`

: `flag` no es un valor válido.

## Estándares

Linux. x86 solamente.

## Historia

Linux 2.6.26 (x86).

## Véase también

`prctl(2)`, `PR_GET_TSC(2const)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->

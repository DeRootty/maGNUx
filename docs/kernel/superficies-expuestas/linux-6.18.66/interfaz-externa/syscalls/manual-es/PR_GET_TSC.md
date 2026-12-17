# PR_GET_TSC(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/PR_GET_TSC.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2008, Erik Bosman <ejbosman@cs.vu.nl>; Copyright 2008-2015, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/PR_GET_TSC.2const`; SHA-256 `b9caa7ee5f5b4765ddaf6b7d1d5f4813234cb362593cd78050ac7c89babc649e`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 9; segmentos con conservación literal por fragmentos: 0.

## Nombre

`PR_GET_TSC` - conseguir el contador de horarios se puede leer

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <linux/prctl.h>  /* Definition of PR_* constants */
#include <sys/prctl.h>
```

```
int prctl(PR_GET_TSC, int *flag);
```

## Descripción

Devuelve el estado de el indicador determinando si el contador de horarios puede ser leído, en la ubicación señalada por `flag`.

## Valor de retorno

En caso de éxito, 0 es devuelto. En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

## Errores

`EFAULT`

: `flag` es una dirección inválida.

## Estándares

Linux. x86 solamente.

## Historia

Linux 2.6.26 (x86).

## Véase también

`prctl(2)`, `PR_SET_TSC(2const)`

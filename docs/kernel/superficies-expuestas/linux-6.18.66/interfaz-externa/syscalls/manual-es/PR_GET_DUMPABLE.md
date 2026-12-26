# PR_GET_DUMPABLE(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/PR_GET_DUMPABLE.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2002-2015, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/PR_GET_DUMPABLE.2const`; SHA-256 `63e6369e8857ae635950a84706d0c666e5876068ada75220adf0a946219d0577`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 8; segmentos con conservación literal por fragmentos: 1.

## Nombre

`PR_GET_DUMPABLE` - obtener el atributo «dumpable» del proceso llamante

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <linux/prctl.h>  /* Definition of PR_* constants */
#include <sys/prctl.h>
```

```
int prctl(PR_GET_DUMPABLE);
```

## Descripción

Devuelve el estado actual del atributo «dumpable» (posibilidad de volcado) del proceso llamante. Véase `PR_SET_DUMPABLE(2const)`.

## Valor de retorno

En caso de éxito, devuelve el valor descrito anteriormente. En caso de error se devuelve -1 y se establece `errno` para indicar el error.

## Estándares

Linux.

## Historia

Linux 2.3.20.

## Véase también

`prctl(2)`, `PR_SET_DUMPABLE(2const)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->

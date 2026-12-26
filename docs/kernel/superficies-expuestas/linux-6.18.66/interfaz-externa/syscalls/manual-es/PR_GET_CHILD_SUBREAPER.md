# PR_GET_CHILD_SUBREAPER(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/PR_GET_CHILD_SUBREAPER.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2012-2015, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/PR_GET_CHILD_SUBREAPER.2const`; SHA-256 `f5683810bcc0718e39d3de5ad7704963d8481196159af3e365986b68a4f6a5dd`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 9; segmentos con conservación literal por fragmentos: 0.

## Nombre

`PR_GET_CHILD_SUBREAPER` - obtener el atributo de subrecolector de procesos hijos (child subreaper) del proceso llamante

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <linux/prctl.h>  /* Definition of PR_* constants */
#include <sys/prctl.h>
```

```
int prctl(PR_GET_CHILD_SUBREAPER, int *isset);
```

## Descripción

Devuelve la configuración de «child subreaper» del proceso llamante en la posición de memoria apuntada por `isset`.

Nota de terminología: se conserva «child subreaper» como nombre del atributo. Su significado se desarrolla en [`PR_SET_CHILD_SUBREAPER(2const)`](PR_SET_CHILD_SUBREAPER.md): un proceso que ejerce el papel de `init` respecto de sus descendientes.

## Valor de retorno

En caso de éxito se devuelve 0. En caso de error se devuelve -1 y se establece `errno` para indicar el error.

## Errores

`EFAULT`

: `isset` es una dirección inválida.

## Estándares

Linux.

## Historia

Linux 3.4.

## Véase también

`prctl(2)`, `PR_SET_CHILD_SUBREAPER(2const)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->

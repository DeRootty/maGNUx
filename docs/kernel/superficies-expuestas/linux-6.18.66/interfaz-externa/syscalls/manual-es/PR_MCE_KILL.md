# PR_MCE_KILL(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/PR_MCE_KILL.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2010, Andi Kleen <andi@firstfloor.org>; Copyright 2012-2015, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/PR_MCE_KILL.2const`; SHA-256 `ebe1397ec6da7f8e625b74b8037a297fc9fb29c094c543d0b259b5186e36df96`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 9; segmentos con conservación literal por fragmentos: 0.

## Nombre

`PR_MCE_KILL` - establecer la política de terminación ante corrupción de memoria detectada por machine check

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <linux/prctl.h>  /* Definition of PR_* constants */
#include <sys/prctl.h>
```

```
int prctl(PR_MCE_KILL, long op, ...);
```

## Descripción

Establece la política de terminación ante corrupción de memoria detectada por machine check para el hilo llamante.

`op` es una de las siguientes operaciones:

`PR_MCE_KILL_CLEAR`

`PR_MCE_KILL_SET`

Los procesos hijos heredan la política.

## Valor de retorno

En caso de éxito se devuelve 0. En caso de error se devuelve -1 y se establece `errno` para indicar el error.

## Errores

`EINVAL`

: `op` no es un valor válido.

## Estándares

Linux.

## Historia

Linux 2.6.32.

## Véase también

`prctl(2)`, `PR_MCE_KILL_CLEAR(2const)`, `PR_MCE_KILL_SET(2const)`, `PR_MCE_KILL_GET(2const)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->

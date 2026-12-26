# PR_SET_KEEPCAPS(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/PR_SET_KEEPCAPS.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2002-2015, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/PR_SET_KEEPCAPS.2const`; SHA-256 `beac755b1c27add85d601ca7abff7dceee6c00d1ad17f741dce5d076b0050d62`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 9; segmentos con conservación literal por fragmentos: 0.

## Nombre

`PR_SET_KEEPCAPS` - establecer el estado del indicador de conservación de capacidades

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <linux/prctl.h>  /* Definition of PR_* constants */
#include <sys/prctl.h>
```

```
int prctl(PR_SET_KEEPCAPS, long state);
```

## Descripción

Establece el estado del indicador de conservación de capacidades (keep capabilities) del hilo llamante. Su efecto se describe en `capabilities(7)`. `state` debe ser `0L` (desactivar el indicador) o `1L` (activarlo). El valor de conservación de capacidades se restablecerá a 0 en las llamadas posteriores a `execve(2)`.

## Valor de retorno

En caso de éxito se devuelve 0. En caso de error se devuelve -1 y se establece `errno` para indicar el error.

## Errores

`EINVAL`

: `state` no es un valor válido.

`EPERM`

: El indicador `SECBIT_KEEP_CAPS_LOCKED` del llamante está activado (véase `capabilities(7)`).

## Estándares

Linux.

## Historia

Linux 2.2.18.

## Véase también

`prctl(2)`, `PR_GET_KEEPCAPS(2const)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->

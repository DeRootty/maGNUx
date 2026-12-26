# PR_CAP_AMBIENT_IS_SET(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/PR_CAP_AMBIENT_IS_SET.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2015, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/PR_CAP_AMBIENT_IS_SET.2const`; SHA-256 `53475cd5459d7628b22f4722ca1fb000eebec2ed2d8ba73a9dc7294f06b1ba25`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 10; segmentos con conservación literal por fragmentos: 0.

## Nombre

`PR_CAP_AMBIENT_IS_SET` - consultar el conjunto de capacidades ambientales del hilo llamante

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <linux/prctl.h>  /* Definition of PR_* constants */
#include <sys/prctl.h>
```

```
int prctl(PR_CAP_AMBIENT, PR_CAP_AMBIENT_IS_SET, long cap, 0L, 0L);
```

## Descripción

Esta llamada devuelve 1 si la capacidad indicada en `cap` pertenece al conjunto de capacidades ambientales y 0 si no pertenece.

## Valor de retorno

En caso de éxito, esta llamada devuelve el valor booleano descrito anteriormente. En caso de error se devuelve -1 y se establece `errno` para indicar el error.

## Errores

`EINVAL`

: `cap` no especifica una capacidad válida.

## Versiones

Vea `PR_CAP_AMBIENT(2const)`.

## Estándares

Linux.

## Historia

Linux 4.3.

## Véase también

`prctl(2)`, `PR_CAP_AMBIENT(2const)`, `libcap(3)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->

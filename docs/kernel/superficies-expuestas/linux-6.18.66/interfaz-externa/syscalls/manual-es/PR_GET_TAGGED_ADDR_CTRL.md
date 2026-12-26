# PR_GET_TAGGED_ADDR_CTRL(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/PR_GET_TAGGED_ADDR_CTRL.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2020, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/PR_GET_TAGGED_ADDR_CTRL.2const`; SHA-256 `6101e41754191bb9305fdef72d2e4927e5bdc5b68a20604289d75874ceef65e4`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 10; segmentos con conservación literal por fragmentos: 0.

## Nombre

`PR_GET_TAGGED_ADDR_CTRL` - obtener el modo de direcciones etiquetadas del hilo llamante

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <linux/prctl.h>  /* Definition of PR_* constants */
#include <sys/prctl.h>
```

```
int prctl(PR_GET_TAGGED_ADDR_CTRL, 0L, 0L, 0L, 0L);
```

## Descripción

Devuelve el modo actual de direcciones etiquetadas para el hilo invocante.

La llamada devuelve un valor no negativo que describe el modo actual de direcciones etiquetadas, codificado de la misma manera que el argumento `mode` de `PR_SET_TAGGED_ADDR_CTRL(2const)`.

## Valor de retorno

En caso de éxito, esta llamada devuelve el valor no negativo descrito anteriormente. En caso de error se devuelve -1 y se establece `errno` para indicar el error.

## Errores

Esta función está deshabilitada o no es compatible con el kernel, o está deshabilitada mediante `/proc/sys/abi/tagged_addr_disabled`.

## Archivos

`/proc/sys/abi/tagged_addr_disabled`

## Estándares

Linux. arm64 solamente.

## Historia

Linux 5.4 (arm64).

## Véase también

`prctl(2)`, `PR_SET_TAGGED_ADDR_CTRL(2const)`

Para más información, consulte el archivo fuente del núcleo `Documentation/arm64/tagged-address-abi.rst`.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->

# PR_SVE_GET_VL(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/PR_SVE_GET_VL.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2020, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/PR_SVE_GET_VL.2const`; SHA-256 `8e0a11f0a3cd31e1f5fbe3f8e72c68aeb41055e540235a849a193dd2a1dd8962`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 10; segmentos con conservación literal por fragmentos: 0.

## Nombre

`PR_SVE_GET_VL` - obtener la longitud de vector `SVE` del hilo

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <linux/prctl.h>  /* Definition of PR_* constants */
#include <sys/prctl.h>
```

```
int prctl(PR_SVE_GET_VL);
```

## Descripción

Obtiene la configuración actual de la longitud de vector `SVE` del hilo.

Esta operación devuelve un valor no negativo que describe la configuración actual. Los bits correspondientes a `PR_SVE_VL_LEN_MASK` contienen la longitud de vector configurada actualmente, en bytes. El bit correspondiente a `PR_SVE_VL_INHERIT` indica si la longitud de vector se heredará a través de `execve(2)`.

## Valor de retorno

En caso de éxito, `PR_SVE_GET_VL` devuelve el valor no negativo descrito anteriormente. En caso de error se devuelve -1 y se establece `errno` para indicar el error.

## Errores

`EINVAL`

: `SVE` no está disponible en esta plataforma.

## Estándares

Linux. arm64 solamente.

## Historia

Linux 4.15 (arm64).

## Advertencias

No hay manera de determinar si hay un cambio de longitud vectorial pendiente que aún no ha tenido efecto.

## Véase también

`prctl(2)`, `PR_SVE_SET_VL(2const)`

Para más información, consulte el archivo fuente del núcleo `Documentation/arch/arm64/sve.rst`.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->

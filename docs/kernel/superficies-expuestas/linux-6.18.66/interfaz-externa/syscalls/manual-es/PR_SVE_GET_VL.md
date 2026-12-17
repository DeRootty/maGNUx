# PR_SVE_GET_VL(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/PR_SVE_GET_VL.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2020, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/PR_SVE_GET_VL.2const`; SHA-256 `8e0a11f0a3cd31e1f5fbe3f8e72c68aeb41055e540235a849a193dd2a1dd8962`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 10; segmentos con conservación literal por fragmentos: 0.

## Nombre

`PR_SVE_GET_VL` - conseguir el hilo `SVE` longitud vectorial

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

Consiga la configuración actual de longitud de vector `SVE`.

Esta operación devuelve un valor no negativo que describe la configuración `current`. Los bits correspondientes a `PR_SVE_VL_LEN_MASK` contienen los bytes de longitud vectorial configurados actualmente. La bit correspondiente a `PR_SVE_VL_INHERIT` indica si la longitud vectorial será heredada a través de `execve(2)`.

## Valor de retorno

En caso de éxito, `PR_SVE_GET_VL`, devuelve los valores no negativos descritos anteriormente. En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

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

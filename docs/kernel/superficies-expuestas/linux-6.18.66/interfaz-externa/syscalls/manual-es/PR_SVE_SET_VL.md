# PR_SVE_SET_VL(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/PR_SVE_SET_VL.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2020, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/PR_SVE_SET_VL.2const`; SHA-256 `16d4d519437f3f5a9ceef4bb86ef00b3d97d3f785731bc54de294bf202f6cda1`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 11; segmentos con conservación literal por fragmentos: 1.

## Nombre

`PR_SVE_SET_VL` - establecer la longitud vectorial SVE del hilo

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <linux/prctl.h>  /* Definition of PR_* constants */
#include <sys/prctl.h>
```

```
int prctl(PR_SVE_SET_VL, unsigned long val);
```

## Descripción

Configura la longitud vectorial SVE del hilo según lo especificado en `val`.

Los bits de `val` correspondientes a `PR_SVE_VL_LEN_MASK` deben establecerse a la longitud vectorial deseada, expresada en bytes. Esto se interpreta como un límite superior: el kernel seleccionará la mayor longitud de vector disponible que no exceda el valor especificado. En particular, especificar `SVE_VL_MAX` (definido en `<asm/sigcontext.h>`) en los bits de `PR_SVE_VL_LEN_MASK` solicita la longitud vectorial máxima admitida.

Además, los otros bits de `val` deben ser fijados a una de las siguientes combinaciones de indicadores:

`0L`

: Realizar el cambio inmediatamente. En el siguiente `execve(2)` en el hilo, la longitud del vector se restablecerá al valor configurado en `/proc/sys/abi/sve_default_vector_length`.

`PR_SVE_VL_INHERIT`

: Realizar el cambio inmediatamente. Las llamadas posteriores `execve(2)` preservarán la nueva longitud vectorial.

`PR_SVE_SET_VL_ONEXEC`

: Aplaza el cambio para que se aplique en la siguiente llamada a `execve(2)` del hilo. Las llamadas a `execve(2)` posteriores a esa restablecerán la longitud vectorial al valor configurado en `/proc/sys/abi/sve_default_vector_length`.

`PR_SVE_SET_VL_ONEXEC | PR_SVE_VL_INHERIT`

: Aplaza el cambio para que se aplique en la siguiente llamada a `execve(2)` del hilo. Las llamadas a `execve(2)` posteriores a esa conservarán la nueva longitud vectorial.

En todos los casos se cancela cualquier cambio aplazado que estuviera pendiente anteriormente.

En caso de éxito, se devuelve un valor no negativo que describe la configuración seleccionada. Si `PR_SVE_SET_VL_ONEXEC` estaba incluido en `val`, la configuración descrita por el retorno surtirá efecto en el siguiente `execve(2)`. De lo contrario, la configuración ya está en vigor cuando retorna la llamada `PR_SVE_SET_VL`. En ambos casos, el valor se codifica igual que el retorno de `PR_SVE_GET_VL`. No hay indicador explícito en el valor de retorno que corresponda a `PR_SVE_SET_VL_ONEXEC`.

La configuración (incluyendo cualquier cambio aplazado pendiente) se hereda a través de `fork(2)` y `clone(2)`.

## Valor de retorno

En caso de éxito, `PR_SVE_SET_VL` devuelve el valor no negativo descrito anteriormente. En caso de error se devuelve -1 y se establece `errno` para indicar el error.

## Errores

`EINVAL`

: `SVE` no está disponible en esta plataforma.

`EINVAL`

: El valor en los bits de `val` correspondiente a `PR_SVE_VL_LEN_MASK` está fuera de la gama [`SVE_VL_MIN`, `SVE_VL_MAX`] o no es un múltiplo de 16.

`EINVAL`

: Los otros bits de `val` son inválidos o no soportados.

## Archivos

`/proc/sys/abi/sve_default_vector_length`

## Estándares

Linux. arm64 solamente.

## Historia

Linux 4.15 (arm64).

## Advertencias

Como el compilador o el entorno de ejecución pueden estar utilizando SVE, realizar esta llamada sin el indicador `PR_SVE_SET_VL_ONEXEC` puede provocar el fallo del proceso invocante. Las condiciones para utilizarla de forma segura son complejas y dependen del sistema. No la utilice a menos que sepa realmente lo que está haciendo.

## Véase también

`prctl(2)`, `PR_SVE_GET_VL(2const)`

Para más información, consulte el archivo fuente del núcleo `Documentation/arch/arm64/sve.rst`.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->

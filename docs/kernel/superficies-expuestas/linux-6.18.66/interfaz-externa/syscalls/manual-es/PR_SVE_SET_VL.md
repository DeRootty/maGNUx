# PR_SVE_SET_VL(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/PR_SVE_SET_VL.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2020, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/PR_SVE_SET_VL.2const`; SHA-256 `16d4d519437f3f5a9ceef4bb86ef00b3d97d3f785731bc54de294bf202f6cda1`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 11; segmentos con conservación literal por fragmentos: 1.

## Nombre

`PR_SVE_SET_VL` - establecer el hilo `SVE` longitud vectorial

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

Configurar la longitud del vector `SVE` del hilo, según lo especificado por `val`.

Los bits de `val` correspondientes a `PR_SVE_VL_LEN_MASK` deben ser fijados a los bytes de longitud vectorial deseados. Esto se interpreta como un límite superior: el kernel seleccionará la mayor longitud de vector disponible que no exceda el valor especificado. En particular, especificando `SVE_VL_MAX` (definido en `<asm/sigcontext.h>)` para los bits `PR_SVE_VL_LEN_MASK` solicita la longitud máxima de vector soportada.

Además, los otros bits de `val` deben ser fijados a una de las siguientes combinaciones de indicadores:

`0L`

: Realizar el cambio inmediatamente. En el siguiente `execve(2)` en el hilo, la longitud del vector se restablecerá al valor configurado en `/proc/sys/abi/sve_default_vector_length`.

`PR_SVE_VL_INHERIT`

: Realizar el cambio inmediatamente. Las llamadas posteriores `execve(2)` preservarán la nueva longitud vectorial.

`PR_SVE_SET_VL_ONEXEC`

: Aplazar el cambio, de modo que se realiza en el siguiente `execve(2)` en el hilo. Además `execve(2)` llamadas se restablecerá la longitud del vector al valor configurado en `/proc/sys/abi/sve_default_vector_length`.

`PR_SVE_SET_VL_ONEXEC | PR_SVE_VL_INHERIT`

: Aplaza el cambio, de modo que se realiza en el siguiente `execve(2)` en el hilo. Además `execve(2)` llamadas preservarán la nueva longitud del vector.

En todos los casos, se cancela cualquier cambio aplazado que haya sido previamente pendiente.

En cuanto al éxito, se devuelve un valor no negativo que describe el `selected` configuración. `PR_SVE_SET_VL_ONEXEC` se incluyó en `val`, entonces la configuración descrita por el valor de retorno tendrá efecto en el siguiente `execve(2)`. De lo contrario, la configuración ya está en vigor cuando la `PR_SVE_SET_VL` la llamada regresa. En cualquier caso, el valor se codifica de la misma manera que el valor de retorno `PR_SVE_GET_VL`. Tenga en cuenta que no hay un indicador explícita en el valor de retorno correspondiente a `PR_SVE_SET_VL_ONEXEC`.

La configuración (incluyendo cualquier cambio aplazado pendiente) se hereda a través de `fork(2)` y `clone(2)`.

## Valor de retorno

En caso de éxito, `PR_SVE_SET_VL` devuelve el valor no negativo descrito anteriormente. En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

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

Debido a que el compilador o entorno de tiempo de ejecución puede estar utilizando `SVE`, usando esta llamada sin el indicador `PR_SVE_SET_VL_ONEXEC` puede chocar el proceso invocante. Las condiciones para utilizarlo son seguras y dependientes del sistema. No lo use a menos que realmente sepa lo que está haciendo.

## Véase también

`prctl(2)`, `PR_SVE_GET_VL(2const)`

Para más información, consulte el archivo fuente del núcleo `Documentation/arch/arm64/sve.rst`.

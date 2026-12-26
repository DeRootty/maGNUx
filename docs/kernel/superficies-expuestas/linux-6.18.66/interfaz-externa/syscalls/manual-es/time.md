# time(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/time.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 1992, Drew Eckhardt <drew@cs.colorado.edu>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/time.2`; SHA-256 `308a6a4d4e829cd497dfc759427d17074e64e6f6d6d1621108ac864f969a28df`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 11; segmentos con conservación literal por fragmentos: 3.

## Nombre

`time` - obtener el tiempo en segundos

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <time.h>
```

```
time_t time(time_t *_Nullable tloc);
```

## Descripción

`time()` devuelve el tiempo como el número de segundos desde la época, 1970-01-01 00:00:00 +0000 (`UTC`).

Si `tloc` no es `NULL`, el valor de retorno también se almacena en la memoria señalada por `tloc`.

## Valor de retorno

En caso de éxito, se devuelve el tiempo en segundos desde la época (Epoch). En caso de error, `((time_t) -1)` es devuelto, y `errno` se establece para indicar el error.

## Errores

`EOVERFLOW`

: El tiempo no puede representarse como un valor `time_t`. Esto puede suceder si un ejecutable con `time_t` de 32 bits se ejecuta en un kernel de 64 bits cuando la fecha y hora son 2038-01-19 03:14:08 UTC o posteriores. No obstante, cuando el tiempo del sistema queda fuera del intervalo de `time_t` en otras situaciones, el comportamiento es indefinido.

`EFAULT`

: `tloc` apunta fuera del espacio de direcciones accesible del proceso (pero ver `BUGS`).

: En los sistemas en los que la función de envoltura de la biblioteca C `time()` invoca una implementación proporcionada por la `vdso(7)` (de modo que no se produce una entrada al kernel mediante trap), una dirección inválida puede desencadenar en su lugar una señal `SIGSEGV`.

## Versiones

POSIX.1 define los segundos desde la época mediante una fórmula que aproxima el número de segundos entre un instante especificado y la época. La fórmula tiene en cuenta que todos los años divisibles por 4 son bisiestos, pero los divisibles por 100 no lo son a menos que también sean divisibles por 400, en cuyo caso sí son bisiestos. Este valor no equivale al número real de segundos entre el instante y la época, debido a los segundos intercalares y porque no se exige que los relojes del sistema estén sincronizados con una referencia estándar. Los sistemas Linux normalmente cumplen el requisito de POSIX de ignorar los segundos intercalares para que los sistemas conformes interpreten este valor de forma coherente; véase POSIX.1-2018 Rationale A.4.16.

Las aplicaciones que se pretenden ejecutar después de 2038 deberían utilizar ABI con `time_t` de más de 32 bits; ver `time_t(3type)`.

### Diferencias entre la biblioteca C y el kernel

En algunas arquitecturas, se proporciona una implementación de `time()` en la `vdso(7)`.

## Estándares

`C11`, `POSIX.1`-2024.

## Historia

SVr4, 4.3BSD, `C89`, `POSIX.1`-2001, V7.

## Fallos

Los retornos de error de esta llamada al sistema son indistinguibles de retornos exitosos que indican un instante unos segundos anterior a la época, por lo que la función envoltorio de la biblioteca C nunca establece `errno` como resultado de esta llamada.

El argumento `tloc` está en desuso y debería ser siempre `NULL` en código nuevo. Cuando `tloc` es `NULL`, la llamada no puede fallar.

## Véase también

`date(1)`, `gettimeofday(2)`, `ctime(3)`, `ftime(3)`, `time(7)`, `vdso(7)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->

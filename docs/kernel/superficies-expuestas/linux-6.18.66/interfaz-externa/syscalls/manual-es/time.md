# time(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/time.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 1992, Drew Eckhardt <drew@cs.colorado.edu>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/time.2`; SHA-256 `308a6a4d4e829cd497dfc759427d17074e64e6f6d6d1621108ac864f969a28df`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 11; segmentos con conservación literal por fragmentos: 3.

## Nombre

`time` - conseguir tiempo en segundos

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

Si `tloc` no es-`NULL`, el valor de retorno también se almacena en la memoria señalada por `tloc`.

## Valor de retorno

En cuanto al éxito, el valor del tiempo en segundos desde que se devuelve la Época. En caso de error, `((time_t) -1)` es devuelto, y `errno` se establece para indicar el error.

## Errores

`EOVERFLOW`

: El tiempo no puede ser representado como `time_t` esto puede suceder si un ejecutable con 32-bito `time_t` se ejecuta en un 64-bit kernel cuando el tiempo es 2038-01-19 03:14:08 `UTC` o más tarde. Sin embargo, cuando el tiempo del sistema está fuera de `time_t` rango en otras situaciones, el comportamiento es indefinido.

`EFAULT`

: `tloc` puntos fuera de su espacio de dirección accesible (pero ver `BUGS`).

: En los sistemas en los que la función de envoltura de la biblioteca C `time()` invoca una implementación proporcionada por la `vdso(7)` (para que no haya trampa en el núcleo), una dirección inválida puede desencadenar una señal `SIGSEGV`.

## Versiones

`POSIX.1` define segundos desde la época usando una fórmula que aproxima el número de segundos entre un tiempo especificado y la época. Esta fórmula tiene en cuenta los hechos que todos los años que son incluso divisibles por 4 son años de salto, pero años que son uniformemente divisibles por 100 no son años de salto a menos que sean también divisibles por 400, en cuyo caso son años de salto. Este valor no es el mismo que el número real de segundos entre el tiempo y la época, debido a segundos de salto y porque los relojes del sistema no son necesarios para ser sincronizados con una referencia estándar. Los sistemas Linux normalmente siguen el `POSIX` requisito de que este valor ignore los segundos bisiestos, de modo que los sistemas de conformación lo interpreten de forma consistente; véase `POSIX.1`-2018 Rationale A.4.16.

Las aplicaciones que se pretenden ejecutar después de 2038 deben utilizar ABIs con `time_t` más ancho que 32 bits; ver `time_t(3type)`.

### Diferencias de biblioteca/canal C

En algunas arquitecturas, se proporciona una implementación de `time()` en la `vdso(7)`.

## Estándares

`C11`, `POSIX.1`-2024.

## Historia

SVr4, 4.3BSD, `C89`, `POSIX.1`-2001, V7.

## Fallos

Los errores de esta llamada al sistema son indistinguibles de informes exitosos que el tiempo es unos segundos `before` el Époch, por lo que la función de envoltorio de la biblioteca C nunca establece `errno` como resultado de esta llamada.

El argumento `tloc` es obsolescente y siempre debe ser `NULL` en nuevo código. Cuando `tloc` es `NULL`, la llamada no puede fallar.

## Véase también

`date(1)`, `gettimeofday(2)`, `ctime(3)`, `ftime(3)`, `time(7)`, `vdso(7)`

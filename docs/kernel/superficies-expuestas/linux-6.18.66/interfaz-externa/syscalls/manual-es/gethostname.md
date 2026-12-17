# gethostname(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/gethostname.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 1993, Rickard E. Faith <faith@cs.unc.edu>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/gethostname.2`; SHA-256 `e923fe869dee5ceb047f09e9692c065516c2d49f0738bab99808d358edb564c9`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 10; segmentos con conservación literal por fragmentos: 1.

## Nombre

`gethostname, sethostname` - nombre de host de inicio

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <unistd.h>
```

```
int gethostname(char *name, size_t size);
int sethostname(const char *name, size_t size);
```

Requisitos para el análisis de imágenes para el macro (ver `feature_test_macros(7)`):

`gethostname()`:

```


    _XOPEN_SOURCE >= 500 || _POSIX_C_SOURCE >= 200112L

        || /* glibc 2.19 and earlier */ _BSD_SOURCE
```

`sethostname()`:

```


    Since glibc 2.21:

        _DEFAULT_SOURCE

    In glibc 2.19 and 2.20:

        _DEFAULT_SOURCE || (_XOPEN_SOURCE && _XOPEN_SOURCE < 500)

    Up to and including glibc 2.19:

        _BSD_SOURCE || (_XOPEN_SOURCE && _XOPEN_SOURCE < 500)
```

## Descripción

Estas llamadas al sistema se utilizan para acceder o cambiar el nombre de host del sistema. Más precisamente, funcionan en el nombre de host asociado con el espacio de llamadas `UTS`.

`sethostname()` establece el nombre de host al valor dado en el array de caracteres `name`. El argumento `size` especifica el número de bytes en `name`. (Así, `name` no requiere un byte null terminante.)

`gethostname()` devuelve el nombre de host null-terminated en el array de caracteres `name`, que tiene un tamaño de `size` bytes. Si el nombre de host null-terminated es demasiado grande para caber, entonces el nombre es truncado, y no se devuelve ningún error (pero vea `VERSIONS` abajo). `POSIX.1` dice que si tal truncación ocurre, entonces no se especifica si el buffer devuelto incluye un

## Valor de retorno

En caso de éxito, se devuelve cero. En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

## Errores

`EFAULT`

: `name` es una dirección inválida.

`EINVAL`

: `size` es negativa o, para `sethostname()`, `size` es mayor que el tamaño máximo permitido.

`ENAMETOOLONG`

: (glibc `gethostname()`) `size` es más pequeño que el tamaño real. (Antes de glibc 2.1, glibc utiliza `EINVAL` para este caso.)

`EPERM`

: Para `sethostname()`, el callador no tenía la capacidad `CAP_SYS_ADMIN` en el espacio de nombres de usuario asociado con su espacio de nombres `UTS` (ver `namespaces(7)`).

## Versiones

SUSv2 garantiza que "los nombres de búsqueda se limitan a 255 bytes". `POSIX.1` garantiza que "los nombres de búsqueda (no incluyendo el byte null terminante) se limitan a `HOST_NAME_MAX` bytes".En Linux, `HOST_NAME_MAX` se define con el valor 64, que ha sido el límite desde Linux 1.0 (los núcleos más cercanos impusieron un límite de 8 bytes).

### Diferencias de biblioteca/canal C

El `GNU` La biblioteca C no emplea la `gethostname()` llamada al sistema; en lugar de ello, implementa `gethostname()` como una función de biblioteca que llama `uname(2)` y copias hasta `size` bytes from the returned `nodename` sobre el terreno en `name`. Habiendo realizado la copia, la función entonces comprueba si la longitud de la `nodename` era mayor o igual a `size`, y si es, entonces la función vuelve -1 con `errno` establecido `ENAMETOOLONG`; en este caso, un byte null terminante no está incluido en el devuelto `name`.

## Estándares

`gethostname()`

: `POSIX.1`-2024.

`sethostname()`

: Ninguno.

## Historia

`gethostname()`

: 4.2BSD, SVr4, `POSIX.1`-2001.

`sethostname()`

: 4.2BSD, SVr4.

Versiones de glibc antes de glibc 2.2 manejar el caso donde la longitud de la `nodename` era mayor o igual a `size` de manera diferente: nada se copia en `name` y la función devuelve -1 con `errno` con set a `ENAMETOOLONG`.

## Véase también

`hostname(1)`, `getdomainname(2)`, `setdomainname(2)`, `uname(2)`, `uts_namespaces(7)`

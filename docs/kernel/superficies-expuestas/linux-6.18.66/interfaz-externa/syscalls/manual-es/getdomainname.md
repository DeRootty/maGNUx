# getdomainname(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/getdomainname.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 1993, Rickard E. Faith <faith@cs.unc.edu>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/getdomainname.2`; SHA-256 `b44a418bc6586cf0180f2b4efcca5cd64ebc236eef215334f2348af51b42448f`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 10; segmentos con conservación literal por fragmentos: 0.

## Nombre

`getdomainname, setdomainname` - get/set `NIS` nombre de dominio

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <unistd.h>
```

```
int getdomainname(size_t size;
                  char name[size], size_t size);
int setdomainname(size_t size;
                  const char name[size], size_t size);
```

Requisitos para el análisis de imágenes para el macro (ver `feature_test_macros(7)`):

`getdomainname()`, `setdomainname()`:

```


    Since glibc 2.21:

        _DEFAULT_SOURCE

    In glibc 2.19 and 2.20:

        _DEFAULT_SOURCE || (_XOPEN_SOURCE && _XOPEN_SOURCE < 500)

    Up to and including glibc 2.19:

        _BSD_SOURCE || (_XOPEN_SOURCE && _XOPEN_SOURCE < 500)
```

## Descripción

Estas funciones se utilizan para acceder o cambiar el nombre de dominio `NIS` del sistema host. Más precisamente, operan en el nombre de dominio `NIS` asociado con el espacio de nombres `UTS` del proceso invocante.

`setdomainname()` establece el nombre de dominio al valor dado en el array de caracteres `name`. El argumento `size` especifica el número de bytes en `name`. (Así, `name` no requiere un byte null terminante.)

`getdomainname()` devuelve el nombre de dominio null-terminated en el array de caracteres `name`, que tiene un tamaño de `size` bytes. Si el nombre de dominio null-terminated requiere más que `len` bytes, `getdomainname()` devuelve el primer `len` bytes (glibc) o da un error (libc).

## Valor de retorno

En caso de éxito, se devuelve cero. En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

## Errores

`setdomainname()` puede fallar con los siguientes errores:

`EFAULT`

: `name` apuntado fuera del espacio de dirección de usuario.

`EINVAL`

: `size` era negativo o demasiado grande.

`EPERM`

: El callador no tenía la capacidad `CAP_SYS_ADMIN` en el espacio de nombres de usuario asociado con su espacio de nombres `UTS` (ver `namespaces(7)`).

`getdomainname()` puede fallar con los siguientes errores:

`EINVAL`

: Para `getdomainname()` bajo libc: `name` es `NULL` o `name` es igual o más que `size` bytes.

## Versiones

En la mayoría de las arquitecturas de Linux (incluyendo x86), no hay llamada al sistema `getdomainname()`; en cambio, glibc implementa `getdomainname()` como una función de biblioteca que devuelve una copia del campo `domainname` devuelta de una llamada a `uname(2)`.

## Estándares

Ninguno.

## Historia

Desde Linux 1.0, el límite sobre el tamaño de un nombre de dominio, incluyendo el byte null terminante, es 64 bytes. En los núcleos más antiguos, fue 8 bytes.

## Véase también

`gethostname(2)`, `sethostname(2)`, `uname(2)`, `uts_namespaces(7)`

# gethostname(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/gethostname.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 1993, Rickard E. Faith <faith@cs.unc.edu>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/gethostname.2`; SHA-256 `e923fe869dee5ceb047f09e9692c065516c2d49f0738bab99808d358edb564c9`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 10; segmentos con conservación literal por fragmentos: 1.

## Nombre

`gethostname`, `sethostname` — obtener o establecer el nombre de host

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

Requisitos de macros de prueba de características para glibc (véase `feature_test_macros(7)`):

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

Estas llamadas al sistema se utilizan para acceder al nombre de host del sistema o cambiarlo. Más precisamente, operan sobre el nombre de host asociado con el espacio de nombres UTS del proceso invocante.

`sethostname()` establece el nombre de host al valor dado en la matriz de caracteres `name`. El argumento `size` especifica el número de bytes de `name`. (Por tanto, `name` no requiere un byte nulo final.)

`gethostname()` devuelve el nombre de host terminado en un byte nulo en la matriz de caracteres `name`, de tamaño `size` bytes. Si el nombre de host terminado en nulo es demasiado grande para caber, se trunca y no se devuelve ningún error (pero véase Versiones). POSIX.1 establece que, si se produce ese truncamiento, queda sin especificar si el búfer devuelto incluye un byte nulo final.

## Valor de retorno

En caso de éxito se devuelve cero. En caso de error se devuelve -1 y se establece `errno` para indicar el error.

## Errores

`EFAULT`

: `name` es una dirección inválida.

`EINVAL`

: `size` es negativo o, para `sethostname()`, `size` es mayor que el máximo permitido.

`ENAMETOOLONG`

: (`gethostname()` de glibc) `size` es menor que el tamaño real. (Antes de glibc 2.1, glibc utiliza `EINVAL` para este caso.)

`EPERM`

: Para `sethostname()`, el invocante carecía de la capacidad `CAP_SYS_ADMIN` en el espacio de nombres de usuario asociado con su espacio de nombres UTS (véase `namespaces(7)`).

## Versiones

SUSv2 garantiza que «los nombres de host están limitados a 255 bytes». POSIX.1 garantiza que «los nombres de host (sin contar el byte nulo final) están limitados a `HOST_NAME_MAX` bytes». En Linux, `HOST_NAME_MAX` está definido con valor 64, límite vigente desde Linux 1.0 (los núcleos anteriores imponían un límite de 8 bytes).

### Diferencias entre la biblioteca C y el núcleo

La biblioteca C de GNU no utiliza la llamada al sistema `gethostname()`; en su lugar, implementa `gethostname()` como función de biblioteca que llama a `uname(2)` y copia hasta `size` bytes del campo `nodename` devuelto a `name`. Tras efectuar la copia, comprueba si la longitud de `nodename` era mayor o igual que `size`; si es así, la función devuelve -1 con `errno` establecido a `ENAMETOOLONG`. En este caso, el `name` devuelto no incluye un byte nulo final.

## Estándares

`gethostname()`

: `POSIX.1`-2024.

`sethostname()`

: Ninguno.

## Historia

`gethostname()`

: 4.2BSD, SVr4, POSIX.1-2001.

`sethostname()`

: 4.2BSD, SVr4.

Las versiones de glibc anteriores a glibc 2.2 tratan de manera distinta el caso en que la longitud de `nodename` era mayor o igual que `size`: no se copia nada a `name` y la función devuelve -1 con `errno` establecido a `ENAMETOOLONG`.

## Véase también

`hostname(1)`, `getdomainname(2)`, `setdomainname(2)`, `uname(2)`, `uts_namespaces(7)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->

# getdomainname(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/getdomainname.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 1993, Rickard E. Faith <faith@cs.unc.edu>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/getdomainname.2`; SHA-256 `b44a418bc6586cf0180f2b4efcca5cd64ebc236eef215334f2348af51b42448f`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 10; segmentos con conservación literal por fragmentos: 0.

## Nombre

`getdomainname, setdomainname` - obtener/establecer el nombre de dominio NIS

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

Requisitos de macros de prueba de características para glibc (ver `feature_test_macros(7)`):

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

`setdomainname()` establece el nombre de dominio con el valor contenido en la matriz de caracteres `name`. `size` especifica el número de bytes de `name`; por ello, `name` no necesita un byte nulo final.

`getdomainname()` devuelve el nombre de dominio terminado en un byte nulo en la matriz de caracteres `name`, de tamaño `size` bytes. Si el nombre, incluido el byte nulo, requiere más de `len` bytes, devuelve los primeros `len` bytes (glibc) o produce un error (libc).

**Nota de cotejo:** en esta última condición la fuente utiliza `len`, aunque la sinopsis llama `size` al argumento de longitud. Se conserva esa nomenclatura del original.

## Valor de retorno

En caso de éxito, se devuelve cero. En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

## Errores

`setdomainname()` puede fallar con los siguientes errores:

`EFAULT`

: `name` apuntaba fuera del espacio de direcciones de usuario.

`EINVAL`

: `size` era negativo o demasiado grande.

`EPERM`

: El invocante carecía de la capacidad `CAP_SYS_ADMIN` en el espacio de nombres de usuario asociado con su espacio de nombres `UTS` (ver `namespaces(7)`).

`getdomainname()` puede fallar con los siguientes errores:

`EINVAL`

: Para `getdomainname()` bajo libc: `name` es `NULL` o la longitud de `name` es igual o superior a `size` bytes.

## Versiones

En la mayoría de las arquitecturas de Linux (incluyendo x86), no hay llamada al sistema `getdomainname()`; en cambio, glibc implementa `getdomainname()` como una función de biblioteca que devuelve una copia del campo `domainname` obtenido mediante `uname(2)`.

## Estándares

Ninguno.

## Historia

Desde Linux 1.0, el límite sobre el tamaño de un nombre de dominio, incluido el byte nulo final, es 64 bytes. En los núcleos más antiguos, fue 8 bytes.

## Véase también

`gethostname(2)`, `sethostname(2)`, `uname(2)`, `uts_namespaces(7)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->

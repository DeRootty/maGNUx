# getsid(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/getsid.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 1996, Andries E. Brouwer <aeb@cwi.nl>; Copyright 2016, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [GPL-2.0-or-later](licencias/GPL-2.0-or-later.txt)

Fuente exacta: `man/man2/getsid.2`; SHA-256 `1e90cc7a44d8ed772046f43b8737e800fafe8e35cb7bca3d76ce3a364be5044b`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 11; segmentos con conservación literal por fragmentos: 1.

## Nombre

`getsid` - obtener ID de sesión

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <unistd.h>
```

```
pid_t getsid(pid_t pid);
```

Requisitos para el análisis de imágenes para el macro (ver `feature_test_macros(7)`):

`getsid()`:

```


    _XOPEN_SOURCE >= 500

        || /* Since glibc 2.12: */ _POSIX_C_SOURCE >= 200809L
```

## Descripción

`getsid()` devuelve el ID de sesión del proceso con ID de proceso `pid`. Si `pid` es 0, `getsid()` devuelve el ID de sesión del proceso invocante.

## Valor de retorno

En cuanto al éxito, se devuelve un ID de sesión. En caso de error, `(pid_t) -1` es devuelto, y `errno` se establece para indicar el error.

## Errores

`EPERM`

: Existe un proceso con ID de proceso `pid`, pero no está en la misma sesión que el proceso de convocatoria, y la implementación considera este error.

`ESRCH`

: No se encontró ningún proceso con ID de proceso `pid`.

## Versiones

Linux no regresa `EPERM`.

## Estándares

`POSIX.1`-2024.

## Historia

SVr4, SUSv1, Linux 2.0, `POSIX.1`-2001 `XSI`, `POSIX.1`-2008.

## Notas

Vea `credentials(7)` para una descripción de las sesiones y los IDs de sesión.

## Véase también

`getpgid(2)`, `setsid(2)`, `credentials(7)`

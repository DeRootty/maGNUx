# chdir(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/chdir.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. La comparación contextual con el original, incluida la sinopsis y todas las secciones, se registra en el [cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 1992, Drew Eckhardt <drew@cs.colorado.edu>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/chdir.2`; SHA-256 `9a62cc2efe99d0c26b1ea3a1cbd4817f63b83a2d604c20fc7e18473c4f0b296a`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 10; segmentos con conservación literal por fragmentos: 1.

## Nombre

`chdir, fchdir` - cambio de directorio de trabajo

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <unistd.h>
```

```
int chdir(const char *path);
int fchdir(int fd);
```

Requisitos de macros de prueba de características para glibc (véase `feature_test_macros(7)`):

`fchdir()`:

```


    _XOPEN_SOURCE >= 500

        || /* Since glibc 2.12: */ _POSIX_C_SOURCE >= 200809L

        || /* glibc up to and including 2.19: */ _BSD_SOURCE
```

## Descripción

`chdir()` cambia el directorio de trabajo actual del proceso invocante al directorio especificado en `path`.

`fchdir()` es idéntica a `chdir()`; la única diferencia es que el directorio se da como un descriptor de archivos abierto.

## Valor de retorno

En caso de éxito, se devuelve cero. En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

## Errores

Dependiendo del sistema de archivos, se pueden devolver otros errores. Los errores más generales para `chdir()` se enumeran a continuación:

`EACCES`

: Se niega el permiso de búsqueda para uno de los componentes de `path`. (Ver también `path_resolution(7)`.)

`EFAULT`

: `path` apunta fuera del espacio de direcciones accesible del proceso.

`EIO`

: Se produjo un error de I/O.

`ELOOP`

: Se encontraron demasiados enlaces simbólicos durante la resolución de `path`.

`ENAMETOOLONG`

: `path` es demasiado largo.

`ENOENT`

: El directorio especificado en `path` no existe.

`ENOMEM`

: No había suficiente memoria del kernel disponible.

`ENOTDIR`

: Un componente de `path` no es un directorio.

Los errores generales para `fchdir()` se enumeran a continuación:

`EACCES`

: Se denegó el permiso de búsqueda en el directorio abierto en `fd`.

`EBADF`

: `fd` no es un descriptor de archivos válido.

`ENOTDIR`

: `fd` no se refiere a un directorio.

## Estándares

`POSIX.1`-2024.

## Historia

`chdir()`

: SVr4, `POSIX.1`-1988, 4.4BSD.

`fchdir()`

: SVr4, 4.4BSD, SUSv1, `POSIX.1`-2001 `XSI`, `POSIX.1`-2008.

## Notas

El directorio de trabajo actual es el punto de partida para interpretar los nombres de ruta relativos (los que no comienzan con '/').

Un proceso hijo creado mediante `fork(2)` hereda el directorio de trabajo actual de su padre. `execve(2)` no modifica el directorio de trabajo actual.

## Véase también

`chroot(2)`, `getcwd(3)`, `path_resolution(7)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->

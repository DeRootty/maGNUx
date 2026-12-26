# futimesat(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/futimesat.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2006, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/futimesat.2`; SHA-256 `03b61f8f6a6e4e326ccc4035671f27cdcc211bc9fb4ae838d497eaa429799f7f`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 11; segmentos con conservación literal por fragmentos: 0.

## Nombre

`futimesat` - cambiar las marcas temporales de un archivo con respecto a un descriptor de directorio

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <fcntl.h>            /* Definition of AT_* constants */
#include <sys/time.h>
```

```
[[deprecated]] int futimesat(int dirfd, const char *path,
                             const struct timeval times[2]);
```

Requisitos de macros de prueba de características para glibc (ver `feature_test_macros(7)`):

`futimesat()`:

```


    _GNU_SOURCE
```

## Descripción

Esta llamada al sistema es obsoleta. Utilice `utimensat(2)` en su lugar.

La llamada al sistema `futimesat()` funciona exactamente de la misma manera que `utimes(2)`, excepto por las diferencias descritas en esta página manual.

Si `path` es relativa, entonces se interpreta en relación al directorio a que se refiere el descriptor de fichero `dirfd` (en vez de relativo al directorio de trabajo actual del proceso invocante, como lo hace `utimes(2)` para un nombre de ruta relativo).

Si `path` es relativa y `dirfd` es el valor especial `AT_FDCWD`, entonces `path` se interpreta en relación con el directorio de trabajo actual del proceso invocante (como `utimes(2)`).

Si `path` es absoluta, entonces `dirfd` es ignorado. (Ver `openat(2)` para una explicación de por qué el argumento `dirfd` es útil.)

## Valor de retorno

En caso de éxito, `futimesat()` devuelve 0. En caso de error, -1 es devuelto y `errno` está establecido para indicar el error.

## Errores

Los mismos errores que se producen para `utimes(2)` también pueden ocurrir para `futimesat()`. Los siguientes errores adicionales pueden ocurrir para `futimesat()`:

`EBADF`

: `path` es relativa pero `dirfd` no es `AT_FDCWD` ni un descriptor de archivos válido.

`ENOTDIR`

: `path` es relativo y `dirfd` es un descriptor de archivos que se refiere a un archivo que no sea un directorio.

## Versiones

### glibc

Si `path` es `NULL`, la función envoltorio `futimesat()` de glibc actualiza las marcas temporales del archivo al que hace referencia `dirfd`.

## Estándares

Ninguno.

## Historia

Linux 2.6.16, glibc 2.4.

Se implementó a partir de una especificación que se propuso para `POSIX.1`, pero esa especificación fue reemplazada por la de `utimensat(2)`.

En Solaris existe una llamada al sistema similar.

## Notas

## Véase también

`stat(2)`, `utimensat(2)`, `utimes(2)`, `futimes(3)`, `path_resolution(7)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->

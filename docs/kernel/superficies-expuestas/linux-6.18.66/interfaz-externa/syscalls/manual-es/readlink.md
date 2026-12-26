# readlink(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/readlink.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 1983-1991, The Regents of the University of California.; Copyright 2011, Guillem Jover <guillem@hadrons.org>; Copyright 2006-2014, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [BSD-4-Clause-UC](licencias/BSD-4-Clause-UC.txt)

Fuente exacta: `man/man2/readlink.2`; SHA-256 `40bb8eab2c01b841f08dd7fbeabd21676f964f8ec11bfa3d9f08e8c404373098`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 11; segmentos con conservación literal por fragmentos: 0.

## Nombre

`readlink, readlinkat` - leer el valor de un enlace simbólico

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <unistd.h>
```

```
ssize_t readlink(size_t bufsiz;
                 const char *restrict path,
                 char buf[restrict bufsiz], size_t bufsiz);
```

```
#include <fcntl.h>            /* Definition of AT_* constants */
#include <unistd.h>
```

```
ssize_t readlinkat(size_t bufsiz;
                 int dirfd, const char *restrict path,
                 char buf[restrict bufsiz], size_t bufsiz);
```

```

```

Requisitos de macros de prueba de características para glibc (ver `feature_test_macros(7)`):

`readlink()`:

```


    _XOPEN_SOURCE >= 500 || _POSIX_C_SOURCE >= 200112L

        || /* glibc <= 2.19: */ _BSD_SOURCE
```

`readlinkat()`:

```


    Since glibc 2.10:

        _POSIX_C_SOURCE >= 200809L

    Before glibc 2.10:

        _ATFILE_SOURCE
```

## Descripción

`readlink()` coloca el contenido del enlace simbólico `path` en el buffer `buf`, que tiene tamaño `bufsiz`. `readlink()` no añade un byte nulo final a `buf`. Trunca silenciosamente el contenido a una longitud de `bufsiz` caracteres si el búfer es demasiado pequeño para contenerlo por completo.

### `readlinkat()`

La llamada al sistema `readlinkat()` funciona exactamente de la misma manera que `readlink()`, excepto por las diferencias descritas aquí.

Si `path` es relativa, entonces se interpreta en relación al directorio a que se refiere el descriptor de fichero `dirfd` (en vez de relativo al directorio de trabajo actual del proceso invocante, como lo hace `readlink()` para un nombre de ruta relativo).

Si `path` es relativa y `dirfd` es el valor especial `AT_FDCWD`, entonces `path` se interpreta en relación con el directorio de trabajo actual del proceso invocante (como `readlink()`).

Si `path` es absoluta, entonces `dirfd` es ignorado.

Desde Linux 2.6.39, `path` puede ser una cadena vacía, en cuyo caso la llamada opera sobre el enlace simbólico al que hace referencia `dirfd` (descriptor que debe haberse obtenido mediante `open(2)` con los indicadores `O_PATH` y `O_NOFOLLOW`).

Vea `openat(2)` para una explicación de la necesidad de `readlinkat()`.

## Valor de retorno

En caso de éxito, estas llamadas devuelven el número de bytes colocados en `buf`. (Si el valor de retorno es igual a `bufsiz`, puede haberse producido un truncamiento). En caso de error, -1 es devuelto y `errno` se establece para indicar el error.

## Errores

`EACCES`

: Se deniega el permiso de búsqueda para un componente del prefijo de la ruta. (Ver también `path_resolution(7)`.)

`EBADF`

: (`readlinkat()`) `path` es relativa pero `dirfd` no es `AT_FDCWD` ni un descriptor de archivos válido.

`EFAULT`

: `buf` se extiende fuera del espacio de direcciones asignado al proceso.

`EINVAL`

: `bufsiz` no es positivo.

`EINVAL`

: El archivo indicado (es decir, el componente final de nombre de archivo de `path`) no es un enlace simbólico.

`EIO`

: Se produjo un error de I/O mientras se leía del sistema de archivos.

`ELOOP`

: Se encontraron demasiados enlaces simbólicos al resolver el nombre de ruta.

`ENAMETOOLONG`

: Un nombre de ruta, o un componente de un nombre de ruta, era demasiado largo.

`ENOENT`

: El archivo no existe.

`ENOMEM`

: No había suficiente memoria del kernel disponible.

`ENOTDIR`

: Un componente del prefijo de ruta no es un directorio.

`ENOTDIR`

: (`readlinkat()`) `path` es relativa y `dirfd` es un descriptor de archivos que se refiere a un archivo distinto de un directorio.

## Estándares

`POSIX.1`-2024.

## Historia

`readlink()`

: 4.4BSD (primero aparecido en 4.2BSD), `POSIX.1`-2001, `POSIX.1`-2008.

`readlinkat()`

: `POSIX.1`-2008. Linux 2.6.16, glibc 2.4.

Hasta glibc 2.4 inclusive, el tipo de retorno de `readlink()` se declaraba como `int`. Actualmente se declara como `ssize_t`, conforme al requisito introducido en POSIX.1-2001.

### glibc

En los núcleos más antiguos donde `readlinkat()` no está disponible, la función envoltorio de glibc recurre a `readlink()`. Cuando `path` es relativa, glibc construye un nombre de ruta basado en el enlace simbólico en `/proc/self/fd` que corresponde al argumento `dirfd`.

## Notas

Un búfer de tamaño fijo puede no ofrecer espacio suficiente para el contenido del enlace simbólico. El tamaño necesario puede obtenerse del valor `stat.st_size` devuelto por `lstat(2)` sobre el enlace. No obstante, se debe comprobar el número de bytes escritos por `readlink()` y `readlinkat()` para asegurarse de que el tamaño del enlace no haya aumentado entre las llamadas. La asignación dinámica del búfer también resuelve un problema habitual de portabilidad: POSIX no garantiza que `PATH_MAX` esté definido si el sistema carece de dicho límite.

## Ejemplos

El siguiente programa asigna dinámicamente el búfer necesario para `readlink()` a partir de la información que proporciona `lstat(2)`; si `lstat(2)` indica un tamaño de cero, recurre a un búfer de tamaño `PATH_MAX`.

```
#include <limits.h>
#include <stdio.h>
#include <stdlib.h>
#include <sys/stat.h>
#include <sys/types.h>
#include <unistd.h>
int
main(int argc, char *argv[])
{

    char         *buf;

    ssize_t      nbytes, bufsiz;

    struct stat  sb;

    if (argc != 2) {

        fprintf(stderr, "Usage: %s <path>\n", argv[0]);

        exit(EXIT_FAILURE);

    }

    if (lstat(argv[1], &sb) == -1) {

        perror("lstat");

        exit(EXIT_FAILURE);

    }

    /* Add one to the link size, so that we can determine whether

       the buffer returned by readlink() was truncated.  */

    bufsiz = sb.st_size + 1;

    /* Some magic symlinks under (for example) /proc and /sys

       report 'st_size' as zero.  In that case, take PATH_MAX as

       a "good enough" estimate.  */

    if (sb.st_size == 0)

        bufsiz = PATH_MAX;

    buf = malloc(bufsiz);

    if (buf == NULL) {

        perror("malloc");

        exit(EXIT_FAILURE);

    }

    nbytes = readlink(argv[1], buf, bufsiz);

    if (nbytes == -1) {

        perror("readlink");

        exit(EXIT_FAILURE);

    }

    /* Print only 'nbytes' of 'buf', as it doesn't contain a terminating

       null byte ('\0').  */

    printf("'%s' points to '%.*s'\n", argv[1], (int) nbytes, buf);

    /* If the return value was equal to the buffer size, then

       the link target was larger than expected (perhaps because the

       target was changed between the call to lstat() and the call to

       readlink()).  Warn the user that the returned target may have

       been truncated.  */

    if (nbytes == bufsiz)

        printf("(Returned buffer may have been truncated)\n");

    free(buf);

    exit(EXIT_SUCCESS);
}
```

## Véase también

`readlink(1)`, `lstat(2)`, `stat(2)`, `symlink(2)`, `realpath(3)`, `path_resolution(7)`, `symlink(7)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->

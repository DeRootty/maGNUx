# stat(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/stat.2) · [Fuentes](../fuentes-man-pages.md)

**Cotejo directo completo por asistente, 21-12-2026 (CD-20261221-097). Revisión semántica humana pendiente.** Traducción inicial automática del 17-12-2026; cotejada y rectificada frente al original roff, conservando los bloques literales. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original. [Registro del cotejo](auditoria-semantica/cotejo-directo-097.md).

Autoría: Copyright Drew Eckhardt <drew@cs.colorado.edu>; Copyright 1995, Nicolai Langfeldt <janl@ifi.uio.no>; Copyright 2006-2014, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/stat.2`; SHA-256 `59683cf949320f4f1c72d878ed5a0fc7b2dbb94cf208701afa02abe8ee068ecb`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 10; segmentos con conservación literal por fragmentos: 2.

## Nombre

`stat`, `fstat`, `lstat`, `fstatat` — obtener el estado de un archivo

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <sys/stat.h>
```

```
int stat(const char *restrict path,
         struct stat *restrict statbuf);
int fstat(int fd, struct stat *statbuf);
int lstat(const char *restrict path,
         struct stat *restrict statbuf);
```

```
#include <fcntl.h>           /* Definition of AT_* constants */
#include <sys/stat.h>
```

```
int fstatat(int dirfd, const char *restrict path,
         struct stat *restrict statbuf, int flags);
```

Requisitos de macros de comprobación de características de glibc (véase `feature_test_macros(7)`):

`lstat()`:

```


    /* Since glibc 2.20 */ _DEFAULT_SOURCE

        || _XOPEN_SOURCE >= 500

        || /* Since glibc 2.10: */ _POSIX_C_SOURCE >= 200112L

        || /* glibc 2.19 and earlier */ _BSD_SOURCE
```

`fstatat()`:

```


    Since glibc 2.10:

        _POSIX_C_SOURCE >= 200809L

    Before glibc 2.10:

        _ATFILE_SOURCE
```

## Descripción

Estas funciones devuelven información sobre un archivo en el búfer al que apunta `statbuf`. No se requieren permisos sobre el propio archivo, pero —en el caso de `stat()`, `fstatat()` y `lstat()`— se requiere permiso de ejecución (búsqueda) en todos los directorios de `path` que conducen al archivo.

`stat()` y `fstatat()` obtienen información sobre el archivo indicado por `path`; las diferencias de `fstatat()` se describen más abajo.

`lstat()` es idéntica a `stat()`, salvo que, si `path` es un enlace simbólico, devuelve información sobre el propio enlace, no sobre el archivo al que este hace referencia.

`fstat()` es idéntica a `stat()`, salvo que el archivo sobre el que se desea obtener información se especifica mediante el descriptor de archivo `fd`.

### La estructura `stat`

Todas estas llamadas al sistema devuelven una estructura `stat` (véase `stat(3type)`).

**Nota:** por razones de rendimiento y simplicidad, distintos campos de la estructura `stat` pueden contener información de estado correspondiente a distintos instantes durante la ejecución de la llamada al sistema. Por ejemplo, si otro proceso modifica `st_mode` o `st_uid` mediante una llamada a `chmod(2)` o `chown(2)`, `stat()` podría devolver el valor anterior de `st_mode` junto con el nuevo valor de `st_uid`, o el valor anterior de `st_uid` junto con el nuevo valor de `st_mode`.

### `fstatat()`

La llamada al sistema `fstatat()` constituye una interfaz más general para acceder a la información de los archivos, que aun así puede proporcionar exactamente el comportamiento de cada una de las llamadas `stat()`, `lstat()` y `fstat()`.

Si `path` es una ruta relativa, se interpreta respecto del directorio al que hace referencia el descriptor de archivo `dirfd` (en lugar de interpretarse respecto del directorio de trabajo actual del proceso llamante, como hacen `stat()` y `lstat()` para una ruta relativa).

Si `path` es una ruta relativa y `dirfd` tiene el valor especial `AT_FDCWD`, entonces `path` se interpreta respecto del directorio de trabajo actual del proceso llamante (como en `stat()` y `lstat()`).

Si `path` es una ruta absoluta, se ignora `dirfd`.

`flags` puede ser 0 o incluir uno o más de los siguientes indicadores combinados mediante una operación OR bit a bit:

`AT_EMPTY_PATH` (desde Linux 2.6.39)

: Si `path` es una cadena vacía (o `NULL`, desde Linux 6.11), opera sobre el archivo al que hace referencia `dirfd` (que puede haberse obtenido utilizando el indicador `O_PATH` de `open(2)`). En ese caso, `dirfd` puede hacer referencia a cualquier tipo de archivo, no solo a un directorio, y el comportamiento de `fstatat()` es similar al de `fstat()`. Si `dirfd` es `AT_FDCWD`, la llamada opera sobre el directorio de trabajo actual. Este indicador es específico de Linux; defina `_GNU_SOURCE` para obtener su definición.

`AT_NO_AUTOMOUNT` (desde Linux 2.6.38)

: No montar automáticamente el componente terminal («basename») de `path`. Desde Linux 3.1 se ignora este indicador. Desde Linux 4.11 está implícito.

`AT_SYMLINK_NOFOLLOW`

: Si `path` es un enlace simbólico, no seguirlo: en su lugar, devolver información sobre el propio enlace, como hace `lstat()`. (De forma predeterminada, `fstatat()` sigue los enlaces simbólicos, como hace `stat()`.)

Véase `openat(2)` para una explicación de la necesidad de `fstatat()`.

## Valor de retorno

En caso de éxito se devuelve cero. En caso de error se devuelve -1 y se establece `errno` para indicar el error.

## Errores

`EACCES`

: Se deniega el permiso de búsqueda en uno de los directorios que forman el prefijo de `path`. (Véase también `path_resolution(7)`.)

`EBADF`

: `fd` no es un descriptor de archivo abierto válido.

`EBADF`

: (`fstatat()`) `path` es una ruta relativa, pero `dirfd` no es ni `AT_FDCWD` ni un descriptor de archivo válido.

`EFAULT`

: Dirección no válida.

`EINVAL`

: (`fstatat()`) Se ha especificado un indicador no válido en `flags`.

`ELOOP`

: Se han encontrado demasiados enlaces simbólicos al recorrer la ruta.

`ENAMETOOLONG`

: `path` es demasiado larga.

`ENOENT`

: Un componente de `path` no existe o es un enlace simbólico cuyo destino no existe.

`ENOENT`

: `path` es una cadena vacía y no se especificó `AT_EMPTY_PATH` en `flags`.

`ENOMEM`

: Memoria agotada (es decir, memoria del núcleo).

`ENOTDIR`

: Un componente del prefijo de `path` no es un directorio.

`ENOTDIR`

: (`fstatat()`) `path` es una ruta relativa y `dirfd` es un descriptor de archivo que hace referencia a un archivo que no es un directorio.

`EOVERFLOW`

: `path` o `fd` hace referencia a un archivo cuyo tamaño, número de inodo o número de bloques no puede representarse, respectivamente, en los tipos `off_t`, `ino_t` o `blkcnt_t`. Este error puede producirse, por ejemplo, cuando una aplicación compilada en una plataforma de 32 bits sin `-D_FILE_OFFSET_BITS=64` llama a `stat()` sobre un archivo cuyo tamaño supera `(1<<31)-1` bytes.

## Estándares

POSIX.1-2024.

## Historia

`stat()`, `fstat()`, `lstat()`

: SVr4, 4.3BSD, POSIX.1-2001.

`fstatat()`

: POSIX.1-2008. Linux 2.6.16, glibc 2.4.

Según POSIX.1-2001, al aplicarse a un enlace simbólico solo es necesario que `lstat()` devuelva información válida en el campo `st_size` y en la parte que indica el tipo de archivo del campo `st_mode` de la estructura `stat`. POSIX.1-2008 hace más estricta la especificación, al exigir que `lstat()` devuelva información válida en todos los campos salvo en los bits de modo de `st_mode`.

El uso de los campos `st_blocks` y `st_blksize` puede ser menos portable. (Se introdujeron en BSD. Su interpretación difiere entre sistemas y posiblemente incluso en un mismo sistema cuando intervienen montajes NFS.)

### Diferencias entre la biblioteca C y el núcleo

Con el tiempo, el aumento del tamaño de la estructura `stat` ha dado lugar a tres versiones sucesivas de `stat()`: `sys_stat()` (entrada `__NR_oldstat`), `sys_newstat()` (entrada `__NR_stat`) y `sys_stat64()` (entrada `__NR_stat64`) en plataformas de 32 bits como i386. Las dos primeras versiones ya estaban presentes en Linux 1.0 (aunque con nombres diferentes); la última se añadió en Linux 2.4. Se aplican consideraciones similares a `fstat()` y `lstat()`.

Las versiones de la estructura `stat` internas al núcleo que manejan las diferentes versiones de la llamada son, respectivamente:

`__old_kernel_stat`

: La estructura original, con campos de anchura bastante reducida y sin relleno.

`stat`

: Campo `st_ino` de mayor tamaño y relleno añadido a diversas partes de la estructura para permitir futuras ampliaciones.

`stat64`

: Campo `st_ino` aún mayor, campos `st_uid` y `st_gid` de mayor tamaño para acomodar la ampliación de los UID y GID a 32 bits en Linux 2.4, y otros campos ampliados y más relleno en la estructura. (Diversos bytes de relleno acabaron utilizándose en Linux 2.6 con la llegada de los identificadores de dispositivo de 32 bits y de los componentes en nanosegundos de los campos de marca temporal.)

La función envoltorio `stat()` de glibc oculta estos detalles a las aplicaciones, invocando la versión más reciente de la llamada al sistema proporcionada por el núcleo y reempaquetando la información devuelta cuando sea necesario para binarios antiguos.

En los sistemas modernos de 64 bits, la situación es más sencilla: hay una sola llamada al sistema `stat()` y el núcleo maneja una estructura `stat` con campos de tamaño suficiente.

La llamada al sistema subyacente que utiliza la función envoltorio `fstatat()` de glibc se denomina en realidad `fstatat64()` o, en algunas arquitecturas, `newfstatat()`.

## Ejemplos

El siguiente programa llama a `lstat()` y muestra algunos campos de la estructura `stat` devuelta.

```
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <sys/stat.h>
#include <sys/sysmacros.h>
#include <time.h>
int
main(int argc, char *argv[])
{

    struct stat sb;

    if (argc != 2) {

        fprintf(stderr, "Usage: %s <path>\n", argv[0]);

        exit(EXIT_FAILURE);

    }

    if (lstat(argv[1], &sb) == -1) {

        perror("lstat");

        exit(EXIT_FAILURE);

    }

    printf("ID of containing device:  [%x,%x]\n",

           major(sb.st_dev),

           minor(sb.st_dev));

    printf("File type:                ");

    switch (sb.st_mode & S_IFMT) {

    case S_IFBLK:  printf("block device\n");            break;

    case S_IFCHR:  printf("character device\n");        break;

    case S_IFDIR:  printf("directory\n");               break;

    case S_IFIFO:  printf("FIFO/pipe\n");               break;

    case S_IFLNK:  printf("symlink\n");                 break;

    case S_IFREG:  printf("regular file\n");            break;

    case S_IFSOCK: printf("socket\n");                  break;

    default:       printf("unknown?\n");                break;

    }

    printf("I-node number:            %ju\n", (uintmax_t) sb.st_ino);

    printf("Mode:                     %jo (octal)\n",

           (uintmax_t) sb.st_mode);

    printf("Link count:               %ju\n", (uintmax_t) sb.st_nlink);

    printf("Ownership:                UID=%ju   GID=%ju\n",

           (uintmax_t) sb.st_uid, (uintmax_t) sb.st_gid);

    printf("Preferred I/O block size: %jd bytes\n",

           (intmax_t) sb.st_blksize);

    printf("File size:                %jd bytes\n",

           (intmax_t) sb.st_size);

    printf("Blocks allocated:         %jd\n",

           (intmax_t) sb.st_blocks);

    printf("Last status change:       %s", ctime(&sb.st_ctime));

    printf("Last file access:         %s", ctime(&sb.st_atime));

    printf("Last file modification:   %s", ctime(&sb.st_mtime));

    exit(EXIT_SUCCESS);
}
```

## Véase también

`ls(1)`, `stat(1)`, `access(2)`, `chmod(2)`, `chown(2)`, `readlink(2)`, `statx(2)`, `utime(2)`, `stat(3type)`, `capabilities(7)`, `inode(7)`, `symlink(7)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->

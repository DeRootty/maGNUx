# stat(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/stat.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright Drew Eckhardt <drew@cs.colorado.edu>; Copyright 1995, Nicolai Langfeldt <janl@ifi.uio.no>; Copyright 2006-2014, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/stat.2`; SHA-256 `59683cf949320f4f1c72d878ed5a0fc7b2dbb94cf208701afa02abe8ee068ecb`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 10; segmentos con conservación literal por fragmentos: 2.

## Nombre

`stat, fstat, lstat, fstatat` - obtener el estado de archivo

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

Requisitos para el análisis de imágenes para el macro (ver `feature_test_macros(7)`):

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

Estas funciones devuelven información sobre un archivo, en el buffer apuntado por `statbuf`. No se requieren permisos en el archivo en sí, pero —en el caso de `stat()`, `fstatat()`, y `lstat()`— se requiere permiso de ejecución (búsqueda) en todos los directorios en `path` que conducen al archivo.

`stat()` y `fstatat()` recuperar información sobre el archivo apuntado por `path`; las diferencias para `fstatat()` se describen a continuación.

`lstat()` es idéntico a `stat()`, excepto que si `path` es un enlace simbólico, entonces devuelve información sobre el enlace en sí, no el archivo al que se refiere el enlace.

`fstat()` es idéntico a `stat()`, excepto que el archivo sobre el cual se va a recuperar la información es especificado por el descriptor de archivo `fd`.

### La estructura de la estatura

Todas estas llamadas de sistema devuelven una estructura `stat` (ver `stat(3type)`).

`Note`: por razones de rendimiento y simplicidad, diferentes campos en la estructura `stat` pueden contener información estatal desde diferentes momentos durante la ejecución de la llamada al sistema. Por ejemplo, si `st_mode` o `st_uid` se cambia por otro proceso llamando a `chmod(2)` o `chown(2)`, `stat()` puede devolver el viejo `st_mode` junto con el nuevo `st_uid`, o el viejo `st_uid` junto con el nuevo `st_mode`.

### `fstatat()`

La llamada al sistema `fstatat()` es una interfaz más general para acceder a la información de archivos que todavía puede proporcionar exactamente el comportamiento de cada uno de `stat()`, `lstat()`, y `fstat()`.

Si `path` es relativo, entonces se interpreta en relación al directorio a que se refiere el descriptor de ficheros `dirfd` (en vez de relativo al directorio de trabajo actual del proceso de convocatoria, como lo hace `stat()` y `lstat()` para un nombre de ruta relativo).

Si `path` es relativo y `dirfd` es el valor especial `AT_FDCWD`, entonces `path` se interpreta en relación con el directorio de trabajo actual del proceso invocante (como `stat()` y `lstat()`).

Si `path` es absoluta, entonces `dirfd` es ignorado.

`flags` puede ser 0, o incluir una o más de las siguientes indicadores ORed:

`AT_EMPTY_PATH` (desde Linux 2.6.39)

: Si `path` es una cadena vacía (o `NULL`, desde Linux 6.11) operar en el archivo a que se refiere `dirfd` (que puede haber sido obtenida usando el `open(2)` `O_PATH` indicador). En este caso, `dirfd` puede referirse a cualquier tipo de archivo, no sólo un directorio, y el comportamiento de `fstatat()` es similar a la de `fstat()`Si `dirfd` es `AT_FDCWD`, la llamada opera en el directorio de trabajo actual. Esta indicador es Linux-specific; definir `_GNU_SOURCE` para obtener su definición.

`AT_NO_AUTOMOUNT` (desde Linux 2.6.38)

: No automontes el componente terminal ("basename") de `path.` Puesto que Linux 3.1 esta indicador es ignorada. Puesto que Linux 4.11 esta indicador es implícita.

`AT_SYMLINK_NOFOLLOW`

: Si `path` es un enlace simbólico, no lo desreferencie: en lugar de devolver información sobre el enlace mismo, como `lstat()`. (Por defecto, `fstatat()` dereferencias enlaces simbólicos, como `stat()`.)

Vea `openat(2)` para una explicación de la necesidad de `fstatat()`.

## Valor de retorno

En caso de éxito, se devuelve cero. En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

## Errores

`EACCES`

: Se niega el permiso de búsqueda para uno de los directorios en el camino prefijo de `path`. (Ver también `path_resolution(7)`.)

`EBADF`

: `fd` no es un descriptor de archivos abierto válido.

`EBADF`

: (`fstatat()`) `path` es relativa pero `dirfd` no es `AT_FDCWD` ni un descriptor de archivos válido.

`EFAULT`

: Mala dirección.

`EINVAL`

: (`fstatat()`) Bandera inválida especificada en `flags`.

`ELOOP`

: Demasiados enlaces simbólicos encontrados mientras atraviesan el camino.

`ENAMETOOLONG`

: `path` es demasiado largo.

`ENOENT`

: Un componente de `path` no existe o es un enlace simbólico colgando.

`ENOENT`

: `path` es una cadena vacía y `AT_EMPTY_PATH` no se especificó en `flags`.

`ENOMEM`

: Fuera de memoria (es decir, memoria del núcleo).

`ENOTDIR`

: Un componente del prefijo de ruta de `path` no es un directorio.

`ENOTDIR`

: (`fstatat()`) `path` es relativa y `dirfd` es un descriptor de archivos que se refiere a un archivo distinto de un directorio.

`EOVERFLOW`

: `path` o `fd` se refiere a un fichero cuyo tamaño, número de inodo o número de bloques no pueden ser representados, respectivamente, en los tipos `off_t`, `ino_t`, o `blkcnt_t`. Este error puede ocurrir cuando, por ejemplo, una aplicación compilada en una plataforma 32-bit sin `-D_FILE_OFFSET_BITS=64` llama `stat()` en un fichero cuyo tamaño excede `(1<<31)-1` bytes.

## Estándares

`POSIX.1`-2024.

## Historia

`stat()`

`fstat()`

`lstat()`

: SVr4, 4.3BSD, `POSIX.1`-2001.

`fstatat()`

: `POSIX.1`-2008. Linux 2.6.16, glibc 2.4.

Según `POSIX.1`-2001, `lstat()` en un enlace simbólico necesita devolver información válida sólo en el campo `st_size` y el tipo de archivo del campo `st_mode` de la estructura `stat`. `POSIX.1`-2008 ajusta la especificación, requiriendo `lstat()` devolver información válida en todos los campos excepto los bits de modo en `st_mode`.

El uso de los campos `st_blocks` y `st_blksize` puede ser menos portátil. (Se introdujeron en `BSD`. La interpretación difiere entre sistemas, y posiblemente en un sistema único cuando se involucran los montajes `NFS`.)

### Diferencias de biblioteca/canal C

Con el tiempo, aumenta el tamaño del `stat` estructura han llevado a tres versiones sucesivas de `stat()`: `sys_stat`() (slot `__NR_oldstat`), `sys_newstat`() (slot `__NR_stat`), y `sys_stat64()` (slot) `__NR_stat64`) on 32-bit plataformas como i386. Las dos primeras versiones ya estaban presentes en Linux 1.0 (aunque con nombres diferentes); el último fue añadido en Linux 2.4. Se aplican comentarios similares para `fstat()` y `lstat()`.

Las versiones internas del núcleo de la estructura `stat` tratadas por las diferentes versiones son, respectivamente:

`__old_kernel_stat`

: La estructura original, con campos bastante estrechos, y sin relleno.

`stat`

: Ampliar `st_ino` campo y relleno agregado a varias partes de la estructura para permitir la expansión futura.

`stat64`

: Incluso mayor campo `st_ino`, más grande `st_uid` y `st_gid` campos para acomodar la expansión Linux-2.4 de UIDs y GIDs a 32 bits, y varios otros campos ampliados y posterior relleno en la estructura. (Los bytes de padding despiadados fueron eventualmente consumidos en Linux 2.6, con el advenimiento de 32-bit IDs de dispositivo y nanos para los campos de los tiempos.

La función glibc `stat()` wrapper esconde estos detalles de las aplicaciones, invocando la versión más reciente de la llamada al sistema proporcionada por el kernel, y reempaquetando la información devuelta si es necesaria para los viejos binarios.

En los sistemas modernos 64-bit, la vida es más simple: hay una llamada única `stat()` sistema y el núcleo trata con una estructura `stat` que contiene campos de un tamaño suficiente.

La llamada al sistema subyacente empleada por la función glibc `fstatat()` wrapper se llama `fstatat64()` o, en algunas arquitecturas, `newfstatat()`.

## Ejemplos

El siguiente programa llama a `lstat()` y muestra campos seleccionados en la estructura devuelta `stat`.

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

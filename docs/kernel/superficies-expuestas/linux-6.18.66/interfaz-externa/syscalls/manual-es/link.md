# link(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/link.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 1992, Drew Eckhardt <drew@cs.colorado.edu>; Copyright 1993, Ian Jackson <iwj10@cus.cam.ac.uk>; Copyright 2006-2014, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/link.2`; SHA-256 `6ce7a25af4baf728f554a0d6e711600ec5f0946a5068c8f2116e2013f2397885`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 12; segmentos con conservación literal por fragmentos: 1.

## Nombre

`link, linkat` - hacer un nuevo nombre para un archivo

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <unistd.h>
```

```
int link(const char *oldpath, const char *newpath);
```

```
#include <fcntl.h>           /* Definition of AT_* constants */
#include <unistd.h>
```

```
int linkat(int olddirfd, const char *oldpath,
           int newdirfd, const char *newpath, int flags);
```

Requisitos para el análisis de imágenes para el macro (ver `feature_test_macros(7)`):

`linkat()`:

```


    Since glibc 2.10:

        _POSIX_C_SOURCE >= 200809L

    Before glibc 2.10:

        _ATFILE_SOURCE
```

## Descripción

`link()` crea un nuevo enlace (también conocido como un enlace duro) a un archivo existente.

Si `newpath` existe, no será sobrescrito.

Este nuevo nombre puede ser utilizado exactamente como el antiguo para cualquier operación; ambos nombres se refieren al mismo archivo (y así tienen los mismos permisos y la propiedad) y es imposible decir cuál nombre era el "original".

### `linkat()`

La llamada al sistema `linkat()` funciona exactamente de la misma manera que `link()`, excepto por las diferencias descritas aquí.

Si el nombre de ruta dado en `oldpath` es relativo, entonces se interpreta en relación con el directorio a que se refiere el descriptor de ficheros `olddirfd` (en vez de relativo al directorio de trabajo actual del proceso invocante, como lo hace `link()` para un nombre de ruta relativo).

Si `oldpath` es relativa y `olddirfd` es el valor especial `AT_FDCWD`, entonces `oldpath` se interpreta en relación con el directorio de trabajo actual del proceso invocante (como `link()`).

Si `oldpath` es absoluta, entonces `olddirfd` es ignorado.

La interpretación de `newpath` es como `oldpath`, excepto que un nombre de ruta relativo se interpreta en relación con el directorio a que se refiere el descriptor de fichero `newdirfd`.

Los siguientes valores pueden ser combinado mediante OR bit a bit en `flags`:

`AT_EMPTY_PATH` (desde Linux 2.6.39)

: Si `oldpath` es una cadena vacía, crear un enlace al archivo referenciado por `olddirfd` (que puede haber sido obtenida usando el `open(2)` `O_PATH` indicador). En este caso, `olddirfd` puede referirse a cualquier tipo de archivo excepto un directorio. Esto generalmente no funcionará si el archivo tiene un recuento de enlace de cero (archivos creados con `O_TMPFILE` y sin `O_EXCL` es una excepción). El callador debe tener el `CAP_DAC_READ_SEARCH` la capacidad para utilizar esta indicador. Esta indicador es específica para Linux; definir `_GNU_SOURCE` para obtener su definición.

`AT_SYMLINK_FOLLOW` (desde Linux 2.6.18)

: Por defecto, `linkat()`, no dereference `oldpath` si es un enlace simbólico (como `link()`). La indicador `AT_SYMLINK_FOLLOW` puede ser especificada en `flags` para que `oldpath` sea dereferida si es un enlace simbólico. Si se monta procfs, esto se puede utilizar como una alternativa a `AT_EMPTY_PATH`, como esta:

:

```
linkat(AT_FDCWD, "/proc/self/fd/<fd>", newdirfd,

       newname, AT_SYMLINK_FOLLOW);
    
```

Antes de Linux 2.6.18, el argumento `flags` no se utilizó, y tuvo que ser especificado como 0.

Vea `openat(2)` para una explicación de la necesidad de `linkat()`.

## Valor de retorno

En caso de éxito, se devuelve cero. En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

## Errores

`EACCES`

: Se niega el acceso a la guía que contiene `newpath`, o se deniega el permiso de búsqueda para uno de los directorios en el prefijo de ruta `oldpath` o `newpath`. (Ver también `path_resolution(7)`.)

`EDQUOT`

: La cuota de bloques de disco del usuario en el sistema de archivos se ha agotado.

`EEXIST`

: `newpath` ya existe.

`EFAULT`

: `oldpath` o `newpath` puntos fuera de su espacio de dirección accesible.

`EIO`

: Se produjo un error de I/O.

`ELOOP`

: Se encontraron demasiados enlaces simbólicos en la resolución `oldpath` o `newpath`.

`EMLINK`

: El archivo a que se refiere `oldpath` ya tiene el número máximo de enlaces a él. Por ejemplo, en un sistema de archivos `ext4(5)` que no emplea la función `dir_index`, el límite en el número de enlaces duros a un archivo es 65,000; en `btrfs(5)`, el límite es 65,535 links.

`ENAMETOOLONG`

: `oldpath` o `newpath` era demasiado largo.

`ENOENT`

: Un componente de directorio en `oldpath` o `newpath` no existe o es un enlace simbólico colgando.

`ENOMEM`

: La memoria del núcleo insuficiente estaba disponible.

`ENOSPC`

: El dispositivo que contiene el archivo no tiene espacio para la nueva entrada del directorio.

`ENOTDIR`

: Un componente utilizado como directorio en `oldpath` o `newpath` no es, de hecho, un directorio.

`EPERM`

: `oldpath` es un directorio.

`EPERM`

: El sistema de archivos que contiene `oldpath` y `newpath` no admite la creación de enlaces duros.

`EPERM` (desde Linux 3.6)

: El callador no tiene permiso para crear un enlace duro con este archivo (ver la descripción de `/proc/sys/fs/protected_hardlinks` en `proc_sys_fs(5)`).

`EPERM`

: `oldpath` está marcada inmutable o solo anexa. (Ver `FS_IOC_SETFLAGS(2const)`.)

`EROFS`

: El archivo está en un sistema de archivos sólo lectura.

`EXDEV`

: `oldpath` y `newpath` no están en el mismo sistema de archivos montados. (Linux permite montar un sistema de archivos en múltiples puntos, pero `link()` no funciona en diferentes montajes, incluso si el mismo sistema de archivos está montado en ambos.)

Los siguientes errores adicionales pueden ocurrir para `linkat()`:

`EBADF`

: `oldpath` (`newpath`) es relativo pero `olddirfd` (`newdirfd`) no es `AT_FDCWD` ni un descriptor de fichero válido.

`EINVAL`

: Se especificó un valor de indicador inválida en `flags`.

`ENOENT`

: `AT_EMPTY_PATH` fue especificado en `flags`, pero el callador no tenía la capacidad `CAP_DAC_READ_SEARCH`.

`ENOENT`

: Se intentó conectarse al archivo `/proc/self/fd/NN` correspondiente a un descriptor de archivos creado con

:

```
open(path, O_TMPFILE | O_EXCL, mode);
    
```

: Vea `open(2)`.

`ENOENT`

: Se intentó conectar a un archivo `/proc/self/fd/NN` correspondiente a un archivo que se ha eliminado.

`ENOENT`

: `oldpath` es un nombre relativo y `olddirfd` se refiere a un directorio que se ha eliminado, o `newpath` es un nombre relativo y `newdirfd` se refiere a un directorio que se ha borrado.

`ENOTDIR`

: `oldpath` es relativa y `olddirfd` es un descriptor de archivos que se refiere a un archivo distinto de un directorio; o similar para `newpath` y `newdirfd`

`EPERM`

: `AT_EMPTY_PATH` fue especificado en `flags`, `oldpath` es una cadena vacía, y `olddirfd` se refiere a un directorio.

## Versiones

`POSIX.1`-2001 dice que `link()` debe dereferir `oldpath` si es un enlace simbólico. Sin embargo, como Linux 2.0, Linux no lo hace: si `oldpath` es un enlace simbólico, entonces `newpath` se crea como un enlace (hard) al mismo fichero simbólico (es decir, `newpath` se convierte en un enlace simbólico al mismo archivo que `oldpath` se refiere a la implementación). `POSIX.1`-2008 cambia la especificación de `link()`, haciendo que sea dependiente de la implementación ya sea `oldpath` es dereferido si es un enlace simbólico. Para un control preciso sobre el tratamiento de enlaces simbólicos al crear un enlace, use `linkat()`.

### glibc

En los núcleos más antiguos donde `linkat()` no está disponible, la función de envoltura glibc se remonta al uso de `link()`, a menos que se especifique el `AT_SYMLINK_FOLLOW`. Cuando `oldpath` y `newpath` son nombres de ruta relativos, glibc construye los nombres de ruta basados en los enlaces simbólicos en `/proc/self/fd` que corresponden a los argumentos `olddirfd` y `newdirfd`.

## Estándares

`POSIX.1`-2024.

## Historia

`link()`

: 4.3BSD, SVr4, `POSIX.1`-1988 (pero véase `VERSIONS`).

`linkat()`

: `POSIX.1`-2008, glibc 2.4, Linux 2.6.16.

## Notas

Enlaces difíciles, como creado por `link()`, no pueden abarcar sistemas de archivos. Utilice `symlink(2)` si esto es necesario.

## Fallos

En `NFS` filesystems, el código de devolución puede estar mal en caso de que el servidor `NFS` realice la creación de enlaces y muere antes de que pueda decirlo. Utilice `stat(2)` para averiguar si el enlace fue creado.

## Véase también

`ln(1)`, `open(2)`, `rename(2)`, `stat(2)`, `symlink(2)`, `unlink(2)`, `path_resolution(7)`, `symlink(7)`

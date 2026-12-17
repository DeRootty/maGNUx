# chmod(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/chmod.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 1992, Drew Eckhardt <drew@cs.colorado.edu>; Copyright 2006-2014, Michael Kerrisk <tmk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/chmod.2`; SHA-256 `4c08b643e86700b9cb05ee2cdde84c60c901132fc129666ba39b5d841c6d9b0f`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 10; segmentos con conservación literal por fragmentos: 1.

## Nombre

`chmod, fchmod, fchmodat` - cambio de permisos de un archivo

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <sys/stat.h>
```

```
int chmod(const char *path, mode_t mode);
int fchmod(int fd, mode_t mode);
```

```
#include <fcntl.h>           /* Definition of AT_* constants */
#include <sys/stat.h>
```

```
int fchmodat(int dirfd, const char *path, mode_t mode, int flags);
```

Requisitos para el análisis de imágenes para el macro (ver `feature_test_macros(7)`):

```
fchmod():

    Since glibc 2.24:

        _POSIX_C_SOURCE >= 199309L

    glibc 2.19 to glibc 2.23

        _POSIX_C_SOURCE

    glibc 2.16 to glibc 2.19:

        _BSD_SOURCE || _POSIX_C_SOURCE

    glibc 2.12 to glibc 2.16:

        _BSD_SOURCE || _XOPEN_SOURCE >= 500

            || _POSIX_C_SOURCE >= 200809L

    glibc 2.11 and earlier:

        _BSD_SOURCE || _XOPEN_SOURCE >= 500
```

`fchmodat()`:

```


    Since glibc 2.10:

        _POSIX_C_SOURCE >= 200809L

    Before glibc 2.10:

        _ATFILE_SOURCE
```

## Descripción

El sistema `chmod()` y `fchmod()` llama a cambiar el modo de archivo bits. (El modo de archivo consiste en los bits de permiso de archivo más el set-user-ID, set-group-ID y bits pegajosos.) Estas llamadas al sistema difieren solamente en cómo se especifica el archivo:

•

: `chmod()` cambia el modo del archivo especificado cuyo nombre de ruta se da en `path`, que se desentiende si es un enlace simbólico.

•

: `fchmod()` cambia el modo del archivo a que se refiere el descriptor de archivo abierto `fd`.

El nuevo modo de archivo se especifica en `mode`, que es una máscara de bit creada por ORing juntos cero o más de los siguientes:

`S_ISUID` (04000)

: set-user-ID (indúzcase el ID de usuario eficaz del proceso de inicio en `execve(2)`)

`S_ISGID` (02000)

: set-group-ID (set process effective group ID on `execve(2)`; mandatory locking, como se describe en `fcntl(2)`; tomar un nuevo grupo de archivos desde el directorio padre, como se describe en `chown(2)` y `mkdir(2)`)

`S_ISVTX` (01000)

: bit pegajoso (marca de eliminación restringida, como se describe en `unlink(2)`)

`S_IRUSR` (00400)

: leído por el propietario

`S_IWUSR` (00200)

: escrito por el propietario

`S_IXUSR` (00100)

: ejecuta/busca por propietario ("busca" se aplica para directorios, y significa que las entradas dentro del directorio pueden ser accedidas)

`S_IRGRP` (00040)

: leído por el grupo

`S_IWGRP` (00020)

: escrito por grupo

`S_IXGRP` (00010)

: ejecución/búsqueda por grupo

`S_IROTH` (00004)

: leído por otros

`S_IWOTH` (00002)

: escrito por otros

`S_IXOTH` (00001)

: ejecuta/busca por otros

El efectivo `UID` del proceso invocante debe coincidir con el propietario del archivo, o el proceso debe ser privilegiado (Linux: debe tener la capacidad `CAP_FOWNER`).

Si el proceso invocante no es privilegiado (Linux: no tiene la capacidad `CAP_FSETID`), y el grupo del archivo no coincide con el ID de grupo efectivo del proceso o uno de sus IDs de grupo suplementarios, el bit `S_ISGID` será apagado, pero esto no causará un error para ser devuelto.

Como medida de seguridad, dependiendo del sistema de archivos, los bits de ejecución set-user-ID y set-group-ID pueden ser apagados si se escribe un archivo. (En Linux, esto ocurre si el proceso de escritura no tiene el `CAP_FSETID` () En algunos sistemas de archivos, sólo el superusuario puede establecer la parte pegajosa, que puede tener un significado especial. Para el bit pegajoso, y para bits de sistema-ID y conjunto-grupo-ID en directorios, ver `inode(7)`.

En `NFS` sistemas de archivos, restringir los permisos influirá inmediatamente en los archivos ya abiertos, porque el control de acceso se realiza en el servidor, pero los archivos abiertos son mantenidos por el cliente. Ampliar los permisos puede ser retrasado para otros clientes si el caché de atributo está habilitado en ellos.

### `fchmodat()`

La llamada al sistema `fchmodat()` funciona exactamente de la misma manera que `chmod()`, excepto por las diferencias descritas aquí.

Si `path` es relativa, entonces se interpreta en relación al directorio a que se refiere el descriptor de fichero `dirfd` (en vez de relativo al directorio de trabajo actual del proceso de convocatoria, como lo hace `chmod()` para un nombre de ruta relativo).

Si `path` es relativa y `dirfd` es el valor especial `AT_FDCWD`, entonces `path` se interpreta en relación con el directorio de trabajo actual del proceso invocante (como `chmod()`).

Si `path` es absoluta, entonces `dirfd` es ignorado.

`flags` puede ser 0, o incluir las siguientes indicadores:

`AT_EMPTY_PATH` (desde Linux 6.6)

: Si `path` es una cadena vacía, opera en el archivo a que se refiere `dirfd` (que puede haber sido obtenido utilizando el indicador `open(2)` `O_PATH`). En este caso, `dirfd` puede referirse a cualquier tipo de archivo, no sólo un directorio. Si `dirfd` es `AT_FDCWD`, la llamada funciona en el directorio de trabajo actual. Esta indicador es Linux-specific; define `_GNU_SOURCE` para obtener su definición.

`AT_SYMLINK_NOFOLLOW`

: Si `path` es un enlace simbólico, no lo desreferencie: en cambio, operen en el enlace mismo.

Vea `openat(2)` para una explicación de la necesidad de `fchmodat()`.

## Valor de retorno

En caso de éxito, se devuelve cero. En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

## Errores

Dependiendo del sistema de archivos, se pueden devolver errores distintos a los enumerados a continuación.

Los errores más generales para `chmod()` se enumeran a continuación:

`EACCES`

: El permiso de búsqueda se niega en un componente del prefijo del camino. (Ver también `path_resolution(7)`.)

`EBADF`

: (`fchmod()`) El descriptor de fichero `fd` no es válido.

`EBADF`

: (`fchmodat()`) `path` es relativa pero `dirfd` no es `AT_FDCWD` ni un descriptor de archivos válido.

`EFAULT`

: `path` puntos fuera de su espacio de dirección accesible.

`EINVAL`

: (`fchmodat()`) Bandera inválida especificada en `flags`.

`EIO`

: Se produjo un error de I/O.

`ELOOP`

: Se encontraron demasiados enlaces simbólicos para resolver `path`.

`ENAMETOOLONG`

: `path` es demasiado largo.

`ENOENT`

: El archivo no existe.

`ENOMEM`

: La memoria del núcleo insuficiente estaba disponible.

`ENOTDIR`

: Un componente del prefijo de ruta no es un directorio.

`ENOTDIR`

: (`fchmodat()`) `path` es relativa y `dirfd` es un descriptor de archivos que se refiere a un archivo distinto de un directorio.

`ENOTSUP`

: (`fchmodat()`) `flags` especificado `AT_SYMLINK_NOFOLLOW`, que no es compatible.

`EPERM`

: El efectivo `UID` no coincide con el propietario del archivo, y el proceso no es privilegiado (Linux: no tiene la capacidad `CAP_FOWNER`).

`EPERM`

: El archivo está marcado inmutable o solo anexado. (Ver `FS_IOC_SETFLAGS(2const)`.)

`EROFS`

: El archivo nombrado reside en un sistema de archivos sólo lectura.

## Versiones

### Diferencias de biblioteca/canal C

La función de envoltura `GNU` C de la biblioteca `fchmodat()` implementa la interfaz especificada `POSIX` descrita en esta página. Esta interfaz difiere de la llamada al sistema Linux subyacente, que no tiene un argumento `flags`.

### notas de glibc

En los núcleos más antiguos donde `fchmodat()` no está disponible, la función de envoltura glibc se remonta al uso de `chmod()`. Cuando `path` es un nombre de ruta relativo, glibc construye un nombre de ruta basado en el enlace simbólico en `/proc/self/fd` que corresponde al argumento `dirfd`.

## Estándares

`POSIX.1`-2024.

## Historia

`chmod()`

: SVr4, `POSIX.1`1988, 4.4BSD.

`fchmod()`

: SVr4, 4.4BSD, SUSv1, `POSIX.1`-1996.

`fchmodat()`

: `POSIX.1`-2008. Linux 2.6.16, glibc 2.4.

`AT_SYMLINK_NOFOLLOW`

: `POSIX.1`-2008, glibc 2.32, Linux 6.5.

## Véase también

`chmod(1)`, `chown(2)`, `execve(2)`, `open(2)`, `stat(2)`, `inode(7)`, `path_resolution(7)`, `symlink(7)`

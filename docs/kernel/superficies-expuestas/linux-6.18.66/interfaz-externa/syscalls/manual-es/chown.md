# chown(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/chown.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 1992, Drew Eckhardt <drew@cs.colorado.edu>; Copyright 1998, Andries E. Brouwer <aeb@cwi.nl>; Copyright 2006-2014, Michael Kerrisk <tmk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/chown.2`; SHA-256 `d291a3ec0aed9bc5dc032c9898e49fb9c25247bae81c318f22024bc9427a171d`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 12; segmentos con conservación literal por fragmentos: 1.

## Nombre

`chown, fchown, lchown, fchownat` - cambio de propiedad de un archivo

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <unistd.h>
```

```
int chown(const char *path, uid_t owner, gid_t group);
int fchown(int fd, uid_t owner, gid_t group);
int lchown(const char *path, uid_t owner, gid_t group);
```

```
#include <fcntl.h>           /* Definition of AT_* constants */
#include <unistd.h>
```

```
int fchownat(int dirfd, const char *path,
             uid_t owner, gid_t group, int flags);
```

Requisitos para el análisis de imágenes para el macro (ver `feature_test_macros(7)`):

`fchown()`, `lchown()`:

```


    /* Since glibc 2.12: */ _POSIX_C_SOURCE >= 200809L

        || _XOPEN_SOURCE >= 500

        || /* glibc <= 2.19: */ _BSD_SOURCE
```

`fchownat()`:

```


    Since glibc 2.10:

        _POSIX_C_SOURCE >= 200809L

    Before glibc 2.10:

        _ATFILE_SOURCE
```

## Descripción

Estas llamadas de sistema cambian el propietario y el grupo de un archivo. Las llamadas `chown()`, `fchown()` y `lchown()` sistema difieren solamente en cómo se especifica el archivo:

•

: `chown()` cambia la propiedad del archivo especificado por `path`, que es dereferido si es un enlace simbólico.

•

: `fchown()` cambia la propiedad del archivo a que se refiere el descriptor de fichero abierto `fd`.

•

: `lchown()` es como `chown()`, pero no dereference enlaces simbólicos.

Sólo un proceso privilegiado (Linux: uno con la capacidad `CAP_CHOWN`) puede cambiar el propietario de un archivo. El propietario de un archivo puede cambiar el grupo del archivo a cualquier grupo de los cuales ese propietario es miembro. Un proceso privilegiado (Linux: con `CAP_CHOWN`) puede cambiar el grupo arbitrariamente.

Si se especifica `owner` o `group` como -1, entonces no se cambia el ID.

Cuando el propietario o grupo de un archivo ejecutable es cambiado por un usuario no privilegiado, se limpian los bits `S_ISUID` y `S_ISGID` mode. `POSIX` no especifica si esto también debe suceder cuando root hace el `chown()`; el comportamiento de Linux depende de la versión del kernel, y desde Linux 2.2.13, root se trata como otros usuarios. En caso de un archivo no ejecutable (es decir, uno para el cual no se establece el bit `S_IXGRP`) el bit `S_ISGID` indica el bloqueo obligatorio, y no es aclarado por `chown()`.

Cuando el propietario o grupo de un archivo ejecutable se cambia (por cualquier usuario), se eliminan todos los conjuntos de capacidad para el archivo.

### `fchownat()`

La llamada al sistema `fchownat()` funciona exactamente de la misma manera que `chown()`, excepto por las diferencias descritas aquí.

Si `path` es relativa, entonces se interpreta en relación al directorio a que se refiere el descriptor de fichero `dirfd` (en vez de relativo al directorio de trabajo actual del proceso de convocatoria, como lo hace `chown()` para un nombre de ruta relativo).

Si `path` es relativa y `dirfd` es el valor especial `AT_FDCWD`, entonces `path` se interpreta en relación con el directorio de trabajo actual del proceso invocante (como `chown()`).

Si `path` es absoluta, entonces `dirfd` es ignorado.

El argumento `flags` es una máscara de bit creada por ORing juntos 0 o más de los siguientes valores;

`AT_EMPTY_PATH` (desde Linux 2.6.39)

: Si `path` es una cadena vacía, opera en el archivo a que se refiere `dirfd` (que puede haber sido obtenido utilizando el indicador `open(2)` `O_PATH`). En este caso, `dirfd` puede referirse a cualquier tipo de archivo, no sólo un directorio. Si `dirfd` es `AT_FDCWD`, la llamada funciona en el directorio de trabajo actual. Esta indicador es Linux-specific; define `_GNU_SOURCE` para obtener su definición.

`AT_SYMLINK_NOFOLLOW`

: Si `path` es un enlace simbólico, no lo desreference: en cambio, opere en el enlace mismo, como `lchown()`. (Por defecto, `fchownat()` dereferencias enlaces simbólicos, como `chown()`.)

Vea `openat(2)` para una explicación de la necesidad de `fchownat()`.

## Valor de retorno

En caso de éxito, se devuelve cero. En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

## Errores

Dependiendo del sistema de archivos, se pueden devolver errores distintos a los enumerados a continuación.

Los errores más generales para `chown()` se enumeran a continuación.

`EACCES`

: El permiso de búsqueda se niega en un componente del prefijo del camino. (Ver también `path_resolution(7)`.)

`EBADF`

: (`fchown()`) `fd` no es un descriptor de fichero abierto válido.

`EBADF`

: (`fchownat()`) `path` es relativa pero `dirfd` no es `AT_FDCWD` ni un descriptor de archivos válido.

`EFAULT`

: `path` puntos fuera de su espacio de dirección accesible.

`EINVAL`

: (`fchownat()`) Bandera inválida especificada en `flags`.

`EIO`

: (`fchown()`) Se produjo un error de nivel I/O bajo al modificar el inodo.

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

: (`fchownat()`) `path` es relativa y `dirfd` es un descriptor de archivos que se refiere a un archivo distinto de un directorio.

`EPERM`

: El proceso de convocatoria no tenía los permisos necesarios (ver arriba) para cambiar de propietario y/o grupo.

`EPERM`

: El archivo está marcado inmutable o solo anexado. (Ver `FS_IOC_SETFLAGS(2const)`.)

`EROFS`

: El archivo nombrado reside en un sistema de archivos sólo lectura.

## Versiones

La versión 4.4BSD puede ser utilizada sólo por el superusuario (es decir, los usuarios ordinarios no pueden dar archivos).

## Estándares

`POSIX.1`-2024.

## Historia

`chown()`

: SVr4, `POSIX.1`1988, 4.4BSD.

`fchown()`

: SVr4, 4.4BSD, SUSv1, `POSIX.1`-2001.

`lchown()`

: SVr4, 4.4BSD, SUSv1, `POSIX.1`-2001 `XSI`, `POSIX.1`-2008.

`fchownat()`

: `POSIX.1`-2008. Linux 2.6.16, glibc 2.4.

## Notas

### Propiedad de nuevos archivos

Cuando se crea un nuevo archivo (por ejemplo, `open(2)` o `mkdir(2)`), su propietario se hace igual que el ID de usuario del sistema de archivos del proceso de creación. El grupo del archivo depende de una gama de factores, incluyendo el tipo de sistema de archivos, las opciones utilizadas para montar el sistema de archivos, y si el bit de modo set-group-ID está habilitado en el directorio padre. Si el sistema de archivos soporta las opciones `-o grpid` (o, sinónimo `-o bsdgroups`) y `-o nogrpid` (o, sinónimo `-o sysvgroups`) `mount(8)`, las reglas son las siguientes:

•

: Si el sistema de archivos se monta con `-o grpid`, entonces el grupo de un nuevo archivo se hace igual que el del directorio padre.

•

: Si el sistema de archivos se monta con `-o nogrpid` y el bit set-group-ID está deshabilitado en el directorio padre, entonces el grupo de un nuevo archivo se hace igual que el sistema de archivos del proceso `GID`.

•

: Si el sistema de archivos se monta con `-o nogrpid` y el bit set-group-ID está habilitado en el directorio padre, entonces el grupo de un nuevo archivo se hace igual que el del directorio padre.

Como en Linux 4.12, las opciones de montaje `-o grpid` y `-o nogrpid` son compatibles con ext2, ext3, ext4, y `XFS`. Los sistemas de archivos que no soportan estas opciones de montaje siguen las reglas `-o nogrpid`.

### notas de glibc

En los núcleos más antiguos donde `fchownat()` no está disponible, la función de envoltura glibc se remonta al uso de `chown()` y `lchown()`. Cuando `path` es relativa, glibc construye un nombre de ruta basado en el enlace simbólico en `/proc/self/fd` que corresponde al argumento `dirfd`.

### `NFS`

La semántica `chown()` se viola deliberadamente en los sistemas de archivos `NFS` que tienen habilitado `UID` asignación. Adicionalmente, la semántica de todas las llamadas al sistema que acceden al contenido del archivo se viola, porque `chown()` puede causar revocación de acceso inmediato en archivos ya abiertos. El caché lateral del cliente puede conducir a un retraso entre el tiempo en que se ha cambiado la propiedad para permitir el acceso de un usuario y el momento en que el archivo puede realmente.

### Detalles históricos

El Linux `chown()` original, `fchown()`, y `lchown()` llamadas al sistema soportaban solamente 16-bit IDs de usuario y grupo. Posteriormente, Linux 2.4 agregó `chown32()`, `fchown32()` y `lchown32()`, apoyando 32-bit IDs. El glibc `chown()`, `fchown()`, y `lchown()` funciones de envoltura se ocupan de manera transparente de las variaciones a través de versiones del kernel.

Antes de Linux 2.1.81 (excepto 2.1.46), `chown()` no siguió enlaces simbólicos. Desde Linux 2.1.81, `chown()` sigue enlaces simbólicos, y hay una nueva llamada al sistema `lchown()` que no sigue enlaces simbólicos. Desde Linux 2.1.86, esta nueva llamada (que tiene la misma semántica que la antigua `chown()`) tiene el mismo número de syscall, y `chown()` tiene el nuevo número.

## Ejemplos

El siguiente programa cambia la propiedad del archivo nombrado en su segundo argumento de línea de comandos al valor especificado en su primer argumento de línea de comandos. El nuevo propietario puede ser especificado ya sea como un ID de usuario numérico, o como nombre de usuario (que se convierte en un ID de usuario utilizando `getpwnam(3)` para realizar una búsqueda en el archivo de contraseña del sistema).

### Código fuente del programa

```
#include <pwd.h>
#include <stdio.h>
#include <stdlib.h>
#include <sys/types.h>
#include <unistd.h>
int
main(int argc, char *argv[])
{

    char           *endptr;

    uid_t          uid;

    struct passwd  *pwd;

    if (argc != 3 || argv[1][0] == '\0') {

        fprintf(stderr, "%s <owner> <file>\n", argv[0]);

        exit(EXIT_FAILURE);

    }

    uid = strtol(argv[1], &endptr, 10);  /* Allow a numeric string */

    if (*endptr != '\0') {         /* Was not pure numeric string */

        pwd = getpwnam(argv[1]);   /* Try getting UID for username */

        if (pwd == NULL) {

            perror("getpwnam");

            exit(EXIT_FAILURE);

        }

        uid = pwd->pw_uid;

    }

    if (chown(argv[2], uid, -1) == -1) {

        perror("chown");

        exit(EXIT_FAILURE);

    }

    exit(EXIT_SUCCESS);
}
```

## Véase también

`chgrp(1)`, `chown(1)`, `chmod(2)`, `flock(2)`, `path_resolution(7)`, `symlink(7)`

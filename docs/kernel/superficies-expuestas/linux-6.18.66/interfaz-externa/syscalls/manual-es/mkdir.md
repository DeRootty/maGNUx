# mkdir(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/mkdir.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 1992, Drew Eckhardt <drew@cs.colorado.edu>; Copyright 1993-1994, Ian Jackson <iwj10@cus.cam.ac.uk>; Copyright 2006-2014, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [GPL-1.0-or-later](licencias/GPL-1.0-or-later.txt)

Fuente exacta: `man/man2/mkdir.2`; SHA-256 `5e9cbb14f4d43da7612f21920a295e6fb270cec4047cdcf2dd8b94c8360844e9`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 11; segmentos con conservación literal por fragmentos: 1.

## Nombre

`mkdir, mkdirat` - crear un directorio

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <sys/stat.h>
```

```
int mkdir(const char *path, mode_t mode);
```

```
#include <fcntl.h>           /* Definition of AT_* constants */
#include <sys/stat.h>
```

```
int mkdirat(int dirfd, const char *path, mode_t mode);
```

Requisitos de macros de prueba de características para glibc (véase `feature_test_macros(7)`):

`mkdirat()`:

```


    Since glibc 2.10:

        _POSIX_C_SOURCE >= 200809L

    Before glibc 2.10:

        _ATFILE_SOURCE
```

## Descripción

`mkdir()` intenta crear un directorio llamado `path`.

El argumento `mode` especifica el modo del nuevo directorio (véase `inode(7)`). Se modifica por la umask del proceso de la manera habitual: si no existe una ACL predeterminada, el modo del directorio creado es `mode & ~umask & 0777`. Que se respeten otros bits de `mode` depende del sistema operativo. Para Linux, véase VERSIONES.

El directorio recién creado será propiedad del UID efectivo del proceso. Si el directorio que contiene el archivo tiene establecido el bit set-group-ID, o si el sistema de archivos se monta con semántica de grupo BSD (`mount -o bsdgroups` o, de forma equivalente, `mount -o grpid`), el nuevo directorio heredará el grupo propietario del directorio padre; en caso contrario tendrá como grupo propietario el GID efectivo del proceso.

Si el directorio padre tiene establecido el bit set-group-ID, también lo tendrá el directorio recién creado.

### `mkdirat()`

La llamada al sistema `mkdirat()` funciona exactamente de la misma manera que `mkdir()`, excepto por las diferencias descritas aquí.

Si `path` es relativa, entonces se interpreta en relación al directorio a que se refiere el descriptor de fichero `dirfd` (en vez de relativo al directorio de trabajo actual del proceso invocante, como lo hace `mkdir()` para un nombre de ruta relativo).

Si `path` es relativa y `dirfd` es el valor especial `AT_FDCWD`, entonces `path` se interpreta en relación con el directorio de trabajo actual del proceso invocante (como `mkdir()`).

Si `path` es absoluta, entonces `dirfd` es ignorado.

Vea `openat(2)` para una explicación de la necesidad de `mkdirat()`.

## Valor de retorno

`mkdir()` y `mkdirat()` devuelven cero en caso de éxito. En caso de error, -1 es devuelto y `errno` se establece para indicar el error.

## Errores

`EACCES`

: El directorio padre no permite el permiso de escritura al proceso, o uno de los directorios en `path` no permitió el permiso de búsqueda. (Ver también `path_resolution(7)`.)

`EBADF`

: (`mkdirat()`) `path` es relativa pero `dirfd` no es `AT_FDCWD` ni un descriptor de archivos válido.

`EDQUOT`

: Se ha agotado la cuota del usuario de bloques de disco o inodos del sistema de archivos.

`EEXIST`

: `path` ya existe (no necesariamente como un directorio). Esto incluye el caso en el que `path` es un enlace simbólico, exista o no su destino.

`EFAULT`

: `path` apunta fuera del espacio de direcciones accesible del proceso.

`EINVAL`

: El componente final ("basename") de `path` del nuevo directorio es inválido (por ejemplo, contiene caracteres no permitidos por el sistema de archivos subyacente).

`ELOOP`

: Se encontraron demasiados enlaces simbólicos para resolver `path`.

`EMLINK`

: El número de enlaces al directorio padre superaría `LINK_MAX`.

`ENAMETOOLONG`

: `path` era demasiado largo.

`ENOENT`

: Un componente de directorio en `path` no existe o es un enlace simbólico cuyo destino no existe.

`ENOMEM`

: No había suficiente memoria del kernel disponible.

`ENOSPC`

: El dispositivo que contiene `path` no tiene espacio para el nuevo directorio.

`ENOSPC`

: El nuevo directorio no se puede crear porque la cuota de disco del usuario está agotada.

`ENOTDIR`

: Un componente utilizado como directorio en `path` no es, de hecho, un directorio.

`ENOTDIR`

: (`mkdirat()`) `path` es relativa y `dirfd` es un descriptor de archivos que se refiere a un archivo distinto de un directorio.

`EPERM`

: El sistema de archivos que contiene `path` no admite la creación de directorios.

`EROFS`

: `path` se refiere a un archivo en un sistema de archivos sólo lectura.

`EOVERFLOW`

: No se han configurado las asignaciones de UID o GID (véase `user_namespaces(7)`).

## Versiones

Bajo Linux, además de los bits de permiso, también se respeta el bit `S_ISVTX` de `mode`.

### notas de glibc

En los núcleos más antiguos donde `mkdirat()` no está disponible, la función envoltorio de glibc recurre a `mkdir()`. Cuando `path` es relativa, glibc construye un nombre de ruta basado en el enlace simbólico en `/proc/self/fd` que corresponde al argumento `dirfd`.

## Estándares

`POSIX.1`-2024.

## Historia

`mkdir()`

: 4.2BSD, SVr4, `POSIX.1`-1988.

`mkdirat()`

: glibc 2.4, Linux 2.6.16, `POSIX.1`-2008.

## Notas

El protocolo subyacente de NFS presenta numerosas deficiencias; algunas afectan a `mkdir()`.

## Véase también

`mkdir(1)`, `chmod(2)`, `chown(2)`, `mknod(2)`, `mount(2)`, `rmdir(2)`, `stat(2)`, `umask(2)`, `unlink(2)`, `acl(5)`, `path_resolution(7)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->

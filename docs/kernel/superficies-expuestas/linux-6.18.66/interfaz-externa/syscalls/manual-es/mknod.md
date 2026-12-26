# mknod(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/mknod.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 1992, Drew Eckhardt <drew@cs.colorado.edu>; Copyright 1993-1994, Ian Jackson <iwj10@cus.cam.ac.uk>; Copyright 2006-2014, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [GPL-1.0-or-later](licencias/GPL-1.0-or-later.txt)

Fuente exacta: `man/man2/mknod.2`; SHA-256 `b88970b25d219b5880f3b89a61cb02fc6572b631f5e1a65b8578f9e649409392`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 11; segmentos con conservación literal por fragmentos: 2.

## Nombre

`mknod, mknodat` - crear un archivo especial o ordinario

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <sys/stat.h>
```

```
int mknod(const char *path, mode_t mode, dev_t dev);
```

```
#include <fcntl.h>           /* Definition of AT_* constants */
#include <sys/stat.h>
```

```
int mknodat(int dirfd, const char *path, mode_t mode, dev_t dev);
```

Requisitos de macros de prueba de características para glibc (ver `feature_test_macros(7)`):

`mknod()`:

```


    _XOPEN_SOURCE >= 500

        || /* Since glibc 2.19: */ _DEFAULT_SOURCE

        || /* glibc <= 2.19: */ _BSD_SOURCE || _SVID_SOURCE
```

## Descripción

La llamada al sistema `mknod()` crea un nodo del sistema de archivos (un archivo, un archivo especial de dispositivo o una tubería con nombre) denominado `path`, con los atributos especificados por `mode` y `dev`.

El argumento `mode` especifica tanto el modo de archivo a utilizar como el tipo de nodo a crear. Debe ser una combinación (mediante OR bit a bit) de uno de los tipos de archivos enumerados a continuación y cero o más de los bits de modo de archivo listados en `inode(7)`.

La máscara `umask` del proceso modifica el modo del archivo de la forma habitual: en ausencia de una ACL predeterminada, los permisos del nodo creado son `mode & ~umask`.

El tipo de archivo debe ser uno de `S_IFREG`, `S_IFCHR`, `S_IFBLK`, `S_IFIFO`, o `S_IFSOCK` para especificar un archivo regular (que se creará vacío), archivo especial de carácter, archivo especial de bloque, FIFO (tubería con nombre) o socket de dominio UNIX, respectivamente. (Un tipo de archivo de valor cero equivale a `S_IFREG`.)

Si el tipo de archivo es `S_IFCHR` o `S_IFBLK`, entonces `dev` especifica los números mayor y menor del archivo especial de dispositivo recién creado (`makedev(3)` puede ser útil para construir el valor para `dev`); de lo contrario se ignora.

Si `path` ya existe, o es un enlace simbólico, esta llamada falla con un error `EEXIST`.

El propietario del nodo recién creado será el UID efectivo del proceso. Si el directorio que lo contiene tiene activado el bit set-group-ID o si el sistema de archivos está montado con semántica de grupos BSD, el nodo hereda el grupo propietario del directorio padre; en caso contrario, su grupo propietario será el GID efectivo del proceso.

### `mknodat()`

La llamada al sistema `mknodat()` funciona exactamente de la misma manera que `mknod()`, excepto por las diferencias descritas aquí.

Si `path` es relativa, entonces se interpreta en relación al directorio a que se refiere el descriptor de fichero `dirfd` (en vez de relativo al directorio de trabajo actual del proceso invocante, como lo hace `mknod()` para un nombre de ruta relativo).

Si `path` es relativa y `dirfd` es el valor especial `AT_FDCWD`, entonces `path` se interpreta en relación con el directorio de trabajo actual del proceso invocante (como `mknod()`).

Si `path` es absoluta, entonces `dirfd` es ignorado.

Vea `openat(2)` para una explicación de la necesidad de `mknodat()`.

## Valor de retorno

`mknod()` y `mknodat()` devuelven cero si tienen éxito. En caso de error, -1 es devuelto y `errno` se establece para indicar el error.

## Errores

`EACCES`

: El directorio padre no concede permiso de escritura al proceso, o alguno de los directorios del prefijo de ruta de `path` no concede permiso de búsqueda. (Ver también `path_resolution(7)`.)

`EBADF`

: (`mknodat()`) `path` es relativa pero `dirfd` no es `AT_FDCWD` ni un descriptor de archivos válido.

`EDQUOT`

: Se ha agotado la cuota del usuario de bloques de disco o inodos del sistema de archivos.

`EEXIST`

: `path` ya existe. Esto incluye el caso en el que `path` es un enlace simbólico, colgante o no.

`EFAULT`

: `path` apunta fuera del espacio de direcciones accesible.

`EINVAL`

: `mode` solicitó la creación de algo que no sea un archivo regular, un archivo especial del dispositivo, `FIFO` o socket.

`ELOOP`

: Se encontraron demasiados enlaces simbólicos para resolver `path`.

`ENAMETOOLONG`

: `path` era demasiado largo.

`ENOENT`

: Un componente de directorio en `path` no existe o es un enlace simbólico colgante.

`ENOMEM`

: No había suficiente memoria del kernel disponible.

`ENOSPC`

: El dispositivo que contiene `path` no tiene espacio para el nuevo nodo.

`ENOTDIR`

: Un componente utilizado como directorio en `path` no es, de hecho, un directorio.

`ENOTDIR`

: (`mknodat()`) `path` es relativa y `dirfd` es un descriptor de archivos que se refiere a un archivo distinto de un directorio.

`EPERM`

: `mode` solicitó la creación de algo que no sea un archivo regular, FIFO (tubería con nombre) o socket de dominio UNIX, y el proceso invocante carece de privilegios (en Linux, de la capacidad `CAP_MKNOD`); también se devuelve si el sistema de archivos que contiene `path` no admite el tipo de nodo solicitado.

`EROFS`

: `path` se refiere a un archivo en un sistema de archivos sólo lectura.

## Versiones

`POSIX.1`-2001 dice: "El único uso portable de `mknod()` es crear un archivo especial FIFO. Si `mode` no es `S_IFIFO` o `dev` no es 0, el comportamiento de `mknod()` no está especificado." Sin embargo, hoy en día uno nunca debe usar `mknod()` para este propósito; uno debe usar `mkfifo(3)`, una función especialmente definida para este propósito.

Bajo Linux, `mknod()` no puede ser utilizado para crear directorios. Uno debe hacer directorios con `mkdir(2)`.

## Estándares

`POSIX.1`-2024 `XSI`.

## Historia

`mknod()`

: SVr4, 4.4BSD, SUSv1, `POSIX.1`-2001 `XSI` (pero véase Versiones).

`mknodat()`

: glibc 2.4, Linux 2.6.16, `POSIX.1`-2008 `XSI`.

## Notas

El protocolo subyacente a NFS presenta numerosos inconvenientes. Algunos de ellos afectan a `mknod()` y `mknodat()`.

## Véase también

`mknod(1)`, `chmod(2)`, `chown(2)`, `fcntl(2)`, `mkdir(2)`, `mount(2)`, `socket(2)`, `stat(2)`, `umask(2)`, `unlink(2)`, `makedev(3)`, `mkfifo(3)`, `acl(5)`, `path_resolution(7)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->

# chmod(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/chmod.2) · [Fuentes](../fuentes-man-pages.md)

**Cotejo directo por el asistente el 20-12-2026.** Traducción automática inicial del 17-12-2026. [Informe del lote](auditoria-semantica/cotejo-directo-048.md). Quedan pendientes la revisión humana y la validación en Linux 6.18.66. Pueden persistir errores. Para decisiones de autorización o ABI debe consultarse el original.

Autoría: Copyright 1992, Drew Eckhardt <drew@cs.colorado.edu>; Copyright 2006-2014, Michael Kerrisk <tmk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/chmod.2`; SHA-256 `4c08b643e86700b9cb05ee2cdde84c60c901132fc129666ba39b5d841c6d9b0f`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 10; segmentos con conservación literal por fragmentos: 1.

## Nombre

`chmod, fchmod, fchmodat` - cambiar los permisos de un archivo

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

Macros de prueba de características que exige glibc (véase `feature_test_macros(7)`).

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

Para `fchmodat()` se aplican los requisitos siguientes.

```


    Since glibc 2.10:

        _POSIX_C_SOURCE >= 200809L

    Before glibc 2.10:

        _ATFILE_SOURCE
```

## Descripción

Las llamadas al sistema `chmod()` y `fchmod()` cambian los bits de modo de un archivo. El modo comprende los bits de permisos y los bits `set-user-ID`, `set-group-ID` y *sticky*. Las dos llamadas solo difieren en cómo se identifica el archivo.

- `chmod()` cambia el modo del archivo indicado por `path`. Si se trata de un enlace simbólico, se sigue el enlace.
- `fchmod()` cambia el modo del archivo al que apunta el descriptor abierto `fd`.

El nuevo modo se indica en `mode`, una máscara formada mediante el OR bit a bit de cero o más de los siguientes valores.

| Bit | Valor octal | Significado |
|---|---|---|
| `S_ISUID` | `04000` | `set-user-ID`. Establece el identificador de usuario efectivo del proceso al ejecutar `execve(2)`. |
| `S_ISGID` | `02000` | `set-group-ID`. Establece el identificador de grupo efectivo del proceso al ejecutar `execve(2)`. También indica bloqueo obligatorio según `fcntl(2)` o que los archivos nuevos toman el grupo del directorio padre según `chown(2)` y `mkdir(2)`. |
| `S_ISVTX` | `01000` | Bit *sticky*. Restringe la eliminación según se describe en `unlink(2)`. |
| `S_IRUSR` | `00400` | Lectura por el propietario. |
| `S_IWUSR` | `00200` | Escritura por el propietario. |
| `S_IXUSR` | `00100` | Ejecución o búsqueda por el propietario. La búsqueda se aplica a los directorios y permite acceder a sus entradas. |
| `S_IRGRP` | `00040` | Lectura por el grupo. |
| `S_IWGRP` | `00020` | Escritura por el grupo. |
| `S_IXGRP` | `00010` | Ejecución o búsqueda por el grupo. |
| `S_IROTH` | `00004` | Lectura por los demás usuarios. |
| `S_IWOTH` | `00002` | Escritura por los demás usuarios. |
| `S_IXOTH` | `00001` | Ejecución o búsqueda por los demás usuarios. |

El UID efectivo del proceso que llama debe coincidir con el del propietario del archivo o el proceso debe tener privilegios. En Linux se requiere para ello la capacidad `CAP_FOWNER`.

Si el proceso carece de privilegios (en Linux, de la capacidad `CAP_FSETID`) y el grupo del archivo no coincide ni con el GID efectivo del proceso ni con ninguno de sus GID suplementarios, se desactiva el bit `S_ISGID` sin que se devuelva un error.

Como medida de seguridad, según el sistema de archivos, al escribir en un archivo pueden desactivarse los bits de ejecución `set-user-ID` y `set-group-ID`. En Linux esto ocurre si el proceso que escribe carece de la capacidad `CAP_FSETID`. En algunos sistemas de archivos, solo el superusuario puede activar el bit *sticky*, que puede tener un significado especial. Para el bit *sticky* y los bits `set-user-ID` y `set-group-ID` en directorios, véase `inode(7)`.

En los sistemas de archivos NFS, restringir los permisos afecta inmediatamente a los archivos ya abiertos porque el servidor controla el acceso y el cliente gestiona los archivos abiertos. Si otros clientes tienen activada la caché de atributos, una ampliación de permisos puede tardar en surtir efecto en ellos.

### `fchmodat()`

`fchmodat()` funciona como `chmod()` con las diferencias siguientes.

- Si `path` es una ruta relativa, se interpreta a partir del directorio al que apunta el descriptor de archivo `dirfd`. Para las rutas relativas, `chmod()` toma como referencia el directorio de trabajo actual del proceso que llama.
- Si `path` es relativa y `dirfd` tiene el valor especial `AT_FDCWD`, se utiliza el directorio de trabajo actual del proceso, como en `chmod()`.
- Si `path` es absoluta, se ignora `dirfd`.

El argumento `flags` puede valer 0 o incluir los siguientes indicadores.

- `AT_EMPTY_PATH` (desde Linux 6.6). Si `path` es una cadena vacía, la llamada opera sobre el archivo al que apunta `dirfd`. El descriptor puede haberse obtenido con el indicador `O_PATH` de `open(2)`. En este caso, `dirfd` puede referirse a cualquier tipo de archivo, incluidos los directorios. Si `dirfd` vale `AT_FDCWD`, se opera sobre el directorio de trabajo actual. Este indicador es específico de Linux. Para obtener su definición hay que definir `_GNU_SOURCE`.
- `AT_SYMLINK_NOFOLLOW`. Si `path` es un enlace simbólico, la llamada actúa sobre el propio enlace sin seguirlo.

En `openat(2)` se explica por qué se necesita `fchmodat()`.

## Valor de retorno

En caso de éxito se devuelve cero. En caso de error se devuelve `-1` y se asigna a `errno` el valor que indica la causa.

## Errores

Estos son los errores más generales de `chmod()`. Según el sistema de archivos, pueden producirse otros.

| Error | Causa |
|---|---|
| `EACCES` | Se deniega el permiso de búsqueda en un componente del prefijo de la ruta. Véase también `path_resolution(7)`. |
| `EBADF` | En `fchmod()`, `fd` no es un descriptor de archivo válido. |
| `EBADF` | En `fchmodat()`, `path` es relativa y `dirfd` no es ni `AT_FDCWD` ni un descriptor de archivo válido. |
| `EFAULT` | `path` apunta fuera del espacio de direcciones accesible para el proceso. |
| `EINVAL` | En `fchmodat()`, se especificó un indicador no válido en `flags`. |
| `EIO` | Se produjo un error de entrada/salida. |
| `ELOOP` | Se encontraron demasiados enlaces simbólicos al resolver `path`. |
| `ENAMETOOLONG` | La ruta `path` es demasiado larga. |
| `ENOENT` | El archivo no existe. |
| `ENOMEM` | No había suficiente memoria en el núcleo. |
| `ENOTDIR` | Un componente del prefijo de la ruta no es un directorio. |
| `ENOTDIR` | En `fchmodat()`, `path` es relativa y `dirfd` es un descriptor que apunta a un archivo que no es un directorio. |
| `ENOTSUP` | En `fchmodat()`, se especificó en `flags` el indicador `AT_SYMLINK_NOFOLLOW`, que no está admitido. |
| `EPERM` | El UID efectivo no coincide con el del propietario y el proceso carece de privilegios (en Linux, de la capacidad `CAP_FOWNER`). |
| `EPERM` | El archivo está marcado como inmutable o solo admite añadir datos al final. Véase `FS_IOC_SETFLAGS(2const)`. |
| `EROFS` | El archivo indicado reside en un sistema de archivos de solo lectura. |

## Versiones

### Diferencias entre la biblioteca de C y el núcleo

La función envoltorio `fchmodat()` de la biblioteca de C de GNU implementa la interfaz especificada por POSIX que se describe en esta página. La llamada al sistema `fchmodat()` subyacente de Linux carece del argumento `flags`.

### Notas sobre glibc

En núcleos antiguos que carecen de `fchmodat()`, la función envoltorio de glibc recurre a `chmod()`. Si `path` es relativa, glibc construye una ruta a partir del enlace simbólico de `/proc/self/fd` que corresponde al argumento `dirfd`.

## Estándares

POSIX.1-2024.

## Historia

| Interfaz o indicador | Antecedentes |
|---|---|
| `chmod()` | SVr4, POSIX.1-1988, 4.4BSD. |
| `fchmod()` | SVr4, 4.4BSD, SUSv1, POSIX.1-1996. |
| `fchmodat()` | POSIX.1-2008. Linux 2.6.16, glibc 2.4. |
| `AT_SYMLINK_NOFOLLOW` | POSIX.1-2008, glibc 2.32, Linux 6.5. |

## Véase también

`chmod(1)`, `chown(2)`, `execve(2)`, `open(2)`, `stat(2)`, `inode(7)`, `path_resolution(7)`, `symlink(7)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->

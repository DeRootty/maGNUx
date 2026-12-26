# chown(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/chown.2) · [Fuentes](../fuentes-man-pages.md)

**Cotejo directo por el asistente el 20-12-2026.** Traducción automática inicial del 17-12-2026. [Informe del lote](auditoria-semantica/cotejo-directo-048.md). Quedan pendientes la revisión humana y la validación en Linux 6.18.66. Pueden persistir errores. Para decisiones de autorización o ABI debe consultarse el original.

Autoría: Copyright 1992, Drew Eckhardt <drew@cs.colorado.edu>; Copyright 1998, Andries E. Brouwer <aeb@cwi.nl>; Copyright 2006-2014, Michael Kerrisk <tmk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/chown.2`; SHA-256 `d291a3ec0aed9bc5dc032c9898e49fb9c25247bae81c318f22024bc9427a171d`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 12; segmentos con conservación literal por fragmentos: 1.

## Nombre

`chown, fchown, lchown, fchownat` - cambiar la propiedad de un archivo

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

Macros de prueba de características que exige glibc (véase `feature_test_macros(7)`).

Para `fchown()` y `lchown()` se aplican estos requisitos.

```


    /* Since glibc 2.12: */ _POSIX_C_SOURCE >= 200809L

        || _XOPEN_SOURCE >= 500

        || /* glibc <= 2.19: */ _BSD_SOURCE
```

Para `fchownat()` se aplican los requisitos siguientes.

```


    Since glibc 2.10:

        _POSIX_C_SOURCE >= 200809L

    Before glibc 2.10:

        _ATFILE_SOURCE
```

## Descripción

Estas llamadas al sistema cambian el propietario y el grupo de un archivo. `chown()`, `fchown()` y `lchown()` solo difieren en cómo se identifica el archivo.

- `chown()` cambia la propiedad del archivo indicado por `path`. Si es un enlace simbólico, sigue el enlace.
- `fchown()` cambia la propiedad del archivo al que apunta el descriptor abierto `fd`.
- `lchown()` funciona como `chown()`, pero no sigue los enlaces simbólicos.

Solo un proceso privilegiado (en Linux, con la capacidad `CAP_CHOWN`) puede cambiar el propietario de un archivo. El propietario puede asignar al archivo cualquier grupo al que pertenezca. Un proceso privilegiado (en Linux, con `CAP_CHOWN`) puede asignarle cualquier grupo.

Si `owner` o `group` vale `-1`, se conserva el identificador correspondiente.

Cuando un usuario sin privilegios cambia el propietario o el grupo de un archivo ejecutable, se desactivan los bits de modo `S_ISUID` y `S_ISGID`. POSIX no especifica si esto debe ocurrir también cuando root llama a `chown()`. En Linux depende de la versión del núcleo. Desde Linux 2.2.13 se trata a root como a los demás usuarios. Si **el grupo** no tiene permiso de ejecución sobre el archivo (el bit `S_IXGRP` está desactivado), `S_ISGID` indica bloqueo obligatorio y `chown()` no lo desactiva.

Cuando cualquier usuario cambia el propietario o el grupo de un archivo ejecutable, se vacían todos los conjuntos de capacidades del archivo.

### `fchownat()`

`fchownat()` funciona como `chown()` con las diferencias siguientes.

- Si `path` es una ruta relativa, se interpreta a partir del directorio al que apunta el descriptor de archivo `dirfd`. Para las rutas relativas, `chown()` toma como referencia el directorio de trabajo actual del proceso que llama.
- Si `path` es relativa y `dirfd` tiene el valor especial `AT_FDCWD`, se utiliza el directorio de trabajo actual del proceso, como en `chown()`.
- Si `path` es absoluta, se ignora `dirfd`.

El argumento `flags` es una máscara formada mediante el OR bit a bit de cero o más de los siguientes valores.

- `AT_EMPTY_PATH` (desde Linux 2.6.39). Si `path` es una cadena vacía, la llamada opera sobre el archivo al que apunta `dirfd`. El descriptor puede haberse obtenido con el indicador `O_PATH` de `open(2)`. En este caso, `dirfd` puede referirse a cualquier tipo de archivo, incluidos los directorios. Si `dirfd` vale `AT_FDCWD`, se opera sobre el directorio de trabajo actual. Este indicador es específico de Linux. Para obtener su definición hay que definir `_GNU_SOURCE`.
- `AT_SYMLINK_NOFOLLOW`. Si `path` es un enlace simbólico, la llamada actúa sobre el propio enlace sin seguirlo, como `lchown()`. Por omisión, `fchownat()` sigue los enlaces simbólicos, como `chown()`.

En `openat(2)` se explica por qué se necesita `fchownat()`.

## Valor de retorno

En caso de éxito se devuelve cero. En caso de error se devuelve `-1` y se asigna a `errno` el valor que indica la causa.

## Errores

Estos son los errores más generales de `chown()`. Según el sistema de archivos, pueden producirse otros.

| Error | Causa |
|---|---|
| `EACCES` | Se deniega el permiso de búsqueda en un componente del prefijo de la ruta. Véase también `path_resolution(7)`. |
| `EBADF` | En `fchown()`, `fd` no es un descriptor de archivo abierto válido. |
| `EBADF` | En `fchownat()`, `path` es relativa y `dirfd` no es ni `AT_FDCWD` ni un descriptor de archivo válido. |
| `EFAULT` | `path` apunta fuera del espacio de direcciones accesible para el proceso. |
| `EINVAL` | En `fchownat()`, se especificó un indicador no válido en `flags`. |
| `EIO` | En `fchown()`, se produjo un error de entrada/salida de bajo nivel al modificar el inodo. |
| `ELOOP` | Se encontraron demasiados enlaces simbólicos al resolver `path`. |
| `ENAMETOOLONG` | La ruta `path` es demasiado larga. |
| `ENOENT` | El archivo no existe. |
| `ENOMEM` | No había suficiente memoria en el núcleo. |
| `ENOTDIR` | Un componente del prefijo de la ruta no es un directorio. |
| `ENOTDIR` | En `fchownat()`, `path` es relativa y `dirfd` es un descriptor que apunta a un archivo que no es un directorio. |
| `EPERM` | El proceso que llama carecía de los permisos descritos anteriormente para cambiar el propietario, el grupo o ambos. |
| `EPERM` | El archivo está marcado como inmutable o solo admite añadir datos al final. Véase `FS_IOC_SETFLAGS(2const)`. |
| `EROFS` | El archivo indicado reside en un sistema de archivos de solo lectura. |

## Versiones

Solo el superusuario puede utilizar la versión de 4.4BSD. Los usuarios ordinarios no pueden ceder la propiedad de sus archivos.

## Estándares

POSIX.1-2024.

## Historia

| Interfaz | Antecedentes |
|---|---|
| `chown()` | SVr4, POSIX.1-1988, 4.4BSD. |
| `fchown()` | SVr4, 4.4BSD, SUSv1, POSIX.1-2001. |
| `lchown()` | SVr4, 4.4BSD, SUSv1, POSIX.1-2001 XSI, POSIX.1-2008. |
| `fchownat()` | POSIX.1-2008. Linux 2.6.16, glibc 2.4. |

## Notas

### Propiedad de los archivos nuevos

Cuando se crea un archivo, por ejemplo con `open(2)` o `mkdir(2)`, se le asigna como propietario el identificador de usuario para el sistema de archivos del proceso que lo crea. El grupo depende de varios factores, entre ellos el tipo de sistema de archivos, las opciones de montaje y el estado del bit `set-group-ID` del directorio padre.

Si el sistema de archivos admite las opciones de `mount(8)` denominadas `-o grpid` (sinónimo de `-o bsdgroups`) y `-o nogrpid` (sinónimo de `-o sysvgroups`), se aplican las reglas siguientes.

| Opción de montaje | Bit `set-group-ID` del directorio padre | Grupo del archivo nuevo |
|---|---|---|
| `-o grpid` | Cualquier estado | Grupo del directorio padre. |
| `-o nogrpid` | Desactivado | GID del proceso para el sistema de archivos. |
| `-o nogrpid` | Activado | Grupo del directorio padre. |

En Linux 4.12, ext2, ext3, ext4 y XFS admitían las opciones de montaje `-o grpid` y `-o nogrpid`. Los sistemas de archivos que no las admiten siguen las reglas de `-o nogrpid`.

### Notas sobre glibc

En núcleos antiguos que carecen de `fchownat()`, la función envoltorio de glibc recurre a `chown()` y `lchown()`. Si `path` es relativa, glibc construye una ruta a partir del enlace simbólico de `/proc/self/fd` que corresponde al argumento `dirfd`.

### NFS

Los sistemas de archivos NFS con traducción de UID activada se apartan deliberadamente de la semántica de `chown()`. También se altera la semántica de todas las llamadas al sistema que acceden al contenido del archivo, ya que `chown()` puede revocar de inmediato el acceso a archivos ya abiertos. Por la caché del cliente, puede transcurrir un tiempo entre el cambio de propiedad que permite a un usuario acceder a un archivo y el momento en que realmente puede acceder a él desde otros clientes.

### Detalles históricos

Las llamadas al sistema originales de Linux `chown()`, `fchown()` y `lchown()` solo admitían identificadores de usuario y grupo de 16 bits. Linux 2.4 incorporó `chown32()`, `fchown32()` y `lchown32()`, que admiten identificadores de 32 bits. Las funciones envoltorio `chown()`, `fchown()` y `lchown()` de glibc resuelven de forma transparente estas diferencias entre versiones del núcleo.

Antes de Linux 2.1.81, salvo en la versión 2.1.46, `chown()` no seguía los enlaces simbólicos. Desde Linux 2.1.81, `chown()` sí los sigue y se dispone de una nueva llamada al sistema, `lchown()`, que no los sigue. Desde Linux 2.1.86, `lchown()` tiene la misma semántica y el mismo número de llamada al sistema que la antigua `chown()`. A `chown()` se le asignó el número nuevo.

## Ejemplos

El siguiente programa cambia el propietario del archivo indicado en el segundo argumento de la línea de órdenes. El primero identifica al nuevo propietario mediante un UID numérico o un nombre de usuario. Para convertir el nombre en UID, el programa consulta el archivo de contraseñas del sistema mediante `getpwnam(3)`.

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

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->

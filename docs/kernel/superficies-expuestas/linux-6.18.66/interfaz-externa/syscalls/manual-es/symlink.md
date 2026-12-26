# symlink(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/symlink.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 1992, Drew Eckhardt <drew@cs.colorado.edu>; Copyright 2006-2014, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/symlink.2`; SHA-256 `2be7b5c8e2cef82f1238286de81c5b60069a69bb1dffeb95c5be896ad2024d94`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 10; segmentos con conservación literal por fragmentos: 0.

## Nombre

`symlink, symlinkat` - crear un nuevo nombre para un archivo

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <unistd.h>
```

```
int symlink(const char *target, const char *linkpath);
```

```
#include <fcntl.h>           /* Definition of AT_* constants */
#include <unistd.h>
```

```
int symlinkat(const char *target, int newdirfd, const char *linkpath);
```

```

```

Requisitos de macros de prueba de características para glibc (ver `feature_test_macros(7)`):

`symlink()`:

```


    _XOPEN_SOURCE >= 500 || _POSIX_C_SOURCE >= 200112L

        || /* glibc <= 2.19: */ _BSD_SOURCE
```

`symlinkat()`:

```


    Since glibc 2.10:

        _POSIX_C_SOURCE >= 200809L

    Before glibc 2.10:

        _ATFILE_SOURCE
```

## Descripción

`symlink()` crea un enlace simbólico llamado `linkpath` que contiene la cadena `target`.

Los enlaces simbólicos se interpretan en tiempo de ejecución como si el contenido del enlace se hubiera insertado en la ruta que se está resolviendo para encontrar un archivo o directorio.

Los enlaces simbólicos pueden contener componentes de ruta `..`, que, si se utilizan al comienzo del enlace, hacen referencia a los directorios ascendientes del directorio en que reside el enlace.

Un enlace simbólico (también conocido como un enlace blando) puede apuntar a un archivo existente o a uno inexistente; este último caso se conoce como un enlace colgante.

Los permisos de un enlace simbólico son irrelevantes; su propietario se ignora al seguir el enlace (salvo cuando está habilitada la función `protected_symlinks`, explicada en `proc(5)`), pero se comprueba al solicitar la eliminación o el renombrado del enlace si este reside en un directorio con el bit sticky (`S_ISVTX`) activado.

Si `linkpath` existe, no será sobrescrito.

### `symlinkat()`

La llamada al sistema `symlinkat()` funciona exactamente de la misma manera que `symlink()`, excepto por las diferencias descritas aquí.

Si el nombre de ruta dado en `linkpath` es relativo, entonces se interpreta en relación con el directorio a que se refiere el descriptor de ficheros `newdirfd` (en vez de relativo al directorio de trabajo actual del proceso invocante, como lo hace `symlink()` para un nombre de ruta relativo).

Si `linkpath` es relativa y `newdirfd` es el valor especial `AT_FDCWD`, entonces `linkpath` se interpreta en relación con el directorio de trabajo actual del proceso invocante (como `symlink()`).

Si `linkpath` es absoluta, entonces `newdirfd` es ignorado.

Vea `openat(2)` para una explicación de la necesidad de `symlinkat()`.

## Valor de retorno

En caso de éxito, se devuelve cero. En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

## Errores

`EACCES`

: Se deniega el permiso de escritura en el directorio que contiene `linkpath`, o uno de los directorios del prefijo de ruta de `linkpath` no concede el permiso de búsqueda. (Ver también `path_resolution(7)`.)

`EBADF`

: (`symlinkat()`) `linkpath` es relativa pero `newdirfd` no es `AT_FDCWD` ni un descriptor de archivos válido.

`EDQUOT`

: Se ha agotado la cuota de recursos del usuario en el sistema de archivos. Los recursos pueden ser inodos o bloques de disco, según la implementación del sistema de archivos.

`EEXIST`

: `linkpath` ya existe.

`EFAULT`

: `target` o `linkpath` apunta fuera del espacio de direcciones accesible.

`EIO`

: Se produjo un error de I/O.

`ELOOP`

: Se encontraron demasiados enlaces simbólicos para resolver `linkpath`.

`ENAMETOOLONG`

: `target` o `linkpath` era demasiado largo.

`ENOENT`

: Un componente de directorio en `linkpath` no existe o es un enlace simbólico colgante, o `target` o `linkpath` es una cadena vacía.

`ENOENT`

: (`symlinkat()`) `linkpath` es un nombre de ruta relativo y `newdirfd` se refiere a un directorio que se ha eliminado.

`ENOMEM`

: No había suficiente memoria del kernel disponible.

`ENOSPC`

: El dispositivo que contiene el archivo no tiene espacio para la nueva entrada del directorio.

`ENOTDIR`

: Un componente utilizado como directorio en `linkpath` no es, de hecho, un directorio.

`ENOTDIR`

: (`symlinkat()`) `linkpath` es relativa y `newdirfd` es un descriptor de archivos que se refiere a un archivo distinto de un directorio.

`EPERM`

: El sistema de archivos que contiene `linkpath` no admite la creación de enlaces simbólicos.

`EROFS`

: `linkpath` está en un sistema de archivos sólo lectura.

## Estándares

`POSIX.1`-2024.

## Historia

`symlink()`

: SVr4, 4.3BSD, `POSIX.1`-2001.

`symlinkat()`

: `POSIX.1`-2008. Linux 2.6.16, glibc 2.4.

### Notas de glibc

En los núcleos más antiguos donde `symlinkat()` no está disponible, la función envoltorio de glibc recurre a `symlink()`. Cuando `linkpath` es un nombre de ruta relativo, glibc construye un nombre de ruta basado en el enlace simbólico en `/proc/self/fd` que corresponde al argumento `newdirfd`.

## Notas

No se hace ninguna comprobación de `target`.

Eliminar el nombre al que hace referencia un enlace simbólico eliminará el archivo (a menos que tenga otros enlaces duros). Si no se desea ese comportamiento, utilice `link(2)`.

## Véase también

`ln(1)`, `namei(1)`, `lchown(2)`, `link(2)`, `lstat(2)`, `open(2)`, `readlink(2)`, `rename(2)`, `unlink(2)`, `path_resolution(7)`, `symlink(7)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->

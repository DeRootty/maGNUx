# rename(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/rename.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 1992, Drew Eckhardt <drew@cs.colorado.edu>; Copyright 1993-1995, Ian Jackson <iwj10@cus.cam.ac.uk>; Copyright 2006-2014, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/rename.2`; SHA-256 `2beca89b19e83b775a5909395c1010265d5526a6faf81e6861f15588a52a9eaf`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 10; segmentos con conservación literal por fragmentos: 3.

## Nombre

`rename, renameat, renameat2` - cambiar el nombre o la ubicación de un archivo

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <stdio.h>
```

```
int rename(const char *oldpath, const char *newpath);
```

```
#include <fcntl.h>           /* Definition of AT_* constants */
#include <stdio.h>
```

```
int renameat(int olddirfd, const char *oldpath,
             int newdirfd, const char *newpath);
int renameat2(int olddirfd, const char *oldpath,
             int newdirfd, const char *newpath, unsigned int flags);
```

Requisitos para el análisis de imágenes para el macro (ver `feature_test_macros(7)`):

```
renameat():

    Since glibc 2.10:

        _POSIX_C_SOURCE >= 200809L

    Before glibc 2.10:

        _ATFILE_SOURCE
```

```
renameat2():

    _GNU_SOURCE
```

## Descripción

`rename()` renombra un archivo, moviendolo entre directorios si es necesario. Cualquier otro enlace duro al archivo (como creado utilizando `link(2)`) no se ve afectado. Descriptores de archivo abierto para `oldpath` también son no afectados.

Varias restricciones determinan si la operación de renombre tiene éxito: véase `ERRORS` abajo.

Si `newpath` ya existe, será reemplazado atópicamente, de modo que no hay punto en el que otro proceso que intenta acceder a `newpath` se encuentra perdido. Sin embargo, probablemente habrá una ventana en la que tanto `oldpath` como `newpath` se refieren al archivo que se renombra.

Si `oldpath` y `newpath` son enlaces duros existentes que se refieren al mismo archivo, entonces `rename()` no hace nada, y devuelve un estado de éxito.

Si `newpath` existe pero la operación falla por alguna razón, `rename()` garantiza dejar un caso de `newpath` en su lugar.

`oldpath` puede especificar un directorio. En este caso, `newpath` no debe existir, o debe especificar un directorio vacío.

Si `oldpath` se refiere a un enlace simbólico, el enlace se renombra; si `newpath` se refiere a un enlace simbólico, el enlace será sobrescrito.

### `renameat()`

La llamada al sistema `renameat()` funciona exactamente de la misma manera que `rename()`, excepto por las diferencias descritas aquí.

Si el nombre de ruta dado en `oldpath` es relativo, entonces se interpreta en relación con el directorio a que se refiere el descriptor de ficheros `olddirfd` (en vez de relativo al directorio de trabajo actual del proceso invocante, como lo hace `rename()` para un nombre de ruta relativo).

Si `oldpath` es relativa y `olddirfd` es el valor especial `AT_FDCWD`, entonces `oldpath` se interpreta en relación con el directorio de trabajo actual del proceso invocante (como `rename()`).

Si `oldpath` es absoluta, entonces `olddirfd` es ignorado.

La interpretación de `newpath` es como `oldpath`, excepto que un nombre de ruta relativo se interpreta en relación con el directorio a que se refiere el descriptor de fichero `newdirfd`.

Vea `openat(2)` para una explicación de la necesidad de `renameat()`.

### `renameat2()`

`renameat2()` tiene un argumento adicional `flags`. Una llamada `renameat2()` con un argumento cero `flags` es equivalente a `renameat()`.

El argumento `flags` es una máscara de bits que consiste en cero o más de las siguientes indicadores:

`RENAME_EXCHANGE`

: Intercambio atómico `oldpath` y `newpath`. Ambos nombres de ruta deben existir pero pueden ser de diferentes tipos (por ejemplo, uno podría ser un directorio no vacío y el otro un enlace simbólico).

`RENAME_NOREPLACE`

: No sobreescribas `newpath` del renombre. Regresa un error si `newpath` ya existe.

: `RENAME_NOREPLACE` no se puede emplear junto con `RENAME_EXCHANGE`.

: `RENAME_NOREPLACE` requiere soporte del sistema de archivos subyacente. Se agregó soporte para varios sistemas de archivos de la siguiente manera:

•

: ext4 (Linux 3.15);

•

: btrfs, tmpfs, and cifs (Linux 3.17);

•

: xfs (Linux 4.0);

•

: La compatibilidad con muchos otros sistemas de archivos se agregó en Linux 4.9, incluyendo ext2, minix, reiserfs, jfs, vfat, y bpf.

`RENAME_WHITEOUT` (desde Linux 3.18)

: Esta operación tiene sentido solamente para las implementaciones de sistemas de archivos superpuestos/sinión.

: Especificar `RENAME_WHITEOUT` crea un objeto "blanco" en la fuente del renombre al mismo tiempo que realiza el renombre. Toda la operación es atómica, de modo que si el renombre tiene éxito, también se habrá creado el blanqueamiento.

: Un "whiteout" es un objeto que tiene significado especial en las construcciones de sistemas de archivos de unión/sobrelay. En estas construcciones existen múltiples capas y sólo la superior se modifica. Un blanqueamiento en una capa superior ocultará efectivamente un archivo de coincidencia en la capa inferior, haciendo que parezca como si el archivo no existiera.

: Cuando se renombra un archivo que existe en la capa inferior, el archivo se copia primero (si no ya está en la capa superior) y luego se renombra en la capa superior de escritura de lectura. Al mismo tiempo, el archivo fuente necesita ser "blanco" (para que la versión del archivo fuente en la capa inferior se haga invisible). Toda la operación debe hacerse atómicamente.

: Cuando no es parte de una unión/sobrecarga, el blanqueamiento aparece como un dispositivo de carácter con un {0,0} número de dispositivo. (Nota que otras implementaciones sindicales/superiores pueden emplear diferentes métodos para almacenar entradas de blanqueamiento; específicamente, `BSD` unión montaje emplea un tipo de inodo separado, `DT_WHT`, que, aunque apoyado por algunos sistemas de archivos disponibles en Linux, como `CODA` y `XFS`, es ignorado por el código de soporte de blanqueamiento del núcleo, como de Linux 4.19, al menos.)

: `RENAME_WHITEOUT` requiere los mismos privilegios que crear un nodo de dispositivo (es decir, la capacidad `CAP_MKNOD`).

: `RENAME_WHITEOUT` no se puede emplear junto con `RENAME_EXCHANGE`.

: `RENAME_WHITEOUT` requiere soporte del sistema de archivos subyacente. Entre los sistemas de archivos que lo soportan son tmpfs (ya que Linux 3.18), ext4 (desde Linux 3.18), `XFS` (desde Linux 4.1), f2fs (desde Linux 4.2), btrfs (desde Linux 4.7), y ubifs (desde Linux 4.9).

## Valor de retorno

En caso de éxito, se devuelve cero. En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

## Errores

`EACCES`

: Se niega el permiso de escritura para el directorio que contiene `oldpath` o `newpath`, o, el permiso de búsqueda se niega para uno de los directorios en el prefijo de ruta de `oldpath` o `newpath`, o `oldpath` es un directorio y no permite el permiso de escritura (necesitado para actualizar la entrada `..`). (Ver también `path_resolution(7)`.)

`EBUSY`

: El renombre falla porque `oldpath` o `newpath` es un directorio que está en uso por algún proceso (tal vez como directorio de trabajo actual, o como directorio raíz, o porque estaba abierto para la lectura) o está en uso por el sistema (por ejemplo como punto de montaje), mientras que el sistema considera este un error. (Nota que no hay necesidad de devolverlo) `EBUSY` en tales casos—no hay nada malo en hacer el renombre de todos modos—pero se permite volver `EBUSY` si el sistema no puede manejar tales situaciones de otra manera).

`EDQUOT`

: La cuota de bloques de disco del usuario en el sistema de archivos se ha agotado.

`EFAULT`

: `oldpath` o `newpath` puntos fuera de su espacio de dirección accesible.

`EINVAL`

: El nuevo nombre de ruta contenía un prefijo de ruta del viejo, o, más generalmente, se intentó hacer un directorio un subdirectorio de sí mismo.

`EISDIR`

: `newpath` es un directorio existente, pero `oldpath` no es un directorio.

`ELOOP`

: Se encontraron demasiados enlaces simbólicos en la resolución `oldpath` o `newpath`.

`EMLINK`

: `oldpath` ya tiene el número máximo de enlaces a él, o era un directorio y el directorio que contiene `newpath` tiene el número máximo de enlaces.

`ENAMETOOLONG`

: `oldpath` o `newpath` era demasiado largo.

`ENOENT`

: El enlace llamado por `oldpath` no existe; o, un componente de directorio en `newpath` no existe; o, `oldpath` o `newpath` es una cadena vacía.

`ENOMEM`

: La memoria del núcleo insuficiente estaba disponible.

`ENOSPC`

: El dispositivo que contiene el archivo no tiene espacio para la nueva entrada del directorio.

`ENOTDIR`

: Un componente utilizado como directorio en `oldpath` o `newpath` no es, de hecho, un directorio. O, `oldpath` es un directorio, y `newpath` existe pero no es un directorio.

`ENOTEMPTY` o `EEXIST`

: `newpath` es un directorio no vacío, es decir, contiene entradas que no sean "." y "..".

`EPERM` o `EACCES`

: El directorio que contiene `oldpath` tiene el conjunto pegajoso bit (`S_ISVTX`) y el ID de usuario eficaz del proceso no es el ID de usuario del archivo que se borra, ni el del directorio que lo contiene, y el proceso no es privilegiado (Linux: no tiene la capacidad `CAP_FOWNER`); o `newpath` es un archivo existente y el directorio que contiene tiene el conjunto pegajoso de bits y el ID de usuario eficaz del proceso no es el ID de usuario del archivo a ser reemplazado ni el del directorio que lo contiene, y el proceso no es privilegiado (Linux: no tiene la capacidad `CAP_FOWNER`); o el sistema de archivos que contiene `oldpath` no admite la renaming del tipo solicitado.

`EROFS`

: El archivo está en un sistema de archivos sólo lectura.

`EXDEV`

: `oldpath` y `newpath` no están en el mismo sistema de archivos montados. (Linux permite montar un sistema de archivos en varios puntos, pero `rename()` no funciona en diferentes puntos de montaje, incluso si el mismo sistema de archivos está montado en ambos.)

Los siguientes errores adicionales pueden ocurrir para `renameat()` y `renameat2()`:

`EBADF`

: `oldpath` (`newpath`) es relativo pero `olddirfd` (`newdirfd`) no es un descriptor de fichero válido.

`ENOTDIR`

: `oldpath` es relativa y `olddirfd` es un descriptor de archivos que se refiere a un archivo distinto de un directorio; o similar para `newpath` y `newdirfd`

Los siguientes errores adicionales pueden ocurrir para `renameat2()`:

`EEXIST`

: `flags` contiene `RENAME_NOREPLACE` y `newpath` ya existe.

`EINVAL`

: Se especificó un indicador inválida en `flags`.

`EINVAL`

: Tanto `RENAME_NOREPLACE` como `RENAME_EXCHANGE` fueron especificados en `flags`.

`EINVAL`

: Tanto `RENAME_WHITEOUT` como `RENAME_EXCHANGE` fueron especificados en `flags`.

`EINVAL`

: El sistema de archivos no admite una de los indicadores en `flags`.

`ENOENT`

: `flags` contiene `RENAME_EXCHANGE` y `newpath` no existe.

`EPERM`

: `RENAME_WHITEOUT` fue especificado en `flags`, pero el callador no tiene la capacidad `CAP_MKNOD`.

## Estándares

`rename()`

: `C11`, `POSIX.1`-2024.

`renameat()`

: `POSIX.1`-2024.

`renameat2()`

: Linux.

## Historia

`rename()`

: `C89`, `POSIX.1`-2001, 4.3BSD.

`renameat()`

: `POSIX.1`-2008. Linux 2.6.16, glibc 2.4.

`renameat2()`

: Linux 3.15, glibc 2.28.

### notas de glibc

En los núcleos más antiguos donde `renameat()` no está disponible, la función de envoltura glibc se remonta al uso de `rename()`. Cuando `oldpath` y `newpath` son nombres de ruta relativos, glibc construye los nombres de ruta basados en los enlaces simbólicos en `/proc/self/fd` que corresponden a los argumentos `olddirfd` y `newdirfd`.

## Fallos

Encendida `NFS` sistema de archivos, no puede asumir que si la operación falló, el archivo no fue renombrado. Si el servidor hace la operación de renombre y luego se bloquea, el retransmitido `RPC` que se procesará cuando el servidor esté levantado de nuevo causa un fracaso. Se espera que la aplicación se ocupe de esto. `link(2)` por un problema similar.

## Véase también

`mv(1)`, `rename(1)`, `chmod(2)`, `link(2)`, `symlink(2)`, `unlink(2)`, `path_resolution(7)`, `symlink(7)`

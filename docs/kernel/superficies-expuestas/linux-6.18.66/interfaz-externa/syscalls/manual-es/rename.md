# rename(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/rename.2) · [Fuentes](../fuentes-man-pages.md)

**Cotejo directo por el asistente el 21-12-2026.** Traducción automática inicial del 17-12-2026. [Informe del lote](auditoria-semantica/cotejo-directo-081.md). Quedan pendientes la revisión humana y la validación en Linux 6.18.66. Para decisiones de autorización o ABI deben consultarse el original y la interfaz del núcleo.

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

Requisitos de macros de prueba de características para glibc (véase `feature_test_macros(7)`):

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

`rename()` cambia el nombre de un archivo, trasladándolo entre directorios si es necesario. No se ve afectado ningún otro enlace duro al archivo (como los creados mediante `link(2)`). Tampoco se ven afectados los descriptores de archivo abiertos para `oldpath`.

Varias restricciones determinan si la operación de cambio de nombre tiene éxito; véase «Errores» más adelante.

Si `newpath` ya existe, se sustituirá de forma atómica, de modo que no habrá ningún instante en el que otro proceso que intente acceder a `newpath` encuentre que no existe. Sin embargo, probablemente habrá un intervalo durante el cual tanto `oldpath` como `newpath` hagan referencia al archivo cuyo nombre se está cambiando.

Si `oldpath` y `newpath` son enlaces duros existentes que hacen referencia al mismo archivo, `rename()` no realiza ninguna acción y devuelve un estado de éxito.

Si `newpath` existe pero la operación falla por algún motivo, `rename()` garantiza que quede una instancia de `newpath` en su lugar.

`oldpath` puede especificar un directorio. En ese caso, `newpath` debe o bien no existir o bien especificar un directorio vacío.

Si `oldpath` hace referencia a un enlace simbólico, se cambia el nombre del enlace; si `newpath` hace referencia a un enlace simbólico, se sobrescribe el enlace.

### `renameat()`

La llamada al sistema `renameat()` funciona exactamente del mismo modo que `rename()`, salvo por las diferencias descritas aquí.

Si el nombre de ruta dado en `oldpath` es relativo, se interpreta con respecto al directorio al que hace referencia el descriptor de archivo `olddirfd` (en lugar de interpretarse con respecto al directorio de trabajo actual del proceso invocante, como hace `rename()` para un nombre de ruta relativo).

Si `oldpath` es relativo y `olddirfd` tiene el valor especial `AT_FDCWD`, `oldpath` se interpreta con respecto al directorio de trabajo actual del proceso invocante (como en `rename()`).

Si `oldpath` es absoluto, se ignora `olddirfd`.

`newpath` se interpreta del mismo modo que `oldpath`, salvo que un nombre de ruta relativo se interpreta con respecto al directorio al que hace referencia el descriptor de archivo `newdirfd`.

Véase `openat(2)` para una explicación de la necesidad de `renameat()`.

### `renameat2()`

`renameat2()` tiene un argumento adicional, `flags`. Una llamada a `renameat2()` con el argumento `flags` igual a cero es equivalente a `renameat()`.

El argumento `flags` es una máscara de bits compuesta por cero o más de los siguientes indicadores:

`RENAME_EXCHANGE`

: Intercambia atómicamente `oldpath` y `newpath`. Ambos nombres de ruta deben existir, pero pueden ser de tipos diferentes (p. ej., uno podría ser un directorio no vacío y el otro un enlace simbólico).

`RENAME_NOREPLACE`

: No sobrescribir `newpath` en el cambio de nombre. Devuelve un error si `newpath` ya existe.

: `RENAME_NOREPLACE` no puede utilizarse junto con `RENAME_EXCHANGE`.

: `RENAME_NOREPLACE` requiere que el sistema de archivos subyacente lo admita. El soporte para distintos sistemas de archivos se añadió del siguiente modo:

  - ext4 (Linux 3.15);
  - btrfs, tmpfs y cifs (Linux 3.17);
  - xfs (Linux 4.0);
  - en Linux 4.9 se añadió el soporte para muchos otros sistemas de archivos, incluidos ext2, minix, reiserfs, jfs, vfat y bpf.

`RENAME_WHITEOUT` (desde Linux 3.18)

: Esta operación solo tiene sentido para implementaciones de sistemas de archivos superpuestos o de unión (overlay/union).

: Especificar `RENAME_WHITEOUT` crea un objeto «whiteout» (marca de ocultación) en el origen del cambio de nombre a la vez que realiza dicho cambio. Toda la operación es atómica, por lo que, si el cambio de nombre tiene éxito, también se habrá creado el objeto whiteout.

: Un «whiteout» es un objeto con un significado especial en las estructuras de sistemas de archivos de unión o superpuestos. En estas estructuras existen varias capas y solo se modifica la superior. Un whiteout en una capa superior oculta efectivamente un archivo correspondiente de la capa inferior, como si ese archivo no existiera.

: Cuando se cambia el nombre de un archivo que existe en la capa inferior, primero se copia el archivo a la capa superior (si aún no está en ella) y después se cambia su nombre en esa capa superior de lectura y escritura. Al mismo tiempo, es necesario ocultar mediante un whiteout el archivo de origen (para que la versión del archivo de origen de la capa inferior quede invisible). Toda la operación debe realizarse atómicamente.

: Cuando no forma parte de una unión o superposición de sistemas de archivos, el whiteout aparece como un dispositivo de caracteres con número de dispositivo {0,0}. (Obsérvese que otras implementaciones de unión o superposición pueden utilizar distintos métodos para almacenar las entradas whiteout; concretamente, el montaje de unión de BSD utiliza un tipo de inodo separado, `DT_WHT`, que, aunque algunos sistemas de archivos disponibles en Linux, como CODA y XFS, lo admiten, el código de soporte de whiteout del núcleo ignora, al menos en Linux 4.19.)

: `RENAME_WHITEOUT` requiere los mismos privilegios que la creación de un nodo de dispositivo (es decir, la capacidad `CAP_MKNOD`).

: `RENAME_WHITEOUT` no puede utilizarse junto con `RENAME_EXCHANGE`.

: `RENAME_WHITEOUT` requiere que el sistema de archivos subyacente lo admita. Entre los sistemas de archivos que lo admiten se encuentran tmpfs (desde Linux 3.18), ext4 (desde Linux 3.18), XFS (desde Linux 4.1), f2fs (desde Linux 4.2), btrfs (desde Linux 4.7) y ubifs (desde Linux 4.9).

## Valor de retorno

En caso de éxito se devuelve cero. En caso de error se devuelve -1 y se establece `errno` para indicar el error.

## Errores

`EACCES`

: Se deniega el permiso de escritura en el directorio que contiene `oldpath` o `newpath`; o se deniega el permiso de búsqueda en uno de los directorios del prefijo de ruta de `oldpath` o `newpath`; o `oldpath` es un directorio en el que no se concede permiso de escritura (necesario para actualizar la entrada `..`). (Véase también `path_resolution(7)`.)

`EBUSY`

: El cambio de nombre falla porque `oldpath` o `newpath` es un directorio que está utilizando algún proceso (quizá como directorio de trabajo actual, como directorio raíz o porque se abrió para lectura), o que está utilizando el sistema (por ejemplo, como punto de montaje), y el sistema considera que esto es un error. (Obsérvese que no es obligatorio devolver `EBUSY` en tales casos—no hay nada incorrecto en realizar de todos modos el cambio de nombre—, pero se permite devolver `EBUSY` si el sistema no puede manejar tales situaciones de otro modo.)

`EDQUOT`

: Se ha agotado la cuota de bloques de disco del usuario en el sistema de archivos.

`EFAULT`

: `oldpath` o `newpath` apunta fuera del espacio de direcciones accesible.

`EINVAL`

: El nuevo nombre de ruta contenía un prefijo de ruta del antiguo o, de modo más general, se intentó convertir un directorio en un subdirectorio de sí mismo.

`EISDIR`

: `newpath` es un directorio existente, pero `oldpath` no es un directorio.

`ELOOP`

: Se encontraron demasiados enlaces simbólicos al resolver `oldpath` o `newpath`.

`EMLINK`

: `oldpath` ya tiene el número máximo de enlaces a él, o era un directorio y el directorio que contiene `newpath` tiene el número máximo de enlaces.

`ENAMETOOLONG`

: `oldpath` o `newpath` era demasiado largo.

`ENOENT`

: No existe el enlace designado por `oldpath`; o no existe un componente de directorio de `newpath`; o `oldpath` o `newpath` es una cadena vacía.

`ENOMEM`

: No había suficiente memoria disponible en el núcleo.

`ENOSPC`

: El dispositivo que contiene el archivo no tiene espacio para la nueva entrada del directorio.

`ENOTDIR`

: Un componente utilizado como directorio en `oldpath` o `newpath` no es realmente un directorio. O bien `oldpath` es un directorio y `newpath` existe pero no es un directorio.

`ENOTEMPTY` o `EEXIST`

: `newpath` es un directorio no vacío, es decir, contiene entradas distintas de "." y "..".

`EPERM` o `EACCES`

: El directorio que contiene `oldpath` tiene establecido el bit sticky (`S_ISVTX`), el ID de usuario efectivo del proceso no es ni el ID de usuario del archivo que se va a eliminar ni el del directorio que lo contiene, y el proceso no es privilegiado (en Linux: no tiene la capacidad `CAP_FOWNER`); o `newpath` es un archivo existente cuyo directorio contenedor tiene establecido el bit sticky, el ID de usuario efectivo del proceso no es ni el ID de usuario del archivo que se va a sustituir ni el del directorio que lo contiene, y el proceso no es privilegiado (en Linux: no tiene la capacidad `CAP_FOWNER`); o el sistema de archivos que contiene `oldpath` no admite el tipo de cambio de nombre solicitado.

`EROFS`

: El archivo está en un sistema de archivos de solo lectura.

`EXDEV`

: `oldpath` y `newpath` no están en el mismo sistema de archivos montado. (Linux permite montar un sistema de archivos en varios puntos, pero `rename()` no funciona entre distintos puntos de montaje, aunque el mismo sistema de archivos esté montado en ambos.)

Pueden producirse los siguientes errores adicionales para `renameat()` y `renameat2()`:

`EBADF`

: `oldpath` (`newpath`) es relativo, pero `olddirfd` (`newdirfd`) no es un descriptor de archivo válido.

`ENOTDIR`

: `oldpath` es relativo y `olddirfd` es un descriptor de archivo que hace referencia a un archivo que no es un directorio; o el caso análogo para `newpath` y `newdirfd`.

Pueden producirse los siguientes errores adicionales para `renameat2()`:

`EEXIST`

: `flags` contiene `RENAME_NOREPLACE` y `newpath` ya existe.

`EINVAL`

: Se especificó un indicador no válido en `flags`.

`EINVAL`

: Se especificaron tanto `RENAME_NOREPLACE` como `RENAME_EXCHANGE` en `flags`.

`EINVAL`

: Se especificaron tanto `RENAME_WHITEOUT` como `RENAME_EXCHANGE` en `flags`.

`EINVAL`

: El sistema de archivos no admite uno de los indicadores de `flags`.

`ENOENT`

: `flags` contiene `RENAME_EXCHANGE` y `newpath` no existe.

`EPERM`

: Se especificó `RENAME_WHITEOUT` en `flags`, pero el invocante no tiene la capacidad `CAP_MKNOD`.

## Estándares

`rename()`

: C11, POSIX.1-2024.

`renameat()`

: POSIX.1-2024.

`renameat2()`

: Linux.

## Historia

`rename()`

: C89, POSIX.1-2001, 4.3BSD.

`renameat()`

: POSIX.1-2008. Linux 2.6.16, glibc 2.4.

`renameat2()`

: Linux 3.15, glibc 2.28.

### Notas de glibc

En los núcleos más antiguos en los que `renameat()` no está disponible, la función envoltorio de glibc recurre a `rename()`. Cuando `oldpath` y `newpath` son nombres de ruta relativos, glibc construye nombres de ruta basados en los enlaces simbólicos de `/proc/self/fd` correspondientes a los argumentos `olddirfd` y `newdirfd`.

## Fallos

En los sistemas de archivos NFS no se puede suponer que, si la operación ha fallado, no se haya cambiado el nombre del archivo. Si el servidor realiza el cambio de nombre y después se bloquea, la RPC retransmitida que se procesará cuando el servidor esté de nuevo operativo provoca un fallo. Se espera que la aplicación gestione esta situación. Véase `link(2)` para un problema similar.

## Véase también

`mv(1)`, `rename(1)`, `chmod(2)`, `link(2)`, `symlink(2)`, `unlink(2)`, `path_resolution(7)`, `symlink(7)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->

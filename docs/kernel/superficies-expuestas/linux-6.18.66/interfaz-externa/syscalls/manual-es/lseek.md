# lseek(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/lseek.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 1980-1991, Regents of the University of California.; Copyright 2011, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [BSD-4-Clause-UC](licencias/BSD-4-Clause-UC.txt)

Fuente exacta: `man/man2/lseek.2`; SHA-256 `da6664b1d755cdd89a61f9868b4340ec35e3169459f83e98055ca0303d7b3231`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 11; segmentos con conservación literal por fragmentos: 0.

## Nombre

`lseek` - reposición read/write file offset

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <unistd.h>
```

```
off_t lseek(int fd, off_t offset, int whence);
```

## Descripción

`lseek()` reposiciones el desplazamiento del archivo de la descripción de archivo abierta asociada con el descriptor de archivos `fd` al argumento `offset` según la directiva `whence` como sigue:

`SEEK_SET`

: El desplazamiento del archivo se establece en `offset` bytes.

`SEEK_CUR`

: El desplazamiento del archivo se establece en su ubicación actual más `offset` bytes.

`SEEK_END`

: El desplazamiento del archivo se establece en el tamaño del archivo más `offset` bytes.

`lseek()` permite que el desplazamiento del archivo se establezca más allá del final del archivo (pero esto no cambia el tamaño del archivo). Si los datos se escriben más adelante en este punto, lecturas posteriores de los datos en la brecha (un "hole") devuelven los bytes null ('\0') hasta que los datos se escriben en la brecha.

### Buscar datos y agujeros de archivos

Desde Linux 3.1, Linux soporta los siguientes valores adicionales para `whence`:

`SEEK_DATA`

: Ajuste el desplazamiento del archivo a la siguiente ubicación en el archivo mayor o igual a `offset` que contiene datos. Si `offset` apunta a los datos, entonces el desplazamiento del archivo se establece a `offset`.

`SEEK_HOLE`

: Ajuste el desplazamiento del archivo al siguiente agujero en el archivo mayor o igual a `offset`. Si `offset` apunta en el centro de un agujero, entonces el desplazamiento del archivo se establece a `offset`. Si no hay agujero pasado `offset`, entonces el desplazamiento del archivo se ajusta al final del archivo (es decir, hay un agujero implícito al final de cualquier archivo).

En ambos casos, `lseek()` falla si `offset` apunta al final del archivo.

Estas operaciones permiten a las aplicaciones mapear agujeros en un archivo escasamente asignado. Esto puede ser útil para aplicaciones como herramientas de copia de seguridad de archivos, que pueden ahorrar espacio al crear copias de seguridad y conservar agujeros, si tienen un mecanismo para descubrir agujeros.

Para los fines de estas operaciones, un agujero es una secuencia de ceros que (normalmente) no se ha asignado en el almacenamiento de archivos subyacente. Sin embargo, un sistema de archivos no está obligado a reportar agujeros, por lo que estas operaciones no son un mecanismo garantizado para la asignación del espacio de almacenamiento realmente asignado a un archivo. (Además, una secuencia de ceros que en realidad se ha escrito al almacenamiento subyacente no puede ser reportada como un agujero.) En la implementación más simple, un sistema de archivos puede soportar las operaciones haciendo `SEEK_HOLE` siempre devolver el offset del final del archivo, y haciendo `SEEK_DATA` siempre volver `offset` (es decir, incluso si la ubicación a la que se refiere `offset` es un agujero, se puede considerar una secuencia de datos que cero es un agujero).

La macro de prueba `_GNU_SOURCE` debe definirse para obtener las definiciones de `SEEK_DATA` y `SEEK_HOLE` de `<unistd.h>`.

Las operaciones `SEEK_HOLE` y `SEEK_DATA` son compatibles con los siguientes sistemas de archivos:

•

: Btrfs (desde Linux 3.1)

•

: `OCFS` (desde Linux 3.2)

•

: `XFS` (desde Linux 3.5)

•

: ext4 (desde Linux 3.8)

•

: `tmpfs(5)` (desde Linux 3.8)

•

: `NFS` (desde Linux 3.18)

•

: `FUSE` (desde Linux 4.5)

•

: `GFS2` (desde Linux 4.15)

## Valor de retorno

Una vez terminado el éxito, `lseek()` devuelve la ubicación offset resultante como medida en bytes desde el comienzo del archivo. En caso de error, el valor `(off_t) -1` es devuelto y `errno` se establece para indicar el error.

## Errores

`EBADF`

: `fd` no es un descriptor de archivos abierto.

`EINVAL`

: `whence` no es válido. O: el desplazamiento del archivo resultante sería negativo, o más allá del final de un dispositivo deseable.

`ENXIO`

: `whence` es `SEEK_DATA` o `SEEK_HOLE`, y `offset` está más allá del final del archivo, o `whence` es `SEEK_DATA` y `offset` está dentro de un agujero al final del archivo.

`EOVERFLOW`

: El offset resultante no puede ser representado en un `off_t`.

`ESPIPE`

: `fd` está asociado con una tubería, socket, o `FIFO`.

## Versiones

En Linux, el uso de `lseek()` en un dispositivo terminal falla con el error `ESPIPE`.

## Estándares

`POSIX.1`-2024.

## Historia

4.3BSD, SVr4, `POSIX.1`-1988.

`SEEK_DATA`

`SEEK_HOLE`

: Solaris 10, FreeBSD 7.0, DragonFly `BSD` 2.3.1, `POSIX.1`-2024.

## Notas

Vea `open(2)` para una discusión de la relación entre descriptores de archivos, descripciones de archivos abiertas, y archivos.

Si el indicador de estado de archivo `O_APPEND` se establece en la descripción de archivo abierta, entonces a `write(2)` siempre mueve el desplazamiento del archivo al final del archivo, independientemente del uso de `lseek()`.

Algunos dispositivos son incapaces de buscar y `POSIX` no especifica qué dispositivos deben soportar `lseek()`.

## Véase también

`dup(2)`, `fallocate(2)`, `fork(2)`, `open(2)`, `fseek(3)`, `posix_fallocate(3)`

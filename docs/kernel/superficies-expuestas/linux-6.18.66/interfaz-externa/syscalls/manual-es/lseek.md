# lseek(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/lseek.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 1980-1991, Regents of the University of California.; Copyright 2011, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [BSD-4-Clause-UC](licencias/BSD-4-Clause-UC.txt)

Fuente exacta: `man/man2/lseek.2`; SHA-256 `da6664b1d755cdd89a61f9868b4340ec35e3169459f83e98055ca0303d7b3231`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 11; segmentos con conservación literal por fragmentos: 0.

## Nombre

`lseek` - reposicionar el desplazamiento de lectura/escritura del archivo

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

`lseek()` reposiciona el desplazamiento de archivo de la descripción de archivo abierto asociada al descriptor `fd`, según el argumento `offset` y la directiva `whence`, de la siguiente forma:

`SEEK_SET`

: El desplazamiento del archivo se establece en `offset` bytes.

`SEEK_CUR`

: El desplazamiento del archivo se establece en su ubicación actual más `offset` bytes.

`SEEK_END`

: El desplazamiento del archivo se establece en el tamaño del archivo más `offset` bytes.

`lseek()` permite que el desplazamiento del archivo se establezca más allá del final del archivo (pero esto no cambia el tamaño del archivo). Si después se escriben datos en esa posición, las lecturas posteriores de la zona intermedia (un hueco) devuelven bytes nulos (`'\0'`) hasta que se escriban datos en ella.

### Buscar datos y huecos en archivos

Desde Linux 3.1, Linux soporta los siguientes valores adicionales para `whence`:

`SEEK_DATA`

: Ajuste el desplazamiento del archivo a la siguiente ubicación en el archivo mayor o igual a `offset` que contiene datos. Si `offset` apunta a los datos, entonces el desplazamiento del archivo se establece a `offset`.

`SEEK_HOLE`

: Ajuste el desplazamiento del archivo al siguiente agujero en el archivo mayor o igual a `offset`. Si `offset` apunta al interior de un hueco, entonces el desplazamiento del archivo se establece a `offset`. Si no hay ningún hueco más allá de `offset`, entonces el desplazamiento del archivo se ajusta al final del archivo (es decir, hay un hueco implícito al final de cualquier archivo).

En ambos casos, `lseek()` falla si `offset` apunta más allá del final del archivo.

Estas operaciones permiten a las aplicaciones cartografiar los huecos de un archivo disperso (sparse file). Esto puede ser útil para aplicaciones como herramientas de copia de seguridad de archivos, que pueden ahorrar espacio al crear copias de seguridad y conservar agujeros, si disponen de un mecanismo para descubrirlos.

A efectos de estas operaciones, un hueco es una secuencia de ceros a la que normalmente no se ha asignado espacio en el almacenamiento subyacente. Sin embargo, un sistema de archivos no está obligado a informar de los huecos: estas operaciones no garantizan la cartografía del espacio de almacenamiento realmente asignado al archivo. (Además, una secuencia de ceros escrita realmente en el almacenamiento subyacente puede no ser notificada como hueco.) En la implementación más sencilla, el sistema de archivos puede hacer que `SEEK_HOLE` devuelva siempre el desplazamiento del final del archivo y que `SEEK_DATA` devuelva siempre `offset`: aunque la posición indicada sea un hueco, puede considerarse que contiene datos consistentes en una secuencia de ceros.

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

Si tiene éxito, `lseek()` devuelve el desplazamiento resultante, medido en bytes desde el comienzo del archivo. En caso de error, el valor `(off_t) -1` es devuelto y `errno` se establece para indicar el error.

## Errores

`EBADF`

: `fd` no es un descriptor de archivos abierto.

`EINVAL`

: `whence` no es válido. O: el desplazamiento del archivo resultante sería negativo, o más allá del final de un dispositivo que admite desplazamientos.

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

Véase `open(2)` para la relación entre descriptores de archivo, descripciones de archivo abierto y archivos.

Si el indicador de estado de archivo `O_APPEND` se establece en la descripción de archivo abierta, una llamada a `write(2)` siempre mueve el desplazamiento del archivo al final del archivo, independientemente del uso de `lseek()`.

Algunos dispositivos no admiten el reposicionamiento, y POSIX no especifica cuáles deben admitir `lseek()`.

## Véase también

`dup(2)`, `fallocate(2)`, `fork(2)`, `open(2)`, `fseek(3)`, `posix_fallocate(3)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->

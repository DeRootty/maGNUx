# FICLONE(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/FICLONE.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2016, Oracle; Copyright, the authors of the Linux man-pages project. Licencia original: [GPL-2.0-or-later](licencias/GPL-2.0-or-later.txt)

Fuente exacta: `man/man2const/FICLONE.2const`; SHA-256 `cec32f560ca712538e994d8977eb85546597071b1afdcb63130ddacfb49f638e`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 10; segmentos con conservación literal por fragmentos: 0.

## Nombre

`FICLONE, FICLONERANGE` - compartir algunos datos de un archivo con otro archivo

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <linux/fs.h>  /* Definition of FICLONE* constants */
#include <sys/ioctl.h>
```

```
int ioctl(int dest_fd, FICLONERANGE, struct file_clone_range *arg);
int ioctl(int dest_fd, FICLONE, int src_fd);
```

## Descripción

Si un sistema de archivos permite compartir almacenamiento físico entre varios archivos (reflink), esta operación `ioctl(2)` permite que parte de los datos de `src_fd` aparezca en `dest_fd` compartiendo el almacenamiento subyacente, lo que resulta más rápido que hacer una copia física independiente. Ambos archivos deben residir en el mismo sistema de archivos. Si se escribe en una región compartida, el sistema de archivos debe garantizar que los cambios sean privados del archivo en el que se escribe. Este comportamiento se conoce como copia en escritura (copy-on-write).

Este ioctl comparte mediante reflink hasta `src_length` bytes del archivo identificado por `src_fd`, a partir del desplazamiento `src_offset`, con el archivo `dest_fd` a partir del desplazamiento `dest_offset`, siempre que ambos sean archivos. Si `src_length` es cero, comparte hasta el final del archivo de origen. Esta información se transmite mediante una estructura de la forma siguiente:

```
struct file_clone_range {

    __s64 src_fd;

    __u64 src_offset;

    __u64 src_length;

    __u64 dest_offset;
};
```

Las clonaciones son atómicas respecto de las escrituras concurrentes, por lo que no es necesario adquirir bloqueos para obtener una copia clonada coherente.

El ioctl `FICLONE` clona archivos completos.

## Valor de retorno

En caso de error se devuelve -1 y se establece `errno` para indicar el error.

## Errores

Los códigos de error pueden ser uno de, pero no se limitan a, los siguientes:

`EBADF`

: `src_fd` no está abierto para lectura; `dest_fd` no está abierto para escritura o está abierto para escritura exclusivamente en modo de adición; o el sistema de archivos en el que reside `src_fd` no admite reflink.

`EINVAL`

: El sistema de archivos no permite compartir mediante reflink los rangos de los archivos indicados. También puede aparecer si alguno de los descriptores identifica un dispositivo, FIFO o socket. Los sistemas de archivos en disco suelen exigir que los desplazamientos y longitudes estén alineados con el tamaño fundamental de bloque. XFS y Btrfs no permiten rangos de reflink superpuestos en un mismo archivo.

`EISDIR`

: Uno de los archivos es un directorio y el sistema de archivos no admite regiones compartidas en directorios.

`EOPNOTSUPP`

: Puede aparecer si el sistema de archivos no permite reflink para alguno de los descriptores o si alguno corresponde a un inodo especial.

`EPERM`

: `dest_fd` es inmutable.

`ETXTBSY`

: Uno de los archivos es un archivo de intercambio. Los archivos de swap no pueden compartir el almacenamiento.

`EXDEV`

: `dest_fd` y `src_fd` no están en el mismo sistema de archivos montados.

## Estándares

Linux.

## Historia

Linux 4.5.

Anteriormente se conocían como `BTRFS_IOC_CLONE` y `BTRFS_IOC_CLONE_RANGE` y eran exclusivos de Btrfs.

## Advertencias

Como una operación de copia en escritura requiere asignar almacenamiento nuevo, `fallocate(2)` puede hacer que los bloques dejen de compartirse para garantizar que las escrituras posteriores no fallen por falta de espacio en disco.

## Véase también

`ioctl(2)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->

# FICLONE(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/FICLONE.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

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

Si un sistema de archivos admite archivos que comparten almacenamiento físico entre múltiples archivos ("reflink"), esta operación `ioctl(2)` puede utilizarse para hacer que algunos de los datos en el archivo `src_fd` aparezcan en el archivo `dest_fd` compartiendo el almacenamiento subyacente, que es más rápido que hacer una copia física separada de los datos. Ambos archivos deben residir dentro del mismo sistema de archivos. Si un archivo debe ocurrir a una región compartida, el sistema de archivos debe asegurarse de que los cambios que se refiere al comportamiento comúnmente.

Este ioctl se conecta a `src_length` bytes desde el descriptor de archivos `src_fd` en offset `src_offset` en el archivo `dest_fd` en offset `dest_offset`, siempre que ambos sean archivos. Si `src_length` es cero, el ioctl se reenlaza al final del archivo fuente. Esta información se transmite en una estructura del siguiente formulario:

```
struct file_clone_range {

    __s64 src_fd;

    __u64 src_offset;

    __u64 src_length;

    __u64 dest_offset;
};
```

Los clones son atómicos con respecto a los escritos concurrentes, por lo que no es necesario tomar bloqueos para obtener una copia clonada consistente.

El `FICLONE` ioctl clona archivos enteros.

## Valor de retorno

En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

## Errores

Los códigos de error pueden ser uno de, pero no se limitan a, los siguientes:

`EBADF`

: `src_fd` no está abierto para la lectura; `dest_fd` no está abierto para la escritura o está abierto para el apéndice sólo escribe; o el sistema de archivos que `src_fd` reside en no soporta el enlace de enlace.

`EINVAL`

: El sistema de archivos no admite la reenlazamiento de los rangos de los archivos dados. Este error también puede aparecer si el descriptor de archivos representa un dispositivo, `FIFO`, o socket. Los sistemas de archivos de disco generalmente requieren los argumentos de compensación y longitud para alinearse con el tamaño fundamental de bloque. `XFS` y Btrfs no admiten la superposición de los rangos de reenlatreno en el mismo archivo.

`EISDIR`

: Uno de los archivos es un directorio y el sistema de archivos no admite regiones compartidas en directorios.

`EOPNOTSUPP`

: Esto puede aparecer si el sistema de archivos no admite la reenlazamiento de cualquier descriptor de archivos, o si cualquiera de los descriptores de archivos se refiere a inodes especiales.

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

Anteriormente eran conocidos como `BTRFS_IOC_CLONE` y `BTRFS_IOC_CLONE_RANGE`, y eran privados a Btrfs.

## Advertencias

Debido a que una operación de copia-en-escritura requiere la asignación de nuevo almacenamiento, la operación `fallocate(2)` puede descomponer bloques compartidos para garantizar que los escritos posteriores no fallarán debido a la falta de espacio de disco.

## Véase también

`ioctl(2)`

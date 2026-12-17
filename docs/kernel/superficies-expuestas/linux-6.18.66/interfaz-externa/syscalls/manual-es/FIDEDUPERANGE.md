# FIDEDUPERANGE(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/FIDEDUPERANGE.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2016, Oracle; Copyright, the authors of the Linux man-pages project. Licencia original: [GPL-2.0-or-later](licencias/GPL-2.0-or-later.txt)

Fuente exacta: `man/man2const/FIDEDUPERANGE.2const`; SHA-256 `b5626d466b5fce2c2d36ef487e3996538115c0ee8355535c8c7b6342bb6f8af1`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 11; segmentos con conservación literal por fragmentos: 2.

## Nombre

`FIDEDUPERANGE` - compartir algunos datos de un archivo con otro archivo

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <linux/fs.h>      /* Definition of FIDEDUPERANGE and
                              FILE_DEDUPE_* constants*/
#include <sys/ioctl.h>
```

```
int ioctl(int src_fd, FIDEDUPERANGE, struct file_dedupe_range *arg);
```

## Descripción

Si un sistema de archivos admite archivos que comparten almacenamiento físico entre múltiples archivos, esta operación `ioctl(2)` puede utilizarse para hacer que algunos de los datos en el archivo `src_fd` aparezcan en el archivo `dest_fd` compartiendo el almacenamiento subyacente si los datos de archivo son idénticos ("deduplicación"). Ambos archivos deben residir dentro del mismo sistema de archivos. Esto reduce el consumo de almacenamiento permitiendo al sistema de archivos almacenar una copia compartida del sistema de datos. Este comportamiento se conoce comúnmente como "copia en escritura".

Este ioctl realiza la operación "compare y comparta si idéntica" en hasta `src_length` bytes desde el descriptor de archivos `src_fd` a offset `src_offset`. Esta información se transmite en una estructura del siguiente formulario:

```
struct file_dedupe_range {

    __u64 src_offset;

    __u64 src_length;

    __u16 dest_count;

    __u16 reserved1;

    __u32 reserved2;

    struct file_dedupe_range_info info[0];
};
```

La deduplicación es atómica con respecto a los escritos concurrentes, por lo que no es necesario tomar bloqueos para obtener una copia deduplicada consistente.

Los campos `reserved1` y `reserved2` deben ser cero.

Los destinos para la operación de deduplicación se transmiten en el array al final de la estructura. El número de destinos se da en `dest_count`, y la información de destino se transmite en el siguiente formulario:

```
struct file_dedupe_range_info {

    __s64 dest_fd;

    __u64 dest_offset;

    __u64 bytes_deduped;

    __s32 status;

    __u32 reserved;
};
```

Cada objetivo de la operación de deduplicación `src_length` bytes en el descriptor de archivos `dest_fd` contra daños y perjuicios `dest_offset`. El campo `reserved` debe ser cero. `src_fd` debe estar abierto para la lectura y `dest_fd` debe estar abierto para escribir. El tamaño combinado de la estructura `file_dedupe_range` y la estructura `file_dedupe_range_info` array no debe exceder el tamaño de la página del sistema. `src_length` es dependiente del sistema de archivos y es típicamente 16 MiB. Este límite será aplicado en silencio por el sistema de archivos. Por convención, el almacenamiento utilizado por `src_fd` se asigna a `dest_fd` y los contenidos anteriores en `dest_fd` son liberados.

Una vez terminado este ioctl, el número de bytes con éxito deduplicado se devuelve en `bytes_deduped` y un código de estado para la operación de deduplicación se devuelve `status`. Si ni siquiera un solo byte en el rango coincide, se ignorará la solicitud de operación de deduplicación y `status` establecido `FILE_DEDUPE_RANGE_DIFFERS`. El `status` el código está establecido `FILE_DEDUPE_RANGE_SAME` para el éxito, un código de error negativo en caso de error, o `FILE_DEDUPE_RANGE_DIFFERS` si los datos no coincidían.

## Valor de retorno

En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

## Errores

Los posibles errores incluyen (pero no se limitan a) los siguientes:

`EBADF`

: `src_fd` no está abierto para la lectura; `dest_fd` no está abierto para la escritura o está abierto para el apéndice sólo escribe; o el sistema de archivos que `src_fd` reside en no soporta la deduplicación.

`EINVAL`

: El sistema de archivos no admite deduplicar los rangos de los archivos dados. Este error también puede aparecer si el descriptor de archivos representa un dispositivo, `FIFO`, o socket. Los sistemas de archivos de disco generalmente requieren los argumentos de compensación y longitud para alinearse con el tamaño de bloque fundamental. Ni Btrfs ni `XFS` soporte superponen los rangos de deduplicación en el mismo archivo.

`EISDIR`

: Uno de los archivos es un directorio y el sistema de archivos no admite regiones compartidas en directorios.

`ENOMEM`

: El núcleo no pudo asignar suficiente memoria para realizar la operación o `dest_count` es tan grande que la descripción de argumentos de entrada abarca más de una sola página de memoria.

`EOPNOTSUPP`

: Esto puede aparecer si el sistema de archivos no admite deduplicar o descriptor de archivos, o si cualquiera de los descriptores de archivos se refiere a inodes especiales.

`EPERM`

: `dest_fd` es inmutable.

`ETXTBSY`

: Uno de los archivos es un archivo de intercambio. Los archivos de swap no pueden compartir el almacenamiento.

`EXDEV`

: `dest_fd` y `src_fd` no están en el mismo sistema de archivos montados.

## Versiones

Algunos sistemas de archivos pueden limitar la cantidad de datos que pueden ser deduplicados en una sola llamada.

## Estándares

Linux.

## Historia

Linux 4.5.

Anteriormente era conocido como `BTRFS_IOC_FILE_EXTENT_SAME` y era privado a Btrfs.

## Notas

Debido a que una operación de copia-en-escritura requiere la asignación de nuevo almacenamiento, la operación `fallocate(2)` puede descomponer bloques compartidos para garantizar que los escritos posteriores no fallarán debido a la falta de espacio de disco.

## Véase también

`ioctl(2)`

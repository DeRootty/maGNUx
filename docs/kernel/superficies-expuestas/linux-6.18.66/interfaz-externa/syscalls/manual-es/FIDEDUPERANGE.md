# FIDEDUPERANGE(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/FIDEDUPERANGE.2const) · [Fuentes](../fuentes-man-pages.md)

**Cotejo directo por el asistente el 18-12-2026.** Traducción automática inicial del 17-12-2026. [Informe del lote](auditoria-semantica/cotejo-directo-024.md). Quedan pendientes la revisión humana y la validación en Linux 6.18.66. Pueden persistir errores. Para decisiones de autorización o ABI debe consultarse el original.

Autoría: Copyright 2016, Oracle; Copyright, the authors of the Linux man-pages project. Licencia original: [GPL-2.0-or-later](licencias/GPL-2.0-or-later.txt)

Fuente exacta: `man/man2const/FIDEDUPERANGE.2const`; SHA-256 `b5626d466b5fce2c2d36ef487e3996538115c0ee8355535c8c7b6342bb6f8af1`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 11; segmentos con conservación literal por fragmentos: 2.

## Nombre

`FIDEDUPERANGE` — compartir parte de los datos de un archivo con otro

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

Si el sistema de archivos permite compartir almacenamiento físico entre archivos, esta operación de `ioctl(2)` permite que parte de los datos del archivo `src_fd` aparezcan en el archivo `dest_fd` compartiendo el almacenamiento subyacente cuando los datos son idénticos («deduplicación»). Ambos archivos deben residir en el mismo sistema de archivos. Mantener una única copia compartida reduce el espacio ocupado. Si se escribe en una región compartida, el sistema de archivos debe garantizar que los cambios afecten exclusivamente al archivo en el que se escribe. Este comportamiento se conoce como «copia en escritura».

La operación compara hasta `src_length` bytes del archivo identificado por `src_fd` a partir del desplazamiento `src_offset` y comparte los datos si son idénticos. Esta información se transmite mediante la siguiente estructura.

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

La deduplicación es atómica respecto a las escrituras concurrentes, por lo que se puede obtener una copia deduplicada coherente sin adquirir bloqueos.

Los campos `reserved1` y `reserved2` deben valer cero.

El vector situado al final de la estructura especifica los destinos de la deduplicación. `dest_count` indica el número de destinos. La información de cada destino tiene la siguiente forma.

```
struct file_dedupe_range_info {

    __s64 dest_fd;

    __u64 dest_offset;

    __u64 bytes_deduped;

    __s32 status;

    __u32 reserved;
};
```

En cada destino, la operación abarca `src_length` bytes del archivo identificado por `dest_fd` a partir del desplazamiento `dest_offset`. El campo `reserved` debe valer cero. Durante la llamada, `src_fd` debe estar abierto para lectura y `dest_fd` para escritura. El tamaño conjunto de la estructura `file_dedupe_range` y del vector de estructuras `file_dedupe_range_info` no debe superar el tamaño de una página del sistema. El máximo de `src_length` depende del sistema de archivos y suele ser de 16 MiB. El sistema de archivos aplica este límite sin avisar. Por convención, el almacenamiento que utiliza `src_fd` se mapea en `dest_fd` y se libera el contenido anterior de `dest_fd`.

Si la llamada a `ioctl` finaliza correctamente, `bytes_deduped` indica el número de bytes deduplicados con éxito y `status` contiene el resultado de la operación para el destino correspondiente. Si difiere siquiera un byte del intervalo, se ignora la solicitud de deduplicación y `status` toma el valor `FILE_DEDUPE_RANGE_DIFFERS`.

Los valores de `status` son `FILE_DEDUPE_RANGE_SAME` si la deduplicación tuvo éxito, un código de error negativo si se produjo un error o `FILE_DEDUPE_RANGE_DIFFERS` si los datos no coincidían.

## Valor de retorno

En caso de error se devuelve -1 y se establece `errno` para indicar el error.

## Errores

Entre los posibles errores se encuentran los siguientes.

- `EBADF`. `src_fd` no está abierto para lectura, `dest_fd` no está abierto para escritura o solo permite añadir datos al final, o el sistema de archivos de `src_fd` no admite deduplicación.
- `EINVAL`. El sistema de archivos no permite deduplicar los intervalos de los archivos indicados. También puede ocurrir si cualquiera de los descriptores representa un dispositivo, una FIFO o un socket. Los sistemas de archivos en disco suelen exigir que el desplazamiento y la longitud estén alineados con el tamaño de bloque fundamental. Ni Btrfs ni XFS admiten intervalos de deduplicación superpuestos en un mismo archivo.
- `EISDIR`. Uno de los archivos es un directorio y el sistema de archivos no admite regiones compartidas en directorios.
- `ENOMEM`. El núcleo no pudo asignar memoria suficiente para realizar la operación o `dest_count` es tan grande que la descripción de los argumentos de entrada ocupa más de una página de memoria.
- `EOPNOTSUPP`. Puede ocurrir si el sistema de archivos no admite la deduplicación para alguno de los dos descriptores o si alguno hace referencia a un inodo especial.
- `EPERM`. El archivo identificado por `dest_fd` es inmutable.
- `ETXTBSY`. Uno de los archivos es un archivo de intercambio. Estos archivos no pueden compartir almacenamiento.
- `EXDEV`. `dest_fd` y `src_fd` no pertenecen al mismo sistema de archivos montado.

## Versiones

Algunos sistemas de archivos pueden limitar la cantidad de datos que pueden ser deduplicados en una sola llamada.

## Estándares

Linux.

## Historia

Linux 4.5.

Anteriormente esta operación se denominaba `BTRFS_IOC_FILE_EXTENT_SAME` y era exclusiva de Btrfs.

## Notas

La copia en escritura requiere asignar almacenamiento nuevo. Por ello, `fallocate(2)` puede hacer que los bloques dejen de compartirse para garantizar que las escrituras posteriores no fallen por falta de espacio en disco.

## Véase también

`ioctl(2)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->

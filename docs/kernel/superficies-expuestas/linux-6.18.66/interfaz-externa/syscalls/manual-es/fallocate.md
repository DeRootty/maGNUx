# fallocate(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/fallocate.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2007, Silicon Graphics, Inc.; Copyright, the authors of the Linux man-pages project. Licencia original: [GPL-2.0-only](licencias/GPL-2.0-only.txt)

Fuente exacta: `man/man2/fallocate.2`; SHA-256 `340a69f0dbaccb634ff9981c8af57ea1306f35774de414edc3558d361f55e29e`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 9; segmentos con conservación literal por fragmentos: 1.

## Nombre

`fallocate` - manipular espacio de archivo

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#define _GNU_SOURCE             /* See feature_test_macros(7) */
#include <fcntl.h>
```

```
int fallocate(int fd, int mode, off_t offset, off_t size);
```

## Descripción

Esta es una llamada de sistema no portátil, específica para Linux. Para el método portátil, `POSIX.1` especificado para asegurar que el espacio se asigna para un archivo, véase `posix_fallocate(3)`.

`fallocate()` permite al callador manipular directamente el espacio de disco asignado para el archivo a que se refiere `fd` para el rango de byte comenzando a `offset` y continuando para `size` bytes.

El argumento `mode` determina la operación que se realizará en el rango dado. Los detalles de las operaciones soportadas se dan en las subsecciones siguientes.

### Asignación de espacio en disco

La operación por defecto (es decir, `mode` es cero) de `fallocate()` asigna el espacio de disco dentro del rango especificado por `offset` y `size`. El tamaño de archivo (como se informó por `stat(2)`) se cambiará si `offset`+`size` es mayor que el tamaño de archivo. Cualquier subregión dentro del rango especificado por `offset` y `size` que no contiene datos antes de la llamada será inicializada a cero. Este comportamiento predeterminado se asemeja estrechamente al comportamiento de la función de la biblioteca `posix_fallocate(3)`, y se pretende como un método de implementación óptima de esa función.

Después de una exitosa llamada, después escribe en el rango especificado por `offset` y `size` están garantizados no fallar debido a la falta de espacio de disco.

Si el indicador `FALLOC_FL_KEEP_SIZE` se especifica en `mode`, el comportamiento de la llamada es similar, pero el tamaño del archivo no se cambiará incluso si `offset`+`size` es mayor que el tamaño del archivo. Prealizar bloques ceros más allá del final del archivo de esta manera es útil para optimizar las cargas de trabajo del apéndice.

Si el indicador `FALLOC_FL_UNSHARE_RANGE` se especifica en `mode`, los datos compartidos de archivos se harán privados al archivo para garantizar que un escrito posterior no fallará debido a la falta de espacio. Típicamente, esto se hará realizando una operación de copia en escritura en todos los datos compartidos en el archivo. Esta indicador puede no ser apoyada por todos los sistemas de archivos.

Debido a que la asignación se hace en pedazos de tamaño de bloque, `fallocate()` puede asignar una mayor gama de espacio de disco que se especificó.

### Localización del espacio de archivo

Especificar el indicador `FALLOC_FL_PUNCH_HOLE` (disponible desde Linux 2.6.38) en `mode` diseña espacio (es decir, crea un agujero) en la gama byte comenzando a `offset` y continuando para `size` bytes. Dentro del rango especificado, bloques de sistema de archivos parciales están ceros, y bloques enteros de sistema de archivos se eliminan del archivo. Después de una llamada exitosa, posteriores lecturas de esta gama devolverán ceros.

La indicador `FALLOC_FL_PUNCH_HOLE` debe ser ordenada con `FALLOC_FL_KEEP_SIZE` en `mode`; en otras palabras, incluso cuando se golpea el extremo del archivo, el tamaño del archivo (como se informó por `stat(2)`) no cambia.

No todos los sistemas de archivos soportan `FALLOC_FL_PUNCH_HOLE`; si un sistema de archivos no admite la operación, se devuelve un error. La operación se soporta en al menos los siguientes sistemas de archivos:

•

: `XFS` (desde Linux 2.6.38)

•

: ext4 (desde Linux 3.0)

•

: Btrfs (desde Linux 3.7)

•

: `tmpfs(5)` (desde Linux 3.5)

•

: `gfs2(5)` (desde Linux 4.16)

### Espacio de archivo de colapso

Especificar el indicador `FALLOC_FL_COLLAPSE_RANGE` (disponible desde Linux 3.15) en `mode` elimina un rango de byte desde un archivo, sin dejar un agujero. La gama byte a derrumbar comienza a `offset` y continúa para `size` bytes. Al completar la operación, el contenido del archivo que comienza en la ubicación `offset+size` será anexado a la ubicación `offset`, y el archivo será `size`

Un sistema de archivos puede poner limitaciones en la granularidad de la operación, para asegurar una implementación eficiente. Típicamente, `offset` y `size` debe ser un múltiple del tamaño lógico del bloque del sistema de archivos, que varía según el tipo y la configuración del sistema de archivos. Si un sistema de archivos tiene tal requisito, `fallocate()` falla con el error `EINVAL` si este requisito es violado.

Si la región especificada por `offset` más `size` llega o pasa el final del archivo, se devuelve un error; en cambio, utilice `ftruncate(2)` para truncar un archivo.

No se pueden especificar otras indicadores en `mode` en conjunto con `FALLOC_FL_COLLAPSE_RANGE`.

Al igual que Linux 3.15, `FALLOC_FL_COLLAPSE_RANGE` es compatible con ext4 (sólo para archivos basados en la extensión) y `XFS`.

### Cero espacio de archivo

Especificar el indicador `FALLOC_FL_ZERO_RANGE` (disponible desde Linux 3.15) en `mode` espacio de ceros en la gama byte comenzando a `offset` y continuando para `size` bytes. Dentro del rango especificado, los bloques están pre-alocados para las regiones que abarcan los agujeros en el archivo. Después de una llamada exitosa, posteriores lecturas de esta gama devolverán ceros.

Cero se realiza dentro del sistema de archivos preferiblemente mediante la conversión de la gama en extensiones no escritas. Este enfoque significa que el rango especificado no se va a cero físicamente en el dispositivo (excepto los bloques parciales en el extremo de la gama), y I/O es (otros) requerido sólo para actualizar metadatos.

Si el indicador `FALLOC_FL_KEEP_SIZE` se especifica adicionalmente en `mode`, el comportamiento de la llamada es similar, pero el tamaño del archivo no se cambiará incluso si `offset`+`size` es mayor que el tamaño del archivo. Este comportamiento es el mismo que cuando se prealienta el espacio con `FALLOC_FL_KEEP_SIZE` especificado.

No todos los sistemas de archivos soportan `FALLOC_FL_ZERO_RANGE`; si un sistema de archivos no admite la operación, se devuelve un error. La operación se soporta en al menos los siguientes sistemas de archivos:

•

: `XFS` (desde Linux 3.15)

•

: ext4, para archivos basados en extensión (desde Linux 3.15)

•

: `SMB3` (desde Linux 3.17)

•

: Btrfs (desde Linux 4.16)

### Escribir ceros en el espacio de archivo

Especificar el indicador `FALLOC_FL_WRITE_ZEROES` (disponible desde Linux 6.17) en `mode` espacio de ceros físicos en el rango byte comenzando a `offset` y continuando para `size` bytes. Dentro del rango especificado, los bloques están pre-alocados para las regiones que abarcan los agujeros en el archivo. Después de una exitosa llamada, posteriores lecturas de este rango devolverán ceros y posteriores escrituras a ese archivo no requieren nuevos cambios en el mapeo.

El sistema de archivos puede utilizar un comando de cero acelerado por hardware o puede enviar escritos regulares. El comportamiento depende del diseño del sistema de archivos y del hardware disponible.

No se pueden especificar otras indicadores en `mode` en conjunto con `FALLOC_FL_WRITE_ZEROES`.

No todos los sistemas de archivos soportan `FALLOC_FL_WRITE_ZEROES`; si un sistema de archivos no soporta la operación, se devuelve un error. La operación se soporta sólo en ext4 (sólo para archivos basados en la extensión) desde Linux 6.17.

### Aumento del espacio de archivos

Especificar el `FALLOC_FL_INSERT_RANGE` indicador (disponible desde Linux 4.1) en `mode` aumenta el espacio de archivo insertando un agujero dentro del tamaño del archivo sin sobrescribir los datos existentes. `offset` y continuar `size` bytes. Al insertar el agujero dentro del archivo, el contenido del archivo comienza en `offset` se desplazará hacia arriba (es decir, a un desplazamiento del archivo superior) por `size` bytes. La inserción de un agujero dentro de un archivo aumenta el tamaño del archivo por `size` bytes.

Este modo tiene las mismas limitaciones que `FALLOC_FL_COLLAPSE_RANGE` en relación con la granularidad de la operación. Si no se cumplen los requisitos de granularidad, `fallocate()` falla con el error `EINVAL`. Si el `offset` es igual o mayor que el final del archivo, se devuelve un error. Para tales operaciones (es decir, insertar un agujero en el final del archivo), `ftruncate(2)` debe ser utilizado.

No se pueden especificar otras indicadores en `mode` en conjunto con `FALLOC_FL_INSERT_RANGE`.

`FALLOC_FL_INSERT_RANGE` requiere soporte de sistema de archivos.Los sistemas de archivos que soportan esta operación incluyen `XFS` (desde Linux 4.1) y ext4 (desde Linux 4.2).

## Valor de retorno

En caso de éxito, `fallocate()` devuelve cero. En caso de error, -1 es devuelto y `errno` se establece para indicar el error.

## Errores

`EBADF`

: `fd` no es un descriptor de archivos válido, o no se abre para escribir.

`EFBIG`

: `offset`+`size` supera el tamaño máximo del archivo.

`EFBIG`

: `mode` es `FALLOC_FL_INSERT_RANGE`, y el tamaño actual de archivo+`len` supera el tamaño máximo del archivo.

`EINTR`

: Una señal fue capturada durante la ejecución; ver `signal(7)`.

`EINVAL`

: `offset` era menos que 0, o `size` era menos o igual a 0.

`EINVAL`

: `mode` es `FALLOC_FL_COLLAPSE_RANGE` y el rango especificado por `offset` más `size` llega o pasa el final del archivo.

`EINVAL`

: `mode` es `FALLOC_FL_INSERT_RANGE` y el rango especificado por `offset` llega o pasa el final del archivo.

`EINVAL`

: `mode` es `FALLOC_FL_COLLAPSE_RANGE` o `FALLOC_FL_INSERT_RANGE`, pero ya sea `offset` o `size` no es un múltiplo del tamaño del bloque del sistema de archivos.

`EINVAL`

: `mode` contiene una de `FALLOC_FL_COLLAPSE_RANGE` o `FALLOC_FL_INSERT_RANGE` y también otras indicadores; no se permiten otras indicadores con `FALLOC_FL_COLLAPSE_RANGE` o `FALLOC_FL_INSERT_RANGE`.

`EINVAL`

: `mode` es `FALLOC_FL_COLLAPSE_RANGE`, `FALLOC_FL_ZERO_RANGE`, `FALLOC_FL_WRITE_ZEROES`, o `FALLOC_FL_INSERT_RANGE`, pero el archivo a que se refiere `fd` no es un archivo regular.

`EIO`

: Se produjo un error de I/O mientras se leía o se escribía a un sistema de archivos.

`ENODEV`

: `fd` no se refiere a un archivo regular o un directorio. (Si `fd` es una tubería o `FIFO`, resultados de error diferentes.)

`ENOSPC`

: No hay suficiente espacio en el dispositivo que contenga el archivo a que se refiere `fd`.

`ENOSYS`

: Este núcleo no implementa `fallocate()`.

`EOPNOTSUPP`

: El sistema de archivos que contiene el archivo a que se refiere `fd` no soporta esta operación; o el `mode` no es compatible con el sistema de archivos que contiene el archivo a que se refiere `fd`.

`EPERM`

: El archivo a que se refiere `fd` es marcado inmutable (ver `chattr(1)`).

`EPERM`

: `mode` especifica `FALLOC_FL_PUNCH_HOLE`, `FALLOC_FL_COLLAPSE_RANGE`, o `FALLOC_FL_INSERT_RANGE` y el archivo a que se refiere `fd` está marcado sólo anexión (ver `chattr(1)`).

`EPERM`

: La operación fue prevenida por un sello de archivo; véase `fcntl(2)`.

`ESPIPE`

: `fd` se refiere a una tubería o `FIFO`.

`ETXTBSY`

: `mode` especifica `FALLOC_FL_COLLAPSE_RANGE` o `FALLOC_FL_INSERT_RANGE`, pero el archivo a que se refiere `fd` está siendo ejecutado actualmente.

## Estándares

Linux.

## Historia

`fallocate()`

: Linux 2.6.23, glibc 2.10.

`FALLOC_FL_`*

: glibc 2.18.

## Véase también

`fallocate(1)`, `ftruncate(2)`, `posix_fadvise(3)`, `posix_fallocate(3)`

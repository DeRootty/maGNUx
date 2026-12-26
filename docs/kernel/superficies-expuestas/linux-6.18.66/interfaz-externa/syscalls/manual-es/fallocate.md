# fallocate(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/fallocate.2) · [Fuentes](../fuentes-man-pages.md)

**Cotejo directo por el asistente el 20-12-2026.** Traducción automática inicial del 17-12-2026. [Informe del lote](auditoria-semantica/cotejo-directo-052.md). Quedan pendientes la revisión humana y la validación en Linux 6.18.66. Pueden persistir errores. Para decisiones de autorización o ABI debe consultarse el original.

Autoría: Copyright 2007, Silicon Graphics, Inc.; Copyright, the authors of the Linux man-pages project. Licencia original: [GPL-2.0-only](licencias/GPL-2.0-only.txt)

Fuente exacta: `man/man2/fallocate.2`; SHA-256 `340a69f0dbaccb634ff9981c8af57ea1306f35774de414edc3558d361f55e29e`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 9; segmentos con conservación literal por fragmentos: 1.

## Nombre

`fallocate` - manipular el espacio asignado a un archivo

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

Esta llamada al sistema es específica de Linux y no es portable. Para garantizar de forma portable la reserva de espacio para un archivo según POSIX.1, véase `posix_fallocate(3)`.

`fallocate()` permite manipular directamente el espacio en disco asignado al archivo identificado por `fd`. La operación se aplica a un intervalo de `size` bytes que comienza en la posición `offset`.

El argumento `mode` determina la operación que se realizará sobre ese intervalo. Los apartados siguientes describen las operaciones admitidas.

### Reserva de espacio en disco

La operación predeterminada de `fallocate()` (`mode` igual a cero) reserva espacio en disco en el intervalo indicado por `offset` y `size`. Si `offset + size` supera el tamaño del archivo, cambia el tamaño que comunica `stat(2)`. Se inicializan a cero todas las partes del intervalo que carecían de datos antes de la llamada. Este comportamiento se asemeja mucho al de la función de biblioteca `posix_fallocate(3)` y está pensado para implementarla de forma óptima.

Si la llamada tiene éxito, se garantiza que las escrituras posteriores en el intervalo indicado por `offset` y `size` no fallarán por falta de espacio en disco.

Con `FALLOC_FL_KEEP_SIZE` en `mode`, el comportamiento es similar, pero el tamaño del archivo se conserva incluso si `offset + size` lo supera. Reservar de antemano bloques a cero más allá del final del archivo permite optimizar las cargas de trabajo que añaden datos al final.

Con `FALLOC_FL_UNSHARE_RANGE` en `mode`, las extensiones de datos compartidas pasan a ser privadas del archivo para garantizar que una escritura posterior no falle por falta de espacio. Normalmente se realiza una operación de copia en escritura sobre todos los datos compartidos del archivo. Algunos sistemas de archivos podrían no admitir este indicador.

Dado que el espacio se asigna por bloques, `fallocate()` puede reservar un intervalo de disco mayor que el solicitado.

### Liberación de espacio del archivo

El indicador `FALLOC_FL_PUNCH_HOLE`, disponible desde Linux 2.6.38, libera espacio al crear un hueco de `size` bytes a partir de `offset`. En el intervalo indicado se ponen a cero las partes de los bloques del sistema de archivos cubiertos solo parcialmente y se eliminan del archivo los bloques completos. Si la llamada tiene éxito, las lecturas posteriores de ese intervalo devolverán ceros.

En `mode` es obligatorio combinar `FALLOC_FL_PUNCH_HOLE` y `FALLOC_FL_KEEP_SIZE` mediante el OR bit a bit. Así, incluso si se crea un hueco en el extremo final del archivo, el tamaño que comunica `stat(2)` se mantiene.

Si el sistema de archivos no admite `FALLOC_FL_PUNCH_HOLE`, se devuelve un error. Al menos los siguientes sistemas de archivos admiten la operación.

| Sistema de archivos | Desde Linux |
|---|---|
| XFS | 2.6.38 |
| ext4 | 3.0 |
| Btrfs | 3.7 |
| `tmpfs(5)` | 3.5 |
| `gfs2(5)` | 4.16 |

### Eliminación de un intervalo sin dejar un hueco

El indicador `FALLOC_FL_COLLAPSE_RANGE`, disponible desde Linux 3.15, elimina del archivo un intervalo de `size` bytes a partir de `offset` sin dejar un hueco. Al terminar la operación, el contenido que empezaba en `offset + size` pasa a comenzar en `offset` y el tamaño del archivo **se reduce en `size` bytes**.

Para implementar esta operación de manera eficiente, el sistema de archivos puede limitar su granularidad. Por lo general, tanto `offset` como `size` deben ser múltiplos del tamaño de bloque lógico del sistema de archivos, que depende de su tipo y configuración. Si el sistema impone este requisito y se incumple, `fallocate()` falla con `EINVAL`.

Si `offset + size` alcanza o sobrepasa el final del archivo, se devuelve un error. Para truncar un archivo debe utilizarse `ftruncate(2)`.

En `mode` no se puede combinar `FALLOC_FL_COLLAPSE_RANGE` con ningún otro indicador.

En Linux 3.15, ext4 (solo para archivos basados en extensiones) y XFS admitían `FALLOC_FL_COLLAPSE_RANGE`.

### Puesta a cero de un intervalo

El indicador `FALLOC_FL_ZERO_RANGE`, disponible desde Linux 3.15, pone a cero un intervalo de `size` bytes a partir de `offset`. Dentro del intervalo se reservan de antemano bloques para las zonas que abarcan huecos del archivo. Si la llamada tiene éxito, las lecturas posteriores de ese intervalo devolverán ceros.

El sistema de archivos realiza la puesta a cero preferiblemente convirtiendo el intervalo en extensiones no escritas. Con este método, salvo en los bloques parciales de los dos extremos, el intervalo no se pone físicamente a cero en el dispositivo y solo hacen falta operaciones de E/S para actualizar los metadatos.

Si se añade `FALLOC_FL_KEEP_SIZE` a `mode`, el tamaño del archivo se conserva aunque `offset + size` lo supere, igual que al reservar espacio con `FALLOC_FL_KEEP_SIZE`.

Si el sistema de archivos no admite `FALLOC_FL_ZERO_RANGE`, se devuelve un error. Al menos los siguientes sistemas de archivos admiten la operación.

| Sistema de archivos | Desde Linux |
|---|---|
| XFS | 3.15 |
| ext4, para archivos basados en extensiones | 3.15 |
| SMB3 | 3.17 |
| Btrfs | 4.16 |

### Escritura física de ceros

El indicador `FALLOC_FL_WRITE_ZEROES`, disponible desde Linux 6.17, pone físicamente a cero un intervalo de `size` bytes a partir de `offset`. Se reservan de antemano bloques para las zonas del intervalo que abarcan huecos del archivo. Si la llamada tiene éxito, las lecturas posteriores del intervalo devolverán ceros y las escrituras posteriores **en ese intervalo** no requerirán más cambios en los metadatos de correspondencia de bloques del archivo.

El sistema de archivos realiza la puesta a cero. Según su diseño y el hardware disponible, puede utilizar una orden de puesta a cero acelerada por hardware o emitir escrituras ordinarias.

En `mode` no se puede combinar `FALLOC_FL_WRITE_ZEROES` con ningún otro indicador.

Si el sistema de archivos no admite `FALLOC_FL_WRITE_ZEROES`, se devuelve un error. Según esta edición, desde Linux 6.17 solo ext4 admite la operación y únicamente para archivos basados en extensiones.

### Ampliación del archivo

El indicador `FALLOC_FL_INSERT_RANGE`, disponible desde Linux 4.1, amplía el archivo insertando un hueco dentro de sus límites sin sobrescribir los datos existentes. El hueco comienza en `offset` y ocupa `size` bytes. El contenido situado a partir de `offset` se desplaza `size` bytes hacia posiciones mayores. El tamaño del archivo **aumenta en `size` bytes**.

Esta operación tiene las mismas restricciones de granularidad que `FALLOC_FL_COLLAPSE_RANGE`. Si no se cumplen, `fallocate()` falla con `EINVAL`. Si `offset` coincide con el final del archivo o lo sobrepasa, se devuelve un error. Para insertar un hueco al final se debe utilizar `ftruncate(2)`.

En `mode` no se puede combinar `FALLOC_FL_INSERT_RANGE` con ningún otro indicador.

`FALLOC_FL_INSERT_RANGE` requiere que el sistema de archivos admita la operación. Entre los que la admiten figuran XFS (desde Linux 4.1) y ext4 (desde Linux 4.2).

## Valor de retorno

En caso de éxito, `fallocate()` devuelve cero. En caso de error, devuelve `-1` y asigna a `errno` el valor que indica la causa.

## Errores

| Error | Causa |
|---|---|
| `EBADF` | `fd` no es un descriptor de archivo válido o no está abierto para escritura. |
| `EFBIG` | `offset + size` supera el tamaño máximo de archivo. |
| `EFBIG` | Con `FALLOC_FL_INSERT_RANGE`, el tamaño actual del archivo más `len` supera el tamaño máximo de archivo. |
| `EINTR` | Se capturó una señal durante la ejecución. Véase `signal(7)`. |
| `EINVAL` | `offset` es menor que 0 o `size` es menor o igual que 0. |
| `EINVAL` | Con `FALLOC_FL_COLLAPSE_RANGE`, `offset + size` alcanza o sobrepasa el final del archivo. |
| `EINVAL` | Con `FALLOC_FL_INSERT_RANGE`, `offset` alcanza o sobrepasa el final del archivo. |
| `EINVAL` | Con `FALLOC_FL_COLLAPSE_RANGE` o `FALLOC_FL_INSERT_RANGE`, `offset` o `size` no es múltiplo del tamaño de bloque del sistema de archivos. |
| `EINVAL` | `mode` combina `FALLOC_FL_COLLAPSE_RANGE` o `FALLOC_FL_INSERT_RANGE` con otros indicadores. Ambos deben usarse por separado. |
| `EINVAL` | Se especificó `FALLOC_FL_COLLAPSE_RANGE`, `FALLOC_FL_ZERO_RANGE`, `FALLOC_FL_WRITE_ZEROES` o `FALLOC_FL_INSERT_RANGE` y `fd` no identifica un archivo ordinario. |
| `EIO` | Se produjo un error de E/S al leer o escribir en un sistema de archivos. |
| `ENODEV` | `fd` no identifica ni un archivo ordinario ni un directorio. Si identifica una tubería o una FIFO, se produce otro error. |
| `ENOSPC` | No queda espacio suficiente en el dispositivo que contiene el archivo identificado por `fd`. |
| `ENOSYS` | Este núcleo no implementa `fallocate()`. |
| `EOPNOTSUPP` | El sistema de archivos que contiene el archivo identificado por `fd` no admite esta operación o el valor de `mode`. |
| `EPERM` | El archivo identificado por `fd` está marcado como inmutable (véase `chattr(1)`). |
| `EPERM` | `mode` especifica `FALLOC_FL_PUNCH_HOLE`, `FALLOC_FL_COLLAPSE_RANGE` o `FALLOC_FL_INSERT_RANGE` y el archivo identificado por `fd` solo admite añadir datos al final (véase `chattr(1)`). |
| `EPERM` | Un sello del archivo impidió la operación. Véase `fcntl(2)`. |
| `ESPIPE` | `fd` identifica una tubería o una FIFO. |
| `ETXTBSY` | `mode` indica `FALLOC_FL_COLLAPSE_RANGE` o `FALLOC_FL_INSERT_RANGE` y el archivo identificado por `fd` se está ejecutando. |

## Estándares

Linux.

## Historia

- `fallocate()` se incorporó en Linux 2.6.23 y glibc 2.10.
- Los indicadores `FALLOC_FL_*` se incorporaron en glibc 2.18.

## Véase también

`fallocate(1)`, `ftruncate(2)`, `posix_fadvise(3)`, `posix_fallocate(3)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->

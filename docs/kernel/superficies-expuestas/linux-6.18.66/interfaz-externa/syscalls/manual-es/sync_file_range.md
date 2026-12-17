# sync_file_range(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/sync_file_range.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2006, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/sync_file_range.2`; SHA-256 `856c91ff93a3a6b2eaed651d28cbbec40641984d9e1d50791042c4f667d97cdf`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 11; segmentos con conservación literal por fragmentos: 1.

## Nombre

`sync_file_range` - sincronizar un segmento de archivo con disco

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#define _GNU_SOURCE         /* See feature_test_macros(7) */
#define _FILE_OFFSET_BITS 64
#include <fcntl.h>
```

```
int sync_file_range(int fd, off_t offset, off_t nbytes,
                    unsigned int flags);
```

## Descripción

`sync_file_range()` permite un control fino al sincronizar el archivo abierto a que se refiere el descriptor de archivo `fd` con disco.

`offset` es el byte inicial del rango de archivos a sincronizarse. `nbytes` especifica la longitud del rango a sincronizar, en bytes; si `nbytes` es cero, entonces todos los bytes de `offset` hasta el final del archivo se sincronizan. Sincronización está en unidades del tamaño de página del sistema: `offset` se redondea a un límite de página; `(offset+nbytes-1)` se redondea.

El argumento `flags` bit-mask puede incluir cualquiera de los siguientes valores:

`SYNC_FILE_RANGE_WAIT_BEFORE`

: Espere a escribir todas las páginas en el rango especificado que ya se han enviado al controlador del dispositivo para su escritura antes de realizar cualquier escritura.

`SYNC_FILE_RANGE_WRITE`

: Inicia el registro de todas las páginas sucias en el rango especificado que no se presentan actualmente anotación. Tenga en cuenta que incluso esto puede bloquear si usted intenta escribir más que el tamaño de la cola de solicitud.

`SYNC_FILE_RANGE_WAIT_AFTER`

: Espera a escribir todas las páginas en el rango después de realizar cualquier escritura.

Se permite la especificación `flags` como 0, como no-op.

### Advertencia

Esta llamada al sistema es extremadamente peligrosa y no debe ser utilizada en programas portátiles. Ninguna de estas operaciones escribe los metadatos del archivo. Por lo tanto, a menos que la aplicación esté ejecutando estrictamente sobreescrituras de bloques de disco ya intantiados, no hay garantías de que los datos estarán disponibles después de un accidente. No hay interfaz de usuario para saber si una escritura es puramente una sobreescritura. `btrfs`) una sobreescritura de los bloques existentes asignados es imposible. Al escribir en espacio preallocado, muchos sistemas de archivos también requieren llamadas al bloqueador, que esta llamada al sistema no se sincroniza en el disco. Esta llamada al sistema no hace la descarga de caches de disco y por lo tanto no proporciona ninguna integridad de datos en los sistemas con caches de escritura de disco volátil.

### Algunos detalles

`SYNC_FILE_RANGE_WAIT_BEFORE` y `SYNC_FILE_RANGE_WAIT_AFTER` detectarán cualquier error de I/O o `ENOSPC` condiciones y devolverán estos al callador.

Combinaciones útiles de los bits `flags` son:

`SYNC_FILE_RANGE_WAIT_BEFORE | SYNC_FILE_RANGE_WRITE`

: Se asegura de que todas las páginas del rango especificado que estaban sucias cuando `sync_file_range()` fue llamado se colocan bajo escritura. Esta es una operación de escritura inicial para la integridad de datos.

`SYNC_FILE_RANGE_WRITE`

: Comience a escribir de todas las páginas sucias en el rango especificado que no están actualmente bajo escritura. Esto es una operación de flujo a disco asincrónico. Esto no es adecuado para las operaciones de integridad de datos.

`SYNC_FILE_RANGE_WAIT_BEFORE` (o `SYNC_FILE_RANGE_WAIT_AFTER`)

: Espere a que se complete el registro de todas las páginas en el rango especificado. Esto se puede utilizar después de una operación anterior `SYNC_FILE_RANGE_WAIT_BEFORE | SYNC_FILE_RANGE_WRITE` para esperar a la terminación de esa operación, y obtener su resultado.

`SYNC_FILE_RANGE_WAIT_BEFORE | SYNC_FILE_RANGE_WRITE | SYNC_FILE_RANGE_WAIT_AFTER`

: Se trata de una operación de escritura por datos-integridad que asegurará que todas las páginas en el rango especificado que estaban sucias cuando `sync_file_range()` fue llamado se comprometen al disco.

## Valor de retorno

En caso de éxito, `sync_file_range()` regresa 0; en el fallo -1 es devuelto y `errno` se establece para indicar el error.

## Errores

`EBADF`

: `fd` no es un descriptor de archivos válido.

`EINVAL`

: `flags` especifica un bit inválido; o `offset` o `nbytes` es inválido.

`EIO`

: Error de I/O.

`ENOMEM`

: Fuera de memoria.

`ENOSPC`

: Fuera del espacio de disco.

`ESPIPE`

: `fd` se refiere a algo que no sea un archivo regular, un dispositivo de bloque, o un directorio.

## Versiones

### `sync_file_range2`()

Algunas arquitecturas (por ejemplo, PowerPC, `ARM`) necesitan argumentos 64-bit para alinearse en un par adecuado de registros. En tales arquitecturas, la firma de llamada de `sync_file_range()` mostrada en el `SYNOPSIS` forzaría un registro para ser desperdiciado como relleno entre los argumentos `fd` y `offset`. (Ver `syscall(2)` para detalles.) Por lo tanto, estas arquitecturas definen un argumento diferente

```
int sync_file_range2(int fd, unsigned int flags,
                     off_t offset, off_t nbytes);
```

El comportamiento de esta llamada al sistema es exactamente igual que `sync_file_range()`.

## Estándares

Linux.

## Historia

Linux 2.6.17.

### `sync_file_range2`()

Una llamada de sistema con esta firma apareció por primera vez en la arquitectura `ARM` en Linux 2.6.20, con el nombre `arm_sync_file_range()`. Fue renombrada en Linux 2.6.22, cuando se agregó la llamada al sistema análogo para PowerPC. En arquitecturas donde se proporciona soporte de glibc, glibc envuelve transparentemente `sync_file_range2()` bajo el nombre `sync_file_range()`.

## Notas

`_FILE_OFFSET_BITS` debe definirse para ser 64 en código que toma la dirección de `sync_file_range`, si el código está destinado a ser portátil a las plataformas tradicionales 32-bit x86 y `ARM` donde la anchura de `off_t` se predetermina a 32 bits.

## Véase también

`fdatasync(2)`, `fsync(2)`, `msync(2)`, `sync(2)`

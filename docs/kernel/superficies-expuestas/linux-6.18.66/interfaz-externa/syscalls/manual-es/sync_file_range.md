# sync_file_range(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/sync_file_range.2) · [Fuentes](../fuentes-man-pages.md)

**Cotejo directo por el asistente el 18-12-2026.** Traducción automática inicial del 17-12-2026. [Informe del lote](auditoria-semantica/cotejo-directo-034.md). Quedan pendientes la revisión humana y la validación en Linux 6.18.66. Pueden persistir errores. Para decisiones de autorización o ABI debe consultarse el original.

Autoría: Copyright 2006, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/sync_file_range.2`; SHA-256 `856c91ff93a3a6b2eaed651d28cbbec40641984d9e1d50791042c4f667d97cdf`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 11; segmentos con conservación literal por fragmentos: 1.

## Nombre

`sync_file_range` — sincronizar un segmento de un archivo con el disco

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

`sync_file_range()` permite controlar con precisión cómo se sincroniza con el disco el archivo abierto al que hace referencia el descriptor `fd`.

`offset` indica el primer byte del intervalo y `nbytes` su longitud en bytes. Si `nbytes` vale cero, se sincroniza desde `offset` hasta el final del archivo. La unidad de sincronización es la página del sistema. `offset` se redondea hacia abajo hasta un límite de página y `(offset+nbytes-1)` hacia arriba hasta un límite de página.

La máscara de bits `flags` admite los siguientes valores.

- `SYNC_FILE_RANGE_WAIT_BEFORE`. Antes de iniciar cualquier escritura, espera a que termine la escritura de todas las páginas del intervalo ya enviadas al controlador del dispositivo para ese fin.
- `SYNC_FILE_RANGE_WRITE`. Inicia la escritura de todas las páginas modificadas del intervalo que aún no se hayan enviado para su escritura. Incluso esta operación puede bloquearse si se intenta escribir más de lo que admite la cola de solicitudes.
- `SYNC_FILE_RANGE_WAIT_AFTER`. Tras iniciar las escrituras que correspondan, espera a que termine la escritura de todas las páginas del intervalo.

Se admite el valor 0 en `flags`, en cuyo caso no se realiza ninguna operación.

### Advertencia

Esta llamada al sistema es extremadamente peligrosa y debe evitarse en programas portables. Ninguna de estas operaciones escribe los metadatos del archivo. Por ello, salvo que la aplicación se limite estrictamente a sobrescribir bloques de disco ya materializados, no se garantiza que los datos estén disponibles tras un fallo del sistema. No existe una interfaz de usuario que permita determinar si una escritura es exclusivamente una sobrescritura.

En sistemas de archivos con copia en escritura, como `btrfs`, es imposible sobrescribir los bloques ya asignados en su ubicación original. Incluso al escribir en espacio reservado de antemano, muchos sistemas de archivos necesitan recurrir al asignador de bloques. Esta llamada no sincroniza con el disco los cambios del asignador. Tampoco vacía las cachés de escritura del disco, por lo que no garantiza la integridad de los datos en sistemas con cachés de escritura volátiles.

### Detalles de funcionamiento

`SYNC_FILE_RANGE_WAIT_BEFORE` y `SYNC_FILE_RANGE_WAIT_AFTER` detectan y comunican a quien llama los errores de E/S y las situaciones de falta de espacio (`ENOSPC`).

Las siguientes combinaciones de `flags` tienen usos específicos.

- `SYNC_FILE_RANGE_WAIT_BEFORE | SYNC_FILE_RANGE_WRITE`. Garantiza que se pongan en curso las escrituras de todas las páginas del intervalo que estaban modificadas al llamar a `sync_file_range()`. Es la fase inicial de una operación de escritura destinada a preservar la integridad de los datos.
- `SYNC_FILE_RANGE_WRITE`. Inicia la escritura de todas las páginas modificadas del intervalo cuya escritura aún no esté en curso. Este volcado asíncrono al disco no es adecuado para operaciones que requieran integridad de los datos.
- `SYNC_FILE_RANGE_WAIT_BEFORE` o `SYNC_FILE_RANGE_WAIT_AFTER`. Espera a que termine la escritura de todas las páginas del intervalo. Permite esperar a que finalice una operación anterior con `SYNC_FILE_RANGE_WAIT_BEFORE | SYNC_FILE_RANGE_WRITE` y obtener su resultado.
- `SYNC_FILE_RANGE_WAIT_BEFORE | SYNC_FILE_RANGE_WRITE | SYNC_FILE_RANGE_WAIT_AFTER`. Esta operación de escritura para preservar la integridad de los datos garantiza que se escriban en disco todas las páginas del intervalo que estaban modificadas al llamar a `sync_file_range()`. Se aplican las limitaciones de la advertencia anterior.

## Valor de retorno

En caso de éxito se devuelve 0. En caso de error se devuelve -1 y se establece `errno` para indicar el error.

## Errores

- `EBADF`. `fd` no es un descriptor de archivo válido.
- `EINVAL`. `flags` contiene un bit no válido o el valor de `offset` o `nbytes` no es válido.
- `EIO`. Error de E/S.
- `ENOMEM`. Se agotó la memoria.
- `ENOSPC`. Se agotó el espacio en disco.
- `ESPIPE`. `fd` no designa un archivo regular, un dispositivo de bloques ni un directorio.

## Versiones

### sync_file_range2()

En algunas arquitecturas, como PowerPC y ARM, los argumentos de 64 bits deben alinearse en un par de registros adecuado. En ellas, la firma de `sync_file_range()` de la sinopsis obligaría a dejar un registro de relleno entre `fd` y `offset` (véase `syscall(2)`). Por eso definen otra llamada al sistema con los argumentos reordenados.

```
int sync_file_range2(int fd, unsigned int flags,
                     off_t offset, off_t nbytes);
```

En todo lo demás, su comportamiento es idéntico al de `sync_file_range()`.

## Estándares

Linux.

## Historia

Linux 2.6.17.

### sync_file_range2()

Esta firma apareció por primera vez en ARM en Linux 2.6.20 con el nombre `arm_sync_file_range()`. Cambió de nombre en Linux 2.6.22, cuando se incorporó la llamada análoga para PowerPC. En las arquitecturas compatibles, glibc ofrece acceso transparente a `sync_file_range2()` bajo el nombre `sync_file_range()`.

## Notas

El código que toma la dirección de `sync_file_range` debe definir `_FILE_OFFSET_BITS` con el valor 64 si se pretende que sea portable a plataformas tradicionales x86 y ARM de 32 bits donde `off_t` tiene por defecto una anchura de 32 bits.

## Véase también

`fdatasync(2)`, `fsync(2)`, `msync(2)`, `sync(2)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->

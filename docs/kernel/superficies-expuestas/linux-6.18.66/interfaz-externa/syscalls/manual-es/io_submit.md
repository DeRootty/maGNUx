# io_submit(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/io_submit.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2003, Free Software Foundation, Inc.; Copyright, the authors of the Linux man-pages project. Licencia original: [GPL-1.0-or-later](licencias/GPL-1.0-or-later.txt)

Fuente exacta: `man/man2/io_submit.2`; SHA-256 `1e14723e10e65f721b7af58a6efa7dea446929cad7744dcf83a45cc4e78b7482`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 10; segmentos con conservación literal por fragmentos: 0.

## Nombre

`io_submit` - enviar bloques de I/O asincrónicos para el procesamiento

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <linux/aio_abi.h>
#include <sys/syscall.h>    /* Definition of SYS_* constants */
#include <unistd.h>
```

```
int syscall(SYS_io_submit, aio_context_t ctx_id,
            long n, struct iocb *iocbpp[n]);
```

## Descripción

`Note`: probablemente desea utilizar la función de envoltura `io_setup(3)` proporcionada por `libaio`; véase `VERSIONS`.

El sistema `io_submit()` llama a las colas `n` I/O a los bloques de solicitud para procesar en el contexto `AIO` `ctx_id`. El argumento `iocbpp` debe ser una matriz de bloques de control `n` `AIO`, que se enviará al contexto `ctx_id`.

La estructura `iocb` (I/O bloque de control) definida en `linux/aio_abi.h` define los parámetros que controlan la operación I/O.

```
#include <linux/aio_abi.h>
struct iocb {

    __u64   aio_data;

    __u32   PADDED(aio_key, aio_rw_flags);

    __u16   aio_lio_opcode;

    __s16   aio_reqprio;

    __u32   aio_fildes;

    __u64   aio_buf;

    __u64   aio_nbytes;

    __s64   aio_offset;

    __u64   aio_reserved2;

    __u32   aio_flags;

    __u32   aio_resfd;
};
```

Los campos de esta estructura son los siguientes:

`aio_data`

: Estos datos se copian en el campo `data` de la estructura `io_event` al finalizar la I/O (ver `io_getevents(2)`).

`aio_key`

: Este es un campo interno utilizado por el núcleo. No modifique este campo después de una llamada `io_submit()`.

`aio_rw_flags`

: Esto define los indicadores R/W pasadas con estructura. Los valores válidos son:

`RWF_APPEND` (desde Linux 4.16)

: Anexa los datos al final del archivo. Vea la descripción de el indicador del mismo nombre en `pwritev2(2)` así como la descripción de `O_APPEND` en `open(2)`. Se ignora el campo `aio_offset`. El offset del archivo no se cambia.

`RWF_DSYNC` (desde Linux 4.13)

: Escribe la operación completa según el requisito de la integridad de datos I/O sincronizada. Vea la descripción de el indicador del mismo nombre en `pwritev2(2)` así como la descripción de `O_DSYNC` en `open(2)`.

`RWF_HIPRI` (desde Linux 4.13)

: Solicitud de alta prioridad, votación si es posible

`RWF_NOWAIT` (desde Linux 4.14)

: No espere si el I/O bloqueará operaciones como asignaciones de bloques de archivos, el flujo de página sucio, las bloqueos de mutex o un dispositivo de bloqueo congestionado dentro del núcleo. Si se cumplen alguna de estas condiciones, el bloque de control se devuelve inmediatamente con un valor de retorno de `-EAGAIN` en el campo `res` de la estructura `io_event` (ver `io_getevents(2)`).

`RWF_SYNC` (desde Linux 4.13)

: Escribe la operación completa según el requisito de la integridad de archivo I/O sincronizada. Vea la descripción de el indicador del mismo nombre en `pwritev2(2)` así como la descripción de `O_SYNC` en `open(2)`.

`RWF_NOAPPEND` (desde Linux 6.9)

: No hon `O_APPEND` `open(2)` flag. Ver la descripción de `RWF_NOAPPEND` en `pwritev2(2)`.

`RWF_ATOMIC` (desde Linux 6.11)

: Escribe un bloque de datos de tal manera que un escrito nunca se desgarra de la falla de energía o similar. Ver la descripción de `RWF_ATOMIC` en `pwritev2(2)`. Para uso con `IOCB_CMD_PWRITEV`, el límite de vectores superior es `stx_atomic_write_segments_max.` Ver `STATX_WRITE_ATOMIC` y `stx_atomic_write_segments_max` descripción en `statx(2)`.

`aio_lio_opcode`

: Esto define el tipo de I/O a ser realizado por la estructura `iocb`. Los valores válidos se definen por el enum definido en `linux/aio_abi.h`:

:

```
enum {

    IOCB_CMD_PREAD = 0,

    IOCB_CMD_PWRITE = 1,

    IOCB_CMD_FSYNC = 2,

    IOCB_CMD_FDSYNC = 3,

    IOCB_CMD_POLL = 5,

    IOCB_CMD_NOOP = 6,

    IOCB_CMD_PREADV = 7,

    IOCB_CMD_PWRITEV = 8,
};
    
```

`aio_reqprio`

: Esto define la prioridad de las solicitudes.

`aio_fildes`

: El descriptor de archivos en el que se realizará la operación I/O.

`aio_buf`

: Este es el búfer utilizado para transferir datos para una operación de lectura o escritura.

`aio_nbytes`

: Este es el tamaño del búfer apuntado por `aio_buf`.

`aio_offset`

: Este es el desplazamiento del archivo en el que se realizará la operación I/O.

`aio_flags`

: Este es el conjunto de indicadores asociadas con la estructura `iocb`. Los valores válidos son:

`IOCB_FLAG_RESFD`

: El control I/O asincrónico debe indicar el descriptor de archivo mencionado en `aio_resfd` al finalizar.

`IOCB_FLAG_IOPRIO` (desde Linux 4.18)

: Interpretar el campo `aio_reqprio` como `IOPRIO_VALUE` definido por `linux/ioprio.h`.

`aio_resfd`

: El descriptor de archivo para indicar en caso de terminación I/O asincrónica.

## Valor de retorno

En caso de éxito, `io_submit()` devuelve el número de `iocb`s enviados (que puede ser inferior a `n`, o 0 si `n` es cero).

En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

## Errores

`EAGAIN`

: Hay recursos insuficientes para colar cualquier `iocb`s.

`EBADF`

: El descriptor de archivo especificado en el primer `iocb` es inválido.

`EFAULT`

: Una de las estructuras de datos apunta a datos inválidos.

`EINVAL`

: El contexto `AIO` especificado por `ctx_id` es inválido.

`EINVAL`

: `n` es menos que 0.

`EINVAL`

: La `iocb` a ``iocbpp[0]* no es debidamente inicializada.

`EINVAL`

: La operación especificada es inválida para el descriptor de archivos en la `iocb`.

`EINVAL`

: El valor en el campo `aio_reqprio` es inválido.

`ENOSYS`

: `io_submit()` no se implementa en esta arquitectura.

`EPERM`

: El campo `aio_reqprio` se establece con la clase `IOPRIO_CLASS_RT`, pero el contexto de presentación no tiene la capacidad `CAP_SYS_ADMIN`.

## Versiones

[*libaio*](https://pagure.io/libaio) proporciona una función de envoltura con el mismo nombre, pero diferente prototipo y valor de retorno. Probablemente desea utilizar ese envoltorio.

## Estándares

Linux.

## Historia

Linux 2.5.

## Véase también

`io_cancel(2)`, `io_destroy(2)`, `io_getevents(2)`, `io_setup(2)`, `io_submit(3)`, `aio(7)`

# io_submit(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/io_submit.2) · [Fuentes](../fuentes-man-pages.md)

**Cotejo directo por el asistente el 20-12-2026.** Traducción automática inicial del 17-12-2026. [Informe del lote](auditoria-semantica/cotejo-directo-060.md). Quedan pendientes la revisión humana y la validación en Linux 6.18.66. Pueden persistir errores. Para decisiones de autorización o ABI debe consultarse el original.

Autoría: Copyright 2003, Free Software Foundation, Inc.; Copyright, the authors of the Linux man-pages project. Licencia original: [GPL-1.0-or-later](licencias/GPL-1.0-or-later.txt)

Fuente exacta: `man/man2/io_submit.2`; SHA-256 `1e14723e10e65f721b7af58a6efa7dea446929cad7744dcf83a45cc4e78b7482`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 10; segmentos con conservación literal por fragmentos: 0.

## Nombre

`io_submit` - enviar bloques de solicitudes de E/S asíncrona para su procesamiento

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

**Nota de la revisión.** La nota inicial del original recomienda la función `io_setup(3)` de `libaio` y remite al apartado «Versiones». Ese apartado describe la función homónima de la llamada que se documenta aquí, `io_submit(3)`, también citada en «Véase también».

La llamada al sistema `io_submit()` pone en cola `n` bloques de solicitud de entrada y salida (E/S) para que se procesen en el contexto de E/S asíncrona (AIO) identificado por `ctx_id`. El argumento `iocbpp` apunta a un vector de `n` punteros a los bloques de control que se envían a ese contexto.

La estructura `iocb` (bloque de control de E/S), definida en `linux/aio_abi.h`, contiene los parámetros de la operación.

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

Los campos de esta estructura se interpretan del modo siguiente.

`aio_data`

: Cuando termina la operación de E/S, estos datos se copian en el campo `data` de la estructura `io_event` (véase `io_getevents(2)`).

`aio_key`

: Campo de uso interno del núcleo. No debe modificarse después de llamar a `io_submit()`.

`aio_rw_flags`

: Contiene los indicadores de lectura y escritura que se pasan en la estructura. Los valores válidos se describen a continuación.

`RWF_APPEND` (desde Linux 4.16)

: Añade los datos al final del archivo. Se ignora `aio_offset` y la posición actual del archivo permanece intacta. Véanse el indicador del mismo nombre en `pwritev2(2)` y `O_APPEND` en `open(2)`.

`RWF_DSYNC` (desde Linux 4.13)

: La escritura se considera completa cuando cumple los requisitos de integridad de los datos de la E/S sincronizada. Véanse el indicador del mismo nombre en `pwritev2(2)` y `O_DSYNC` en `open(2)`.

`RWF_HIPRI` (desde Linux 4.13)

: Solicita una operación de alta prioridad y utiliza sondeo cuando es posible.

`RWF_NOWAIT` (desde Linux 4.14)

: Evita la espera si la E/S tendría que bloquearse, por ejemplo, para asignar bloques al archivo, escribir páginas modificadas en disco, adquirir un mutex o esperar a que se descongestione un dispositivo de bloques en el núcleo. En esos casos, el bloque de control se devuelve de inmediato y el campo `res` de la estructura `io_event` contiene `-EAGAIN` (véase `io_getevents(2)`).

`RWF_SYNC` (desde Linux 4.13)

: La escritura se considera completa cuando cumple los requisitos de integridad del archivo de la E/S sincronizada. Véanse el indicador del mismo nombre en `pwritev2(2)` y `O_SYNC` en `open(2)`.

`RWF_NOAPPEND` (desde Linux 6.9)

: Omite el efecto del indicador `O_APPEND` de `open(2)` para esta operación. Véase `RWF_NOAPPEND` en `pwritev2(2)`.

`RWF_ATOMIC` (desde Linux 6.11)

: Escribe un bloque de datos de modo que un corte de alimentación o un fallo similar no deje el bloque parcialmente actualizado. Véase `RWF_ATOMIC` en `pwritev2(2)`. Con `IOCB_CMD_PWRITEV`, el número máximo de segmentos del vector viene dado por `stx_atomic_write_segments_max`. Véanse `STATX_WRITE_ATOMIC` y `stx_atomic_write_segments_max` en `statx(2)`.

`aio_lio_opcode`

: Indica el tipo de operación de E/S que solicita el bloque `iocb`. La siguiente enumeración de `linux/aio_abi.h` define los valores válidos.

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

: Prioridad de la solicitud.

`aio_fildes`

: Descriptor de archivo sobre el que se realizará la operación de E/S.

`aio_buf`

: Dirección del búfer utilizado para transferir los datos en una lectura o escritura.

`aio_nbytes`

: Tamaño del búfer al que apunta `aio_buf`.

`aio_offset`

: Desplazamiento dentro del archivo en el que se realizará la operación de E/S.

`aio_flags`

: Conjunto de indicadores asociados a la estructura `iocb`. Se admiten los dos valores siguientes.

`IOCB_FLAG_RESFD`

: Al finalizar la operación de E/S asíncrona, se debe enviar una notificación al descriptor de archivo indicado en `aio_resfd`.

`IOCB_FLAG_IOPRIO` (desde Linux 4.18)

: Interpreta el campo `aio_reqprio` como un valor `IOPRIO_VALUE` según la definición de `linux/ioprio.h`.

`aio_resfd`

: Descriptor de archivo al que se notificará la finalización de la operación de E/S asíncrona.

## Valor de retorno

En caso de éxito, `io_submit()` devuelve el número de bloques `iocb` enviados. La cifra puede ser inferior a `n`. Si `n` vale cero, devuelve cero.

En caso de error, devuelve `-1` y establece `errno` para indicar la causa.

## Errores

`EAGAIN`

: No hay recursos suficientes para poner en cola ni un solo bloque `iocb`.

`EBADF`

: El descriptor de archivo especificado en el primer bloque `iocb` no es válido.

`EFAULT`

: Una de las estructuras de datos apunta a datos no válidos.

`EINVAL`

: El contexto AIO identificado por `ctx_id` no es válido.

`EINVAL`

: `n` es menor que cero.

`EINVAL`

: El bloque de control `*iocbpp[0]` no está correctamente inicializado.

`EINVAL`

: La operación especificada no es válida para el descriptor de archivo indicado en el bloque `iocb`.

`EINVAL`

: El valor del campo `aio_reqprio` no es válido.

`ENOSYS`

: Esta arquitectura carece de una implementación de `io_submit()`.

`EPERM`

: El campo `aio_reqprio` especifica la clase `IOPRIO_CLASS_RT`, pero el contexto desde el que se envía la solicitud carece de la capacidad `CAP_SYS_ADMIN`.

## Versiones

La biblioteca [libaio](https://pagure.io/libaio) proporciona una función del mismo nombre con un prototipo y un valor de retorno diferentes. El manual recomienda utilizar esa función de biblioteca.

## Estándares

Linux.

## Historia

Linux 2.5.

## Véase también

`io_cancel(2)`, `io_destroy(2)`, `io_getevents(2)`, `io_setup(2)`, `io_submit(3)`, `aio(7)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->

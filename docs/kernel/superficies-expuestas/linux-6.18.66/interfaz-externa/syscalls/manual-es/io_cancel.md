# io_cancel(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/io_cancel.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2003, Free Software Foundation, Inc.; Copyright, the authors of the Linux man-pages project. Licencia original: [GPL-1.0-or-later](licencias/GPL-1.0-or-later.txt)

Fuente exacta: `man/man2/io_cancel.2`; SHA-256 `3e86e4c3f7e648666f461e734ad7b3bc2fa35dc6d2d1f046b9779e0a64595c80`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 10; segmentos con conservación literal por fragmentos: 0.

## Nombre

`io_cancel` - cancelar una operación de I/O asombrosa

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <linux/aio_abi.h>    /* Definition of needed types */
#include <sys/syscall.h>      /* Definition of SYS_* constants */
#include <unistd.h>
```

```
int syscall(SYS_io_cancel, aio_context_t ctx_id, struct iocb *iocb,
            struct io_event *result);
```

## Descripción

`Note`: probablemente desea utilizar la función de envoltura `io_getevents(3)` proporcionada por `libaio`; véase `VERSIONS`.

La llamada al sistema `io_cancel()` intenta cancelar una operación de I/O asincrónica previamente presentada con `io_submit(2)`. El argumento `iocb` describe la operación a cancelar y el argumento `ctx_id` es el contexto `AIO` al que se presentó la operación. Si la operación se cancela con éxito, el evento será copiado en la memoria señalada por `result` sin ser colocado en la cola de terminación.

## Valor de retorno

En caso de éxito, `io_cancel()` devuelve 0. En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

## Errores

`EAGAIN`

: El `iocb` especificado no fue cancelado.

`EFAULT`

: Una de las estructuras de datos apunta a datos inválidos.

`EINVAL`

: El contexto `AIO` especificado por `ctx_id` es inválido.

`ENOSYS`

: `io_cancel()` no se implementa en esta arquitectura.

## Versiones

[*libaio*](https://pagure.io/libaio) proporciona una función de envoltura con el mismo nombre, pero diferente prototipo y valor de retorno. Probablemente desea utilizar ese envoltorio.

## Estándares

Linux.

## Historia

Linux 2.5.

## Véase también

`io_destroy(2)`, `io_getevents(2)`, `io_setup(2)`, `io_submit(2)`, `io_cancel(3)`, `aio(7)`

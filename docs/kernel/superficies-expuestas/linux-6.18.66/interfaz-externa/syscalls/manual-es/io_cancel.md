# io_cancel(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/io_cancel.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2003, Free Software Foundation, Inc.; Copyright, the authors of the Linux man-pages project. Licencia original: [GPL-1.0-or-later](licencias/GPL-1.0-or-later.txt)

Fuente exacta: `man/man2/io_cancel.2`; SHA-256 `3e86e4c3f7e648666f461e734ad7b3bc2fa35dc6d2d1f046b9779e0a64595c80`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 10; segmentos con conservación literal por fragmentos: 0.

## Nombre

`io_cancel` - cancelar una operación de E/S asíncrona pendiente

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

Nota: probablemente desee utilizar la función envoltorio `io_getevents(3)` proporcionada por `libaio`; véase Versiones.

**Nota de cotejo:** se conserva la referencia a `io_getevents(3)` que aparece en el original; la sección Véase también remite asimismo a `io_cancel(3)`. No deben confundirse ambas operaciones.

La llamada al sistema `io_cancel()` intenta cancelar una operación de E/S asíncrona previamente enviada mediante `io_submit(2)`. `iocb` describe la operación que se desea cancelar y `ctx_id` es el contexto AIO al que se envió. Si se cancela correctamente, el evento se copia a la memoria apuntada por `result` sin introducirse en la cola de finalización.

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

[*libaio*](https://pagure.io/libaio) proporciona una función envoltorio del mismo nombre, pero con un prototipo y un valor de retorno distintos. Probablemente prefiera utilizar esa función.

## Estándares

Linux.

## Historia

Linux 2.5.

## Véase también

`io_destroy(2)`, `io_getevents(2)`, `io_setup(2)`, `io_submit(2)`, `io_cancel(3)`, `aio(7)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->

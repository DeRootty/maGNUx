# io_destroy(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/io_destroy.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2003, Free Software Foundation, Inc.; Copyright, the authors of the Linux man-pages project. Licencia original: [GPL-1.0-or-later](licencias/GPL-1.0-or-later.txt)

Fuente exacta: `man/man2/io_destroy.2`; SHA-256 `790071fbdd3b0f79f9176782668ab7ef1c5ff9549361f283370ae6142c7f98e8`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 10; segmentos con conservación literal por fragmentos: 0.

## Nombre

`io_destroy` - destruir un contexto de I/O asincrónico

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <linux/aio_abi.h>    /* Definition of aio_context_t */
#include <sys/syscall.h>      /* Definition of SYS_* constants */
#include <unistd.h>
```

```
int syscall(SYS_io_destroy, aio_context_t ctx_id);
```

## Descripción

`Note`: probablemente desea utilizar la función de envoltura `io_destroy(3)` proporcionada por `libaio`; véase `VERSIONS`.

La llamada al sistema `io_destroy()` intentará cancelar todas las operaciones asombrosas de I/O contra `ctx_id`, bloqueará la terminación de todas las operaciones que no puedan ser canceladas, y destruirá la `ctx_id`.

## Valor de retorno

En caso de éxito, `io_destroy()` devuelve 0. En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

## Errores

`EFAULT`

: `ctx_id` no era una dirección válida.

`EINVAL`

: El contexto `AIO` especificado por `ctx_id` es inválido.

`ENOSYS`

: `io_destroy()` no se implementa en esta arquitectura.

## Versiones

[*libaio*](https://pagure.io/libaio) proporciona una función de envoltura con el mismo nombre, pero diferente prototipo y valor de retorno. Probablemente desea utilizar ese envoltorio.

## Estándares

Linux.

## Historia

Linux 2.5.

## Véase también

`io_cancel(2)`, `io_getevents(2)`, `io_setup(2)`, `io_submit(2)`, `io_destroy(3)`, `aio(7)`

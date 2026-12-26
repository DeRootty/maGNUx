# io_setup(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/io_setup.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2003, Free Software Foundation, Inc.; Copyright, the authors of the Linux man-pages project. Licencia original: [GPL-1.0-or-later](licencias/GPL-1.0-or-later.txt)

Fuente exacta: `man/man2/io_setup.2`; SHA-256 `506ab8e5de0814f310c93e4a2772259455503c1c1340423d3152b91380153302`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 10; segmentos con conservación literal por fragmentos: 0.

## Nombre

`io_setup` - crear un contexto de E/S asíncrona

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <linux/aio_abi.h>
#include <sys/syscall.h>    /* Definition of SYS_* constants */
#include <unistd.h>
```

```
long syscall(SYS_io_setup, unsigned int n, aio_context_t *ctx_idp);
```

## Descripción

Nota: probablemente desee utilizar la función envoltorio `io_setup(3)` que proporciona `libaio`; véase Versiones.

La llamada al sistema `io_setup()` crea un contexto de E/S asíncrona adecuado para procesar `n` operaciones simultáneamente. `ctx_idp` no debe apuntar a un contexto AIO ya existente y el valor `*ctx_idp` debe inicializarse a 0 antes de la llamada. Si se crea correctamente el contexto AIO, se almacena el identificador resultante en `*ctx_idp`.

## Valor de retorno

En caso de éxito, `io_setup()` devuelve 0. En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

## Errores

`EAGAIN`

: El `n` especificado supera el límite de los eventos disponibles, según se define en `/proc/sys/fs/aio-max-nr` (ver `proc_sys_fs(5)`).

`EFAULT`

: Se ha pasado un puntero no válido en `ctx_idp`.

`EINVAL`

: `*ctx_idp` no se ha inicializado a 0.

`EINVAL`

: El `n` especificado supera los límites internos. `n` debe ser mayor que 0.

`ENOMEM`

: No hay suficientes recursos del kernel disponibles.

`ENOSYS`

: `io_setup()` no se implementa en esta arquitectura.

## Versiones

[*libaio*](https://pagure.io/libaio) proporciona una función envoltorio del mismo nombre, pero con un prototipo y valor de retorno distintos. Probablemente prefiera utilizarla.

## Estándares

Linux.

## Historia

Linux 2.5.

## Véase también

`io_cancel(2)`, `io_destroy(2)`, `io_getevents(2)`, `io_submit(2)`, `io_setup(3)`, `aio(7)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->

# io_getevents(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/io_getevents.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2003, Free Software Foundation, Inc.; Copyright, the authors of the Linux man-pages project. Licencia original: [GPL-1.0-or-later](licencias/GPL-1.0-or-later.txt)

Fuente exacta: `man/man2/io_getevents.2`; SHA-256 `79ec8a192108e694469e839936e4c0a29b6c980b2a95b946d41bb2852f833981`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 10; segmentos con conservación literal por fragmentos: 0.

## Nombre

`io_getevents` - leer eventos de E/S asíncrona de la cola de finalización

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <linux/aio_abi.h>    /* Definition of *io_* types */
#include <sys/syscall.h>      /* Definition of SYS_* constants */
#include <unistd.h>
```

```
int syscall(SYS_io_getevents, aio_context_t ctx_id,
            long min_nr, long nr, struct io_event *events,
            struct timespec *timeout);
```

## Descripción

Nota: probablemente convenga utilizar la función envoltorio `io_getevents(3)` proporcionada por `libaio`; véase Versiones.

La llamada al sistema `io_getevents()` intenta leer al menos `min_nr` y hasta `nr` eventos de la cola de finalización del contexto `AIO` especificado por `ctx_id`.

El argumento `timeout` especifica la cantidad de tiempo para esperar a los eventos, y se especifica como un plazo relativo en una estructura `timespec(3)`.

El tiempo indicado se redondea hacia arriba a la granularidad del reloj del sistema; se garantiza que no vencerá antes del plazo.

Especificar `timeout` como `NULL` significa bloquear indefinidamente hasta que se hayan obtenido al menos `min_nr` eventos.

## Valor de retorno

En caso de éxito, `io_getevents()` devuelve el número de eventos leídos. Puede ser 0, o un número menor que `min_nr`, si venció el plazo `timeout`. También puede ser distinto de cero pero inferior a `min_nr` si la llamada fue interrumpida por un manejador de señales.

En caso de error se devuelve -1 y se establece `errno` para indicar el error.

## Errores

`EFAULT`

: `events` o `timeout` es un puntero no válido.

`EINTR`

: Interrumpido por un manejador de señales; véase `signal(7)`.

`EINVAL`

: `ctx_id` es inválido.

`EINVAL`

: `min_nr` está fuera de rango o `nr` está fuera de rango.

`ENOSYS`

: `io_getevents()` no se implementa en esta arquitectura.

## Versiones

[*libaio*](https://pagure.io/libaio) proporciona una función envoltorio del mismo nombre, pero con un prototipo y valor de retorno diferentes. Probablemente convenga usarla.

## Estándares

Linux.

## Historia

Linux 2.5.

## Véase también

`io_cancel(2)`, `io_destroy(2)`, `io_setup(2)`, `io_submit(2)`, `io_getevents(3)`, `timespec(3)`, `aio(7)`, `time(7)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->

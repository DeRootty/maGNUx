# timer_settime(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/timer_settime.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/timer_settime.2`; SHA-256 `bcd1f82b46853da643136d88725fe6227b86abf1bb810df84ccc751d3f2c35e8`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 10; segmentos con conservación literal por fragmentos: 1.

## Nombre

`timer_settime, timer_gettime` - activar, desactivar y obtener el estado de un temporizador POSIX por proceso

## Biblioteca

Biblioteca en tiempo real (`librt`, `-lrt`)

## Sinopsis

```
#include <time.h>
```

```
int timer_gettime(timer_t timerid, struct itimerspec *curr_value);
int timer_settime(timer_t timerid, int flags,
                  const struct itimerspec *restrict new_value,
                  struct itimerspec *_Nullable restrict old_value);
```

Requisitos de macros de prueba de características para glibc (véase `feature_test_macros(7)`):

`timer_settime()`, `timer_gettime()`:

```


    _POSIX_C_SOURCE >= 199309L
```

## Descripción

`timer_settime()` activa (arma) o desactiva (desarma) el temporizador identificado por `timerid`. El argumento `new_value` apunta a una estructura `itimerspec` que especifica el nuevo valor inicial y el nuevo intervalo para el temporizador. La estructura `itimerspec` se describe en `itimerspec(3type)`.

Cada una de las subestructuras de la estructura `itimerspec` es una estructura `timespec(3)` que permite especificar un valor de tiempo en segundos y nanosegundos. Estos valores de tiempo se miden según el reloj que se especificó cuando el temporizador fue creado por `timer_create(2)`.

Si `new_value->it_value` especifica un valor distinto de cero (al menos uno de sus subcampos no es cero), `timer_settime()` activa (inicia) el temporizador, fijando su vencimiento inicial en el tiempo indicado. Si el temporizador ya estaba armado, se sustituyen los ajustes anteriores. Si el valor es cero (ambos subcampos cero), se desactiva el temporizador.

El campo `new_value->it_interval` especifica el período del temporizador, en segundos y nanosegundos. Si este campo es no cero, entonces cada vez que un temporizador armado expira, el temporizador se recarga del valor especificado en `new_value->it_interval`. Si `new_value->it_interval` especifica un valor cero, entonces el temporizador expira una vez, en el tiempo especificado por `it_value`.

Por defecto, el tiempo de caducidad inicial especificado en `new_value->it_value` se interpreta en relación con el tiempo actual en el reloj del temporizador al momento de la llamada. Esto se puede modificar especificando `TIMER_ABSTIME` en `flags`, en cuyo caso `new_value->it_value` se interpreta como un valor absoluto medido en el reloj del temporizador; es decir, el temporizador expirará cuando el valor del reloj alcance el valor especificado por `new_value->it_value`. Si el tiempo absoluto especificado ya ha pasado, entonces el temporizador expira inmediatamente, y el recuento de vencimientos excedentes (overruns) (ver `timer_getoverrun(2)`) se establecerá correctamente.

Si el valor del reloj `CLOCK_REALTIME` se ajusta mientras un temporizador absoluto basado en ese reloj está armado, entonces la expiración del temporizador será ajustado adecuadamente. Los ajustes al reloj `CLOCK_REALTIME` no tienen efecto en los temporizadores relativos basados en ese reloj.

Si `old_value` no es `NULL`, entonces apunta a un búfer que se utiliza para devolver el intervalo anterior del temporizador (en `old_value->it_interval`) y el tiempo que faltaba hasta el siguiente vencimiento que tenía programado el temporizador (en `old_value->it_value`).

`timer_gettime()` devuelve el tiempo hasta la siguiente expiración, y el intervalo, para el temporizador especificado por `timerid`, en el búfer apuntado por `curr_value`. El tiempo restante hasta el próximo vencimiento se devuelve en `curr_value->it_value`; siempre es un valor relativo, con independencia de que se utilizara `TIMER_ABSTIME` al activar el temporizador. Si el valor de retorno en `curr_value->it_value` es cero, entonces el temporizador está actualmente desarmado. El intervalo de tiempo se devuelve en `curr_value->it_interval`. Si el valor de retorno en `curr_value->it_interval` es cero, entonces este es un temporizador de un solo vencimiento (one-shot).

## Valor de retorno

En caso de éxito, `timer_settime()` y `timer_gettime()` devuelven 0. En caso de error se devuelve -1 y se establece `errno` para indicar el error.

## Errores

Estas funciones pueden fallar con los siguientes errores:

`EFAULT`

: `new_value`, `old_value`, o `curr_value` no es un puntero válido.

`EINVAL`

: `timerid` es inválido.

`timer_settime()` puede fallar con los siguientes errores:

`EINVAL`

: `new_value.it_value` es negativo; o `new_value.it_value.tv_nsec` es negativo o superior a 999 999 999.

## Estándares

`POSIX.1`-2024.

## Historia

Linux 2.6. `POSIX.1`-2001.

## Ejemplos

Vea `timer_create(2)`.

## Véase también

`timer_create(2)`, `timer_getoverrun(2)`, `timespec(3)`, `time(7)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->

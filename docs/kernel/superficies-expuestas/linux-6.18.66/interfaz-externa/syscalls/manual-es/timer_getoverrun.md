# timer_getoverrun(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/timer_getoverrun.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/timer_getoverrun.2`; SHA-256 `0a5273dbd36a4963e970b830aad2ad44fb39d1dc59187282eeec9eb6815df238`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 12; segmentos con conservación literal por fragmentos: 1.

## Nombre

`timer_getoverrun` - obtener el recuento de vencimientos adicionales de un temporizador POSIX por proceso

## Biblioteca

Biblioteca en tiempo real (`librt`, `-lrt`)

## Sinopsis

```
#include <time.h>
```

```
int timer_getoverrun(timer_t timerid);
```

Requisitos de macros de prueba de características para glibc (ver `feature_test_macros(7)`):

`timer_getoverrun()`:

```


    _POSIX_C_SOURCE >= 199309L
```

## Descripción

`timer_getoverrun()` devuelve el recuento de vencimientos adicionales (overrun count) del temporizador al que hace referencia `timerid`. Una aplicación puede utilizarlo para calcular con precisión cuántos vencimientos del temporizador se habrían producido en un intervalo de tiempo determinado. Pueden producirse vencimientos adicionales tanto al recibir notificaciones mediante señales (`SIGEV_SIGNAL`) como mediante hilos (`SIGEV_THREAD`).

Cuando las notificaciones de vencimiento se entregan por medio de una señal, pueden producirse vencimientos adicionales (overruns) del siguiente modo. Independientemente de si se utiliza una señal de tiempo real para las notificaciones, el sistema encola como máximo una señal por temporizador. (Es el comportamiento especificado por `POSIX.1`. La alternativa, encolar una señal por cada vencimiento, podría desbordar fácilmente los límites permitidos de señales encoladas.) Por retrasos de planificación o porque la señal puede estar bloqueada temporalmente, puede transcurrir tiempo entre la generación de la señal de notificación y su entrega (p. ej., capturada por un manejador) o aceptación (p. ej., con `sigwaitinfo(2)`). En ese intervalo pueden producirse más vencimientos. El recuento de vencimientos adicionales es el número de vencimientos del temporizador ocurridos entre la generación de la señal y su entrega o aceptación.

También pueden producirse vencimientos adicionales cuando las notificaciones se entregan invocando un hilo: puede haber un retraso arbitrario entre un vencimiento del temporizador y la invocación del hilo de notificación, durante el cual se produzcan más vencimientos.

## Valor de retorno

En caso de éxito, `timer_getoverrun()` devuelve el recuento de vencimientos adicionales del temporizador indicado; puede ser 0 si no se ha producido ninguno. Al fallar, -1 es devuelto, y `errno` se establece para indicar el error.

## Errores

`EINVAL`

: `timerid` no es un ID de temporizador válido.

## Versiones

Cuando las notificaciones de temporizador se entregan a través de señales (`SIGEV_SIGNAL`), en Linux también es posible obtener el recuento de vencimientos adicionales mediante el campo `si_overrun` de la estructura `siginfo_t` (ver `sigaction(2)`). Esto permite que una aplicación evite el coste de realizar una llamada al sistema para obtener ese recuento, pero es una extensión no portable de POSIX.1.

POSIX.1 solo trata los vencimientos adicionales en el contexto de las notificaciones de temporizador mediante señales.

## Estándares

`POSIX.1`-2024.

## Historia

Linux 2.6. `POSIX.1`-2001.

## Fallos

POSIX.1 especifica que si el recuento de vencimientos adicionales es igual o superior al máximo definido por la implementación, `DELAYTIMER_MAX`, `timer_getoverrun()` debe devolver `DELAYTIMER_MAX`. Sin embargo, antes de Linux 4.19, si el recuento superaba el entero máximo representable, el contador daba la vuelta y volvía a valores bajos. Desde Linux 4.19, en ese caso devuelve `DELAYTIMER_MAX` (definido como `INT_MAX` en `<limits.h>`) y el recuento se reinicia a 0.

## Ejemplos

Vea `timer_create(2)`.

## Véase también

`clock_gettime(2)`, `sigaction(2)`, `signalfd(2)`, `sigwaitinfo(2)`, `timer_create(2)`, `timer_delete(2)`, `timer_settime(2)`, `signal(7)`, `time(7)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->

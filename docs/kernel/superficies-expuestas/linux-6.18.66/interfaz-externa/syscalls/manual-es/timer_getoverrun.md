# timer_getoverrun(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/timer_getoverrun.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/timer_getoverrun.2`; SHA-256 `0a5273dbd36a4963e970b830aad2ad44fb39d1dc59187282eeec9eb6815df238`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 12; segmentos con conservación literal por fragmentos: 1.

## Nombre

`timer_getoverrun` - conseguir el recuento de sobrecosto para un temporizador `POSIX` por proceso

## Biblioteca

Biblioteca en tiempo real (`librt`, `-lrt`)

## Sinopsis

```
#include <time.h>
```

```
int timer_getoverrun(timer_t timerid);
```

Requisitos para el análisis de imágenes para el macro (ver `feature_test_macros(7)`):

`timer_getoverrun()`:

```


    _POSIX_C_SOURCE >= 199309L
```

## Descripción

`timer_getoverrun()` devuelve el "conteo de sobrecostos" para el temporizador a que se refiere `timerid`. Una aplicación puede utilizar el recuento de sobrecostos para calcular con precisión el número de vencimientos de temporizador que habrían ocurrido a lo largo de un intervalo de tiempo determinado. Los sobrecostos de temporizador pueden ocurrir tanto cuando reciben notificaciones de vencimiento a través de señales (`SIGEV_SIGNAL`) como mediante hilos (`SIGEV_THREAD`).

Cuando las notificaciones de vencimiento se entregan por medio de una señal, pueden producirse vencimientos adicionales (overruns) del siguiente modo. Independientemente de si se utiliza una señal de tiempo real para las notificaciones, el sistema encola como máximo una señal por temporizador. (Es el comportamiento especificado por `POSIX.1`. La alternativa, encolar una señal por cada vencimiento, podría desbordar fácilmente los límites permitidos de señales encoladas.) Por retrasos de planificación o porque la señal puede estar bloqueada temporalmente, puede transcurrir tiempo entre la generación de la señal de notificación y su entrega (p. ej., capturada por un manejador) o aceptación (p. ej., con `sigwaitinfo(2)`). En ese intervalo pueden producirse más vencimientos. El recuento de vencimientos adicionales es el número de vencimientos del temporizador ocurridos entre la generación de la señal y su entrega o aceptación.

También pueden producirse sobrecostos de temporizador cuando se envían notificaciones de caducidad mediante invocación de un hilo, ya que puede haber un retraso arbitrario entre la expiración del temporizador y la invocación del hilo de notificación, y en ese intervalo de demora pueden ocurrir caducidad adicionales del temporizador.

## Valor de retorno

En caso de éxito, `timer_getoverrun()` devuelve el recuento de sobrecostos del temporizador especificado; este recuento puede ser 0 si no se han producido sobrecostos. Al fallar, -1 es devuelto, y `errno` se establece para indicar el error.

## Errores

`EINVAL`

: `timerid` no es un ID de temporizador válido.

## Versiones

Cuando las notificaciones de temporizador se entregan a través de señales (`SIGEV_SIGNAL`), en Linux también es posible obtener el recuento de sobrecostos a través del campo `si_overrun` de la estructura `siginfo_t` (ver `sigaction(2)`). Esto permite una aplicación para evitar la sobrecarga de hacer una llamada al sistema para obtener el recuento de sobrecostos, pero es una extensión noportable a `POSIX.1`.

`POSIX.1` discute timer sobrecosta sólo en el contexto de notificaciones de temporizador utilizando señales.

## Estándares

`POSIX.1`-2024.

## Historia

Linux 2.6. `POSIX.1`-2001.

## Fallos

`POSIX.1` especifica que si el recuento de sobrecosto de temporizador es igual o superior a un máximo definido en la implementación, `DELAYTIMER_MAX`, entonces `timer_getoverrun()` debe volver `DELAYTIMER_MAX`. Sin embargo, antes de Linux 4.19, si el valor de sobrecosto de temporizador supera el entero máximo representable, los ciclos de contrarretro, comenzando una vez más de valores bajos. Desde Linux 4.19, `timer_getoverrun()` devuelve `DELAYTIMER_MAX` (definido como `INT_MAX` en `<limits.h>`) en este caso (y el valor de sobrecosto se reinicia a 0).

## Ejemplos

Vea `timer_create(2)`.

## Véase también

`clock_gettime(2)`, `sigaction(2)`, `signalfd(2)`, `sigwaitinfo(2)`, `timer_create(2)`, `timer_delete(2)`, `timer_settime(2)`, `signal(7)`, `time(7)`

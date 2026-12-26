# alarm(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/alarm.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 1992, Drew Eckhardt <drew@cs.colorado.edu>; Copyright 1993, Ian Jackson <iwj10@cus.cam.ac.uk>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/alarm.2`; SHA-256 `10a4a7fe374a1c6fc94a9dedea79f5f59c328cc8c439b6f3ada454ab51ed6771`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 9; segmentos con conservación literal por fragmentos: 0.

## Nombre

`alarm` - programar una alarma para entregar una señal

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <unistd.h>
```

```
unsigned int alarm(unsigned int seconds);
```

## Descripción

`alarm()` programa la entrega de una señal `SIGALRM` al proceso invocante en `seconds` segundos.

Si `seconds` es cero, se cancela cualquier alarma pendiente.

En cualquier caso, se cancela toda alarma programada previamente mediante `alarm()`.

## Valor de retorno

`alarm()` devuelve el número de segundos que faltaban para la entrega de la alarma programada anteriormente, o cero si no había una alarma anterior.

## Estándares

`POSIX.1`-2024.

## Historia

4.3BSD, SVr4, `POSIX.1`-1988.

## Notas

`alarm()` y `setitimer(2)` comparten el mismo temporizador; las llamadas a una interfieren con el uso de la otra.

Las alarmas creadas por `alarm()` se conservan tras `execve(2)` y los procesos hijo creados mediante `fork(2)` no las heredan.

`sleep(3)` puede ser implementado usando `SIGALRM`; mezclar llamadas a `alarm()` y `sleep(3)` es una mala idea.

Como siempre, los retrasos de la planificación de procesos pueden demorar la ejecución del proceso durante un tiempo arbitrario.

## Véase también

`gettimeofday(2)`, `pause(2)`, `select(2)`, `setitimer(2)`, `sigaction(2)`, `signal(2)`, `timer_create(2)`, `timerfd_create(2)`, `sleep(3)`, `time(7)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->

# alarm(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/alarm.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 1992, Drew Eckhardt <drew@cs.colorado.edu>; Copyright 1993, Ian Jackson <iwj10@cus.cam.ac.uk>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/alarm.2`; SHA-256 `10a4a7fe374a1c6fc94a9dedea79f5f59c328cc8c439b6f3ada454ab51ed6771`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 9; segmentos con conservación literal por fragmentos: 0.

## Nombre

`alarm` - establecer un reloj de alarma para la entrega de una señal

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

`alarm()` organiza una señal `SIGALRM` para ser entregada al proceso invocante en `seconds` segundos.

Si `seconds` es cero, se cancela cualquier alarma pendiente.

En cualquier caso, cualquier set `alarm()` previamente es cancelado.

## Valor de retorno

`alarm()` devuelve el número de segundos que quedan hasta que se haya dado la alarma programada previamente, o cero si no hubiera alarma programada previamente.

## Estándares

`POSIX.1`-2024.

## Historia

4.3BSD, SVr4, `POSIX.1`-1988.

## Notas

`alarm()` y `setitimer(2)` compartir el mismo temporizador; las llamadas a uno interferirán con el uso del otro.

Los alarmas creados por `alarm()` se conservan a través de `execve(2)` y no son heredados por los niños creados a través de `fork(2)`.

`sleep(3)` puede ser implementado usando `SIGALRM`; mezclar llamadas a `alarm()` y `sleep(3)` es una mala idea.

Las demoras de programación pueden, como siempre, hacer que la ejecución del proceso se retrase por un tiempo arbitrario.

## Véase también

`gettimeofday(2)`, `pause(2)`, `select(2)`, `setitimer(2)`, `sigaction(2)`, `signal(2)`, `timer_create(2)`, `timerfd_create(2)`, `sleep(3)`, `time(7)`

# PR_SET_TIMERSLACK(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/PR_SET_TIMERSLACK.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2012-2015, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/PR_SET_TIMERSLACK.2const`; SHA-256 `1860f493fcfd5d719ddd9958e8d709c786a58f5b721719727f4588e1bf3f95b4`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 8; segmentos con conservación literal por fragmentos: 2.

## Nombre

`PR_SET_TIMERSLACK` - establecer el valor de tiempo de "current" para el hilo invocante

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <linux/prctl.h>  /* Definition of PR_* constants */
#include <sys/prctl.h>
```

```
int prctl(PR_SET_TIMERSLACK, unsigned long slack);
```

## Descripción

Cada hilo tiene asociados dos valores de tolerancia de temporizador (timer slack): uno predeterminado y otro actual. Esta operación fija el valor actual para el hilo invocante. `slack` es un valor de tipo `unsigned long` en el intervalo [`1L`, `ULONG_MAX`]. Si el valor en nanosegundos suministrado en `slack` es mayor que cero, se establece como valor actual. Si `slack` vale `0L`, el valor actual se restablece al valor predeterminado del hilo.

El kernel utiliza el valor actual de tolerancia de temporizador para agrupar los vencimientos de temporizadores cercanos entre sí del hilo invocante; como consecuencia, pueden vencer con un retraso de hasta el número especificado de nanosegundos (pero nunca antes de tiempo). Agrupar vencimientos puede reducir el consumo de energía del sistema al minimizar los despertares de CPU.

Los plazos afectados por timer slack son los fijados por `select(2)`, `pselect(2)`, `poll(2)`, `ppoll(2)`, `epoll_wait(2)`, `epoll_pwait(2)`, `clock_nanosleep(2)`, `nanosleep(2)`, y `futex(2)` (y por lo tanto la biblioteca funciona a través de futexes, `pthread_cond_timedwait(3)`, `pthread_mutex_timedlock(3)`, `pthread_rwlock_timedrdlock(3)`, `pthread_rwlock_timedwrlock(3)`, y `sem_timedwait(3)`).

Timer slack no se aplica a los hilos que están programados bajo una política de programación en tiempo real (véase `sched_setscheduler(2)`).

Cuando se crea un nuevo hilo, los dos valores de la correa de tiempo se hacen igual que el valor "currente" del hilo de creación. Posteriormente, un hilo puede ajustar su valor de la correa "currente" de temporizador a través de `PR_SET_TIMERSLACK`El valor "default" no puede cambiarse. `init(1)` (`PID` 1), el antepasado de todos los procesos, son 50,000 nanosegundos (nósegundos)50 microsegundos). El valor de la correa de tiempo es heredado por un niño creado a través de `fork(2)`, y se conserva a través de `execve(2)`.

## Valor de retorno

En caso de éxito, 0 es devuelto. En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

## Estándares

Linux.

## Historia

Linux 2.6.28.

## Véase también

`prctl(2)`, `PR_GET_TIMERSLACK(2const)`, `proc_pid_timerslack_ns(5)`

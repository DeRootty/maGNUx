# PR_SET_TIMERSLACK(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/PR_SET_TIMERSLACK.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2012-2015, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/PR_SET_TIMERSLACK.2const`; SHA-256 `1860f493fcfd5d719ddd9958e8d709c786a58f5b721719727f4588e1bf3f95b4`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 8; segmentos con conservación literal por fragmentos: 2.

## Nombre

`PR_SET_TIMERSLACK` - establecer el valor «actual» de holgura de los temporizadores del hilo llamante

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

Cada hilo tiene asociados dos valores de holgura de los temporizadores (timer slack): uno predeterminado y otro actual. Esta operación fija el valor actual para el hilo invocante. `slack` es un valor de tipo `unsigned long` en el intervalo [`1L`, `ULONG_MAX`]. Si el valor en nanosegundos suministrado en `slack` es mayor que cero, se establece como valor actual. Si `slack` vale `0L`, el valor actual se restablece al valor predeterminado del hilo.

El kernel utiliza el valor actual de holgura de los temporizadores para agrupar los vencimientos de temporizadores cercanos entre sí del hilo invocante; como consecuencia, pueden vencer con un retraso de hasta el número especificado de nanosegundos (pero nunca antes de tiempo). Agrupar vencimientos puede reducir el consumo de energía del sistema al minimizar los despertares de CPU.

Los vencimientos afectados por la holgura de los temporizadores son los establecidos mediante `select(2)`, `pselect(2)`, `poll(2)`, `ppoll(2)`, `epoll_wait(2)`, `epoll_pwait(2)`, `clock_nanosleep(2)`, `nanosleep(2)`, y `futex(2)` (y, por tanto, también los de las funciones de biblioteca implementadas mediante futexes, incluidas `pthread_cond_timedwait(3)`, `pthread_mutex_timedlock(3)`, `pthread_rwlock_timedrdlock(3)`, `pthread_rwlock_timedwrlock(3)`, y `sem_timedwait(3)`).

La holgura de los temporizadores no se aplica a los hilos planificados mediante una política de planificación en tiempo real (véase `sched_setscheduler(2)`).

Cuando se crea un nuevo hilo, sus dos valores de holgura de los temporizadores se igualan al valor «actual» del hilo que lo crea. A partir de entonces, un hilo puede ajustar su valor «actual» mediante `PR_SET_TIMERSLACK`. El valor «predeterminado» no puede modificarse. Los valores de holgura de los temporizadores de `init(1)` (`PID` 1), el antecesor de todos los procesos, son de 50 000 nanosegundos (50 microsegundos). El valor de holgura de los temporizadores se hereda en un hijo creado mediante `fork(2)` y se conserva a través de `execve(2)`.

## Valor de retorno

En caso de éxito se devuelve 0. En caso de error se devuelve -1 y se establece `errno` para indicar el error.

## Estándares

Linux.

## Historia

Linux 2.6.28.

## Véase también

`prctl(2)`, `PR_GET_TIMERSLACK(2const)`, `proc_pid_timerslack_ns(5)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->

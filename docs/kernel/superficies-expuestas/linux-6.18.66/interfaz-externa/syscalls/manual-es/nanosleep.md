# nanosleep(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/nanosleep.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 1996, Markus Kuhn <mkuhn@acm.org>; Copyright, the authors of the Linux man-pages project. Licencia original: [GPL-2.0-or-later](licencias/GPL-2.0-or-later.txt)

Fuente exacta: `man/man2/nanosleep.2`; SHA-256 `7a5aaf089062d69f816338a1d2aae7428aeb8a4aa806ba9bb7abc370a126cb4d`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 12; segmentos con conservación literal por fragmentos: 1.

## Nombre

`nanosleep` - suspensión de alta resolución

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <time.h>
```

```
int nanosleep(const struct timespec *duration,
              struct timespec *_Nullable rem);
```

Requisitos de macros de prueba de características para glibc (véase `feature_test_macros(7)`):

`nanosleep()`:

```


    _POSIX_C_SOURCE >= 199309L
```

## Descripción

`nanosleep()` suspende la ejecución del hilo invocante hasta que haya transcurrido al menos el tiempo especificado en `*duration`, o se entregue una señal que provoque la invocación de un manejador en el hilo invocante o termine el proceso.

Si un manejador de señales interrumpe la llamada, `nanosleep()` devuelve -1, establece `errno` a `EINTR` y escribe el tiempo restante en la estructura apuntada por `rem`, salvo si `rem` es `NULL`. El valor de `*rem` puede utilizarse para llamar de nuevo a `nanosleep()` y completar la pausa solicitada (pero véase NOTAS).

La estructura `timespec(3)` se utiliza para especificar intervalos de tiempo con precisión nanosegundo.

El valor del campo de nanosegundos debe estar en el rango [0, 999999999].

Comparado con `sleep(3)` y `usleep(3)`, `nanosleep()` tiene las siguientes ventajas: proporciona una resolución superior para especificar el intervalo de sueño; `POSIX.1` especifica explícitamente que no interactúa con las señales; y hace la tarea de reanudar un sueño que ha sido interrumpido por un manipulador de señal más fácil.

## Valor de retorno

Al dormir con éxito durante la duración solicitada, `nanosleep()` regresa 0. Si la llamada es interrumpida por un manipulador de señal o encuentra un error, entonces vuelve -1, con `errno` conjunto para indicar el error.

## Errores

`EFAULT`

: Problema con la copia de información desde el espacio de usuario.

`EINTR`

: La pausa ha sido interrumpida por una señal que se entregó al hilo (ver `signal(7)`). El tiempo de suspensión restante se ha escrito en `*rem` para que el hilo pueda llamar fácilmente a `nanosleep()` de nuevo y continuar con la pausa.

`EINVAL`

: El valor en el campo `tv_nsec` no estaba en el rango [0, 999999999] o `tv_sec` era negativo.

## Versiones

`POSIX.1` especifica que `nanosleep()` debería medir el tiempo con respecto al reloj `CLOCK_REALTIME`. Sin embargo, Linux mide el tiempo utilizando el reloj `CLOCK_MONOTONIC`. Esto probablemente no importa, ya que la especificación `POSIX.1` para `clock_settime(2)` dice que los cambios discontinuos en `CLOCK_REALTIME` no deben afectar a `nanosleep()`:

Cambiar el valor del reloj `CLOCK_REALTIME` mediante `clock_settime(2)` no tendrá efecto sobre hilos bloqueados esperando un servicio de tiempo relativo basado en ese reloj, incluida la función `nanosleep()`. En consecuencia, esos servicios vencerán cuando transcurra la duración solicitada, independientemente del valor nuevo o anterior del reloj.

## Estándares

`POSIX.1`-2024.

## Historia

`POSIX.1`-2001.

Para admitir aplicaciones que requerían pausas mucho más precisas (por ejemplo, para controlar hardware con requisitos temporales críticos), `nanosleep()` gestionaba pausas de hasta 2 milisegundos mediante espera activa con precisión de microsegundos cuando se invocaba desde un hilo planificado con una política de tiempo real como `SCHED_FIFO` o `SCHED_RR`. Esta extensión especial se eliminó en Linux 2.5.39, por lo que no está disponible en Linux 2.6.0 y posteriores.

## Notas

Si `duration` no es un múltiplo exacto de la granularidad del reloj subyacente (véase `time(7)`), el intervalo se redondeará hacia arriba al siguiente múltiplo. Además, una vez terminada la suspensión, puede todavía haber un retraso hasta que la CPU esté disponible para ejecutar de nuevo el hilo invocante.

Que `nanosleep()` suspenda durante un intervalo relativo puede ser problemático si la llamada se reinicia repetidamente después de interrupciones por señales: el tiempo entre las interrupciones y los reinicios provoca una deriva en el instante en que termina la suspensión. Este problema puede evitarse mediante `clock_nanosleep(2)` con un tiempo absoluto.

## Fallos

Si un programa que captura señales y usa `nanosleep()` recibe señales a una frecuencia muy alta, los retrasos de planificación y los errores de redondeo en el cálculo del intervalo de suspensión por el kernel y del valor restante devuelto (`remain`) pueden hacer que `remain` aumente progresivamente en reinicios sucesivos de `nanosleep()`. Para evitar estos problemas, utilícese `clock_nanosleep(2)` con el indicador `TIMER_ABSTIME` para suspender hasta una fecha límite absoluta.

En Linux 2.4, si `nanosleep()` es detenido por una señal (por ejemplo, `SIGTSTP`), entonces la llamada falla con el error `EINTR` después de que el hilo se reanude por una señal `SIGCONT`. Si la llamada al sistema se reinicia posteriormente, entonces el tiempo que el hilo gastado en el estado detenido no se cuenta en contra del intervalo de sueño. Este problema se fija en Linux 2.6.0 y núcleos posteriores.

## Véase también

`clock_nanosleep(2)`, `restart_syscall(2)`, `sched_setscheduler(2)`, `timer_create(2)`, `sleep(3)`, `timespec(3)`, `usleep(3)`, `time(7)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->

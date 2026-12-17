# nanosleep(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/nanosleep.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 1996, Markus Kuhn <mkuhn@acm.org>; Copyright, the authors of the Linux man-pages project. Licencia original: [GPL-2.0-or-later](licencias/GPL-2.0-or-later.txt)

Fuente exacta: `man/man2/nanosleep.2`; SHA-256 `7a5aaf089062d69f816338a1d2aae7428aeb8a4aa806ba9bb7abc370a126cb4d`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 12; segmentos con conservación literal por fragmentos: 1.

## Nombre

`nanosleep` - sueño de alta resolución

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

Requisitos para el análisis de imágenes para el macro (ver `feature_test_macros(7)`):

`nanosleep()`:

```


    _POSIX_C_SOURCE >= 199309L
```

## Descripción

`nanosleep()` suspende la ejecución del hilo invocante hasta que al menos el tiempo especificado en ``duration* haya transcurrido, o la entrega de una señal que activa la invocación de un manipulador en el hilo invocante o que termina el proceso.

Si la llamada es interrumpida por un manipulador de señal, `nanosleep()` devuelve -1, establece `errno` a `EINTR`, y escribe el tiempo restante en la estructura apuntada por `rem` a menos que `rem` es `NULL`. El valor de ``rem* se puede utilizar para llamar a `nanosleep()` nuevamente y completar la pausa especificada (pero ver `NOTES`).

La estructura `timespec(3)` se utiliza para especificar intervalos de tiempo con precisión nanosegundo.

El valor del campo de nanosegundos debe estar en el rango [0, 999999999].

Comparado con `sleep(3)` y `usleep(3)`, `nanosleep()` tiene las siguientes ventajas: proporciona una resolución superior para especificar el intervalo de sueño; `POSIX.1` especifica explícitamente que no interactúa con las señales; y hace la tarea de reanudar un sueño que ha sido interrumpido por un manipulador de señal más fácil.

## Valor de retorno

Al dormir con éxito durante la duración solicitada, `nanosleep()` regresa 0. Si la llamada es interrumpida por un manipulador de señal o encuentra un error, entonces vuelve -1, con `errno` conjunto para indicar el error.

## Errores

`EFAULT`

: Problema con la copia de información desde el espacio de usuario.

`EINTR`

: La pausa ha sido interrumpida por una señal que se entregó al hilo (ver `signal(7)`). El tiempo de sueño restante se ha escrito en ``rem* para que el hilo pueda llamar fácilmente a `nanosleep()` de nuevo y continuar con la pausa.

`EINVAL`

: El valor en el campo `tv_nsec` no estaba en el rango [0, 999999999] o `tv_sec` era negativo.

## Versiones

`POSIX.1` especifica que `nanosleep()` debe medir tiempo contra el reloj `CLOCK_REALTIME`. Sin embargo, Linux mide el tiempo utilizando el reloj `CLOCK_MONOTONIC`. Esto probablemente no importa, ya que la especificación `POSIX.1` para `clock_settime(2)` dice que los cambios discontinuous en `CLOCK_REALTIME` no deben afectar a `nanosleep()`:

Establecer el valor del `CLOCK_REALTIME` reloj a través de `clock_settime(2)` no tendrá efecto en los hilos que están bloqueados esperando un servicio de tiempo relativo basado en este reloj, incluyendo la función `nanosleep()`. Por lo tanto, estos servicios de tiempo expirarán cuando el tiempo solicitado el tiempo se elimine, independientemente del nuevo o antiguo valor del reloj.

## Estándares

`POSIX.1`-2024.

## Historia

`POSIX.1`-2001.

Para apoyar aplicaciones que requieren pausas mucho más precisas (por ejemplo, para controlar algún hardware crítico de tiempo), `nanosleep()` manejaría pausas de hasta 2 milliseconds por ocupado esperando con microsegundo precisión cuando se llama de un hilo programado bajo una política en tiempo real como `SCHED_FIFO` o `SCHED_RR`. Esta extensión especial fue eliminada en Linux 2.5.39, y por lo tanto no está disponible en Linux 2.6.0 y más tarde núcleos.

## Notas

Si el `duration` no es un múltiplo exacto del reloj subyacente de granularidad (ver `time(7)`), entonces el intervalo será redondeado hasta el siguiente múltiplo. Además, después de que el sueño termine, puede haber un retraso antes de que el `CPU` se haga libre para ejecutar de nuevo el hilo invocante.

El hecho de que `nanosleep()` duerme por un intervalo relativo puede ser problemático si la llamada se reinicia repetidamente después de ser interrumpida por señales, ya que el tiempo entre las interrupciones y las reiniciaciones de la llamada llevará a la deriva en el momento en que el sueño finalmente se completa. Este problema puede evitarse utilizando `clock_nanosleep(2)` con un valor de tiempo absoluto.

## Fallos

Si un programa que captura señales y utiliza `nanosleep()` recibe señales a un ritmo muy alto, a continuación, programando demoras y errores de redondeo en el cálculo del intervalo de sueño del kernel y el valor de retorno `remain` significa que el valor `remain` puede sistemáticamente `increase` en reiniciamientos sucesivos de la llamada `nanosleep()`. Para evitar tales problemas, utilice `clock_nanosleep(2)` con el plazo de `TIMER_ABSTIME` para dormir indicador absoluta.

En Linux 2.4, si `nanosleep()` es detenido por una señal (por ejemplo, `SIGTSTP`), entonces la llamada falla con el error `EINTR` después de que el hilo se reanude por una señal `SIGCONT`. Si la llamada al sistema se reinicia posteriormente, entonces el tiempo que el hilo gastado en el estado detenido no se cuenta en contra del intervalo de sueño. Este problema se fija en Linux 2.6.0 y núcleos posteriores.

## Véase también

`clock_nanosleep(2)`, `restart_syscall(2)`, `sched_setscheduler(2)`, `timer_create(2)`, `sleep(3)`, `timespec(3)`, `usleep(3)`, `time(7)`

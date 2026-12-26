# sched_setscheduler(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/sched_setscheduler.2) · [Fuentes](../fuentes-man-pages.md)

**Cotejo directo por el asistente el 18-12-2026.** Traducción automática inicial del 17-12-2026. [Informe del lote](auditoria-semantica/cotejo-directo-030.md). Quedan pendientes la revisión humana y la validación en Linux 6.18.66. Pueden persistir errores. Para decisiones de autorización o ABI debe consultarse el original.

Autoría: Copyright 2014, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/sched_setscheduler.2`; SHA-256 `d8c4e02d4355a5edfcc8bb122e11418adc69b3d48257484959791c1a2ca05705`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 12; segmentos con conservación literal por fragmentos: 1.

## Nombre

`sched_setscheduler`, `sched_getscheduler` — establecer y consultar la política y los parámetros de planificación

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <sched.h>
```

```
int sched_setscheduler(pid_t pid, int policy,
                       const struct sched_param *param);
int sched_getscheduler(pid_t pid);
```

## Descripción

La llamada al sistema `sched_setscheduler()` establece la política y los parámetros de planificación del hilo cuyo identificador se indica en `pid`. Si `pid` vale 0, el cambio se aplica al hilo que llama.

El argumento `param` apunta a una estructura que contiene los parámetros de planificación y tiene la forma siguiente.

```
struct sched_param {

    ...

    int sched_priority;

    ...
};
```

En la implementación actual, la estructura solo contiene el campo `sched_priority`. La interpretación de `param` depende de la política seleccionada.

Linux admite en `policy` las siguientes políticas de planificación normales, sin requisitos de tiempo real.

- `SCHED_OTHER`. Política estándar de tiempo compartido por turnos (*round-robin*).
- `SCHED_BATCH`. Ejecución de procesos por lotes.
- `SCHED_IDLE`. Ejecución de tareas en segundo plano de prioridad muy baja.

Para las tres políticas, `param->sched_priority` debe valer 0.

También se admiten políticas de tiempo real para aplicaciones con requisitos temporales críticos que necesitan controlar con precisión qué hilo se elige entre los que están listos para ejecutarse. Véanse en `sched(7)` las reglas que determinan cuándo puede utilizarlas un proceso. Los valores de tiempo real admitidos en `policy` son los siguientes.

- `SCHED_FIFO`. El primero en entrar es el primero en salir.
- `SCHED_RR`. Planificación por turnos cíclicos (*round-robin*).

En ambos casos, `param->sched_priority` fija la prioridad de planificación del hilo. Sus límites se obtienen llamando a `sched_get_priority_min(2)` y `sched_get_priority_max(2)` con la política elegida. En Linux devuelven 1 y 99, respectivamente.

Desde Linux 2.6.32 se puede combinar `SCHED_RESET_ON_FORK` con el valor de `policy` mediante OR bit a bit al llamar a `sched_setscheduler()`. Así, los procesos hijos creados mediante `fork(2)` no heredan las políticas de planificación privilegiadas. Véase `sched(7)` para más detalles.

`sched_getscheduler()` devuelve la política actual de planificación del hilo identificado por `pid`. Si `pid` vale 0, consulta la del hilo que llama.

## Valor de retorno

En caso de éxito, `sched_setscheduler()` devuelve 0 y `sched_getscheduler()` devuelve la política del hilo, expresada como entero no negativo. En caso de error, ambas devuelven -1 y establecen `errno` para indicar el error.

## Errores

- `EINVAL`. Los argumentos no son válidos porque `pid` es negativo o `param` es `NULL`.
- `EINVAL` (`sched_setscheduler()`). `policy` no identifica una política reconocida.
- `EINVAL` (`sched_setscheduler()`). Los parámetros de `param` son incompatibles con la política indicada en `policy`.
- `EPERM`. El hilo que llama carece de los privilegios necesarios.
- `ESRCH`. No se encontró el hilo identificado por `pid`.

## Versiones

POSIX.1 no detalla los permisos que necesita un hilo sin privilegios para llamar a `sched_setscheduler()`. Los requisitos varían entre sistemas. Por ejemplo, según el manual de Solaris 7, el identificador de usuario real o efectivo de quien llama ha de coincidir con el identificador de usuario real o el identificador de usuario guardado (*saved set-user-ID*) del destinatario.

En Linux, la política y los parámetros de planificación son atributos de cada hilo. En `pid` puede pasarse el valor devuelto por `gettid(2)`. El valor 0 selecciona los atributos del hilo que llama y el valor devuelto por `getpid(2)` selecciona los del hilo principal del grupo de hilos.

Si se utiliza la API de hilos POSIX, deben emplearse `pthread_setschedparam(3)`, `pthread_getschedparam(3)` y `pthread_setschedprio(3)` en lugar de las llamadas al sistema `sched_*(2)`.

## Estándares

POSIX.1-2024 (véase el apartado de fallos).

`SCHED_BATCH` y `SCHED_IDLE` son específicas de Linux.

## Historia

POSIX.1-2001.

## Notas

`sched(7)` explica con más detalle todas las políticas normales y de tiempo real anteriores. También describe `SCHED_DEADLINE`, una política adicional que solo puede establecerse mediante `sched_setattr(2)`.

Los sistemas POSIX que ofrecen `sched_setscheduler()` y `sched_getscheduler()` definen `_POSIX_PRIORITY_SCHEDULING` en `<unistd.h>`.

## Fallos

POSIX.1 exige que `sched_setscheduler()` devuelva la política de planificación anterior cuando la llamada tiene éxito. Linux incumple este requisito porque siempre devuelve 0 en caso de éxito.

## Véase también

`chrt(1)`, `nice(2)`, `sched_get_priority_max(2)`, `sched_get_priority_min(2)`, `sched_getaffinity(2)`, `sched_getattr(2)`, `sched_getparam(2)`, `sched_rr_get_interval(2)`, `sched_setaffinity(2)`, `sched_setattr(2)`, `sched_setparam(2)`, `sched_yield(2)`, `setpriority(2)`, `capabilities(7)`, `cpuset(7)`, `sched(7)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->

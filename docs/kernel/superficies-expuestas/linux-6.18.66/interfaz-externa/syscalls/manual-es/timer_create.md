# timer_create(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/timer_create.2) · [Fuentes](../fuentes-man-pages.md)

**Cotejo directo completo por asistente, 22-12-2026 (CD-20261222-102). Revisión semántica humana pendiente.** Traducción inicial automática del 17-12-2026; cotejada y rectificada frente al original roff, conservando los bloques literales. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original. [Registro del cotejo](auditoria-semantica/cotejo-directo-102.md).

Autoría: Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/timer_create.2`; SHA-256 `85b21a575f485e9b0963bc8c4dbf855dcef9fd914901ec4614a0ea63c7500cd8`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 12; segmentos con conservación literal por fragmentos: 3.

## Nombre

`timer_create` — crear un temporizador POSIX por proceso

## Biblioteca

Biblioteca de tiempo real (`librt`, `-lrt`)

## Sinopsis

```
#include <signal.h>           /* Definition of SIGEV_* constants */
#include <time.h>
```

```
int timer_create(clockid_t clockid,
                 struct sigevent *_Nullable restrict sevp,
                 timer_t *restrict timerid);
```

Requisitos de macros de comprobación de características de glibc (véase `feature_test_macros(7)`):

`timer_create()`:

```


    _POSIX_C_SOURCE >= 199309L
```

## Descripción

`timer_create()` crea un nuevo temporizador de intervalos por proceso. El identificador del nuevo temporizador se devuelve en el búfer al que apunta `timerid`, que debe ser un puntero no nulo. Este identificador es único dentro del proceso hasta que se elimina el temporizador. El nuevo temporizador está inicialmente desarmado.

El argumento `clockid` especifica el reloj que utiliza el nuevo temporizador para medir el tiempo. Puede especificarse uno de los valores siguientes:

`CLOCK_REALTIME`

: Un reloj de tiempo real de todo el sistema que puede ajustarse.

`CLOCK_MONOTONIC`

: Un reloj monótonamente creciente que no puede ajustarse y que mide el tiempo desde algún instante no especificado del pasado que no cambia tras el arranque del sistema.

`CLOCK_PROCESS_CPUTIME_ID` (desde Linux 2.6.12)

: Un reloj que mide el tiempo de CPU (de usuario y de sistema) consumido por todos los hilos del proceso llamante.

`CLOCK_THREAD_CPUTIME_ID` (desde Linux 2.6.12)

: Un reloj que mide el tiempo de CPU (de usuario y de sistema) consumido por el hilo llamante.

`CLOCK_BOOTTIME` (desde Linux 2.6.39)

: Como `CLOCK_MONOTONIC`, es un reloj monótonamente creciente. Sin embargo, mientras que `CLOCK_MONOTONIC` no mide el tiempo durante el que un sistema está suspendido, `CLOCK_BOOTTIME` sí incluye ese tiempo. Es útil para aplicaciones que necesitan tener en cuenta la suspensión. `CLOCK_REALTIME` no es adecuado para tales aplicaciones, ya que el reloj se ve afectado por cambios discontinuos del reloj del sistema.

`CLOCK_REALTIME_ALARM` (desde Linux 3.0)

: Este reloj es como `CLOCK_REALTIME`, pero despertará al sistema si está suspendido. El llamante debe disponer de la capacidad `CAP_WAKE_ALARM` para establecer un temporizador basado en este reloj.

`CLOCK_BOOTTIME_ALARM` (desde Linux 3.0)

: Este reloj es como `CLOCK_BOOTTIME`, pero despertará al sistema si está suspendido. El llamante debe disponer de la capacidad `CAP_WAKE_ALARM` para establecer un temporizador basado en este reloj.

`CLOCK_TAI` (desde Linux 3.10)

: Un reloj de todo el sistema derivado del tiempo del reloj de pared, pero que cuenta los segundos intercalares.

Véase `clock_getres(2)` para más detalles sobre los relojes anteriores.

Además de los valores anteriores, `clockid` puede especificarse como el identificador de reloj devuelto por una llamada a `clock_getcpuclockid(3)` o `pthread_getcpuclockid(3)`.

El argumento `sevp` apunta a una estructura `sigevent` que especifica cómo debe notificarse al llamante cuando expire el temporizador. Para la definición y los detalles generales de esta estructura, véase `sigevent(3type)`.

El campo `sevp.sigev_notify` puede tener los valores siguientes:

`SIGEV_NONE`

: No notificar de forma asíncrona cuando expire el temporizador. Puede supervisarse su progreso mediante `timer_gettime(2)`.

`SIGEV_SIGNAL`

: Al expirar el temporizador, generar la señal `sigev_signo` para el proceso. Véase `sigevent(3type)` para los detalles generales. El campo `si_code` de la estructura `siginfo_t` se establece en `SI_TIMER`. En cualquier instante, para un temporizador dado, hay como máximo una señal encolada para el proceso; véase `timer_getoverrun(2)` para más detalles.

`SIGEV_THREAD`

: Al expirar el temporizador, invocar `sigev_notify_function` como si fuera la función de inicio de un hilo nuevo. Véase `sigevent(3type)` para más detalles.

`SIGEV_THREAD_ID` (específico de Linux)

: Como `SIGEV_SIGNAL`, pero la señal se dirige al hilo cuyo identificador se indica en `sigev_notify_thread_id`, que debe ser un hilo del mismo proceso que el llamante. El campo `sigev_notify_thread_id` especifica un identificador de hilo del núcleo, es decir, el valor devuelto por `clone(2)` o `gettid(2)`. Este indicador está destinado únicamente al uso por bibliotecas de hilos.

Especificar `sevp` como `NULL` equivale a especificar un puntero a una estructura `sigevent` en la que `sigev_notify` es `SIGEV_SIGNAL`, `sigev_signo` es `SIGALRM` y `sigev_value.sival_int` es el identificador del temporizador.

## Valor de retorno

En caso de éxito, `timer_create()` devuelve 0 y el identificador del nuevo temporizador se almacena en `*timerid`. En caso de fallo se devuelve -1 y se establece `errno` para indicar el error.

## Errores

`EAGAIN`

: Error temporal durante la asignación de estructuras de temporizador por el núcleo.

`EINVAL`

: El identificador de reloj, `sigev_notify`, `sigev_signo` o `sigev_notify_thread_id` no es válido.

`ENOMEM`

: No se pudo asignar memoria.

`ENOTSUP`

: El núcleo no admite la creación de un temporizador basado en este `clockid`.

`EPERM`

: `clockid` era `CLOCK_REALTIME_ALARM` o `CLOCK_BOOTTIME_ALARM`, pero el llamante no disponía de la capacidad `CAP_WAKE_ALARM`.

## Versiones

### Diferencias entre la biblioteca C y el núcleo

Parte de la implementación de la API de temporizadores POSIX la proporciona glibc. En particular:

- Gran parte de la funcionalidad de `SIGEV_THREAD` se implementa en glibc y no en el núcleo. (Necesariamente es así, puesto que el hilo que maneja la notificación debe ser gestionado por la implementación de hilos POSIX de la biblioteca C.) Aunque la notificación se entrega al proceso por medio de un hilo, internamente la implementación NPTL utiliza `SIGEV_THREAD_ID` como valor de `sigev_notify`, junto con una señal de tiempo real reservada por la implementación (véase `nptl(7)`).
- El caso predeterminado en el que `evp` es `NULL` se maneja dentro de glibc, que invoca la llamada al sistema subyacente con una estructura `sigevent` rellenada adecuadamente.
- Los identificadores de temporizadores presentados al nivel de usuario los mantiene glibc, que establece una correspondencia entre ellos y los identificadores de temporizadores empleados por el núcleo.

## Estándares

POSIX.1-2024.

## Historia

Linux 2.6. POSIX.1-2001.

Antes de Linux 2.6, glibc proporcionaba una implementación incompleta en el espacio de usuario (solo temporizadores `CLOCK_REALTIME`) mediante hilos POSIX y, antes de glibc 2.17, la implementación recurre a esta técnica en sistemas que ejecutan núcleos anteriores a Linux 2.6.

## Notas

Un programa puede crear varios temporizadores de intervalos mediante `timer_create()`.

Los temporizadores no son heredados por el proceso hijo de un `fork(2)), y se desarman y eliminan durante un `execve(2)`.

El núcleo asigna previamente una «señal de tiempo real encolada» a cada temporizador creado mediante `timer_create()`. En consecuencia, el número de temporizadores está limitado por el límite de recursos `RLIMIT_SIGPENDING` (véase `setrlimit(2)`).

Los temporizadores creados por `timer_create()` se conocen habitualmente como «temporizadores POSIX (de intervalos)». La API de temporizadores POSIX consta de las interfaces siguientes:

`timer_create()`

: Crear un temporizador.

`timer_settime(2)`

: Armar (iniciar) o desarmar (detener) un temporizador.

`timer_gettime(2)`

: Obtener el tiempo restante hasta la próxima expiración de un temporizador, junto con la configuración de su intervalo.

`timer_getoverrun(2)`

: Devolver el recuento de expiraciones adicionales correspondiente a la última expiración del temporizador.

`timer_delete(2)`

: Desarmar y eliminar un temporizador.

Desde Linux 3.10, puede utilizarse el archivo `/proc/pid/timers` para enumerar los temporizadores POSIX del proceso con PID `pid`. Véase `proc(5)` para más información.

Desde Linux 4.10, la compatibilidad con los temporizadores POSIX es una opción configurable habilitada de forma predeterminada. Puede deshabilitarse el soporte en el núcleo mediante la opción `CONFIG_POSIX_TIMERS`.

## Ejemplos

El programa siguiente acepta dos argumentos: un período de espera (sleep) en segundos y la frecuencia del temporizador expresada en nanosegundos. El programa establece un manejador para la señal que utiliza para el temporizador, bloquea dicha señal, crea y arma un temporizador que expira con la frecuencia indicada, duerme durante el número de segundos especificado y luego desbloquea la señal del temporizador. Suponiendo que el temporizador haya expirado al menos una vez mientras el programa dormía, se invocará el manejador de señales, que muestra cierta información sobre la notificación del temporizador. El programa termina después de una invocación del manejador de señales.

En la ejecución de ejemplo siguiente, el programa duerme durante 1 segundo tras crear un temporizador que tiene una frecuencia de 100 nanosegundos. Cuando se desbloquea y entrega la señal, se han producido alrededor de diez millones de expiraciones adicionales.

```
$ ./a.out 1 100;
Establishing handler for signal 34
Blocking signal 34
timer ID is 0x804c008
Sleeping for 1 seconds
Unblocking signal 34
Caught signal 34

    sival_ptr = 0xbfb174f4;     *sival_ptr = 0x804c008

    overrun count = 10004886
```

### Código fuente del programa

```
#include <err.h>
#include <signal.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <time.h>
#include <unistd.h>
#define CLOCKID CLOCK_REALTIME
#define SIG SIGRTMIN
static void
print_siginfo(siginfo_t *si)
{

    int      or;

    timer_t  *tidp;

    tidp = si->si_value.sival_ptr;

    printf("    sival_ptr = %p; ", si->si_value.sival_ptr);

    printf("    *sival_ptr = %#jx\n", (uintmax_t) *tidp);

    or = timer_getoverrun(*tidp);

    if (or == -1)

        err(EXIT_FAILURE, "timer_getoverrun");

    printf("    overrun count = %d\n", or);
}
static void
handler(int sig, siginfo_t *si, void *uc)
{

    /* Note: calling printf() from a signal handler is not safe

       (and should not be done in production programs), since

       printf() is not async-signal-safe; see signal-safety(7).

       Nevertheless, we use printf() here as a simple way of

       showing that the handler was called.  */

    printf("Caught signal %d\n", sig);

    print_siginfo(si);

    signal(sig, SIG_IGN);
}
int
main(int argc, char *argv[])
{

    timer_t            timerid;

    sigset_t           mask;

    long long          freq_nanosecs;

    struct sigevent    sev;

    struct sigaction   sa;

    struct itimerspec  its;

    if (argc != 3) {

        fprintf(stderr, "Usage: %s <sleep-secs> <freq-nanosecs>\n",

                argv[0]);

        exit(EXIT_FAILURE);

    }

    /* Establish handler for timer signal.  */

    printf("Establishing handler for signal %d\n", SIG);

    sa.sa_flags = SA_SIGINFO;

    sa.sa_sigaction = handler;

    sigemptyset(&sa.sa_mask);

    if (sigaction(SIG, &sa, NULL) == -1)

        err(EXIT_FAILURE, "sigaction");

    /* Block timer signal temporarily.  */

    printf("Blocking signal %d\n", SIG);

    sigemptyset(&mask);

    sigaddset(&mask, SIG);

    if (sigprocmask(SIG_SETMASK, &mask, NULL) == -1)

        err(EXIT_FAILURE, "sigprocmask");

    /* Create the timer.  */

    sev.sigev_notify = SIGEV_SIGNAL;

    sev.sigev_signo = SIG;

    sev.sigev_value.sival_ptr = &timerid;

    if (timer_create(CLOCKID, &sev, &timerid) == -1)

        err(EXIT_FAILURE, "timer_create");

    printf("timer ID is %#jx\n", (uintmax_t) timerid);

    /* Start the timer.  */

    freq_nanosecs = atoll(argv[2]);

    its.it_value.tv_sec = freq_nanosecs / 1000000000;

    its.it_value.tv_nsec = freq_nanosecs % 1000000000;

    its.it_interval.tv_sec = its.it_value.tv_sec;

    its.it_interval.tv_nsec = its.it_value.tv_nsec;

    if (timer_settime(timerid, 0, &its, NULL) == -1)

         err(EXIT_FAILURE, "timer_settime");

    /* Sleep for a while; meanwhile, the timer may expire

       multiple times.  */

    printf("Sleeping for %d seconds\n", atoi(argv[1]));

    sleep(atoi(argv[1]));

    /* Unlock the timer signal, so that timer notification

       can be delivered.  */

    printf("Unblocking signal %d\n", SIG);

    if (sigprocmask(SIG_UNBLOCK, &mask, NULL) == -1)

        err(EXIT_FAILURE, "sigprocmask");

    exit(EXIT_SUCCESS);
}
```

## Véase también

`clock_gettime(2)`, `setitimer(2)`, `timer_delete(2)`, `timer_getoverrun(2)`, `timer_settime(2)`, `timerfd_create(2)`, `clock_getcpuclockid(3)`, `pthread_getcpuclockid(3)`, `pthreads(7)`, `sigevent(3type)`, `signal(7)`, `time(7)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->

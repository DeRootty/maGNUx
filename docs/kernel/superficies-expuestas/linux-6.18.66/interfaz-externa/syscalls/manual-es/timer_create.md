# timer_create(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/timer_create.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/timer_create.2`; SHA-256 `85b21a575f485e9b0963bc8c4dbf855dcef9fd914901ec4614a0ea63c7500cd8`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 12; segmentos con conservación literal por fragmentos: 3.

## Nombre

`timer_create` - crear un temporizador `POSIX` por proceso

## Biblioteca

Biblioteca en tiempo real (`librt`, `-lrt`)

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

Requisitos para el análisis de imágenes para el macro (ver `feature_test_macros(7)`):

`timer_create()`:

```


    _POSIX_C_SOURCE >= 199309L
```

## Descripción

`timer_create()` crea un nuevo temporizador de intervalos de proceso. El ID del nuevo temporizador es devuelto en el bófer apuntado por `timerid`, que debe ser un puntero no nulo. Este ID es único dentro del proceso, hasta que se elimina el temporizador. El nuevo temporizador se desarmó inicialmente.

El argumento `clockid` especifica el reloj que el nuevo temporizador utiliza para medir el tiempo. Puede especificarse como uno de los siguientes valores:

`CLOCK_REALTIME`

: Un reloj de tiempo real para todo el sistema.

`CLOCK_MONOTONIC`

: Un reloj monotonicamente inestable que mide tiempo desde algún punto no especificado en el pasado que no cambia después de la puesta en marcha del sistema.

`CLOCK_PROCESS_CPUTIME_ID` (desde Linux 2.6.12)

: Un reloj que mide (usuario y sistema) `CPU` tiempo consumido por (todos los hilos en) el proceso invocante.

`CLOCK_THREAD_CPUTIME_ID` (desde Linux 2.6.12)

: Un reloj que mide (usuario y sistema) `CPU` tiempo consumido por el hilo invocante.

`CLOCK_BOOTTIME` (Desde Linux 2.6.39)

: Como `CLOCK_MONOTONIC`, este es un reloj monotonicamente creciente. Sin embargo, mientras que el reloj `CLOCK_MONOTONIC` no mide el tiempo mientras un sistema se suspende, el `CLOCK_BOOTTIME` reloj incluye el tiempo durante el cual se suspende el sistema. Esto es útil para aplicaciones que necesitan ser de suspensión-aware. `CLOCK_REALTIME` no es adecuado para tales aplicaciones, ya que ese reloj se ve afectado por cambios discontinuos al reloj del sistema.

`CLOCK_REALTIME_ALARM` (desde Linux 3.0)

: Este reloj es como `CLOCK_REALTIME`, pero despertará el sistema si está suspendido. El callador debe tener la capacidad `CAP_WAKE_ALARM` para establecer un temporizador contra este reloj.

`CLOCK_BOOTTIME_ALARM` (desde Linux 3.0)

: Este reloj es como `CLOCK_BOOTTIME`, pero despertará el sistema si está suspendido. El callador debe tener la capacidad `CAP_WAKE_ALARM` para establecer un temporizador contra este reloj.

`CLOCK_TAI` (desde Linux 3.10)

: Un reloj de todo el sistema se deriva del tiempo de la pared pero contando segundos de salto.

Vea `clock_getres(2)` para más detalles sobre los relojes anteriores.

Además de los valores anteriores, `clockid` puede ser especificado como `clockid` devuelto por una llamada a `clock_getcpuclockid(3)` o `pthread_getcpuclockid(3)`.

El argumento `sevp` apunta a una estructura `sigevent` que especifica cómo debe notificarse el callador cuando el temporizador expira. Para la definición y detalles generales de esta estructura, consulte `sigevent(3type)`.

El campo `sevp.sigev_notify` puede tener los siguientes valores:

`SIGEV_NONE`

: No avises con asincrónicamente cuando el temporizador expira. El progreso del temporizador puede ser monitoreado usando `timer_gettime(2)`.

`SIGEV_SIGNAL`

: Cuando vence el temporizador, genera la señal `sigev_signo` para el proceso. Véase `sigevent(3type)` para los detalles generales. El campo `si_code` de la estructura `siginfo_t` se establece en `SI_TIMER`. En cualquier momento, se encola como máximo una señal en el proceso para un temporizador dado; véase `timer_getoverrun(2)` para más detalles.

`SIGEV_THREAD`

: Cuando expira el plazo, invoque `sigev_notify_function` como si fuera la función de inicio de un nuevo hilo. `sigevent(3type)` para detalles.

`SIGEV_THREAD_ID` (Linux-specific)

: En cuanto a `SIGEV_SIGNAL`, pero la señal se dirige al hilo cuyo ID se da en `sigev_notify_thread_id`, que debe ser un hilo en el mismo proceso que el callador. El campo `sigev_notify_thread_id` especifica un ID de hilo del núcleo, es decir, el valor de retorno por `clone(2)` o `gettid(2)`. Esta indicador está destinada sólo para su uso mediante bibliotecas de hilo.

Especificar `sevp` como `NULL` es equivalente a especificar un puntero a una estructura `sigevent` en la que `sigev_notify` es `SIGEV_SIGNAL`, `sigev_signo` es `SIGALRM`, y `sigev_value.sival_int` es el cdd del cd del cd del cd.

## Valor de retorno

En caso de éxito, `timer_create()` devuelve 0, y el ID del nuevo temporizador se coloca en ``timerid`. On failure, -1 is returned, and `errno* se establece para indicar el error.

## Errores

`EAGAIN`

: Error temporal durante la asignación del núcleo de estructuras temporizador.

`EINVAL`

: Clock ID, `sigev_notify`, `sigev_signo`, o `sigev_notify_thread_id` es inválido.

`ENOMEM`

: No podía asignar memoria.

`ENOTSUP`

: El núcleo no admite crear un temporizador contra este `clockid`.

`EPERM`

: `clockid` era `CLOCK_REALTIME_ALARM` o `CLOCK_BOOTTIME_ALARM` pero el callador no tenía la capacidad `CAP_WAKE_ALARM`.

## Versiones

### Diferencias de biblioteca/canal C

Parte de la implementación de los temporizadores `POSIX` `API` es proporcionado por glibc. En particular:

•

: Gran parte de la funcionalidad para `SIGEV_THREAD` se implementa dentro de glibc, en lugar del kernel. (Esto es necesariamente así, ya que el hilo involucrado en el manejo de la notificación es uno que debe ser gestionado por la biblioteca C `POSIX` aplicación de hilos.) Aunque la notificación entregada al proceso es a través de un hilo, internamente la implementación `NPTL` utiliza un valor `sigev_notify` de `SIGEV_THREAD_ID` junto con una señal en tiempo real que se reserva por la implementación (ver `nptl(7)`).

•

: La implementación del caso predeterminado donde `evp` es `NULL` se maneja dentro de glibc, que invoca la llamada al sistema subyacente con una estructura `sigevent` adecuadamente poblada.

•

: Los IDs de temporizador presentados a nivel de usuario se mantienen por glibc, que mapea estos IDs a los IDs de temporizador empleados por el kernel.

## Estándares

`POSIX.1`-2024.

## Historia

Linux 2.6. `POSIX.1`-2001.

Antes de Linux 2.6, glibc proporcionó una implementación incompleta del espacio-usuario (`CLOCK_REALTIME` temporizadores solamente) `POSIX` hilos, y antes de glibc 2.17, la implementación se remonta a esta técnica en sistemas que ejecutan núcleos mayores que Linux 2.6.

## Notas

Un programa puede crear varios temporizadores de intervalo usando `timer_create()`.

Las máquinas no son heredadas por el niño de un `fork(2)`, y son desarmadas y eliminadas durante un `execve(2)`.

El núcleo prealloca una "señal en tiempo real de la demanda" para cada temporizador creado utilizando `timer_create()`. En consecuencia, el número de temporizadores se limita por el límite de recursos `RLIMIT_SIGPENDING` (ver `setrlimit(2)`).

Los temporizadores creados por `timer_create()` son conocidos comúnmente como "`POSIX` (interval) timers".Los temporizadores `POSIX` `API` consisten en las siguientes interfaces:

`timer_create()`

: Crea un temporizador.

`timer_settime(2)`

: Arm (start) o desarmar (stop) un temporizador.

`timer_gettime(2)`

: Trae el tiempo restante hasta la siguiente expiración de un temporizador, junto con el intervalo de configuración del temporizador.

`timer_getoverrun(2)`

: Devuelve el recuento de sobrecostos para la última expiración del temporizador.

`timer_delete(2)`

: Desarmar y eliminar un temporizador.

Desde Linux 3.10, el `/proc/`pid`/timers` archivo se puede utilizar para la lista de `POSIX` temporizadores para el proceso con `PID` `pid`. Véase `proc(5)` para más información.

Desde Linux 4.10, el soporte para temporizadores `POSIX` es una opción configurable que se activa por defecto. El soporte de kernel puede ser deshabilitado a través de la opción `CONFIG_POSIX_TIMERS`.

## Ejemplos

El programa de abajo toma dos argumentos: un período de sueño en segundos, y una frecuencia de temporizador en nanosegundos. El programa establece un manejador para la señal que utiliza para el temporizador, bloquea esa señal, crea y arma un temporizador que expira con la frecuencia dada, duerme para el número especificado de segundos, y luego desbloquea la señal del temporizador. Suponiendo que el temporizador caducó al menos una vez mientras el programa dur, el manillador de la notificación será invocado, el manillador de señal de señal de la señal de la información. El programa termina después de una invocación del manipulador de señal.

En el siguiente ejemplo de ejecución, el programa duerme para 1 segundo, después de crear un temporizador que tiene una frecuencia de 100 nanosegundos. Para el momento en que la señal se desbloquea y entrega, ha habido alrededor de diez millones de sobrecostos.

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

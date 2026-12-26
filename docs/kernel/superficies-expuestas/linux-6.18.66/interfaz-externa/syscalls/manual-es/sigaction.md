# sigaction(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/sigaction.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra cotejada directamente por el asistente (21-12-2026).** Véase [lote CD-20261221-093](auditoria-semantica/cotejo-directo-093.md). Revisión humana y validación de comportamiento en el núcleo Linux 6.18.66 pendientes. No es documentación oficial. Para decisiones de autorización o ABI debe contrastarse el original.

Autoría: Copyright 1994-1995, Mike Battersby <mib@deakin.edu.au>; Copyright 2004-2005, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/sigaction.2`; SHA-256 `f43c759f9f13f65c365744a97ec9e227a73d5a0fab7ee3e1ad2ed33a89d27c0a`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 13; segmentos con conservación literal por fragmentos: 11.

## Nombre

`sigaction`, `rt_sigaction` — examinar y cambiar una acción de señal

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`).

## Sinopsis

```
#include <signal.h>
```

```
int sigaction(int signum,
              const struct sigaction *_Nullable restrict act,
              struct sigaction *_Nullable restrict oldact);
```

Requisitos de macros de prueba de características para glibc (véase `feature_test_macros(7)`):

`sigaction()`:

```


    _POSIX_C_SOURCE
```

`siginfo_t`:

```


    _POSIX_C_SOURCE >= 199309L
```

## Descripción

La llamada al sistema `sigaction()` se utiliza para cambiar la acción que realiza un proceso al recibir una señal determinada. (Véase `signal(7)` para una descripción general de las señales).

`signum` especifica la señal y puede ser cualquier señal válida excepto `SIGKILL` y `SIGSTOP`.

Si `act` no es NULL, se instala la nueva acción para la señal `signum` a partir de `act`. Si `oldact` no es NULL, se guarda la acción anterior en `oldact`.

La estructura `sigaction` se define de forma similar a la siguiente:

```
struct sigaction {

    void     (*sa_handler)(int);

    void     (*sa_sigaction)(int, siginfo_t *, void *);

    sigset_t   sa_mask;

    int        sa_flags;

    void     (*sa_restorer)(void);
};
```

En algunas arquitecturas interviene una unión: no se asignen valores a la vez a `sa_handler` y a `sa_sigaction`.

El campo `sa_restorer` no está destinado al uso por aplicaciones. (POSIX no especifica un campo `sa_restorer`). En `sigreturn(2)` se ofrecen detalles adicionales sobre la finalidad de este campo.

`sa_handler` especifica la acción que se asociará con `signum` y puede tener uno de los valores siguientes:

- `SIG_DFL`, para la acción predeterminada.
- `SIG_IGN`, para ignorar esta señal.
- Un puntero a una función manejadora de señales. Esta función recibe el número de señal como único argumento.

Si se especifica `SA_SIGINFO` en `sa_flags`, `sa_sigaction` (en lugar de `sa_handler`) especifica la función manejadora de señales para `signum`. Esta función recibe tres argumentos, como se describe más abajo.

`sa_mask` especifica una máscara de señales que se deben bloquear (es decir, añadir a la máscara de señales del hilo en el que se invoca el manejador) durante la ejecución del manejador de señales. Además, se bloqueará la señal que activó el manejador, salvo que se utilice el indicador `SA_NODEFER`.

`sa_flags` especifica un conjunto de indicadores que modifican el comportamiento de la señal. Se forma mediante la operación OR bit a bit de cero o más de los siguientes:

`SA_NOCLDSTOP`

: Si `signum` es `SIGCHLD`, no se reciben notificaciones cuando los procesos hijos se detienen (es decir, cuando reciben una de las señales `SIGSTOP`, `SIGTSTP`, `SIGTTIN` o `SIGTTOU`) o reanudan su ejecución (es decir, reciben `SIGCONT`) (véase `wait(2)`). Este indicador solo tiene sentido al establecer un manejador para `SIGCHLD`.

`SA_NOCLDWAIT` (desde Linux 2.6)

: Si `signum` es `SIGCHLD`, no se convierte a los procesos hijos en zombis cuando terminan. Véase también `waitpid(2)`. Este indicador solo tiene sentido al establecer un manejador para `SIGCHLD` o al establecer la disposición de esa señal a `SIG_DFL`.

: Si se establece el indicador `SA_NOCLDWAIT` al establecer un manejador para `SIGCHLD`, POSIX.1 no especifica si se genera una señal `SIGCHLD` al terminar un proceso hijo. En Linux se genera una señal `SIGCHLD` en este caso; en algunas otras implementaciones no se genera.

`SA_NODEFER`

: No añade la señal a la máscara de señales del hilo mientras se ejecuta el manejador, salvo que la señal esté especificada en `act.sa_mask`. Por consiguiente, se puede entregar otra instancia de la señal al hilo mientras este ejecuta el manejador. Este indicador solo tiene sentido al establecer un manejador de señales.

: `SA_NOMASK` es un sinónimo obsoleto y no estándar de este indicador.

`SA_ONSTACK`

: Invoca el manejador de señales en una pila alternativa de señales proporcionada mediante `sigaltstack(2)`. Si no está disponible una pila alternativa, se utilizará la pila predeterminada. Este indicador solo tiene sentido al establecer un manejador de señales.

`SA_RESETHAND`

: Restablece la acción de la señal a la predeterminada al entrar en el manejador de señales. Este indicador solo tiene sentido al establecer un manejador de señales.

: `SA_ONESHOT` es un sinónimo obsoleto y no estándar de este indicador.

`SA_RESTART`

: Proporciona un comportamiento compatible con la semántica de señales de BSD al permitir que determinadas llamadas al sistema se reinicien tras una señal. Este indicador solo tiene sentido al establecer un manejador de señales. Véase `signal(7)` para una descripción del reinicio de llamadas al sistema.

`SA_RESTORER`

: *No está destinado al uso por aplicaciones*. Las bibliotecas C utilizan este indicador para señalar que el campo `sa_restorer` contiene la dirección de un «trampolín de señales». Véase `sigreturn(2)` para más detalles.

`SA_SIGINFO` (desde Linux 2.2)

: El manejador de señales recibe tres argumentos, no uno. En este caso se debe establecer `sa_sigaction` en lugar de `sa_handler`. Este indicador solo tiene sentido al establecer un manejador de señales.

`SA_UNSUPPORTED` (desde Linux 5.11)

: Se utiliza para comprobar dinámicamente la compatibilidad con los bits de indicadores.

: Si un intento de registrar un manejador tiene éxito con este indicador establecido en `act->sa_flags` junto con otros indicadores que podrían no estar admitidos por el núcleo, y una llamada a `sigaction()` inmediatamente posterior que especifique el mismo número de señal y un argumento `oldact` no nulo devuelve el bit `SA_UNSUPPORTED` desactivado en `oldact->sa_flags`, entonces se puede utilizar `oldact->sa_flags` como máscara de bits que describe cuáles de los indicadores cuya compatibilidad era incierta están realmente admitidos. Para más detalles, véase la subsección «Comprobación dinámica de la compatibilidad con bits de indicadores» más abajo.

`SA_EXPOSE_TAGBITS` (desde Linux 5.11)

: Normalmente, al entregar una señal se borran del campo `si_addr` de `siginfo_t` ciertos bits de etiqueta específicos de la arquitectura. Si se establece este indicador, se conservará en `si_addr` un subconjunto de los bits de etiqueta específico de la arquitectura.

: Los programas que deban ser compatibles con versiones de Linux anteriores a 5.11 deben utilizar `SA_UNSUPPORTED` para comprobar la compatibilidad.

### El argumento siginfo_t de un manejador SA_SIGINFO

Cuando se especifica el indicador `SA_SIGINFO` en `act.sa_flags`, la dirección del manejador de señales se pasa mediante el campo `act.sa_sigaction`. Este manejador recibe tres argumentos, como sigue:

```
void
handler(int sig, siginfo_t *info, void *ucontext)
{

    ...
}
```

Estos tres argumentos son los siguientes:

`sig`

: El número de la señal que provocó la invocación del manejador.

`info`

: Un puntero a un `siginfo_t`, que es una estructura que contiene más información acerca de la señal, como se describe más abajo.

`ucontext`

: Es un puntero a una estructura `ucontext_t`, convertido al tipo `void *`. La estructura a la que apunta este campo contiene información del contexto de la señal que el núcleo guardó en la pila del espacio de usuario; para más detalles, véase `sigreturn(2)`. Se puede encontrar más información sobre la estructura `ucontext_t` en `getcontext(3)` y `signal(7)`. Normalmente, la función manejadora no hace uso del tercer argumento.

El tipo de datos `siginfo_t` es una estructura con los campos siguientes:

```
siginfo_t {

    int      si_signo;     /* Signal number */

    int      si_errno;     /* An errno value */

    int      si_code;      /* Signal code */

    int      si_trapno;    /* Trap number that caused

                              hardware-generated signal

                              (unused on most architectures) */

    pid_t    si_pid;       /* Sending process ID */

    uid_t    si_uid;       /* Real user ID of sending process */

    int      si_status;    /* Exit value or signal */

    clock_t  si_utime;     /* User time consumed */

    clock_t  si_stime;     /* System time consumed */

    union sigval si_value; /* Signal value */

    int      si_int;       /* POSIX.1b signal */

    void    *si_ptr;       /* POSIX.1b signal */

    int      si_overrun;   /* Timer overrun count;

                              POSIX.1b timers */

    int      si_timerid;   /* Timer ID; POSIX.1b timers */

    void    *si_addr;      /* Memory location which caused fault */

    long     si_band;      /* Band event (was int in

                              glibc 2.3.2 and earlier) */

    int      si_fd;        /* File descriptor */

    short    si_addr_lsb;  /* Least significant bit of address

                              (since Linux 2.6.32) */

    void    *si_lower;     /* Lower bound when address violation

                              occurred (since Linux 3.19) */

    void    *si_upper;     /* Upper bound when address violation

                              occurred (since Linux 3.19) */

    int      si_pkey;      /* Protection key on PTE that caused

                              fault (since Linux 4.6) */

    void    *si_call_addr; /* Address of system call instruction

                              (since Linux 3.5) */

    int      si_syscall;   /* Number of attempted system call

                              (since Linux 3.5) */

    unsigned int si_arch;  /* Architecture of attempted system call

                              (since Linux 3.5) */
}
```

`si_signo`, `si_errno` y `si_code` están definidos para todas las señales. (`si_errno` generalmente no se utiliza en Linux). El resto de la estructura puede ser una unión, por lo que solo deben leerse los campos que tengan significado para la señal dada:

- Las señales enviadas mediante `kill(2)` y `sigqueue(3)` rellenan `si_pid` y `si_uid`. Además, las señales enviadas mediante `sigqueue(3)` rellenan `si_int` y `si_ptr` con los valores especificados por el emisor de la señal; véase `sigqueue(3)` para más detalles.
- Las señales enviadas por temporizadores POSIX.1b (desde Linux 2.6) rellenan `si_overrun` y `si_timerid`. El campo `si_timerid` es un identificador interno utilizado por el núcleo para identificar el temporizador; no es el mismo que el identificador de temporizador devuelto por `timer_create(2)`. El campo `si_overrun` es el recuento de expiraciones adicionales del temporizador (overruns); es la misma información que se obtiene mediante una llamada a `timer_getoverrun(2)`. Estos campos son extensiones no estándar de Linux.
- Las señales enviadas para la notificación de colas de mensajes (véase la descripción de `SIGEV_SIGNAL` en `mq_notify(3)`) rellenan `si_int`/`si_ptr` con el `sigev_value` suministrado a `mq_notify(3)`; `si_pid` con el ID de proceso del emisor del mensaje; y `si_uid` con el ID de usuario real del emisor del mensaje.
- `SIGCHLD` rellena `si_pid`, `si_uid`, `si_status`, `si_utime` y `si_stime`, proporcionando información sobre el proceso hijo. El campo `si_pid` es el ID de proceso del hijo; `si_uid` es el ID de usuario real del hijo. El campo `si_status` contiene el estado de salida del hijo (si `si_code` es `CLD_EXITED`) o el número de la señal que hizo que el proceso cambiara de estado. `si_utime` y `si_stime` contienen el tiempo de CPU en modo usuario y en modo sistema que utilizó el proceso hijo; estos campos no incluyen los tiempos utilizados por los procesos hijos por los que se ha efectuado una espera (a diferencia de `getrusage(2)` y `times(2)`). Hasta Linux 2.6, y desde Linux 2.6.27, estos campos informan del tiempo de CPU en unidades de `sysconf(_SC_CLK_TCK)`. En los núcleos Linux 2.6 anteriores a Linux 2.6.27, un fallo hacía que estos campos informaran del tiempo en unidades del jiffy (configurable) del sistema (véase `time(7)`).
- `SIGILL`, `SIGFPE`, `SIGSEGV`, `SIGBUS` y `SIGTRAP` rellenan `si_addr` con la dirección del fallo. En algunas arquitecturas estas señales rellenan también el campo `si_trapno`.

  Algunos suberrores de `SIGBUS`, en particular `BUS_MCEERR_AO` y `BUS_MCEERR_AR`, rellenan también `si_addr_lsb`. Este campo indica el bit menos significativo de la dirección comunicada y, por tanto, la extensión de la corrupción. Por ejemplo, si se corrompió una página completa, `si_addr_lsb` contiene `log2(sysconf(_SC_PAGESIZE))`. Cuando se entrega `SIGTRAP` en respuesta a un evento de `ptrace(2)` (`PTRACE_EVENT_foo`), no se rellena `si_addr`, pero `si_pid` y `si_uid` se rellenan con el ID de proceso y el ID de usuario, respectivamente, responsables de entregar la trampa. En el caso de `seccomp(2)`, se mostrará el proceso trazado como el que entrega el evento. `BUS_MCEERR_*` y `si_addr_lsb` son extensiones específicas de Linux.

  El suberror `SEGV_BNDERR` de `SIGSEGV` rellena `si_lower` y `si_upper`.

  El suberror `SEGV_PKUERR` de `SIGSEGV` rellena `si_pkey`.
- `SIGIO`/`SIGPOLL` (los dos nombres son sinónimos en Linux) rellena `si_band` y `si_fd`. El evento `si_band` es una máscara de bits que contiene los mismos valores que `poll(2)` coloca en el campo `revents`. El campo `si_fd` indica el descriptor de archivo para el que se produjo el evento de E/S; para más detalles, véase la descripción de `F_SETSIG` en `fcntl(2)`.
- `SIGSYS`, generada (desde Linux 3.5) cuando un filtro seccomp devuelve `SECCOMP_RET_TRAP`, rellena `si_call_addr`, `si_syscall`, `si_arch`, `si_errno` y otros campos, como se describe en `seccomp(2)`.

### El campo si_code

El campo `si_code` del argumento `siginfo_t` que se pasa a un manejador de señales `SA_SIGINFO` es un valor (no una máscara de bits) que indica por qué se envió esta señal. Para un evento de `ptrace(2)`, `si_code` contendrá `SIGTRAP` y tendrá el evento ptrace en el byte alto:

```
(SIGTRAP | PTRACE_EVENT_foo << 8).
```

Para un evento que no sea de `ptrace(2)`, los valores que pueden aparecer en `si_code` se describen en el resto de esta subsección. Desde glibc 2.20, las definiciones de la mayoría de estos símbolos se obtienen de `<signal.h>` definiendo macros de prueba de características (antes de incluir *cualquier* archivo de cabecera) del modo siguiente:

- `_XOPEN_SOURCE` con el valor 500 o superior;
- `_XOPEN_SOURCE` y `_XOPEN_SOURCE_EXTENDED`; o
- `_POSIX_C_SOURCE` con el valor 200809L o superior.

Para las constantes `TRAP_*`, las definiciones de los símbolos solo se proporcionan en los dos primeros casos. Antes de glibc 2.20 no se requerían macros de prueba de características para obtener estos símbolos.

Para una señal ordinaria, la siguiente lista muestra los valores que se pueden colocar en `si_code` para cualquier señal, junto con el motivo por el que se generó la señal.

`SI_USER`

: `kill(2)`.

`SI_KERNEL`

: Enviada por el núcleo.

`SI_QUEUE`

: `sigqueue(3)`.

`SI_TIMER`

: Expiró un temporizador POSIX, de `setitimer(2)` o de `alarm(2)`.

`SI_MESGQ` (desde Linux 2.6.6)

: Cambió el estado de una cola de mensajes POSIX; véase `mq_notify(3)`.

`SI_ASYNCIO`

: Finalizó una operación de E/S asíncrona (AIO).

`SI_SIGIO`

: `SIGIO` puesta en cola (solo hasta Linux 2.2; a partir de Linux 2.4, `SIGIO`/`SIGPOLL` rellena `si_code` como se describe más abajo).

`SI_TKILL` (desde Linux 2.4.19)

: `tkill(2)` o `tgkill(2)`.

`SI_ASYNCNL`

: Finalizó una resolución asíncrona de nombres.

Los siguientes valores se pueden colocar en `si_code` para una señal `SIGILL`:

`ILL_ILLOPC`

: Código de operación no válido.

`ILL_ILLOPN`

: Operando no válido.

`ILL_ILLADR`

: Modo de direccionamiento no válido.

`ILL_ILLTRP`

: Trampa no válida.

`ILL_PRVOPC`

: Código de operación privilegiado.

`ILL_PRVREG`

: Registro privilegiado.

`ILL_COPROC`

: Error del coprocesador.

`ILL_BADSTK`

: Error interno de pila.

Los siguientes valores se pueden colocar en `si_code` para una señal `SIGFPE`:

`FPE_INTDIV`

: División entera por cero.

`FPE_INTOVF`

: Desbordamiento de entero.

`FPE_FLTDIV`

: División en coma flotante por cero.

`FPE_FLTOVF`

: Desbordamiento en coma flotante.

`FPE_FLTUND`

: Subdesbordamiento en coma flotante (underflow).

`FPE_FLTRES`

: Resultado inexacto en coma flotante.

`FPE_FLTINV`

: Operación de coma flotante no válida.

`FPE_FLTSUB`

: Subíndice fuera de rango.

`FPE_FLTUNK` (desde Linux 4.17)

: Excepción de coma flotante no diagnosticada.

`FPE_CONDTRAP` (solo PARISC)

: Trampa al cumplirse una condición.

Los siguientes valores se pueden colocar en `si_code` para una señal `SIGSEGV`:

`SEGV_MAPERR`

: Dirección no mapeada a un objeto.

`SEGV_ACCERR`

: Permisos no válidos para el objeto mapeado.

`SEGV_BNDERR` (desde Linux 3.19)

: Fallo en las comprobaciones de límites de dirección.

`SEGV_PKUERR` (desde Linux 4.6)

: Las claves de protección de memoria denegaron el acceso. Véase `pkeys(7)`. La clave de protección aplicada a este acceso está disponible mediante `si_pkey`.

`SEGV_ACCADI` (desde Linux 4.17; solo SPARC)

: La integridad de datos de aplicaciones (Application Data Integrity) no está habilitada para el objeto mapeado.

`SEGV_ADIDERR` (desde Linux 4.17; solo SPARC)

: Error disruptivo de detección de corrupción de memoria (Disrupting Memory Corruption Detection).

`SEGV_ADIPERR` (desde Linux 4.17; solo SPARC)

: Excepción precisa de detección de corrupción de memoria (Precise Memory Corruption Detection).

`SEGV_MTEAERR` (desde Linux 5.10; solo ARM)

: Error asíncrono de la extensión de etiquetado de memoria (Memory Tagging Extension).

`SEGV_MTESERR` (desde Linux 5.10; solo ARM)

: Excepción síncrona de la extensión de etiquetado de memoria (Memory Tagging Extension).

`SEGV_CPERR` (desde Linux 6.10)

: Fallo de protección de control.

Los siguientes valores se pueden colocar en `si_code` para una señal `SIGBUS`:

`BUS_ADRALN`

: Alineación de dirección no válida.

`BUS_ADRERR`

: Dirección física inexistente.

`BUS_OBJERR`

: Error de hardware específico del objeto.

`BUS_MCEERR_AR` (desde Linux 2.6.32)

: Error de memoria de hardware consumido en una comprobación de máquina (machine check); se requiere actuar.

`BUS_MCEERR_AO` (desde Linux 2.6.32)

: Error de memoria de hardware detectado en el proceso, pero no consumido; la actuación es opcional.

Los siguientes valores se pueden colocar en `si_code` para una señal `SIGTRAP`:

`TRAP_BRKPT`

: Punto de interrupción del proceso.

`TRAP_TRACE`

: Trampa de trazado del proceso.

`TRAP_BRANCH` (desde Linux 2.4; solo IA64)

: Trampa por un salto tomado por el proceso.

`TRAP_HWBKPT` (desde Linux 2.4; solo IA64)

: Punto de interrupción o punto de vigilancia de hardware.

`TRAP_UNK` (desde Linux 4.18)

: Trampa no diagnosticada.

`TRAP_PERF` (desde Linux 5.13 y glibc 2.43)

: Evento de perf con `sigtrap=1`.

Los siguientes valores se pueden colocar en `si_code` para una señal `SIGCHLD`:

`CLD_EXITED`

: El proceso hijo ha terminado.

`CLD_KILLED`

: Se mató al proceso hijo.

`CLD_DUMPED`

: El proceso hijo terminó de forma anómala.

`CLD_TRAPPED`

: El proceso hijo trazado ha incurrido en una trampa.

`CLD_STOPPED`

: El proceso hijo se ha detenido.

`CLD_CONTINUED` (desde Linux 2.6.9)

: El proceso hijo que estaba detenido ha reanudado su ejecución.

Los siguientes valores se pueden colocar en `si_code` para una señal `SIGIO`/`SIGPOLL`:

`POLL_IN`

: Datos de entrada disponibles.

`POLL_OUT`

: Búferes de salida disponibles.

`POLL_MSG`

: Mensaje de entrada disponible.

`POLL_ERR`

: Error de E/S.

`POLL_PRI`

: Entrada de alta prioridad disponible.

`POLL_HUP`

: Dispositivo desconectado.

Los siguientes valores se pueden colocar en `si_code` para una señal `SIGSYS`:

`SYS_SECCOMP` (desde Linux 3.5 y glibc 2.43)

: Provocado por una regla de un filtro de `seccomp(2)`.

`SYS_USER_DISPATCH` (desde Linux 5.11 y glibc 2.43)

: Se activó el despacho de llamadas al sistema en espacio de usuario (Syscall User Dispatch).

El siguiente valor se puede colocar en `si_code` para una señal `SIGEMT`:

`EMT_TAGOVF` (solo SPARC)

: Desbordamiento de etiqueta.

### Comprobación dinámica de la compatibilidad con bits de indicadores

La llamada `sigaction()` en Linux acepta sin error bits desconocidos establecidos en `act->sa_flags`. El comportamiento del núcleo a partir de Linux 5.11 consiste en que una segunda llamada a `sigaction()` borra los bits desconocidos de `oldact->sa_flags`. Sin embargo, históricamente una segunda llamada a `sigaction()` solía dejar esos bits establecidos en `oldact->sa_flags`.

Esto significa que no se puede detectar la compatibilidad con nuevos indicadores comprobando simplemente si un indicador está establecido en `sa_flags`; un programa debe comprobar que `SA_UNSUPPORTED` se ha borrado antes de confiar en el contenido de `sa_flags`.

Puesto que no se puede garantizar el comportamiento del manejador de señales si la comprobación no tiene éxito, es prudente bloquear la señal afectada mientras se registra el manejador y se realiza la comprobación o, cuando esto no es posible (por ejemplo, si la señal es síncrona), efectuar la segunda llamada a `sigaction()` en el propio manejador de señales.

En los núcleos que no admiten un indicador determinado, el comportamiento del núcleo es como si no se hubiese establecido el indicador, incluso si se estableció en `act->sa_flags`.

No se puede comprobar de forma fiable mediante este mecanismo la compatibilidad con los indicadores `SA_NOCLDSTOP`, `SA_NOCLDWAIT`, `SA_SIGINFO`, `SA_ONSTACK`, `SA_RESTART`, `SA_NODEFER`, `SA_RESETHAND` y, si está definido por la arquitectura, `SA_RESTORER`, porque se introdujeron antes de Linux 5.11. Sin embargo, en general los programas pueden suponer que estos indicadores están admitidos, pues todos lo están desde Linux 2.6, que se publicó en el año 2003.

Véase EJEMPLOS más abajo para una demostración del uso de `SA_UNSUPPORTED`.

## Valor de retorno

`sigaction()` devuelve 0 en caso de éxito; en caso de error se devuelve -1 y se establece `errno` para indicar el error.

## Errores

`EFAULT`

: `act` u `oldact` apunta a memoria que no es una parte válida del espacio de direcciones del proceso.

`EINVAL`

: Se especificó una señal no válida. Este error también se genera si se intenta cambiar la acción de `SIGKILL` o `SIGSTOP`, que no se pueden capturar ni ignorar.

## Versiones

### Diferencias entre la biblioteca C y el núcleo

La función envoltorio de glibc para `sigaction()` devuelve un error (`EINVAL`) ante los intentos de cambiar la disposición de las dos señales de tiempo real utilizadas internamente por la implementación de hilos NPTL. Véase `nptl(7)` para más detalles.

En las arquitecturas en las que el trampolín de señales reside en la biblioteca C, la función envoltorio de glibc para `sigaction()` coloca la dirección del código del trampolín en el campo `act.sa_restorer` y establece el indicador `SA_RESTORER` en el campo `act.sa_flags`. Véase `sigreturn(2)`.

La llamada al sistema original de Linux se denominaba `sigaction()`. Sin embargo, con la incorporación de las señales de tiempo real en Linux 2.2, el tipo `sigset_t` de tamaño fijo de 32 bits que admitía aquella llamada al sistema dejó de ser adecuado. Por ello se añadió una nueva llamada al sistema, `rt_sigaction()`, para admitir un tipo `sigset_t` de mayor tamaño. La nueva llamada al sistema recibe un cuarto argumento, `size_t sigsetsize`, que especifica el tamaño en bytes de los conjuntos de señales en `act.sa_mask` y `oldact.sa_mask`. Actualmente este argumento debe tener el valor `sizeof(sigset_t)` (en caso contrario, se produce el error `EINVAL`). La función envoltorio `sigaction()` de glibc oculta estos detalles, llamando de forma transparente a `rt_sigaction()` cuando el núcleo la proporciona.

## Estándares

POSIX.1-2024.

## Historia

POSIX.1-2001, SVr4.

POSIX.1-1990 no permitía establecer la acción de `SIGCHLD` a `SIG_IGN`. POSIX.1-2001 y posteriores permiten esta posibilidad, de modo que se puede utilizar el hecho de ignorar `SIGCHLD` para evitar la creación de zombis (véase `wait(2)`). No obstante, el comportamiento histórico de BSD y de System V al ignorar `SIGCHLD` difiere, por lo que el único método completamente portable para garantizar que los procesos hijos terminados no se conviertan en zombis es capturar la señal `SIGCHLD` y efectuar una llamada a `wait(2)` o similar.

POSIX.1-1990 solo especificaba `SA_NOCLDSTOP`. POSIX.1-2001 añadió `SA_NOCLDWAIT`, `SA_NODEFER`, `SA_ONSTACK`, `SA_RESETHAND`, `SA_RESTART` y `SA_SIGINFO` como extensiones XSI. POSIX.1-2008 trasladó `SA_NODEFER`, `SA_RESETHAND`, `SA_RESTART` y `SA_SIGINFO` a las especificaciones de base. El uso de estos últimos valores en `sa_flags` puede ser menos portable en aplicaciones destinadas a implementaciones UNIX más antiguas.

El indicador `SA_RESETHAND` es compatible con el indicador de SVr4 del mismo nombre.

El indicador `SA_NODEFER` es compatible con el indicador de SVr4 del mismo nombre en los núcleos 1.3.9 y posteriores. En núcleos más antiguos, la implementación de Linux permitía la recepción de cualquier señal, no solo la señal cuya acción estábamos instalando (lo que anulaba en la práctica cualquier configuración de `sa_mask`).

## Notas

Un proceso hijo creado mediante `fork(2)` hereda una copia de las disposiciones de señales de su padre. Durante un `execve(2)`, las disposiciones de las señales manejadas se restablecen a la predeterminada; las disposiciones de las señales ignoradas permanecen inalteradas.

Según POSIX, el comportamiento de un proceso es indefinido después de ignorar una señal `SIGFPE`, `SIGILL` o `SIGSEGV` que no haya sido generada mediante `kill(2)` o `raise(3)`. La división entera por cero tiene un resultado indefinido. En algunas arquitecturas generará una señal `SIGFPE`. (Dividir el entero más negativo por -1 también puede generar `SIGFPE`). Ignorar esta señal podría dar lugar a un bucle infinito.

Se puede llamar a `sigaction()` con un segundo argumento NULL para consultar el manejador actual de la señal. También se puede utilizar para comprobar si una señal dada es válida en la máquina actual, llamándola con el segundo y el tercer argumento NULL.

No es posible bloquear `SIGKILL` ni `SIGSTOP` (especificándolas en `sa_mask`). Los intentos de hacerlo se ignoran silenciosamente.

Véase `sigsetops(3)` para más detalles sobre la manipulación de conjuntos de señales.

Véase `signal-safety(7)` para una lista de funciones seguras frente a señales asíncronas (async-signal-safe) que se pueden invocar de forma segura desde un manejador de señales.

POSIX solo garantiza `SI_TIMER` para las señales creadas mediante `timer_create(2)`. Las implementaciones pueden proporcionarlo también para otros tipos de temporizadores. El comportamiento de Linux coincide con el de NetBSD.

### Sin documentar

Antes de la introducción de `SA_SIGINFO`, también era posible obtener información adicional sobre la señal. Se hacía proporcionando un manejador de señales `sa_handler` con un segundo argumento de tipo `struct sigcontext`, que es la misma estructura que se pasa en el campo `uc_mcontext` de la estructura `ucontext` que se pasa (mediante un puntero) en el tercer argumento del manejador `sa_sigaction`. Véanse las fuentes relevantes del núcleo Linux para más detalles. Este uso es actualmente obsoleto.

## Fallos

Cuando se entrega una señal resultante de una excepción de hardware a un manejador `SA_SIGINFO`, el núcleo no siempre proporciona valores significativos para todos los campos de `siginfo_t` relevantes para esa señal. Por ejemplo, cuando se invoca la instrucción `int` de x86 con un argumento prohibido (cualquier número distinto de 3 o 128), se entrega una señal `SIGSEGV`, pero el `siginfo_t` pasado al manejador de señales tiene todos sus campos, salvo `si_signo` y `si_code`, establecidos a cero, incluso si deberían estar establecidos otros campos (por ejemplo, `si_addr` debería ser distinto de cero para todas las señales `SIGSEGV`).

Hasta Linux 2.6.13 inclusive, especificar `SA_NODEFER` en `sa_flags` impedía enmascarar durante la ejecución del manejador no solo la señal entregada, sino también las señales especificadas en `sa_mask`. Este fallo se corrigió en Linux 2.6.14.

## Ejemplos

Véase `mprotect(2)`.

### Comprobación de la compatibilidad con indicadores

El siguiente programa de ejemplo termina con el estado `EXIT_SUCCESS` si se determina que `SA_EXPOSE_TAGBITS` está admitido y con `EXIT_FAILURE` en caso contrario.

```
#include <signal.h>
#include <stdio.h>
#include <stdlib.h>
#include <unistd.h>
static void
handler(int signo, siginfo_t *info, void *context)
{

    struct sigaction oldact;

    if (sigaction(SIGSEGV, NULL, &oldact) == -1

        || (oldact.sa_flags & SA_UNSUPPORTED)

        || !(oldact.sa_flags & SA_EXPOSE_TAGBITS))

    {

        _exit(EXIT_FAILURE);

    }

    _exit(EXIT_SUCCESS);
}
int
main(void)
{

    struct sigaction act = { 0 };

    act.sa_flags = SA_SIGINFO | SA_UNSUPPORTED | SA_EXPOSE_TAGBITS;

    act.sa_sigaction = &handler;

    if (sigaction(SIGSEGV, &act, NULL) == -1) {

        perror("sigaction");

        exit(EXIT_FAILURE);

    }

    raise(SIGSEGV);
}
```

## Véase también

`kill(1)`, `kill(2)`, `pause(2)`, `pidfd_send_signal(2)`, `restart_syscall(2)`, `seccomp(2)`, `sigaltstack(2)`, `signal(2)`, `signalfd(2)`, `sigpending(2)`, `sigprocmask(2)`, `sigreturn(2)`, `sigsuspend(2)`, `wait(2)`, `killpg(3)`, `raise(3)`, `siginterrupt(3)`, `sigqueue(3)`, `sigsetops(3)`, `sigvec(3)`, `core(5)`, `signal(7)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->

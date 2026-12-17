# sigaction(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/sigaction.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 1994-1995, Mike Battersby <mib@deakin.edu.au>; Copyright 2004-2005, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/sigaction.2`; SHA-256 `f43c759f9f13f65c365744a97ec9e227a73d5a0fab7ee3e1ad2ed33a89d27c0a`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 13; segmentos con conservación literal por fragmentos: 11.

## Nombre

`sigaction, rt_sigaction` - examinar y cambiar una acción de señal

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <signal.h>
```

```
int sigaction(int signum,
              const struct sigaction *_Nullable restrict act,
              struct sigaction *_Nullable restrict oldact);
```

Requisitos para el análisis de imágenes para el macro (ver `feature_test_macros(7)`):

`sigaction()`:

```


    _POSIX_C_SOURCE
```

`siginfo_t`:

```


    _POSIX_C_SOURCE >= 199309L
```

## Descripción

La llamada al sistema `sigaction()` se utiliza para cambiar la acción que se realiza mediante un proceso de recepción de una señal específica. (Ver `signal(7)` para una visión general de las señales.)

`signum` especifica la señal y puede ser cualquier señal válida excepto `SIGKILL` y `SIGSTOP`.

Si `act` no es-`NULL`, la nueva acción para señal `signum` se instala desde `act`. Si `oldact` no es-`NULL`, la acción anterior se guarda en `oldact`.

La estructura `sigaction` se define como algo como:

```
struct sigaction {

    void     (*sa_handler)(int);

    void     (*sa_sigaction)(int, siginfo_t *, void *);

    sigset_t   sa_mask;

    int        sa_flags;

    void     (*sa_restorer)(void);
};
```

En algunas arquitecturas interviene una unión (`union`): no asigne valores simultáneamente a `sa_handler` y `sa_sigaction`.

El campo `sa_restorer` no está destinado a uso de la aplicación. (`POSIX` no especifica un campo `sa_restorer`.) Algunos detalles adicionales del propósito de este campo se pueden encontrar en `sigreturn(2)`.

`sa_handler` especifica la acción que se asocia con `signum` y puede ser una de las siguientes:

•

: `SIG_DFL` para la acción predeterminada.

•

: `SIG_IGN` para ignorar esta señal.

•

: Un puntero a una función de manejo de señales. Esta función recibe el número de señal como su único argumento.

Si `SA_SIGINFO` se especifica en `sa_flags`, entonces `sa_sigaction` (en lugar de `sa_handler`) especifica la función de dirección de señal para `signum`. Esta función recibe tres argumentos, como se describe a continuación.

`sa_mask` especifica una máscara de señales que deben ser bloqueadas (es decir, agregada a la máscara de señal del hilo en el que se invoca el manipulador de señal) durante la ejecución del manipulador de señal. Además, la señal que activa el manejador será bloqueada, a menos que se utilice el indicador `SA_NODEFER`.

`sa_flags` especifica un conjunto de indicadores que modifican el comportamiento de la señal. Se forma por el bitwise OR de cero o más de los siguientes:

`SA_NOCLDSTOP`

: Si `signum` es `SIGCHLD`, no recibe notificación cuando se detienen los procesos infantiles (es decir, cuando reciben uno de `SIGSTOP`, `SIGTSTP`, `SIGTTIN`, o `SIGTTOU`) o reanuden (es decir, reciben `SIGCONT`) (ver `wait(2)`). Esta indicador es significativa sólo cuando se establece un manipulador para `SIGCHLD`.

`SA_NOCLDWAIT` (desde Linux 2.6)

: Si `signum` es `SIGCHLD`, no transforme a los niños en zombies cuando terminan. Vea también `waitpid(2)`. Esta indicador es significativa sólo cuando se establece un manejador para `SIGCHLD`, o cuando se establece la disposición de esa señal a `SIG_DFL`.

: Si el indicador `SA_NOCLDWAIT` se establece al establecer un manejador para `SIGCHLD`, `POSIX.1` deja sin especificar si se genera una señal `SIGCHLD` cuando se termina un proceso de niño. En Linux, se genera una señal `SIGCHLD` en este caso; en algunas otras implementaciones, no lo es.

`SA_NODEFER`

: No agregue la señal a la máscara de señal del hilo mientras el manejador está ejecutando, a menos que la señal se especifique en `act.sa_mask`. En consecuencia, una instancia adicional de la señal puede ser entregado al hilo mientras está ejecutando el manejador. Esta indicador es significativa sólo cuando se establece un manipulador de señal.

: `SA_NOMASK` es un sinónimo obsoleto y no estándar para esta indicador.

`SA_ONSTACK`

: Llame al controlador de señal en una pila de señal alternativa proporcionada por `sigaltstack(2)`. Si una pila alternativa no está disponible, se utilizará la pila predeterminada. Esta indicador es significativa sólo cuando se establece un controlador de señal.

`SA_RESETHAND`

: Restaurar la acción de señal al predeterminado al entrar al manipulador de señal. Esta indicador es significativa sólo cuando se establece un manipulador de señal.

: `SA_ONESHOT` es un sinónimo obsoleto y no estándar para esta indicador.

`SA_RESTART`

: Proporcionar comportamiento compatible con `BSD` señal semántica haciendo que ciertas llamadas al sistema sean reparables a través de las señales. Esta indicador sólo tiene sentido cuando se establece un manipulador de señal. `signal(7)` para una discusión de la llamada al sistema de reiniciación.

`SA_RESTORER`

: No está destinado al uso por aplicaciones. Este indicador lo utilizan bibliotecas C para indicar que el campo `sa_restorer` contiene la dirección de un «trampolín de señales». Véase `sigreturn(2)` para más detalles.

`SA_SIGINFO` (desde Linux 2.2)

: El manipulador de señales toma tres argumentos, no uno. En este caso, `sa_sigaction` debe ser fijado en lugar de `sa_handler`. Esta indicador es significativa sólo cuando se establece un manipulador de señal.

`SA_UNSUPPORTED` (desde Linux 5.11)

: Se utiliza para sonda dinámica para soporte de bits de indicador.

: Si un intento de registrar un manejador tiene éxito con esta indicador establecida en `act->sa_flags` junto con otras indicadores que son potencialmente no compatibles por el núcleo, y una llamada inmediatamente posterior `sigaction()` que especifica el mismo número de señal y con un argumento no-`NULL` `oldact` rinde `SA_UNSUPPORTED` `clear` en `oldact->sa_flags`, entonces `oldact->sa_flags` puede ser utilizado como un bitmask describiendo cuál de los hechos potencialmente no soportados Vea la sección "Probación Dinámica para soporte de bits de indicador" abajo para más detalles.

`SA_EXPOSE_TAGBITS` (desde Linux 5.11)

: Normalmente, cuando se entrega una señal, se limpia un conjunto de bits de etiquetas de arquitectura específica desde el campo `si_addr` de `siginfo_t`. Si esta indicador está establecida, un subconjunto de arquitectura específico de los bits de etiquetas se conservará en `si_addr`.

: Programas que necesitan ser compatibles con versiones Linux mayores de 5.11 deben usar `SA_UNSUPPORTED` para la sonda de soporte.

### El argumento `siginfo_t` a un manipulador `SA_SIGINFO`

Cuando el indicador `SA_SIGINFO` se especifica en `act.sa_flags`, la dirección del manipulador de señal se transmite a través del campo `act.sa_sigaction`. Este manejador toma tres argumentos, como sigue:

```
void
handler(int sig, siginfo_t *info, void *ucontext)
{

    ...
}
```

Estos tres argumentos son los siguientes

`sig`

: El número de la señal que causó invocación del manejador.

`info`

: Un puntero a `siginfo_t`, que es una estructura que contiene más información sobre la señal, como se describe a continuación.

`ucontext`

: Esta es una puntero a una estructura `ucontext_t`, lanzada a *void **. La estructura señalada por este campo contiene información de contexto de señal que fue guardada en la pila de espacio-usuario por el núcleo; para detalles, véase `sigreturn(2)`. Más información sobre la estructura `ucontext_t` se puede encontrar en `getcontext(3)` y `signal(7)`. Comúnmente, la función handler no hace uso alguno del tercer argumento.

El tipo de datos `siginfo_t` es una estructura con los siguientes campos:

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

`si_signo`, `si_errno` y `si_code` se definen para todas las señales. (`si_errno` generalmente no se usa en Linux.) El resto de la estructura puede ser un sindicato, de modo que uno debe leer solamente los campos que son significativos para la señal dada:

•

: Las señales enviadas con `kill(2)` y `sigqueue(3)` rellenan `si_pid` y `si_uid`. Además, las señales enviadas con `sigqueue(3)` rellenan `si_int` y `si_ptr` con los valores especificados por el remitente de la señal; véase `sigqueue(3)` para más detalles.

•

: Signales enviados por `POSIX`.1b temporizadores (desde Linux 2.6) relleno `si_overrun` y `si_timerid`. El `si_timerid` campo es un ID interno utilizado por el kernel para identificar el temporizador; no es el mismo que el ID de temporizador devuelto por el `timer_create(2)`. El `si_overrun` campo es el recuento de sobrecostos del temporizador; esta es la misma información que se obtiene por una llamada a `timer_getoverrun(2)`. Estos campos son extensiones Linux no estándar.

•

: Las señales enviadas para la notificación de la cola de mensajes (ver la descripción de `SIGEV_SIGNAL` en `mq_notify(3)`) rellenan `si_int`/`si_ptr`, con el `sigev_value` suministrado a `mq_notify(3)`; `si_pid`, con el ID de proceso del remitente de mensajes; y `si_uid`, con el ID de usuario real del remitente de mensajes.

•

: `SIGCHLD` llena `si_pid`, `si_uid`, `si_status`, `si_utime`, y `si_stime`, proporcionando información sobre el niño. El campo `si_pid` es el ID de proceso del niño; `si_uid` es el ID de usuario real del niño. El campo `si_status` contiene el estado de salida del niño (si `si_code` es `CLD_EXITED`), o el número de señal que causó el proceso. Los `si_utime` y `si_stime` contienen el usuario y el sistema `CPU` tiempo utilizado por el proceso infantil; estos campos no incluyen los tiempos utilizados por los niños esperados (a diferencia de `getrusage(2)` y `times(2)`). Hasta Linux 2.6, y desde Linux 2.6.27, estos campos informan `CPU` tiempo en unidades de `sysconf(_SC_CLK_TCK)`. En Linux 2.6 kernels antes de Linux 2.6.27, un error significaba que estos campos reportaron tiempo en unidades del sistema (configurable) jiffy (ver `time(7)`).

•

: `SIGILL`, `SIGFPE`, `SIGSEGV`, `SIGBUS`, y `SIGTRAP` rellenar `si_addr` con la dirección de la falla. En algunas arquitecturas, estas señales también llenan el campo `si_trapno`.

: Algunos suberrores de `SIGBUS`, en particular `BUS_MCEERR_AO` y `BUS_MCEERR_AR`, también rellenan `si_addr_lsb`. Este campo indica el bit menos significativo de la dirección reportada y por lo tanto el alcance de la corrupción. Por ejemplo, si una página completa fue corrompida, `si_addr_lsb` contiene `log2(sysconf(_SC_PAGESIZE))`. Cuando `SIGTRAP` se entrega en respuesta a un evento `ptrace(2)` (`PTRACE_EVENT_foo`), `si_addr` no es poblada, pero `si_pid` y `si_uid` son pobladas con el ID de proceso y ID de usuario correspondientes responsables de entregar la trampa. En el caso de `seccomp(2)`, el trazado se mostrará como entrega del evento. `BUS_MCEERR_`* y `si_addr_lsb` son extensiones específicas para Linux.

: El suberror `SEGV_BNDERR` de `SIGSEGV` populates `si_lower` y `si_upper`.

: El suberror `SEGV_PKUERR` de `SIGSEGV` populates `si_pkey`.

•

: `SIGIO`/`SIGPOLL` (los dos nombres son sinónimos en Linux) se llenan `si_band` y `si_fd`. El `si_band` evento es una máscara de bit que contiene los mismos valores que se llenan en el `revents` sobre el terreno por `poll(2)`. El `si_fd` campo indica el descriptor de archivos para el que ocurrió el evento I/O; para más detalles, vea la descripción `F_SETSIG` in in ingles `fcntl(2)`.

•

: `SIGSYS`, generado (desde Linux 3.5) cuando un filtro seccomp devuelve `SECCOMP_RET_TRAP`, se llena en `si_call_addr`, `si_syscall`, `si_arch`, `si_errno`, y otros campos como se describe en `seccomp(2)`.

### El campo `si_code`

El campo `si_code` dentro del argumento `siginfo_t` que se transmite a un manipulador de señal `SA_SIGINFO` es un valor (no una máscara de bit) indicando por qué se envió esta señal. Para un evento `ptrace(2)`, `si_code` contendrá `SIGTRAP` y tendrá el evento ptrace en el alto byte:

```
(SIGTRAP | PTRACE_EVENT_foo << 8).
```

Para un evento no-`ptrace(2)`, los valores que pueden aparecer en `si_code` se describen en el resto de esta sección. Desde glibc 2.20, las definiciones de la mayoría de estos símbolos se obtienen de `<signal.h>` definiendo macros de prueba de características (antes de incluir cualquier archivo de cabecera) como sigue:

•

: `_XOPEN_SOURCE` con el valor 500 o mayor;

•

: `_XOPEN_SOURCE` y `_XOPEN_SOURCE_EXTENDED`; o

•

: `_POSIX_C_SOURCE` con el valor 200809L o mayor.

Para las constantes `TRAP_`*, las definiciones de símbolo se proporcionan sólo en los dos primeros casos. Antes de glibc 2.20, no se requerían macros de prueba de características para obtener estos símbolos.

Para una señal regular, la siguiente lista muestra los valores que se pueden colocar en `si_code` para cualquier señal, junto con la razón por la que se generó la señal.

`SI_USER`

: `kill(2)`.

`SI_KERNEL`

: Enviado por el núcleo.

`SI_QUEUE`

: `sigqueue(3)`.

`SI_TIMER`

: `POSIX`, o `setitimer(2)` o `alarm(2)` temporizador expirado.

`SI_MESGQ` (desde Linux 2.6.6)

: `POSIX` mensaje estado de cola cambiado; ver `mq_notify(3)`.

`SI_ASYNCIO`

: `AIO` completado.

`SI_SIGIO`

: `SIGIO` encolada (solo hasta Linux 2.2; desde Linux 2.4, `SIGIO`/`SIGPOLL` rellena `si_code` como se describe a continuación).

`SI_TKILL` (desde Linux 2.4.19)

: `tkill(2)` o `tgkill(2)`.

`SI_ASYNCNL`

: Async name lookup completion.

Los siguientes valores se pueden colocar en `si_code` para una señal `SIGILL`:

`ILL_ILLOPC`

: Ocodificación ilegal.

`ILL_ILLOPN`

: Operador ilegal.

`ILL_ILLADR`

: Modo de abordaje ilegal.

`ILL_ILLTRP`

: Una trampa ilegal.

`ILL_PRVOPC`

: Oopcode prerrogado.

`ILL_PRVREG`

: Registro prerrogado.

`ILL_COPROC`

: Error de coprocesador.

`ILL_BADSTK`

: Error de pila interna.

Los siguientes valores se pueden colocar en `si_code` para una señal `SIGFPE`:

`FPE_INTDIV`

: Dividencia de enteros por cero.

`FPE_INTOVF`

: Rebosa de entero.

`FPE_FLTDIV`

: Dividencia de punto flotante por cero.

`FPE_FLTOVF`

: Desbordamiento de punto flotante.

`FPE_FLTUND`

: Desbordamiento de punto flotante.

`FPE_FLTRES`

: Resultado inexacto de punto flotante.

`FPE_FLTINV`

: Operación inválida de punto de inundación.

`FPE_FLTSUB`

: Subscript out of range.

`FPE_FLTUNK` (desde Linux 4.17)

: Excepción de punto flotante no diagnosticada.

`FPE_CONDTRAP` (solo PARISC)

: Trampa con condición.

Los siguientes valores se pueden colocar en `si_code` para una señal `SIGSEGV`:

`SEGV_MAPERR`

: Dirección no mapeada para el objeto.

`SEGV_ACCERR`

: Permisos inválidos para objeto mapeado.

`SEGV_BNDERR` (desde Linux 3.19)

: Controles de destino fallados.

`SEGV_PKUERR` (desde Linux 4.6)

: El acceso fue denegado por las llaves de protección de memoria. Ver `pkeys(7)`. La clave de protección que se aplicó a este acceso está disponible a través de `si_pkey`.

`SEGV_ACCADI` (desde Linux 4.17; solo SPARC)

: Datos de aplicación Integridad no activada para objeto mapeado.

`SEGV_ADIDERR` (desde Linux 4.17; solo SPARC)

: Descomposición de errores de detección de corrupción de memoria.

`SEGV_ADIPERR` (desde Linux 4.17; solo SPARC)

: Precisa de detección de corrupción de memoria.

`SEGV_MTEAERR` (desde Linux 5.10; solo ARM)

: Error de extensión de etiquetado de memoria asincrónico.

`SEGV_MTESERR` (desde Linux 5.10; solo ARM)

: Excepción síncrona de la extensión de etiquetado de memoria (Memory Tagging Extension).

`SEGV_CPERR` (desde Linux 6.10)

: Falla de protección de control.

Los siguientes valores se pueden colocar en `si_code` para una señal `SIGBUS`:

`BUS_ADRALN`

: Alineación de dirección inválida.

`BUS_ADRERR`

: Dirección física inexistente.

`BUS_OBJERR`

: Error de hardware específico de objetos.

`BUS_MCEERR_AR` (desde Linux 2.6.32)

: Error de memoria de hardware consumido en un cheque de máquina; acción necesaria.

`BUS_MCEERR_AO` (desde Linux 2.6.32)

: Error de memoria de hardware detectado en proceso pero no consumido; acción opcional.

Los siguientes valores se pueden colocar en `si_code` para una señal `SIGTRAP`:

`TRAP_BRKPT`

: Punto de ruptura del proceso.

`TRAP_TRACE`

: Trampa de traza de proceso.

`TRAP_BRANCH` (desde Linux 2.4; solo IA64)

: Proceso tomado trampa de rama.

`TRAP_HWBKPT` (desde Linux 2.4; solo IA64)

: Punto de ruptura / punto de mira.

`TRAP_UNK` (desde Linux 4.18)

: Una trampa sin diagnosticar.

`TRAP_PERF` (desde Linux 5.13 y glibc 2.43)

: Evento de perf con sigtrap=1.

Los siguientes valores se pueden colocar en `si_code` para una señal `SIGCHLD`:

`CLD_EXITED`

: El niño ha salido.

`CLD_KILLED`

: El niño fue asesinado.

`CLD_DUMPED`

: El niño terminó anormalmente.

`CLD_TRAPPED`

: El niño trazado ha atrapado.

`CLD_STOPPED`

: El niño se ha detenido.

`CLD_CONTINUED` (desde Linux 2.6.9)

: El niño detenido ha continuado.

Los siguientes valores se pueden colocar en `si_code` para una señal `SIGIO`/`SIGPOLL`:

`POLL_IN`

: Entrada de datos disponible.

`POLL_OUT`

: Hay buffers disponibles.

`POLL_MSG`

: Mensaje de entrada disponible.

`POLL_ERR`

: Error de I/O.

`POLL_PRI`

: Se dispone de una aportación de alta prioridad.

`POLL_HUP`

: Dispositivo desconectado.

Los siguientes valores se pueden colocar en `si_code` para una señal `SIGSYS`:

`SYS_SECCOMP` (desde Linux 3.5 y glibc 2.43)

: Provocado por una regla de filtro `seccomp(2)`.

`SYS_USER_DISPATCH` (desde Linux 5.11 y glibc 2.43)

: El envío de usuarios de Syscall se activa.

El siguiente valor se puede colocar en `si_code` para una señal `SIGEMT`:

`EMT_TAGOVF` (solo SPARC)

: Rebosa de la etiqueta.

### Probing dinámico para soporte de bits de indicador

La llamada `sigaction()` a Linux acepta bits desconocidos establecidos en `act->sa_flags` sin error. El comportamiento del kernel comenzando con Linux 5.11 es que un segundo `sigaction()` despeja bits desconocidos de `oldact->sa_flags`. Sin embargo, históricamente, una segunda llamada `sigaction()` normalmente dejaría esos bits en `oldact->sa_flags`.

Esto significa que el soporte para nuevas indicadores no puede ser detectado simplemente mediante pruebas para un indicador en `sa_flags`, y un programa debe probar que `SA_UNSUPPORTED` ha sido despejado antes de confiar en el contenido de `sa_flags`.

Como el comportamiento del manejador de señal no puede garantizarse a menos que el cheque pase, es prudente bloquear la señal afectada mientras registra el manejador y realiza el cheque en este caso, o donde esto no es posible, por ejemplo si la señal es sincronizada, emitir el segundo `sigaction()` en el manejador de señal en sí mismo.

En los núcleos que no soportan un indicador específica, el comportamiento del kernel es como si el indicador no fuera establecida, incluso si el indicador se fijó en `act->sa_flags`.

Las indicadores `SA_NOCLDSTOP`, `SA_NOCLDWAIT`, `SA_SIGINFO`, `SA_ONSTACK`, `SA_RESTART`, `SA_NODEFER`, `SA_RESETHAND`, y, si se define por la arquitectura, `SA_RESTORER` no se puede probar fiablemente para utilizar este mecanismo, porque fueron introducidos antes de Linux 5.11. Sin embargo, en general, los programas pueden asumir que estas indicadores son compatibles, ya que todas han sido compatibles desde Linux 2.6, que fue liberado en el año 2003.

Vea `EXAMPLES` abajo para una demostración del uso de `SA_UNSUPPORTED`.

## Valor de retorno

`sigaction()` devuelve 0 sobre el éxito; en error, -1 es devuelto, y `errno` se establece para indicar el error.

## Errores

`EFAULT`

: `act` o `oldact` apunta a la memoria que no es una parte válida del espacio de dirección de proceso.

`EINVAL`

: Se especificó una señal inválida. Esto también se generará si se intenta cambiar la acción para `SIGKILL` o `SIGSTOP`, que no puede ser capturada o ignorada.

## Versiones

### Diferencias de biblioteca/canal C

La función de envoltura glibc para `sigaction()` da un error (`EINVAL`) sobre intentos de cambiar la disposición de las dos señales en tiempo real utilizadas internamente por `NPTL` aplicación de hilo. Véase `nptl(7)` para detalles.

Sobre arquitecturas donde reside la trampolina de señal en la biblioteca C, la función de envoltura glibc `sigaction()` coloca la dirección del código trampolín en el `act.sa_restorer` campo y establece el `SA_RESTORER` indicador en `act.sa_flags` campo. `sigreturn(2)`.

La llamada original del sistema Linux fue nombrada `sigaction()`. Sin embargo, con la adición de señales en tiempo real en Linux 2.2, el tamaño fijo, 32-bito `sigset_t` tipo apoyado por esa llamada al sistema ya no era adecuado para su propósito. `rt_sigaction()`, se añadió para apoyar una ampliación `sigset_t` La nueva llamada al sistema toma un cuarto argumento, `size_t sigsetsize`, que especifica el tamaño en bytes de la señal se establece en `act.sa_mask` y `oldact.sa_mask`. Este argumento es actualmente necesario para tener el valor `sizeof(sigset_t)` (o el error `EINVAL` resultados). La función glibc `sigaction()` wrapper esconde estos detalles de nosotros, llamando transparentemente a `rt_sigaction()` cuando el kernel lo proporciona.

## Estándares

`POSIX.1`-2024.

## Historia

`POSIX.1`2001, SVr4.

`POSIX.1`-1990 de la acción para `SIGCHLD` a `SIG_IGN`. `POSIX.1`-2001 y más tarde permitir esta posibilidad, para que ignorar `SIGCHLD` se puede utilizar para prevenir la creación de zombis (ver `wait(2)`). Sin embargo, el histórico `BSD` y comportamientos del sistema V para ignorar `SIGCHLD` diferente, de modo que el único método completamente portátil de asegurar que los niños terminados no se conviertan en zombis es atrapar el `SIGCHLD` señal y realizar a `wait(2)` o similar.

`POSIX.1`-1990 especificado únicamente `SA_NOCLDSTOP`. `POSIX.1`-2001 añadido `SA_NOCLDWAIT`, `SA_NODEFER`, `SA_ONSTACK`, `SA_RESETHAND`, `SA_RESTART`, y `SA_SIGINFO` como `XSI` extensiones. `POSIX.1`-2008 movido `SA_NODEFER`, `SA_RESETHAND`, `SA_RESTART`, y `SA_SIGINFO` a las especificaciones de base. El uso de estos últimos valores en `sa_flags` puede ser menos portátil en aplicaciones destinadas a implementaciones más antiguas `UNIX`.

La indicador `SA_RESETHAND` es compatible con el indicador SVr4 del mismo nombre.

La indicador `SA_NODEFER` es compatible con el indicador SVr4 del mismo nombre bajo kernels 1.3.9 y más tarde. En los núcleos más antiguos la implementación de Linux permitió la recepción de cualquier señal, no sólo la que estamos instalando (realmente sobrescribiendo cualquier configuración `sa_mask`).

## Notas

Un niño creado a través de `fork(2)` hereda una copia de las disposiciones de señal de su padre. Durante una `execve(2)`, las disposiciones de las señales manejadas se reasientan al defecto; las disposiciones de las señales ignoradas se dejan sin cambios.

Según `POSIX`, el comportamiento de un proceso no se define después de que ignore a `SIGFPE`, `SIGILL`, o `SIGSEGV` señal que no fue generada por `kill(2)` o `raise(3)`. La división entero por cero tiene un resultado indefinido. En algunas arquitecturas generará una señal `SIGFPE`. (También dividir el entero más negativo por -1 puede generar `SIGFPE` señal.) Igno

`sigaction()` se puede llamar con un segundo argumento `NULL` para consultar el controlador de señal actual. También se puede utilizar para comprobar si una señal dada es válida para la máquina actual llamando con `NULL` segundo y tercer argumentos.

No es posible bloquear `SIGKILL` o `SIGSTOP` (por especificarlos en `sa_mask`). Los intentos de hacerlo son ignorados silenciosamente.

Vea `sigsetops(3)` para más detalles sobre la manipulación de conjuntos de señales.

Vea `signal-safety(7)` para una lista de las funciones asinc-signal-safe que se pueden llamar de forma segura desde dentro de un controlador de señal.

`POSIX` sólo garantías `SI_TIMER` para las señales creadas por `timer_create`(2). Las implementaciones son libres para proporcionar también para otros tipos de temporizadores. El comportamiento de Linux coincide con NetBSD.

### Indocumentados

Antes de introducirse `SA_SIGINFO`, también era posible obtener información adicional sobre la señal. Se hacía proporcionando un manejador de señales `sa_handler` con un segundo argumento de tipo `struct sigcontext`, la misma estructura que se pasa en el campo `uc_mcontext` de la estructura `ucontext` suministrada (mediante un puntero) en el tercer argumento del manejador `sa_sigaction`. Consulte las fuentes relevantes del kernel Linux para más detalles. Este uso es actualmente obsoleto.

## Fallos

Cuando se entrega una señal resultante de una excepción de hardware con una `SA_SIGINFO` manejador, el núcleo no siempre proporciona valores significativos para todos los campos de los `siginfo_t` que son relevantes para esa señal. Por ejemplo, cuando el x86 `int` la instrucción se llama con un argumento prohibido (cualquier número más que 3 o 128), a `SIGSEGV` señal es entregada, pero la `siginfo_t` pasó al manipulador de señal tiene todos sus campos además de `si_signo` y `si_code` establecido a cero, incluso si otros campos deben ser set (como ejemplo, `si_addr` debe ser no cero para todas las señales `SIGSEGV`).

Hasta e incluyendo Linux 2.6.13, especificando `SA_NODEFER` en `sa_flags` evita que la señal entregada no sólo sea enmascarada durante la ejecución del manejador, sino también las señales especificadas en `sa_mask`. Este fallo fue fijo en Linux 2.6.14.

## Ejemplos

Vea `mprotect(2)`.

### Probing for flag support

El siguiente programa de ejemplo sale con status `EXIT_SUCCESS` si `SA_EXPOSE_TAGBITS` está determinado a ser apoyado, y `EXIT_FAILURE` de otra manera.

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

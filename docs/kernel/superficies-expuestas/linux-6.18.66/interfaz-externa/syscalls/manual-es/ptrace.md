# ptrace(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/ptrace.2) · [Fuentes](../fuentes-man-pages.md)

**Cotejo directo completo por asistente, 22-12-2026 (CD-20261222-118). Revisión semántica humana pendiente.** Traducción inicial automática del 17-12-2026; cotejada y rectificada frente al original roff, conservando los bloques literales. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original. [Registro del cotejo](auditoria-semantica/cotejo-directo-118.md).

Autoría: Copyright 1999, ike Coleman <mkc@acm.org>; Copyright 2011, Denys Vlasenko <dvlasenk@redhat.com>; Copyright 2015-2016, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [GPL-2.0-or-later](licencias/GPL-2.0-or-later.txt)

Fuente exacta: `man/man2/ptrace.2`; SHA-256 `c63c97b30b438794aa4acfcc5a6a34da94bc0db4d9f884467d1e22f6b74154d3`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 11; segmentos con conservación literal por fragmentos: 23.

## Nombre

`ptrace` — trazado de procesos

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <sys/ptrace.h>
```

```
long ptrace(enum __ptrace_request op, pid_t pid,
            void *addr, void *data);
```

## Descripción

La llamada al sistema `ptrace()` proporciona un medio por el que un proceso (el trazador, *tracer*) puede observar y controlar la ejecución de otro proceso (el trazado, *tracee*) y examinar y modificar su memoria y sus registros. Se utiliza principalmente para implementar la depuración mediante puntos de interrupción y el trazado de llamadas al sistema.

Primero hay que vincular el trazado al trazador. La vinculación y las órdenes posteriores se realizan por hilo: en un proceso multihilo, cada hilo puede vincularse individualmente a un trazador (que puede ser distinto para cada uno), o dejarse sin vincular y, por tanto, sin depurar. Así, «trazado» siempre significa «un hilo», no «un proceso (posiblemente multihilo)». Las órdenes ptrace siempre se envían a un trazado específico mediante una llamada de la forma:

```
ptrace(PTRACE_foo, pid, ...)
```

donde `pid` es el identificador del hilo Linux correspondiente.

(Obsérvese que, en esta página, «proceso multihilo» significa un grupo de hilos compuesto por hilos creados mediante `clone(2)` con el indicador `CLONE_THREAD`.)

Un proceso puede iniciar el trazado llamando a `fork(2)` y haciendo que el proceso hijo resultante ejecute `PTRACE_TRACEME`, seguido normalmente de `execve(2)`. Como alternativa, un proceso puede comenzar a trazar otro mediante `PTRACE_ATTACH` o `PTRACE_SEIZE`.

Mientras esté siendo trazado, el hilo se detendrá cada vez que se entregue una señal, incluso si se está ignorando dicha señal. (Una excepción es `SIGKILL`, que tiene su efecto habitual.) El trazador será notificado en su siguiente llamada a `waitpid(2)` (o a una de las llamadas al sistema relacionadas de la familia wait). Dicha llamada devolverá un valor `status` con información que indica la causa de la parada del trazado. Mientras este permanece detenido, el trazador puede utilizar diversas operaciones ptrace para inspeccionarlo y modificarlo. Después, el trazador hace que el trazado continúe, pudiendo ignorar la señal entregada o incluso entregar otra en su lugar.

Si la opción `PTRACE_O_TRACEEXEC` no está activa, cada llamada exitosa a `execve(2)` por parte del proceso trazado provocará el envío a este de una señal `SIGTRAP`, dando al padre la oportunidad de tomar el control antes de que el nuevo programa comience a ejecutarse.

Cuando el trazador termina el trazado, puede hacer que el trazado continúe ejecutándose en modo normal, sin trazado, mediante `PTRACE_DETACH`.

El valor de `op` determina la operación que se realizará:

`PTRACE_TRACEME`

: Indica que este proceso va a ser trazado por su padre. Probablemente un proceso no deba realizar esta operación si su padre no espera trazarlo. (Se ignoran `pid`, `addr` y `data`.)

: La operación `PTRACE_TRACEME` solo es utilizada por el trazado; las demás operaciones solo las utiliza el trazador. En las siguientes operaciones, `pid` especifica el identificador de hilo del trazado sobre el que se actuará. Para las operaciones distintas de `PTRACE_ATTACH`, `PTRACE_SEIZE`, `PTRACE_INTERRUPT` y `PTRACE_KILL`, el trazado debe estar detenido.

`PTRACE_PEEKTEXT`

`PTRACE_PEEKDATA`

: Lee una palabra en la dirección `addr` de la memoria del trazado y la devuelve como resultado de la llamada a `ptrace()`. Linux no cuenta con espacios de direcciones separados para texto y datos, por lo que actualmente estas dos operaciones son equivalentes. (Se ignora `data`; pero véase Notas.)

`PTRACE_PEEKUSER`

: Lee una palabra en el desplazamiento `addr` dentro del área USER del trazado, que contiene los registros y otra información del proceso (véase `<sys/user.h>`). La palabra se devuelve como resultado de la llamada a `ptrace()`. Normalmente el desplazamiento debe estar alineado a una palabra, aunque esto puede variar según la arquitectura. Véase Notas. (Se ignora `data`; pero véase Notas.)

`PTRACE_POKETEXT`

`PTRACE_POKEDATA`

: Copia la palabra `data` en la dirección `addr` de la memoria del trazado. Al igual que `PTRACE_PEEKTEXT` y `PTRACE_PEEKDATA`, actualmente estas dos operaciones son equivalentes.

`PTRACE_POKEUSER`

: Copia la palabra `data` en el desplazamiento `addr` dentro del área USER del trazado. Al igual que en `PTRACE_PEEKUSER`, normalmente el desplazamiento debe estar alineado a una palabra. Para mantener la integridad del núcleo, no se permiten ciertas modificaciones del área USER.

`PTRACE_GETREGS`

`PTRACE_GETFPREGS`

: Copia los registros de propósito general o de coma flotante del trazado, respectivamente, en la dirección `data` del trazador. Véase `<sys/user.h>` para conocer el formato de estos datos. (Se ignora `addr`.) Obsérvese que, en sistemas SPARC, el significado de `data` y `addr` se invierte; es decir, se ignora `data` y los registros se copian en la dirección `addr`. `PTRACE_GETREGS` y `PTRACE_GETFPREGS` no están presentes en todas las arquitecturas.

`PTRACE_GETREGSET` (desde Linux 2.6.34)

: Lee los registros del trazado. `addr` especifica, de una manera dependiente de la arquitectura, el tipo de registros que se leerán. `NT_PRSTATUS` (de valor numérico 1) suele dar lugar a la lectura de los registros de propósito general. Si la CPU dispone, por ejemplo, de registros de coma flotante o vectoriales, pueden obtenerse estableciendo `addr` en la constante `NT_foo` correspondiente. `data` apunta a una `struct iovec`, que describe la ubicación y el tamaño del búfer de destino. Al retornar, el núcleo modifica `iov.len` para indicar el número real de bytes devueltos.

`PTRACE_SETREGS`

`PTRACE_SETFPREGS`

: Modifica los registros de propósito general o de coma flotante del trazado, respectivamente, a partir de la dirección `data` del trazador. Como ocurre con `PTRACE_POKEUSER`, puede no permitirse la modificación de ciertos registros de propósito general. (Se ignora `addr`.) Obsérvese que, en sistemas SPARC, el significado de `data` y `addr` se invierte; es decir, se ignora `data` y los registros se copian desde la dirección `addr`. `PTRACE_SETREGS` y `PTRACE_SETFPREGS` no están presentes en todas las arquitecturas.

`PTRACE_SETREGSET` (desde Linux 2.6.34)

: Modifica los registros del trazado. El significado de `addr` y `data` es análogo al de `PTRACE_GETREGSET`.

`PTRACE_GETSIGINFO` (desde Linux 2.3.99-pre6)

: Obtiene información sobre la señal que provocó la parada. Copia una estructura `siginfo_t` (véase `sigaction(2)`) desde el trazado en la dirección `data` del trazador. (Se ignora `addr`.)

`PTRACE_SETSIGINFO` (desde Linux 2.3.99-pre6)

: Establece la información de la señal: copia una estructura `siginfo_t` desde la dirección `data` del trazador al trazado. Esto afecta únicamente a las señales que normalmente se entregarían al trazado y que fueron interceptadas por el trazador. Puede resultar difícil distinguir dichas señales normales de las señales sintéticas generadas por el propio `ptrace()`. (Se ignora `addr`.)

`PTRACE_PEEKSIGINFO` (desde Linux 3.10)

: Obtiene estructuras `siginfo_t` sin retirar las señales de una cola. `addr` apunta a una estructura `ptrace_peeksiginfo_args` que especifica la posición ordinal a partir de la cual deben copiarse las señales y el número de señales que se copiarán. Las estructuras `siginfo_t` se copian en el búfer al que apunta `data`. El valor de retorno contiene el número de señales copiadas (cero indica que no hay una señal correspondiente a la posición ordinal especificada). En las estructuras `siginfo` devueltas, el campo `si_code` incluye información (`__SI_CHLD`, `__SI_FAULT`, etc.) que de otro modo no se expone al espacio de usuario.

```
struct ptrace_peeksiginfo_args {

    u64 off;    /* Ordinal position in queue at which

                   to start copying signals */

    u32 flags;  /* PTRACE_PEEKSIGINFO_SHARED or 0 */

    s32 nr;     /* Number of signals to copy */
};
```

: Actualmente solo existe un indicador, `PTRACE_PEEKSIGINFO_SHARED`, para volcar señales de la cola de señales de todo el proceso. Si no está establecido, las señales se leen de la cola individual del hilo especificado.

`PTRACE_GETSIGMASK` (desde Linux 3.11)

: Coloca una copia de la máscara de señales bloqueadas (véase `sigprocmask(2)`) en el búfer al que apunta `data`, que debe ser un puntero a un búfer de tipo `sigset_t`. El argumento `addr` contiene el tamaño del búfer al que apunta `data` (es decir, `sizeof(sigset_t)`).

`PTRACE_SETSIGMASK` (desde Linux 3.11)

: Cambia la máscara de señales bloqueadas (véase `sigprocmask(2)`) al valor especificado en el búfer al que apunta `data`, que debe ser un puntero a un búfer de tipo `sigset_t`. El argumento `addr` contiene el tamaño del búfer al que apunta `data` (es decir, `sizeof(sigset_t)`).

`PTRACE_SETOPTIONS` (desde Linux 2.4.6; véanse las salvedades en Fallos)

: Establece las opciones ptrace a partir de `data`. (Se ignora `addr`.) `data` se interpreta como una máscara de bits de opciones, especificadas por los indicadores siguientes:

`PTRACE_O_EXITKILL` (desde Linux 3.8)

: Envía una señal `SIGKILL` al trazado si el trazador termina. Esta opción es útil para supervisores de confinamiento basados en ptrace que quieran garantizar que los trazados nunca escapen al control del trazador.

`PTRACE_O_TRACECLONE` (desde Linux 2.5.46)

: Detiene el trazado en la próxima llamada a `clone(2)` e inicia automáticamente el trazado del proceso recién clonado, que comenzará con una señal `SIGSTOP` o con `PTRACE_EVENT_STOP` si se utilizó `PTRACE_SEIZE`. Una llamada a `waitpid(2)` por el trazador devolverá un valor `status` tal que:

```


  status>>8 == (SIGTRAP | (PTRACE_EVENT_CLONE<<8))
```

: El PID del nuevo proceso puede obtenerse mediante `PTRACE_GETEVENTMSG`.

: Esta opción puede no interceptar las llamadas a `clone(2)` en todos los casos. Si el trazado llama a `clone(2)` con el indicador `CLONE_VFORK`, se entregará en su lugar `PTRACE_EVENT_VFORK` si está establecido `PTRACE_O_TRACEVFORK`; en caso contrario, si el trazado llama a `clone(2)` con la señal de salida establecida en `SIGCHLD`, se entregará `PTRACE_EVENT_FORK` si está establecido `PTRACE_O_TRACEFORK`.

`PTRACE_O_TRACEEXEC` (desde Linux 2.5.46)

: Detiene el trazado en la próxima llamada a `execve(2)`. Una llamada a `waitpid(2)` por el trazador devolverá un valor `status` tal que:

```


  status>>8 == (SIGTRAP | (PTRACE_EVENT_EXEC<<8))
```

: Si el hilo que ejecuta exec no es el líder del grupo de hilos, el identificador del hilo se restablece al del líder del grupo antes de esta parada. Desde Linux 3.0 puede obtenerse el antiguo identificador de hilo mediante `PTRACE_GETEVENTMSG`.

`PTRACE_O_TRACEEXIT` (desde Linux 2.5.60)

: Detiene el trazado al terminar. Una llamada a `waitpid(2)` por el trazador devolverá un valor `status` tal que:

```


  status>>8 == (SIGTRAP | (PTRACE_EVENT_EXIT<<8))
```

: El estado de salida del trazado puede obtenerse mediante `PTRACE_GETEVENTMSG`.

: El trazado se detiene en una fase temprana de la terminación del proceso, cuando aún están disponibles sus registros, lo que permite al trazador observar dónde se produjo la salida; en cambio, la notificación normal de salida se realiza una vez que el proceso ha terminado de salir. Aunque se dispone del contexto, el trazador no puede impedir la terminación en este punto.

`PTRACE_O_TRACEFORK` (desde Linux 2.5.46)

: Detiene el trazado en la próxima llamada a `fork(2)` e inicia automáticamente el trazado del nuevo proceso hijo, que comenzará con una señal `SIGSTOP` o con `PTRACE_EVENT_STOP` si se utilizó `PTRACE_SEIZE`. Una llamada a `waitpid(2)` por el trazador devolverá un valor `status` tal que:

```


  status>>8 == (SIGTRAP | (PTRACE_EVENT_FORK<<8))
```

: El PID del nuevo proceso puede obtenerse mediante `PTRACE_GETEVENTMSG`.

`PTRACE_O_TRACESYSGOOD` (desde Linux 2.4.6)

: Al entregar las trampas de llamada al sistema, establece el bit 7 del número de señal (es decir, entrega `SIGTRAP|0x80`). Esto permite al trazador distinguir fácilmente las trampas normales de las provocadas por una llamada al sistema.

`PTRACE_O_TRACEVFORK` (desde Linux 2.5.46)

: Detiene el trazado en la próxima llamada a `vfork(2)` e inicia automáticamente el trazado del nuevo proceso creado mediante vfork, que comenzará con una señal `SIGSTOP` o con `PTRACE_EVENT_STOP` si se utilizó `PTRACE_SEIZE`. Una llamada a `waitpid(2)` por el trazador devolverá un valor `status` tal que:

```


  status>>8 == (SIGTRAP | (PTRACE_EVENT_VFORK<<8))
```

: El PID del nuevo proceso puede obtenerse mediante `PTRACE_GETEVENTMSG`.

`PTRACE_O_TRACEVFORKDONE` (desde Linux 2.5.60)

: Detiene el trazado cuando se completa la próxima llamada a `vfork(2)`. Una llamada a `waitpid(2)` por el trazador devolverá un valor `status` tal que:

```


  status>>8 == (SIGTRAP | (PTRACE_EVENT_VFORK_DONE<<8))
```

: El PID del nuevo proceso puede obtenerse (desde Linux 2.6.18) mediante `PTRACE_GETEVENTMSG`.

`PTRACE_O_TRACESECCOMP` (desde Linux 3.5)

: Detiene el trazado cuando se activa una regla `SECCOMP_RET_TRACE` de `seccomp(2)`. Una llamada a `waitpid(2)` por el trazador devolverá un valor `status` tal que:

```


  status>>8 == (SIGTRAP | (PTRACE_EVENT_SECCOMP<<8))
```

: Aunque esto desencadena una parada PTRACE_EVENT, es semejante a una parada de entrada en una llamada al sistema. Para más detalles, véase la nota sobre `PTRACE_EVENT_SECCOMP` más adelante. Los datos del mensaje del evento seccomp (de la parte `SECCOMP_RET_DATA` de la regla del filtro seccomp) pueden obtenerse mediante `PTRACE_GETEVENTMSG`.

`PTRACE_O_SUSPEND_SECCOMP` (desde Linux 4.3)

: Suspende las protecciones seccomp del trazado. Se aplica con independencia del modo y puede utilizarse cuando el trazado aún no ha instalado filtros seccomp. Es decir, un caso de uso válido consiste en suspender las protecciones seccomp del trazado antes de que este las instale, permitir que instale los filtros y después desactivar este indicador cuando deban restablecerse los filtros. Para establecer esta opción, el trazador debe poseer la capacidad `CAP_SYS_ADMIN`, no tener instalada ninguna protección seccomp y no tener establecido `PTRACE_O_SUSPEND_SECCOMP` sobre sí mismo.

`PTRACE_GETEVENTMSG` (desde Linux 2.5.46)

: Obtiene un mensaje (como `unsigned long`) sobre el evento ptrace que acaba de producirse y lo coloca en la dirección `data` del trazador. Para `PTRACE_EVENT_EXIT`, se trata del estado de salida del trazado. Para `PTRACE_EVENT_FORK`, `PTRACE_EVENT_VFORK`, `PTRACE_EVENT_VFORK_DONE` y `PTRACE_EVENT_CLONE`, se trata del PID del nuevo proceso. Para `PTRACE_EVENT_SECCOMP`, se trata del valor `SECCOMP_RET_DATA` del filtro `seccomp(2)` asociado a la regla activada. (Se ignora `addr`.)

`PTRACE_CONT`

: Reanuda el proceso trazado que está detenido. Si `data` es distinto de cero, se interpreta como el número de una señal que se entregará al trazado; en caso contrario, no se entrega ninguna señal. Así, por ejemplo, el trazador puede controlar si se entrega al trazado una señal que se le ha enviado. (Se ignora `addr`.)

`PTRACE_SYSCALL`

`PTRACE_SINGLESTEP`

: Reanuda el trazado que está detenido como en `PTRACE_CONT`, pero dispone que se detenga en la próxima entrada o salida de una llamada al sistema, o después de ejecutar una sola instrucción, respectivamente. (Como es habitual, el trazado también se detendrá al recibir una señal.) Desde el punto de vista del trazador, parecerá que el trazado se ha detenido al recibir una señal `SIGTRAP`. Así, por ejemplo, con `PTRACE_SYSCALL` se pretende inspeccionar los argumentos de la llamada al sistema en la primera parada, efectuar después otro `PTRACE_SYSCALL` e inspeccionar el valor de retorno de la llamada al sistema en la segunda parada. El argumento `data` se trata como en `PTRACE_CONT`. (Se ignora `addr`.)

`PTRACE_SET_SYSCALL` (desde Linux 2.6.16)

: En una parada de entrada en llamada al sistema, cambia el número de la llamada que está a punto de ejecutarse al especificado por el argumento `data`. Se ignora el argumento `addr`. Según la fuente, actualmente esta operación solo está admitida en ARM (y ARM64, aunque solo por compatibilidad con versiones anteriores), pero la mayoría de las demás arquitecturas cuentan con otros medios de conseguirlo (normalmente modificando el registro en el que el código de espacio de usuario pasó el número de llamada al sistema).

`PTRACE_SYSEMU`

`PTRACE_SYSEMU_SINGLESTEP` (desde Linux 2.6.14)

: Con `PTRACE_SYSEMU`, continúa y se detiene al entrar en la próxima llamada al sistema, que no se ejecutará. Véase la documentación de las paradas de llamada al sistema más adelante. Con `PTRACE_SYSEMU_SINGLESTEP`, hace lo mismo, efectuando además un paso de una instrucción si no se trata de una llamada al sistema. Esta llamada la utilizan programas como User Mode Linux que desean emular todas las llamadas al sistema del trazado. El argumento `data` se trata como en `PTRACE_CONT`. Se ignora el argumento `addr`. Actualmente estas operaciones solo se admiten en x86.

`PTRACE_LISTEN` (desde Linux 3.4)

: Reanuda el trazado detenido, pero impide que se ejecute. El estado resultante del trazado es semejante al de un proceso detenido mediante `SIGSTOP` (u otra señal de parada). Véase el apartado «Parada de grupo» para más información. `PTRACE_LISTEN` solo funciona con trazados vinculados mediante `PTRACE_SEIZE`.

`PTRACE_KILL`

: Envía al trazado una señal `SIGKILL` para terminarlo. (Se ignoran `addr` y `data`.)

: *Esta operación está obsoleta; no debe utilizarse.* En su lugar, envíese directamente `SIGKILL` mediante `kill(2)` o `tgkill(2)`. El problema de `PTRACE_KILL` es que requiere que el trazado esté en una parada de entrega de señal; en caso contrario puede no funcionar (es decir, puede completarse satisfactoriamente sin terminar el trazado). En cambio, enviar directamente `SIGKILL` no tiene dicha limitación.

`PTRACE_INTERRUPT` (desde Linux 3.4)

: Detiene un trazado. Si el trazado se está ejecutando o está en espera en el espacio del núcleo y está activo `PTRACE_SYSCALL`, la llamada al sistema se interrumpe y se comunica una parada de salida de llamada al sistema. (La llamada interrumpida se reinicia cuando se reanuda el trazado.) Si el trazado ya estaba detenido por una señal y se le envió `PTRACE_LISTEN`, se detiene con `PTRACE_EVENT_STOP` y `WSTOPSIG(status)` devuelve la señal de parada. Si se genera simultáneamente otra parada ptrace (por ejemplo, si se envía una señal al trazado), se produce esta última parada ptrace. Si no se aplica ninguno de los casos anteriores (por ejemplo, si el trazado se está ejecutando en espacio de usuario), se detiene con `PTRACE_EVENT_STOP` y `WSTOPSIG(status) == SIGTRAP`. `PTRACE_INTERRUPT` solo funciona con trazados vinculados mediante `PTRACE_SEIZE`.

`PTRACE_ATTACH`

: Se vincula al proceso especificado en `pid`, convirtiéndolo en un trazado del proceso invocante. Se envía al trazado una señal `SIGSTOP`, pero no necesariamente estará detenido al completarse esta llamada; utilícese `waitpid(2)` para esperar a que el trazado se detenga. Véase el apartado «Vinculación y desvinculación» para más información. (Se ignoran `addr` y `data`.)

: El permiso para realizar `PTRACE_ATTACH` se rige por una comprobación del modo de acceso ptrace `PTRACE_MODE_ATTACH_REALCREDS`; véase más adelante.

`PTRACE_SEIZE` (desde Linux 3.4)

: Se vincula al proceso especificado en `pid`, convirtiéndolo en un trazado del proceso invocante. A diferencia de `PTRACE_ATTACH`, `PTRACE_SEIZE` no detiene el proceso. Las paradas de grupo se comunican como `PTRACE_EVENT_STOP` y `WSTOPSIG(status)` devuelve la señal de parada. Los hijos vinculados automáticamente se detienen con `PTRACE_EVENT_STOP` y `WSTOPSIG(status)` devuelve `SIGTRAP`, en lugar de entregárseles una señal `SIGSTOP`. `execve(2)` no entrega un `SIGTRAP` adicional. Solo un proceso vinculado con `PTRACE_SEIZE` puede aceptar las órdenes `PTRACE_INTERRUPT` y `PTRACE_LISTEN`. El comportamiento especial de dicha vinculación descrito anteriormente se hereda en los hijos vinculados automáticamente mediante `PTRACE_O_TRACEFORK`, `PTRACE_O_TRACEVFORK` y `PTRACE_O_TRACECLONE`. `addr` debe ser cero. `data` contiene una máscara de bits de opciones ptrace que se activarán inmediatamente.

: El permiso para realizar `PTRACE_SEIZE` se rige por una comprobación del modo de acceso ptrace `PTRACE_MODE_ATTACH_REALCREDS`; véase más adelante.

`PTRACE_SECCOMP_GET_FILTER` (desde Linux 4.4)

: Esta operación permite al trazador volcar los filtros BPF clásicos del trazado.

: `addr` es un entero que especifica el índice del filtro que se volcará. El filtro instalado más recientemente tiene el índice 0. Si `addr` es mayor que el número de filtros instalados, la operación falla con el error `ENOENT`.

: `data` es un puntero a un array de `struct sock_filter` lo bastante grande para almacenar el programa BPF, o NULL si no se desea almacenar el programa.

: En caso de éxito, el valor de retorno es el número de instrucciones del programa BPF. Si `data` era NULL, este valor permite determinar correctamente el tamaño del array de `struct sock_filter` que se pasará en una llamada posterior.

: Esta operación falla con el error `EACCES` si el invocante no posee la capacidad `CAP_SYS_ADMIN` o se encuentra en modo seccomp estricto o de filtro. Si el filtro al que hace referencia `addr` no es un filtro BPF clásico, la operación falla con el error `EMEDIUMTYPE`.

: Esta operación está disponible si el núcleo se configuró con las opciones `CONFIG_SECCOMP_FILTER` y `CONFIG_CHECKPOINT_RESTORE`.

`PTRACE_DETACH`

: Reanuda el trazado detenido como en `PTRACE_CONT`, pero primero se desvincula de él. En Linux puede desvincularse así de un trazado independientemente del método empleado para iniciar el trazado. (Se ignora `addr`.)

`PTRACE_GET_THREAD_AREA` (desde Linux 2.6.0)

: Realiza una tarea similar a `get_thread_area(2)`. Lee la entrada TLS de la GDT cuyo índice se indica en `addr`, colocando una copia de la entrada en la `struct user_desc` a la que apunta `data`. (A diferencia de `get_thread_area(2)`, se ignora `entry_number` de la `struct user_desc`.)

`PTRACE_SET_THREAD_AREA` (desde Linux 2.6.0)

: Realiza una tarea similar a `set_thread_area(2)`. Establece la entrada TLS de la GDT cuyo índice se indica en `addr`, asignándole los datos suministrados en la `struct user_desc` a la que apunta `data`. (A diferencia de `set_thread_area(2)`, se ignora `entry_number` de la `struct user_desc`; en otras palabras, esta operación ptrace no puede utilizarse para asignar una entrada TLS libre.)

`PTRACE_GET_SYSCALL_INFO` (desde Linux 5.3)

: Obtiene información sobre la llamada al sistema que provocó la parada. La información se coloca en el búfer al que apunta el argumento `data`, que debe ser un puntero a un búfer de tipo `struct ptrace_syscall_info`. El argumento `addr` contiene el tamaño del búfer al que apunta `data` (es decir, `sizeof(struct ptrace_syscall_info)`). El valor de retorno contiene el número de bytes disponibles para que los escriba el núcleo. Si el tamaño de los datos que debe escribir el núcleo excede el tamaño especificado por el argumento `addr`, se truncan los datos de salida.

: La estructura `ptrace_syscall_info` contiene los siguientes campos:

```
struct ptrace_syscall_info {

    __u8 op;        /* Type of system call stop */

    __u8 reserved;  /* Reserved for future use, must be zero */

    __u16 flags;    /* Reserved for future use, must be zero */

    __u32 arch;     /* AUDIT_ARCH_* value; see seccomp(2) */

    __u64 instruction_pointer; /* CPU instruction pointer */

    __u64 stack_pointer;    /* CPU stack pointer */

    union {

        struct {    /* op == PTRACE_SYSCALL_INFO_ENTRY */

            __u64 nr;       /* System call number */

            __u64 args[6];  /* System call arguments */

        } entry;

        struct {    /* op == PTRACE_SYSCALL_INFO_EXIT */

            __s64 rval;     /* System call return value */

            __u8 is_error;  /* System call error flag;

                               Boolean: does rval contain

                               an error value (-ERRCODE) or

                               a nonerror return value? */

        } exit;

        struct {    /* op == PTRACE_SYSCALL_INFO_SECCOMP */

            __u64 nr;       /* System call number */

            __u64 args[6];  /* System call arguments */

            __u32 ret_data; /* SECCOMP_RET_DATA portion

                               of SECCOMP_RET_TRACE

                               return value */

        } seccomp;

    };
};
    
```

: Los campos `op`, `arch`, `instruction_pointer` y `stack_pointer` están definidos para todos los tipos de parada ptrace de llamada al sistema. El resto de la estructura es una unión; solo deben leerse los campos que tengan significado para el tipo de parada de llamada al sistema especificado por `op`.

: El campo `op` tiene uno de los valores siguientes (definidos en `<linux/ptrace.h>`), que indica qué tipo de parada se produjo y qué parte de la unión está rellenada:

`PTRACE_SYSCALL_INFO_ENTRY`

: El componente `entry` de la unión contiene información relativa a una parada de entrada en llamada al sistema.

`PTRACE_SYSCALL_INFO_EXIT`

: El componente `exit` de la unión contiene información relativa a una parada de salida de llamada al sistema.

`PTRACE_SYSCALL_INFO_SECCOMP`

: El componente `seccomp` de la unión contiene información relativa a una parada `PTRACE_EVENT_SECCOMP`.

`PTRACE_SYSCALL_INFO_NONE`

: Ningún componente de la unión contiene información pertinente.

: En caso de paradas de entrada o salida de llamada al sistema, los datos devueltos por `PTRACE_GET_SYSCALL_INFO` se limitan al tipo `PTRACE_SYSCALL_INFO_NONE`, a menos que se haya establecido la opción `PTRACE_O_TRACESYSGOOD` antes de que se produzca la correspondiente parada de llamada al sistema.

`PTRACE_SET_SYSCALL_INFO` (desde Linux 6.16)

: Modifica la información sobre la llamada al sistema que provocó la parada. El argumento `data` es un puntero a una `struct ptrace_syscall_info` que especifica la información de llamada al sistema que se establecerá. El argumento `addr` debe establecerse en `sizeof(struct ptrace_syscall_info)`. Solo pueden modificarse los campos `nr`, `args` y `rval`.

### Terminación bajo ptrace

Cuando un proceso (posiblemente multihilo) recibe una señal que provoca su terminación (una señal cuya disposición es `SIG_DFL` y cuya acción predeterminada es terminar el proceso), todos los hilos terminan. Los trazados comunican su terminación a sus respectivos trazadores. La notificación de este evento se entrega mediante `waitpid(2)`.

Obsérvese que la señal de terminación provocará primero una parada de entrega de señal (en un único trazado); solo después de que el trazador inyecte la señal (o después de que se haya despachado a un hilo que no se está trazando), la terminación por señal se producirá en todos los trazados del proceso multihilo. (El término «parada de entrega de señal» se explica más adelante.)

`SIGKILL` no genera una parada de entrega de señal y, por tanto, el trazador no puede suprimirla. `SIGKILL` provoca la terminación incluso dentro de las llamadas al sistema (no se genera una parada de salida de llamada al sistema antes de la terminación por `SIGKILL`). El efecto neto es que `SIGKILL` siempre termina el proceso (todos sus hilos), incluso cuando algunos hilos del proceso están siendo trazados mediante ptrace.

Cuando el trazado llama a `_exit(3)`, comunica su terminación a su trazador. Los demás hilos no se ven afectados.

Cuando cualquier hilo ejecuta `exit_group(2)`, cada trazado de su grupo de hilos comunica su terminación a su trazador.

Si está activada la opción `PTRACE_O_TRACEEXIT`, se producirá un `PTRACE_EVENT_EXIT` antes de la terminación efectiva. Esto se aplica a las terminaciones por `_exit(3)`, `exit_group(2)` y por señales (excepto `SIGKILL`, según la versión del núcleo; véase Fallos más adelante), así como a la eliminación de hilos durante `execve(2)` en un proceso multihilo.

El trazador no puede dar por supuesto que existe el trazado en parada ptrace. Hay muchas situaciones en las que el trazado puede terminar mientras está detenido (por ejemplo, por `SIGKILL`). Por tanto, el trazador debe estar preparado para gestionar un error `ESRCH` en cualquier operación ptrace. Desafortunadamente, se devuelve el mismo error si el trazado existe pero no está en parada ptrace (en órdenes que requieren un trazado detenido), o si no está siendo trazado por el proceso que emitió la llamada ptrace. El trazador debe mantener un registro del estado detenido o en ejecución del trazado, e interpretar `ESRCH` como «el trazado terminó inesperadamente» solo si sabe que se ha observado su entrada en parada ptrace. Obsérvese que no hay garantía de que `waitpid(WNOHANG)` comunique de forma fiable el estado de terminación del trazado cuando una operación ptrace ha devuelto `ESRCH`. En su lugar, `waitpid(WNOHANG)` puede devolver 0. En otras palabras, el trazado puede no haber terminado aún completamente, pero estar rechazando ya las operaciones ptrace.

El trazador no puede dar por supuesto que el trazado siempre termina su vida comunicando `WIFEXITED(status)` o `WIFSIGNALED(status)`; hay casos en los que esto no ocurre. Por ejemplo, si un hilo distinto del líder del grupo de hilos realiza `execve(2)`, desaparece; su PID no volverá a observarse y cualquier parada ptrace posterior se comunicará bajo el PID del líder del grupo de hilos.

### Estados de parada

Un trazado puede estar en dos estados: en ejecución o detenido. A efectos de ptrace, un trazado bloqueado en una llamada al sistema (como `read(2)`, `pause(2)`, etc.) se considera, no obstante, en ejecución, incluso cuando permanece bloqueado durante mucho tiempo. El estado del trazado después de `PTRACE_LISTEN` es un caso intermedio: no se encuentra en ninguna parada ptrace (las órdenes ptrace no funcionarán sobre él y entregará notificaciones de `waitpid(2)`), pero también puede considerarse «detenido» porque no está ejecutando instrucciones (no está planificado para ejecución) y, si estaba en una parada de grupo antes de `PTRACE_LISTEN`, no responderá a las señales hasta recibir `SIGCONT`.

Hay muchos tipos de estados cuando el trazado está detenido y en las discusiones sobre ptrace se confunden con frecuencia. Por ello, es importante utilizar términos precisos.

En esta página de manual, cualquier estado detenido en el que el trazado esté preparado para aceptar órdenes ptrace del trazador se denomina parada ptrace (*ptrace-stop*). Las paradas ptrace pueden subdividirse en paradas de entrega de señal (*signal-delivery-stop*), paradas de grupo (*group-stop*), paradas de llamada al sistema (*syscall-stop*), paradas PTRACE_EVENT, etc. Estos estados de parada se describen con detalle más adelante.

Cuando el trazado en ejecución entra en una parada ptrace, lo notifica a su trazador mediante `waitpid(2)` (o una de las otras llamadas al sistema de la familia wait). La mayor parte de esta página de manual supone que el trazador espera mediante:

```
pid = waitpid(pid_or_minus_1, &status, __WALL);
```

Los trazados en parada ptrace se comunican mediante retornos con `pid` mayor que 0 y `WIFSTOPPED(status)` verdadero.

El indicador `__WALL` no incluye los indicadores `WSTOPPED` y `WEXITED`, pero implica su funcionalidad.

No se recomienda establecer el indicador `WCONTINUED` al llamar a `waitpid(2)`: el estado de continuación es propio del proceso y consumirlo puede confundir al padre real del trazado.

El uso del indicador `WNOHANG` puede hacer que `waitpid(2)` devuelva 0 («aún no hay resultados de espera disponibles»), incluso cuando el trazador sabe que debería haber una notificación. Ejemplo:

```
errno = 0;
ptrace(PTRACE_CONT, pid, 0L, 0L);
if (errno == ESRCH) {

    /* tracee is dead */

    r = waitpid(tracee, &status, __WALL | WNOHANG);

    /* r can still be 0 here! */
}
```

Existen los siguientes tipos de paradas ptrace: paradas de entrega de señal, paradas de grupo, paradas PTRACE_EVENT y paradas de llamada al sistema. Todas se comunican por `waitpid(2)` con `WIFSTOPPED(status)` verdadero. Pueden distinguirse examinando el valor `status>>8` y, si dicho valor resulta ambiguo, consultando `PTRACE_GETSIGINFO`. (Nota: no puede utilizarse la macro `WSTOPSIG(status)` para realizar este examen, ya que devuelve el valor `(status>>8) & 0xff`.)

### Parada de entrega de señal (signal-delivery-stop)

Cuando un proceso (posiblemente multihilo) recibe cualquier señal excepto `SIGKILL`, el núcleo selecciona un hilo arbitrario para gestionar la señal. (Si la señal se genera mediante `tgkill(2)`, el invocante puede seleccionar explícitamente el hilo de destino.) Si el hilo seleccionado está siendo trazado, entra en una parada de entrega de señal. En este punto, aún no se ha entregado la señal al proceso y el trazador puede suprimirla. Si el trazador no suprime la señal, se la pasa al trazado en la próxima operación ptrace de reanudación. Este segundo paso de la entrega de señal se denomina «inyección de señal» en esta página de manual. Obsérvese que, si la señal está bloqueada, no se produce la parada de entrega de señal hasta que se desbloquea la señal, con la excepción habitual de que `SIGSTOP` no puede bloquearse.

El trazador observa una parada de entrega de señal como un retorno de `waitpid(2)` con `WIFSTOPPED(status)` verdadero y con la señal devuelta por `WSTOPSIG(status)`. Si la señal es `SIGTRAP`, puede tratarse de otro tipo de parada ptrace; véanse los apartados «Paradas de llamada al sistema» y «execve» más adelante para más detalles. Si `WSTOPSIG(status)` devuelve una señal de parada, puede tratarse de una parada de grupo; véase más adelante.

### Inyección y supresión de señales

Después de observar una parada de entrega de señal, el trazador debe reanudar el trazado mediante la llamada:

```
ptrace(PTRACE_restart, pid, 0, sig)
```

donde `PTRACE_restart` es una de las operaciones ptrace de reanudación. Si `sig` es 0, no se entrega ninguna señal. En caso contrario, se entrega la señal `sig`. Esta operación se denomina «inyección de señal» en esta página de manual, para distinguirla de la parada de entrega de señal.

El valor de `sig` puede diferir del valor de `WSTOPSIG(status)`: el trazador puede provocar la inyección de una señal distinta.

Obsérvese que una señal suprimida sigue haciendo que las llamadas al sistema retornen prematuramente. En este caso, se reiniciarán las llamadas al sistema: si el trazador utiliza `PTRACE_SYSCALL`, observará que el trazado vuelve a ejecutar la llamada al sistema interrumpida (o la llamada al sistema `restart_syscall(2)` para algunas llamadas al sistema que utilizan un mecanismo de reinicio diferente). Incluso las llamadas al sistema (como `poll(2)`) que no pueden reiniciarse después de una señal se reinician tras suprimirse la señal; sin embargo, existen fallos del núcleo que hacen que algunas llamadas al sistema fallen con `EINTR` pese a que no se inyecte ninguna señal observable al trazado.

No se garantiza que las órdenes ptrace de reanudación emitidas en paradas ptrace distintas de la parada de entrega de señal inyecten una señal, incluso si `sig` es distinto de cero. No se comunica ningún error; un valor de `sig` distinto de cero puede simplemente ignorarse. Los usuarios de ptrace no deben intentar «crear una nueva señal» de este modo: utilícese `tgkill(2)` en su lugar.

El hecho de que puedan ignorarse las operaciones de inyección de señal al reanudar el trazado después de paradas ptrace que no sean de entrega de señal es causa de confusión entre los usuarios de ptrace. Un caso típico es que el trazador observe una parada de grupo, la confunda con una parada de entrega de señal y reanude el trazado con:

```
ptrace(PTRACE_restart, pid, 0, stopsig)
```

con la intención de inyectar `stopsig`, pero se ignore `stopsig` y el trazado continúe ejecutándose.

La señal `SIGCONT` tiene el efecto secundario de despertar a todos los hilos de un proceso en parada de grupo. Este efecto secundario ocurre antes de la parada de entrega de señal. El trazador no puede suprimir este efecto secundario (solo puede suprimir la inyección de señal, lo que únicamente provoca que no se ejecute en el trazado el manejador de `SIGCONT`, si está instalado). De hecho, al despertar de una parada de grupo pueden seguirle paradas de entrega de señales distintas de `SIGCONT`, si estaban pendientes cuando se entregó `SIGCONT`. En otras palabras, es posible que `SIGCONT` no sea la primera señal observada por el trazado después de enviarse.

Las señales de parada hacen que todos los hilos de un proceso entren en una parada de grupo. Este efecto secundario ocurre después de la inyección de señal y, por tanto, el trazador puede suprimirlo.

En Linux 2.4 y anteriores no puede inyectarse la señal `SIGSTOP`.

Puede utilizarse `PTRACE_GETSIGINFO` para obtener una estructura `siginfo_t` correspondiente a la señal entregada. Puede utilizarse `PTRACE_SETSIGINFO` para modificarla. Si se ha utilizado `PTRACE_SETSIGINFO` para alterar `siginfo_t`, deben coincidir el campo `si_signo` y el parámetro `sig` de la orden de reanudación; de lo contrario, el resultado no está definido.

### Parada de grupo (group-stop)

Cuando un proceso (posiblemente multihilo) recibe una señal de parada, todos sus hilos se detienen. Si algunos están siendo trazados, entran en una parada de grupo. Obsérvese que la señal de parada provocará primero una parada de entrega de señal (en un único trazado), y solo después de que sea inyectada por el trazador (o de que se haya despachado a un hilo no trazado) se iniciará la parada de grupo en todos los trazados del proceso multihilo. Como es habitual, cada trazado comunica su parada de grupo por separado al trazador correspondiente.

El trazador observa una parada de grupo como un retorno de `waitpid(2)` con `WIFSTOPPED(status)` verdadero, estando disponible la señal de parada mediante `WSTOPSIG(status)`. Algunas otras clases de parada ptrace devuelven el mismo resultado; por tanto, se recomienda realizar la llamada:

```
ptrace(PTRACE_GETSIGINFO, pid, 0, &siginfo)
```

Puede evitarse la llamada si la señal no es `SIGSTOP`, `SIGTSTP`, `SIGTTIN` o `SIGTTOU`; solo estas cuatro señales son señales de parada. Si el trazador observa otra señal, no puede tratarse de una parada de grupo. De lo contrario, el trazador necesita llamar a `PTRACE_GETSIGINFO`. Si `PTRACE_GETSIGINFO` falla con `EINVAL`, se trata definitivamente de una parada de grupo. (Son posibles otros códigos de fallo, como `ESRCH` —«no existe tal proceso»— si un `SIGKILL` terminó el trazado.)

Si el trazado se vinculó mediante `PTRACE_SEIZE`, la parada de grupo viene indicada por `PTRACE_EVENT_STOP`: `status>>16 == PTRACE_EVENT_STOP`. Esto permite detectar las paradas de grupo sin necesidad de una llamada adicional a `PTRACE_GETSIGINFO`.

Desde Linux 2.6.38, después de que el trazador observe la parada ptrace del trazado y hasta que lo reanude o termine, el trazado no se ejecutará ni enviará notificaciones (excepto su terminación por `SIGKILL`) al trazador, incluso si el trazador realiza otra llamada a `waitpid(2)`.

El comportamiento del núcleo descrito en el párrafo anterior provoca un problema en la gestión transparente de las señales de parada. Si el trazador reanuda el trazado tras una parada de grupo, la señal de parada se ignora en la práctica: el trazado no permanece detenido, sino que se ejecuta. Si el trazador no reanuda el trazado antes de la siguiente llamada a `waitpid(2)`, las futuras señales `SIGCONT` no se comunicarán al trazador; esto haría que dichas señales `SIGCONT` no tuvieran efecto sobre el trazado.

Desde Linux 3.4 existe un método para resolver este problema: en lugar de `PTRACE_CONT`, puede utilizarse una orden `PTRACE_LISTEN` para reanudar el trazado de una manera en la que no se ejecuta, sino que espera un nuevo evento que pueda comunicar mediante `waitpid(2)` (por ejemplo, cuando se reanuda por una señal `SIGCONT`).

### Paradas PTRACE_EVENT

Si el trazador establece las opciones `PTRACE_O_TRACE_*`, el trazado entrará en paradas ptrace denominadas paradas PTRACE_EVENT.

El trazador observa las paradas PTRACE_EVENT como retornos de `waitpid(2)` con `WIFSTOPPED(status)` verdadero, y `WSTOPSIG(status)` devuelve `SIGTRAP` (o, para `PTRACE_EVENT_STOP`, devuelve la señal de parada si el trazado se encuentra en parada de grupo). Se establece un bit adicional en el byte superior de la palabra de estado: el valor `status>>8` será:

```
((PTRACE_EVENT_foo<<8) | SIGTRAP).
```

Existen los siguientes eventos:

`PTRACE_EVENT_VFORK`

: Parada antes de retornar de `vfork(2)` o de `clone(2)` con el indicador `CLONE_VFORK`. Cuando se reanuda el trazado después de esta parada, esperará a que el hijo termine o ejecute exec antes de continuar su ejecución (es decir, el comportamiento habitual de `vfork(2)`).

`PTRACE_EVENT_FORK`

: Parada antes de retornar de `fork(2)` o de `clone(2)` con la señal de salida establecida en `SIGCHLD`.

`PTRACE_EVENT_CLONE`

: Parada antes de retornar de `clone(2)`.

`PTRACE_EVENT_VFORK_DONE`

: Parada antes de retornar de `vfork(2)` o de `clone(2)` con el indicador `CLONE_VFORK`, pero después de que el hijo haya desbloqueado a este trazado al terminar o ejecutar exec.

Para las cuatro paradas descritas anteriormente, la parada ocurre en el padre (es decir, el trazado), no en el hilo recién creado. Puede utilizarse `PTRACE_GETEVENTMSG` para obtener el identificador del nuevo hilo.

`PTRACE_EVENT_EXEC`

: Parada antes de retornar de `execve(2)`. Desde Linux 3.0, `PTRACE_GETEVENTMSG` devuelve el antiguo identificador de hilo.

`PTRACE_EVENT_EXIT`

: Parada antes de la terminación (incluida la terminación por `exit_group(2)`), la terminación por señal o la terminación provocada por `execve(2)` en un proceso multihilo. `PTRACE_GETEVENTMSG` devuelve el estado de salida. Pueden examinarse los registros (a diferencia de lo que sucede durante la terminación efectiva). El trazado todavía está vivo; debe reanudarse mediante `PTRACE_CONT` o desvincularse mediante `PTRACE_DETACH` para completar su terminación.

`PTRACE_EVENT_STOP`

: Parada inducida por la orden `PTRACE_INTERRUPT`, por una parada de grupo o por la parada ptrace inicial al vincularse un nuevo hijo (solo si se realizó la vinculación mediante `PTRACE_SEIZE`).

`PTRACE_EVENT_SECCOMP`

: Parada desencadenada por una regla de `seccomp(2)` al entrar el trazado en una llamada al sistema, cuando el trazador ha establecido `PTRACE_O_TRACESECCOMP`. Los datos del mensaje del evento seccomp (de la parte `SECCOMP_RET_DATA` de la regla del filtro seccomp) pueden obtenerse mediante `PTRACE_GETEVENTMSG`. La semántica de esta parada se describe con detalle en un apartado aparte más adelante.

Al aplicarse a las paradas PTRACE_EVENT, `PTRACE_GETSIGINFO` devuelve `SIGTRAP` en `si_signo`, con `si_code` establecido en `(event<<8) | SIGTRAP`.

### Paradas de llamada al sistema (syscall-stops)

Si el trazado se reanudó mediante `PTRACE_SYSCALL` o `PTRACE_SYSEMU`, entra en una parada de entrada en llamada al sistema (*syscall-enter-stop*) justo antes de entrar en cualquier llamada al sistema (que no se ejecutará si la reanudación se realizó mediante `PTRACE_SYSEMU`, independientemente de cualquier modificación de los registros en ese momento o de cómo se reanude el trazado después de esta parada). Sea cual sea el método que haya provocado la parada de entrada, si el trazador reanuda el trazado con `PTRACE_SYSCALL`, el trazado entra en una parada de salida de llamada al sistema (*syscall-exit-stop*) cuando finaliza la llamada al sistema o si la interrumpe una señal. (Es decir, nunca se produce una parada de entrega de señal entre la parada de entrada y la de salida de llamada al sistema; se produce después de la parada de salida.) Si se reanuda el trazado de cualquier otra manera (incluido `PTRACE_SYSEMU`), no se produce una parada de salida de llamada al sistema. Obsérvese que todas las menciones de `PTRACE_SYSEMU` se aplican igualmente a `PTRACE_SYSEMU_SINGLESTEP`.

Sin embargo, aunque se reanude el trazado mediante `PTRACE_SYSCALL`, no se garantiza que la próxima parada sea una parada de salida de llamada al sistema. Otras posibilidades son que el trazado se detenga en una parada PTRACE_EVENT (incluidas las paradas seccomp), termine (si entró en `_exit(3)` o `exit_group(2)`), termine por `SIGKILL` o termine silenciosamente (si es el líder de un grupo de hilos, se produjo un `execve(2)` en otro hilo y dicho hilo no está siendo trazado por el mismo trazador; esta situación se trata más adelante).

El trazador observa las paradas de entrada y de salida de llamada al sistema como un retorno de `waitpid(2)` con `WIFSTOPPED(status)` verdadero y con `WSTOPSIG(status)` igual a `SIGTRAP`. Si el trazador estableció la opción `PTRACE_O_TRACESYSGOOD`, entonces `WSTOPSIG(status)` dará el valor `(SIGTRAP | 0x80)`.

Las paradas de llamada al sistema pueden distinguirse de las paradas de entrega de señal con `SIGTRAP` mediante una consulta con `PTRACE_GETSIGINFO` para los siguientes casos:

`si_code <= 0`

: `SIGTRAP` se entregó como resultado de una acción del espacio de usuario, por ejemplo, una llamada al sistema (`tgkill(2)`, `kill(2)`, `sigqueue(3)`, etc.), el vencimiento de un temporizador POSIX, un cambio de estado en una cola de mensajes POSIX o la finalización de una operación asíncrona de E/S.

`si_code == SI_KERNEL (0x80)`

: El núcleo envió `SIGTRAP`.

`si_code == SIGTRAP` o `si_code == (SIGTRAP|0x80)`

: Se trata de una parada de llamada al sistema.

Sin embargo, las paradas de llamada al sistema se producen muy a menudo (dos veces por llamada al sistema), y efectuar `PTRACE_GETSIGINFO` para cada parada de llamada al sistema puede resultar algo costoso.

Algunas arquitecturas permiten distinguir los casos examinando registros. Por ejemplo, en x86, `rax == -ENOSYS` en una parada de entrada en llamada al sistema. Puesto que `SIGTRAP` (como cualquier otra señal) siempre se produce después de la parada de salida de llamada al sistema, y en ese momento `rax` casi nunca contiene `-ENOSYS`, el `SIGTRAP` parece una «parada de llamada al sistema que no es de entrada»; en otras palabras, parece una parada de salida de llamada al sistema inesperada y puede detectarse de este modo. Pero tal detección es frágil y es mejor evitarla.

El uso de la opción `PTRACE_O_TRACESYSGOOD` es el método recomendado para distinguir las paradas de llamada al sistema de otros tipos de paradas ptrace, ya que es fiable y no penaliza el rendimiento.

El trazador no puede distinguir entre sí las paradas de entrada y de salida de llamada al sistema. Debe mantener un registro de la secuencia de paradas ptrace para no interpretar erróneamente una parada de entrada como una de salida, o viceversa. En general, a una parada de entrada en llamada al sistema le sigue siempre una parada de salida de llamada al sistema, una parada PTRACE_EVENT o la terminación del trazado; no puede producirse ningún otro tipo de parada ptrace entre ambas. Sin embargo, obsérvese que las paradas seccomp (véase más adelante) pueden provocar paradas de salida de llamada al sistema sin paradas de entrada previas. Si se utiliza seccomp, debe tenerse cuidado para no interpretar erróneamente esas paradas como paradas de entrada en llamada al sistema.

Si después de una parada de entrada en llamada al sistema el trazador utiliza una orden de reanudación distinta de `PTRACE_SYSCALL`, no se genera la parada de salida de llamada al sistema.

Al aplicarse a paradas de llamada al sistema, `PTRACE_GETSIGINFO` devuelve `SIGTRAP` en `si_signo`, con `si_code` establecido en `SIGTRAP` o `(SIGTRAP|0x80)`.

### Paradas PTRACE_EVENT_SECCOMP (Linux 3.5 a Linux 4.7)

El comportamiento de las paradas `PTRACE_EVENT_SECCOMP` y su interacción con otros tipos de paradas ptrace ha cambiado entre versiones del núcleo. Aquí se documenta el comportamiento desde su introducción hasta Linux 4.7 inclusive. El comportamiento de las versiones posteriores del núcleo se documenta en el apartado siguiente.

Se produce una parada `PTRACE_EVENT_SECCOMP` cada vez que se activa una regla `SECCOMP_RET_TRACE`. Esto es independiente de los métodos utilizados para reanudar la llamada al sistema. En particular, seccomp sigue ejecutándose incluso cuando el trazado se ha reanudado mediante `PTRACE_SYSEMU` y se omite incondicionalmente dicha llamada al sistema.

Las reanudaciones desde esta parada se comportarán como si la parada hubiera ocurrido justo antes de la llamada al sistema en cuestión. En particular, tanto `PTRACE_SYSCALL` como `PTRACE_SYSEMU` normalmente causarán una parada de entrada posterior. Sin embargo, si después de la parada `PTRACE_EVENT_SECCOMP` el número de llamada al sistema es negativo, se omitirán tanto la parada de entrada como la propia llamada al sistema. Esto significa que, si el número de llamada al sistema es negativo después de una parada `PTRACE_EVENT_SECCOMP` y se reanuda el trazado mediante `PTRACE_SYSCALL`, la próxima parada observada será una parada de salida de llamada al sistema en lugar de la parada de entrada que podría haberse esperado.

### Paradas PTRACE_EVENT_SECCOMP (desde Linux 4.8)

A partir de Linux 4.8, se reordenó la parada `PTRACE_EVENT_SECCOMP` para que se produzca entre la parada de entrada y la de salida de llamada al sistema. Obsérvese que seccomp ya no se ejecuta (ni se comunicará ningún `PTRACE_EVENT_SECCOMP`) si se omite la llamada al sistema debido a `PTRACE_SYSEMU`.

Funcionalmente, una parada `PTRACE_EVENT_SECCOMP` es comparable a una parada de entrada en una llamada al sistema (esto es, continuar con `PTRACE_SYSCALL` provocará paradas de salida de llamada al sistema; se puede cambiar el número de llamada al sistema y cualquier otro registro modificado resulta asimismo visible para la llamada que se ejecutará). Obsérvese que puede haber habido una parada de entrada previa, pero no es obligatorio.

Después de una parada `PTRACE_EVENT_SECCOMP`, se ejecutará seccomp de nuevo, funcionando ahora una regla `SECCOMP_RET_TRACE` de igual modo que `SECCOMP_RET_ALLOW`. En concreto, esto significa que, si no se modifican los registros durante la parada `PTRACE_EVENT_SECCOMP`, se permitirá entonces la llamada al sistema.

### Paradas PTRACE_SINGLESTEP

[Todavía no se han documentado los detalles de este tipo de paradas.]

### Órdenes ptrace informativas y de reanudación

La mayoría de las órdenes ptrace (todas, excepto `PTRACE_ATTACH`, `PTRACE_SEIZE`, `PTRACE_TRACEME`, `PTRACE_INTERRUPT` y `PTRACE_KILL`) requieren que el trazado se encuentre en parada ptrace; en caso contrario fallan con `ESRCH`.

Cuando el trazado se encuentra en parada ptrace, el trazador puede leer y escribir datos del trazado mediante órdenes informativas. Estas órdenes dejan al trazado en estado de parada ptrace:

```
ptrace(PTRACE_PEEKTEXT/PEEKDATA/PEEKUSER, pid, addr, 0);
ptrace(PTRACE_POKETEXT/POKEDATA/POKEUSER, pid, addr, long_val);
ptrace(PTRACE_GETREGS/GETFPREGS, pid, 0, &struct);
ptrace(PTRACE_SETREGS/SETFPREGS, pid, 0, &struct);
ptrace(PTRACE_GETREGSET, pid, NT_foo, &iov);
ptrace(PTRACE_SETREGSET, pid, NT_foo, &iov);
ptrace(PTRACE_GETSIGINFO, pid, 0, &siginfo);
ptrace(PTRACE_SETSIGINFO, pid, 0, &siginfo);
ptrace(PTRACE_GETEVENTMSG, pid, 0, &long_var);
ptrace(PTRACE_SETOPTIONS, pid, 0, PTRACE_O_flags);
```

Obsérvese que algunos errores no se comunican. Por ejemplo, establecer la información de señal (`siginfo`) puede no tener efecto en algunas paradas ptrace y, sin embargo, la llamada puede tener éxito (devolver 0 y no establecer `errno`); una consulta mediante `PTRACE_GETEVENTMSG` puede tener éxito y devolver algún valor arbitrario si la parada ptrace actual no está documentada como una parada que devuelve un mensaje de evento significativo.

La llamada:

```
ptrace(PTRACE_SETOPTIONS, pid, 0, PTRACE_O_flags);
```

afecta a un solo trazado. Se sustituyen los indicadores actuales del trazado. Los nuevos trazados creados y vinculados automáticamente mediante las opciones activas `PTRACE_O_TRACEFORK`, `PTRACE_O_TRACEVFORK` o `PTRACE_O_TRACECLONE` heredan estos indicadores.

Otro grupo de órdenes hace que se ejecute el trazado en parada ptrace. Tienen la forma:

```
ptrace(cmd, pid, 0, sig);
```

donde `cmd` es `PTRACE_CONT`, `PTRACE_LISTEN`, `PTRACE_DETACH`, `PTRACE_SYSCALL`, `PTRACE_SINGLESTEP`, `PTRACE_SYSEMU` o `PTRACE_SYSEMU_SINGLESTEP`. Si el trazado se encuentra en parada de entrega de señal, `sig` es la señal que se inyectará (si es distinto de cero). En caso contrario, puede ignorarse `sig`. (Al reanudar un trazado desde una parada ptrace distinta de la parada de entrega de señal, se recomienda pasar siempre 0 en `sig`.)

### Vinculación y desvinculación

Un hilo puede vincularse al trazador mediante la llamada:

```
ptrace(PTRACE_ATTACH, pid, 0, 0);
```

o bien:

```
ptrace(PTRACE_SEIZE, pid, 0, PTRACE_O_flags);
```

`PTRACE_ATTACH` envía `SIGSTOP` a este hilo. Si el trazador quiere que esta señal `SIGSTOP` no tenga efecto, debe suprimirla. ¡Obsérvese que, si se envían simultáneamente otras señales a este hilo durante la vinculación, el trazador puede observar primero que el trazado entra en una parada de entrega de señal por otras señales! La práctica habitual es reinyectar dichas señales hasta observar `SIGSTOP` y después suprimir la inyección de `SIGSTOP`. El fallo de diseño aquí es que una vinculación ptrace y un `SIGSTOP` entregado simultáneamente pueden competir entre sí, y puede perderse el `SIGSTOP` concurrente.

Como la vinculación envía `SIGSTOP` y el trazador normalmente lo suprime, esto puede provocar un retorno espurio de `EINTR` de la llamada al sistema que se esté ejecutando en el trazado, como se describe en el apartado «Inyección y supresión de señales».

Desde Linux 3.4 puede utilizarse `PTRACE_SEIZE` en lugar de `PTRACE_ATTACH`. `PTRACE_SEIZE` no detiene el proceso vinculado. Si es necesario detenerlo después de vincularlo (o en cualquier otro momento) sin enviarle señales, utilícese la orden `PTRACE_INTERRUPT`.

La operación:

```
ptrace(PTRACE_TRACEME, 0, 0, 0);
```

convierte el hilo invocante en un trazado. El hilo sigue ejecutándose (no entra en una parada ptrace). Una práctica común es hacer seguir `PTRACE_TRACEME` de:

```
raise(SIGSTOP);
```

y permitir que el padre (que ahora es nuestro trazador) observe nuestra parada de entrega de señal.

Si están activadas las opciones `PTRACE_O_TRACEFORK`, `PTRACE_O_TRACEVFORK` o `PTRACE_O_TRACECLONE`, los hijos creados mediante, respectivamente, `vfork(2)` o `clone(2)` con el indicador `CLONE_VFORK`, `fork(2)` o `clone(2)` con la señal de salida establecida en `SIGCHLD`, y otras variantes de `clone(2)`, quedan automáticamente vinculados al mismo trazador que trazaba a su padre. (El orden de la enumeración se conserva tal como figura en el original; véanse las descripciones individuales de cada opción.) Se entrega `SIGSTOP` a los hijos, lo que hace que entren en una parada de entrega de señal después de salir de la llamada al sistema que los creó.

La desvinculación del trazado se realiza mediante:

```
ptrace(PTRACE_DETACH, pid, 0, sig);
```

`PTRACE_DETACH` es una operación de reanudación; por ello requiere que el trazado esté en parada ptrace. Si está en una parada de entrega de señal, puede inyectarse una señal. En caso contrario, el parámetro `sig` puede ignorarse silenciosamente.

Si el trazado está en ejecución cuando el trazador desea desvincularse de él, la solución habitual es enviar `SIGSTOP` (mediante `tgkill(2)`, para asegurarse de que llega al hilo correcto), esperar a que el trazado se detenga en una parada de entrega de señal por `SIGSTOP` y después desvincularlo (suprimiendo la inyección de `SIGSTOP`). Un fallo de diseño es que esto puede competir con señales `SIGSTOP` concurrentes. Otra complicación es que el trazado puede entrar en otras paradas ptrace y es necesario reanudarlo y volver a esperar hasta observar `SIGSTOP`. Otra complicación es asegurarse de que el trazado no esté ya en parada ptrace, puesto que mientras lo está no se produce ninguna entrega de señal, ni siquiera de `SIGSTOP`.

Si el trazador termina, todos los trazados se desvinculan y reanudan automáticamente, salvo cuando se encontraban en parada de grupo. La gestión de la reanudación desde una parada de grupo presenta actualmente fallos, pero el comportamiento previsto es dejar el trazado detenido y a la espera de `SIGCONT`. Si el trazado se reanuda desde una parada de entrega de señal, se inyecta la señal pendiente.

### execve(2) bajo ptrace

Cuando un hilo de un proceso multihilo llama a `execve(2)`, el núcleo destruye todos los demás hilos del proceso y restablece el identificador de hilo del que ejecuta exec al identificador del grupo de hilos (identificador de proceso). (O, expresado de otro modo, cuando un proceso multihilo realiza un `execve(2)`, al completarse la llamada parece que el `execve(2)` ocurrió en el líder del grupo de hilos, independientemente de qué hilo realizó el `execve(2)`.) Este restablecimiento del identificador de hilo resulta muy confuso para los trazadores:

- Todos los demás hilos se detienen en una parada `PTRACE_EVENT_EXIT` si se activó la opción `PTRACE_O_TRACEEXIT`. Después, todos los demás hilos excepto el líder del grupo de hilos comunican su terminación como si hubieran terminado mediante `_exit(3)` con código de salida 0.
- El trazado que está ejecutando exec cambia su identificador de hilo mientras está en `execve(2)`. (Recuérdese que, bajo ptrace, el «pid» devuelto por `waitpid(2)` o pasado a las llamadas ptrace es el identificador de hilo del trazado.) Es decir, se restablece el identificador de hilo del trazado para que sea igual a su identificador de proceso, que coincide con el identificador de hilo del líder del grupo de hilos.
- A continuación se produce una parada `PTRACE_EVENT_EXEC`, si se activó la opción `PTRACE_O_TRACEEXEC`.
- Si el líder del grupo de hilos ha comunicado ya su parada `PTRACE_EVENT_EXIT`, al trazador le parece que el líder del grupo, ya terminado, «reaparece de la nada». (Nota: el original afirma que el líder del grupo de hilos no comunica su terminación mediante `WIFEXITED(status)` «hasta que haya al menos otro hilo vivo». Esta formulación se conserva por fidelidad al original y se señala en el registro del cotejo. Según el texto, ello elimina la posibilidad de que el trazador observe que termina y luego reaparece.) Si el líder del grupo de hilos aún estaba vivo, al trazador puede parecerle que retorna de una llamada al sistema distinta de aquella en la que entró, o incluso que «retorna de una llamada al sistema aunque no estaba en ninguna llamada al sistema». Si el líder del grupo de hilos no estaba siendo trazado (o estaba siendo trazado por otro trazador), durante `execve(2)` parecerá que se ha convertido en un trazado del trazador del hilo trazado que ejecuta exec.

Todos los efectos anteriores son consecuencias del cambio de identificador de hilo en el trazado.

La opción `PTRACE_O_TRACEEXEC` es la herramienta recomendada para gestionar esta situación. En primer lugar, habilita la parada `PTRACE_EVENT_EXEC`, que ocurre antes de que retorne `execve(2)`. En esta parada, el trazador puede utilizar `PTRACE_GETEVENTMSG` para obtener el antiguo identificador de hilo del trazado. (Esta funcionalidad se introdujo en Linux 3.0.) En segundo lugar, la opción `PTRACE_O_TRACEEXEC` deshabilita la generación histórica de `SIGTRAP` en `execve(2)`.

Cuando el trazador recibe la notificación de parada `PTRACE_EVENT_EXEC`, se garantiza que, excepto este trazado y el líder del grupo de hilos, no queda vivo ningún otro hilo del proceso.

Al recibir la notificación de parada `PTRACE_EVENT_EXEC`, el trazador debe limpiar todas sus estructuras internas de datos que describen los hilos de este proceso y conservar una sola estructura de datos: la que describe el único trazado que sigue en ejecución, con:

```
thread ID == thread group ID == process ID.
```

Ejemplo: dos hilos llaman a `execve(2)` al mismo tiempo:

```
*** we get syscall-enter-stop in thread 1: **
PID1 execve("/bin/foo", "foo" <unfinished ...>
*** we issue PTRACE_SYSCALL for thread 1 **
*** we get syscall-enter-stop in thread 2: **
PID2 execve("/bin/bar", "bar" <unfinished ...>
*** we issue PTRACE_SYSCALL for thread 2 **
*** we get PTRACE_EVENT_EXEC for PID0, we issue PTRACE_SYSCALL **
*** we get syscall-exit-stop for PID0: **
PID0 <... execve resumed> )             = 0
```

Si la opción `PTRACE_O_TRACEEXEC` no está activa para el trazado que ejecuta exec, y si este se vinculó mediante `PTRACE_ATTACH` en lugar de `PTRACE_SEIZE`, el núcleo entrega una señal `SIGTRAP` adicional al trazado después de que retorne `execve(2)`. Se trata de una señal ordinaria (similar a la que puede generar `kill -TRAP`), no de un tipo especial de parada ptrace. Aplicar `PTRACE_GETSIGINFO` a esta señal devuelve `si_code` establecido en 0 (`SI_USER`). Esta señal puede estar bloqueada por la máscara de señales y, por tanto, puede entregarse mucho más tarde.

Normalmente, el trazador (por ejemplo, `strace(1)`) no querrá mostrar al usuario esta señal `SIGTRAP` adicional posterior a execve, y suprimiría su entrega al trazado (si `SIGTRAP` tiene la disposición `SIG_DFL`, es una señal de terminación). Sin embargo, no resulta fácil determinar qué `SIGTRAP` debe suprimirse. El método recomendado es establecer la opción `PTRACE_O_TRACEEXEC` o utilizar `PTRACE_SEIZE`, suprimiendo así este `SIGTRAP` adicional.

### Padre real

La API ptrace utiliza (o abusa de) la señalización estándar padre/hijo de UNIX mediante `waitpid(2)`. Esto solía hacer que el padre real del proceso dejara de recibir varios tipos de notificaciones de `waitpid(2)` cuando algún otro proceso estaba trazando al proceso hijo.

Muchos de estos fallos se han corregido, pero en Linux 2.6.38 aún existían varios; véase Fallos más adelante.

En Linux 2.6.38, se considera que lo siguiente funciona correctamente:

- La terminación normal o por señal se comunica primero al trazador y después, cuando el trazador consume el resultado de `waitpid(2)`, al padre real (a este último solo cuando termina todo el proceso multihilo). Si el trazador y el padre real son el mismo proceso, se envía la notificación una sola vez.

## Valor de retorno

En caso de éxito, las operaciones `PTRACE_PEEK*` devuelven los datos solicitados (pero véase Notas), la operación `PTRACE_SECCOMP_GET_FILTER` devuelve el número de instrucciones del programa BPF, la operación `PTRACE_GET_SYSCALL_INFO` devuelve el número de bytes disponibles para que los escriba el núcleo y las demás operaciones devuelven cero.

En caso de error, todas las operaciones devuelven -1 y se establece `errno` para indicar el error. Dado que el valor devuelto por una operación `PTRACE_PEEK*` exitosa puede ser -1, el invocante debe poner `errno` a cero antes de la llamada y comprobarlo después para determinar si se produjo o no un error.

## Errores

`EBUSY`

: (Solo i386.) Se produjo un error al asignar o liberar un registro de depuración.

`EFAULT`

: Se intentó leer o escribir en un área no válida de la memoria del trazador o del trazado, probablemente porque el área no estaba mapeada o no era accesible. Desafortunadamente, en Linux diferentes variantes de este fallo devuelven `EIO` o `EFAULT` de manera más o menos arbitraria.

`EINVAL`

: Se intentó establecer una opción no válida.

`EIO`

: `op` no es válido, se intentó leer o escribir en un área no válida de la memoria del trazador o del trazado, no se respetó la alineación a palabra o se especificó una señal no válida durante una operación de reanudación.

`EPERM`

: El proceso especificado no puede trazarse. Esto puede deberse a que el trazador tiene privilegios insuficientes (la capacidad requerida es `CAP_SYS_PTRACE`); los procesos sin privilegios no pueden trazar procesos a los que no pueden enviar señales o que ejecutan programas set-user-ID/set-group-ID, por razones obvias. Como alternativa, el proceso puede estar ya siendo trazado o (antes de Linux 2.6.26) ser `init(1)` (PID 1).

`ESRCH`

: El proceso especificado no existe, no está siendo trazado actualmente por el invocante o no está detenido (en operaciones que requieren un trazado detenido).

## Estándares

Ninguno.

## Historia

SVr4, 4.3BSD.

Antes de Linux 2.6.26, `init(1)`, el proceso con PID 1, no podía ser trazado.

## Notas

Aunque los argumentos de `ptrace()` se interpretan según el prototipo indicado, glibc declara actualmente `ptrace()` como una función variádica con solo el argumento `op` fijo. Se recomienda suministrar siempre cuatro argumentos, incluso cuando la operación solicitada no los utilice, estableciendo los argumentos no utilizados o ignorados en `0L` o `(void *) 0`.

El padre de un trazado sigue siendo el trazador incluso si ese trazador llama a `execve(2)` (formulación del original).

La disposición del contenido de la memoria y del área USER es muy específica del sistema operativo y la arquitectura. El desplazamiento suministrado y los datos devueltos podrían no ajustarse por completo a la definición de `struct user`.

El tamaño de una «palabra» viene determinado por la variante del sistema operativo (por ejemplo, en Linux de 32 bits es de 32 bits).

Esta página documenta cómo funciona actualmente la llamada a `ptrace()` en Linux. Su comportamiento difiere considerablemente en otras variantes de UNIX. En cualquier caso, el uso de `ptrace()` es muy específico del sistema operativo y la arquitectura.

### Comprobación del modo de acceso ptrace

Diversas partes de la API entre el núcleo y el espacio de usuario (no solo las operaciones `ptrace()`) requieren las denominadas comprobaciones del modo de acceso ptrace, cuyo resultado determina si se permite una operación (o, en algunos casos, hace que una operación de «lectura» devuelva datos depurados). Estas comprobaciones se realizan en casos en los que un proceso puede inspeccionar información sensible sobre otro proceso o, en algunos casos, modificar su estado. Se basan en factores como las credenciales y capacidades de los dos procesos, si el proceso «destino» tiene habilitado el atributo de volcado de memoria (dumpable), y los resultados de las comprobaciones realizadas por cualquier módulo de seguridad de Linux (LSM) habilitado —por ejemplo, SELinux, Yama o Smack— y por el LSM commoncap (que siempre se invoca).

Antes de Linux 2.6.27, todas las comprobaciones de acceso eran de un solo tipo. Desde Linux 2.6.27 se distinguen dos niveles de modo de acceso:

`PTRACE_MODE_READ`

: Para operaciones de «lectura» u otras operaciones menos peligrosas, como `get_robust_list(2)`; `kcmp(2)`; lectura de `/proc/pid/auxv`, `/proc/pid/environ` o `/proc/pid/stat`; o `readlink(2)` de un archivo `/proc/pid/ns/*`.

`PTRACE_MODE_ATTACH`

: Para operaciones de «escritura» u otras operaciones más peligrosas, como la vinculación mediante ptrace (`PTRACE_ATTACH`) a otro proceso o la llamada a `process_vm_writev(2)`. (`PTRACE_MODE_ATTACH` era, en la práctica, el modo predeterminado antes de Linux 2.6.27.)

Desde Linux 4.5, las comprobaciones de modo de acceso anteriores se combinan mediante una operación OR bit a bit con uno de los modificadores siguientes:

`PTRACE_MODE_FSCREDS`

: Utiliza los UID y GID de sistema de archivos del invocante (véase `credentials(7)`) o las capacidades efectivas para las comprobaciones del LSM.

`PTRACE_MODE_REALCREDS`

: Utiliza los UID y GID reales del invocante o las capacidades permitidas para las comprobaciones del LSM. En la práctica, este era el comportamiento predeterminado antes de Linux 4.5.

Dado que suele combinarse uno de los modificadores de credenciales con uno de los modos de acceso mencionados, se definen en el código fuente del núcleo ciertas macros para las combinaciones:

`PTRACE_MODE_READ_FSCREDS`

: Definida como `PTRACE_MODE_READ | PTRACE_MODE_FSCREDS`.

`PTRACE_MODE_READ_REALCREDS`

: Definida como `PTRACE_MODE_READ | PTRACE_MODE_REALCREDS`.

`PTRACE_MODE_ATTACH_FSCREDS`

: Definida como `PTRACE_MODE_ATTACH | PTRACE_MODE_FSCREDS`.

`PTRACE_MODE_ATTACH_REALCREDS`

: Definida como `PTRACE_MODE_ATTACH | PTRACE_MODE_REALCREDS`.

Puede combinarse mediante una operación OR otro modificador con el modo de acceso:

`PTRACE_MODE_NOAUDIT` (desde Linux 3.3)

: No audita esta comprobación del modo de acceso. El modificador se emplea para comprobaciones de modo de acceso ptrace (como las efectuadas al leer `/proc/pid/stat`) que se limitan a hacer que la salida se filtre o depure, en lugar de devolver un error al invocante. En estos casos, acceder al archivo no constituye una violación de seguridad y no hay motivo para generar un registro de auditoría de seguridad. Este modificador suprime la generación de dicho registro para esa comprobación de acceso concreta.

Obsérvese que todas las constantes `PTRACE_MODE_*` descritas en este apartado son internas del núcleo y no visibles desde el espacio de usuario. Los nombres de las constantes se mencionan aquí para identificar los distintos tipos de comprobación del modo de acceso ptrace que se realizan para diversas llamadas al sistema y accesos a distintos pseudoarchivos (por ejemplo, bajo `/proc`). Estos nombres se emplean en otras páginas de manual como una forma abreviada de identificar las diferentes comprobaciones del núcleo.

El algoritmo que se emplea para comprobar el modo de acceso ptrace determina si el proceso invocante está autorizado a realizar la acción correspondiente sobre el proceso destino. (En el caso de la apertura de archivos de `/proc/pid`, el «proceso invocante» es el que abre el archivo y el proceso con el PID correspondiente es el «proceso destino».) El algoritmo es el siguiente:

**(1)** Si el hilo invocante y el hilo destino pertenecen al mismo grupo de hilos, siempre se permite el acceso.

**(2)** Si el modo de acceso especifica `PTRACE_MODE_FSCREDS`, se emplean, para la comprobación del siguiente paso, los UID y GID de sistema de archivos del invocante. (Como se señala en `credentials(7)`, los UID y GID de sistema de archivos tienen casi siempre los mismos valores que los identificadores efectivos correspondientes.)

En caso contrario, el modo de acceso especifica `PTRACE_MODE_REALCREDS`, por lo que se utilizan los UID y GID reales del invocante para las comprobaciones del paso siguiente. (La mayoría de las API que comprueban los UID y GID del invocante utilizan los identificadores efectivos. Por motivos históricos, la comprobación `PTRACE_MODE_REALCREDS` utiliza en su lugar los identificadores reales.)

**(3)** Denegar el acceso si no es verdadera ninguna de las condiciones siguientes:

- Los identificadores de usuario real, efectivo y guardado del destino coinciden con el identificador de usuario del invocante, y los identificadores de grupo real, efectivo y guardado del destino coinciden con el identificador de grupo del invocante.
- El invocante posee la capacidad `CAP_SYS_PTRACE` en el espacio de nombres de usuario del destino.

**(4)** Denegar el acceso si el atributo dumpable del proceso destino tiene un valor distinto de 1 (`SUID_DUMP_USER`; véase la descripción de `PR_SET_DUMPABLE` en `prctl(2)`) y el invocante no posee la capacidad `CAP_SYS_PTRACE` en el espacio de nombres de usuario del proceso destino.

**(5)** Se invoca la interfaz LSM del núcleo `security_ptrace_access_check()` para determinar si se permite el acceso ptrace. Los resultados dependen del LSM o de los LSM. La implementación de esta interfaz en el LSM commoncap lleva a cabo los pasos siguientes:

**(5.1)** Si el modo de acceso incluye `PTRACE_MODE_FSCREDS`, utilizar el conjunto de capacidades *efectivas* del invocante en la comprobación siguiente; en caso contrario (el modo de acceso especifica `PTRACE_MODE_REALCREDS`), utilizar el conjunto de capacidades *permitidas* del invocante.

**(5.2)** Denegar el acceso si no es verdadera ninguna de las condiciones siguientes:

- El invocante y el proceso destino están en el mismo espacio de nombres de usuario y las capacidades del invocante son un superconjunto de las capacidades *permitidas* del proceso destino.
- El invocante posee la capacidad `CAP_SYS_PTRACE` en el espacio de nombres de usuario del proceso destino.

Obsérvese que el LSM commoncap no distingue entre `PTRACE_MODE_READ` y `PTRACE_MODE_ATTACH`.

**(6)** Si ninguno de los pasos anteriores ha denegado el acceso, se permite.

### /proc/sys/kernel/yama/ptrace_scope

En sistemas con el módulo de seguridad de Linux (LSM) Yama instalado (es decir, cuyo núcleo se configuró con `CONFIG_SECURITY_YAMA`), puede utilizarse el archivo `/proc/sys/kernel/yama/ptrace_scope` (disponible desde Linux 3.4) para restringir la posibilidad de trazar un proceso mediante `ptrace()` (y, por tanto, también la posibilidad de utilizar herramientas como `strace(1)` y `gdb(1)`). El objetivo de tales restricciones es impedir la escalada de ataques en los que un proceso comprometido puede vincularse mediante ptrace a otros procesos sensibles (por ejemplo, un agente GPG o una sesión SSH) pertenecientes al usuario, con el fin de obtener credenciales adicionales que puedan existir en memoria y ampliar así el alcance del ataque.

Más precisamente, el LSM Yama limita dos tipos de operaciones:

- Cualquier operación que realice una comprobación del modo de acceso ptrace `PTRACE_MODE_ATTACH`, por ejemplo, `PTRACE_ATTACH` de `ptrace()`. (Véase la explicación sobre comprobación del modo de acceso ptrace más arriba.)
- `PTRACE_TRACEME` de `ptrace()`.

Un proceso que posea la capacidad `CAP_SYS_PTRACE` puede actualizar el archivo `/proc/sys/kernel/yama/ptrace_scope` con uno de los valores siguientes:

0 («permisos ptrace clásicos»)

: Ninguna restricción adicional para las operaciones que realizan comprobaciones `PTRACE_MODE_ATTACH` (más allá de las impuestas por commoncap y los demás LSM).

: El uso de `PTRACE_TRACEME` no cambia.

1 («ptrace restringido») [valor predeterminado]

: Al realizar una operación que requiera una comprobación `PTRACE_MODE_ATTACH`, el proceso invocante debe poseer la capacidad `CAP_SYS_PTRACE` en el espacio de nombres de usuario del proceso destino o tener una relación predefinida con este. De manera predeterminada, la relación predefinida consiste en que el proceso destino debe ser descendiente del invocante.

: Un proceso destino puede emplear la operación `PR_SET_PTRACER` de `prctl(2)` para declarar un PID adicional al que se permite realizar operaciones `PTRACE_MODE_ATTACH` sobre el destino. Véase el archivo del código fuente del núcleo `Documentation/admin-guide/LSM/Yama.rst` para más detalles.

: El uso de `PTRACE_TRACEME` no cambia.

2 («vinculación solo para administradores»)

: Solo los procesos que posean la capacidad `CAP_SYS_PTRACE` en el espacio de nombres de usuario del proceso destino pueden realizar operaciones `PTRACE_MODE_ATTACH` o trazar hijos que empleen `PTRACE_TRACEME`.

3 («sin vinculación»)

: Ningún proceso puede realizar operaciones `PTRACE_MODE_ATTACH` ni trazar hijos que empleen `PTRACE_TRACEME`.

: Una vez escrito este valor en el archivo, no puede cambiarse.

Respecto a los valores 1 y 2, obsérvese que crear un nuevo espacio de nombres de usuario elimina en la práctica la protección que ofrece Yama. Esto se debe a que un proceso del espacio de nombres de usuario padre cuyo UID efectivo coincide con el UID del creador de un espacio de nombres hijo posee todas las capacidades (incluida `CAP_SYS_PTRACE`) al realizar operaciones dentro de ese espacio de nombres de usuario hijo (y de sus descendientes más alejados). Por consiguiente, cuando un proceso intenta utilizar espacios de nombres de usuario para confinarse, debilita inadvertidamente las protecciones ofrecidas por el LSM Yama.

### Diferencias entre la biblioteca C y el núcleo

En el nivel de la llamada al sistema, las operaciones `PTRACE_PEEKTEXT`, `PTRACE_PEEKDATA` y `PTRACE_PEEKUSER` tienen una API diferente: almacenan el resultado en la dirección especificada por el parámetro `data` y el valor de retorno es el indicador de error. La función envolvente de glibc proporciona la API indicada anteriormente en Descripción, en la que el resultado se devuelve mediante el valor de retorno de la función.

## Fallos

En hosts con cabeceras del núcleo Linux 2.6, `PTRACE_SETOPTIONS` está declarado con un valor distinto al de Linux 2.4. Esto hace que aplicaciones compiladas con las cabeceras del núcleo Linux 2.6 fallen al ejecutarse en Linux 2.4. Puede evitarse este problema redefiniendo `PTRACE_SETOPTIONS` como `PTRACE_OLDSETOPTIONS`, si está definido.

Las notificaciones de parada de grupo se envían al trazador, pero no al padre real. Última confirmación en 2.6.38.6.

Si se está trazando un líder de grupo de hilos y termina llamando a `_exit(3)`, se producirá para él una parada `PTRACE_EVENT_EXIT` (si se solicitó), pero la notificación `WIFEXITED` posterior no se entregará hasta que terminen todos los demás hilos. Como se ha explicado anteriormente, si uno de los otros hilos llama a `execve(2)`, nunca se comunicará la terminación del líder del grupo de hilos. Si el hilo que ejecuta exec no está siendo trazado por este trazador, el trazador nunca sabrá que ocurrió un `execve(2)`. Una posible solución alternativa consiste en desvincular el líder del grupo de hilos mediante `PTRACE_DETACH` en lugar de reanudarlo en este caso. Última confirmación en 2.6.38.6.

Una señal `SIGKILL` todavía puede provocar una parada `PTRACE_EVENT_EXIT` antes de la terminación efectiva por señal. Esto podría cambiar en el futuro; se pretende que `SIGKILL` siempre termine de inmediato las tareas, incluso bajo ptrace. Última confirmación en Linux 3.13.

Algunas llamadas al sistema retornan con `EINTR` si se envió una señal a un trazado, pero el trazador suprimió su entrega. (Es una operación muy habitual: normalmente, los depuradores la efectúan en cada vinculación para no introducir una señal `SIGSTOP` espuria.) En Linux 3.2.9 se ven afectadas las siguientes llamadas al sistema (esta lista probablemente esté incompleta): `epoll_wait(2)` y `read(2)` de un descriptor de archivo de `inotify(7)`. El síntoma habitual de este fallo es que, al vincularse a un proceso en reposo mediante la orden:

```
strace -p <process-ID>
```

entonces, en lugar de la salida habitual y esperada de una sola línea, como:

```
restart_syscall(<... resuming interrupted call ...>_
```

o:

```
select(6, [5], NULL, [5], NULL_
```

(donde «_» indica la posición del cursor), se observa más de una línea. Por ejemplo:

```


    clock_gettime(CLOCK_MONOTONIC, {15370, 690928118}) = 0

    epoll_wait(4,_
```

Lo que no se ve aquí es que el proceso estaba bloqueado en `epoll_wait(2)` antes de que `strace(1)` se vinculara a él. La vinculación hizo que `epoll_wait(2)` retornara al espacio de usuario con el error `EINTR`. En este caso concreto, el programa reaccionó a `EINTR` comprobando la hora actual y ejecutando de nuevo `epoll_wait(2)`. (Los programas que no esperan dichos errores `EINTR` espurios pueden comportarse de forma imprevista al vincularse a ellos `strace(1)`.)

Contrariamente a las reglas habituales, la función envolvente de glibc para `ptrace()` puede establecer `errno` en cero.

## Véase también

`gdb(1)`, `ltrace(1)`, `strace(1)`, `clone(2)`, `execve(2)`, `fork(2)`, `gettid(2)`, `prctl(2)`, `seccomp(2)`, `sigaction(2)`, `tgkill(2)`, `vfork(2)`, `waitpid(2)`, `exec(3)`, `capabilities(7)`, `signal(7)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->

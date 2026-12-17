# ptrace(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/ptrace.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 1999, ike Coleman <mkc@acm.org>; Copyright 2011, Denys Vlasenko <dvlasenk@redhat.com>; Copyright 2015-2016, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [GPL-2.0-or-later](licencias/GPL-2.0-or-later.txt)

Fuente exacta: `man/man2/ptrace.2`; SHA-256 `c63c97b30b438794aa4acfcc5a6a34da94bc0db4d9f884467d1e22f6b74154d3`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 11; segmentos con conservación literal por fragmentos: 23.

## Nombre

ptrace - traza de proceso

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

La llamada al sistema `ptrace()` proporciona un medio por el cual un proceso (el "tracer") puede observar y controlar la ejecución de otro proceso (el "tracee"), y examinar y cambiar la memoria y los registros del trazado. Se utiliza principalmente para implementar depuración de puntos de ruptura y rastreo de llamadas al sistema.

Un trazo primero necesita ser apegado al trazador. El apego y los comandos posteriores son por hilo: en un proceso multitejido, cada hilo puede ser apegado individualmente a un trazador (potencialmente diferente), o no se adjunta y por lo tanto no depurado. Por lo tanto, "tracee" siempre significa "(uno) hilo", nunca "un proceso (posiblemente multiteleido)".

```
ptrace(PTRACE_foo, pid, ...)
```

donde `pid` es el ID de hilo del hilo correspondiente de Linux.

(Nota que en esta página, un "proceso multitrecho" significa un grupo de hilos compuesto por hilos creados usando el `clone(2)` `CLONE_THREAD` indicador.)

Un proceso puede iniciar un trazo llamando a `fork(2)` y teniendo al niño resultante hacer un `PTRACE_TRACEME`, seguido (típicamente) por un `execve(2)`. Alternativamente, un proceso puede comenzar a trazar otro proceso utilizando `PTRACE_ATTACH` o `PTRACE_SEIZE`.

Mientras se rastrea, el trazado se detendrá cada vez que se entrega una señal, incluso si la señal se está ignorando. (Una excepción es `SIGKILL`, que tiene su efecto habitual.) El trazador será notificado en su siguiente llamada a `waitpid(2)` (o una de las llamadas al sistema "espera" relacionadas); esa llamada devolverá una `status` valor que contiene información que indica la causa de la parada en el trazado. Mientras el trazado se detiene, el trazador puede utilizar varios ptrace operaciones para inspeccionar y modificar el trazo. El rastreador entonces hace que el trazado continúe, opcionalmente ignorando la señal entregada (o incluso entregando una señal diferente en su lugar).

Si la opción `PTRACE_O_TRACEEXEC` no está en vigor, todas las llamadas exitosas a `execve(2)` por el proceso trazado harán que se envíe una señal `SIGTRAP`, dándole al padre la oportunidad de ganar control antes de que el nuevo programa comience a ejecutar.

Cuando el trazador está terminado de rastrear, puede hacer que el trazado siga ejecutando en un modo normal y sin tracción a través de `PTRACE_DETACH`.

El valor de `op` determina la operación a realizar:

`PTRACE_TRACEME`

: Indicar que este proceso debe ser trazado por su padre. Un proceso probablemente no debe hacer esta operación si su padre no está esperando rastrearlo. (`pid`, `addr`, y `data` son ignorados.)

: La operación `PTRACE_TRACEME` es utilizada sólo por el trazado; las operaciones restantes son utilizadas sólo por el trazador. En las siguientes operaciones, `pid` especifica el identificador de hilo del trazado para ser actuado. Para operaciones distintas a `PTRACE_ATTACH`, `PTRACE_SEIZE`, `PTRACE_INTERRUPT`, y `PTRACE_KILL`, el trazado debe ser detenido.

`PTRACE_PEEKTEXT`

`PTRACE_PEEKDATA`

: Lea una palabra en la dirección `addr` en la memoria del tracee, devolviendo la palabra como resultado de la llamada `ptrace()`. Linux no tiene espacios separados de texto y dirección de datos, por lo que estas dos operaciones son actualmente equivalentes. (`data` es ignorado; pero ver `NOTES`.)

`PTRACE_PEEKUSER`

: Lea una palabra en offset `addr` en la zona `USER` del trazado, que contiene los registros y otra información sobre el proceso (véase `<sys/user.h>`). La palabra se devuelve como resultado de la llamada `ptrace()`. Típicamente, el offset debe ser alineado por palabra, aunque esto puede variar por arquitectura. Véase `NOTES`. (`data` es ignorado; pero véase `NOTES`.)

`PTRACE_POKETEXT`

`PTRACE_POKEDATA`

: Copiar la palabra `data` a la dirección `addr` en la memoria del trazado. En cuanto a `PTRACE_PEEKTEXT` y `PTRACE_PEEKDATA`, estas dos operaciones son actualmente equivalentes.

`PTRACE_POKEUSER`

: Copiar la palabra `data` para compensar `addr` en el área `USER` del trazado. En cuanto a `PTRACE_PEEKUSER`, el offset debe normalmente ser alineado con palabras. Para mantener la integridad del núcleo, algunas modificaciones en el área `USER` se desacoplan.

`PTRACE_GETREGS`

`PTRACE_GETFPREGS`

: Copiar los registros generales o de puntos flotantes del trazado, respectivamente, a la dirección `data` en el rastreador. `<sys/user.h>` para información sobre el formato de estos datos. (`addr` ) Tenga en cuenta que `SPARC` sistemas tienen el significado de `data` y `addr` invertido; es decir, `data` es ignorado y los registros son copiados a la dirección `addr`. `PTRACE_GETREGS` y `PTRACE_GETFPREGS` no están presentes en todas las arquitecturas.

`PTRACE_GETREGSET` (desde Linux 2.6.34)

: `addr` especifica, de una manera dependiente de la arquitectura, el tipo de registros a leer. `NT_PRSTATUS` (con valor numérico 1) suele resultar en la lectura de registros de uso general. Si el `CPU` tiene, por ejemplo, el punto flotante y/o los registros vectoriales, se pueden recuperar mediante la configuración `addr` a la constante `NT_foo` correspondiente. `data` apunta a un iovec struct, que describe la ubicación y tamaño del búfer de destino. A su regreso, el kernel modifica `iov.len` para indicar el número real de bytes devueltos.

`PTRACE_SETREGS`

`PTRACE_SETFPREGS`

: Modifique los registros generales o de puntos flotantes del trazado, respectivamente, desde la dirección `data` en el rastreador. `PTRACE_POKEUSER`, algunas modificaciones de registro de fines generales pueden ser desapercibidas. (`addr` ) Tenga en cuenta que `SPARC` sistemas tienen el significado de `data` y `addr` invertido; es decir, `data` es ignorado y los registros son copiados de la dirección `addr`. `PTRACE_SETREGS` y `PTRACE_SETFPREGS` no están presentes en todas las arquitecturas.

`PTRACE_SETREGSET` (desde Linux 2.6.34)

: Modificar los registros del trazado. El significado de `addr` y `data` es análogo a `PTRACE_GETREGSET`.

`PTRACE_GETSIGINFO` (desde Linux 2.3.99-pre6)

: Retira información sobre la señal que causó la parada. Copia una estructura `siginfo_t` (ver `sigaction(2)`) desde el trazado hasta la dirección `data` en el trazador. (`addr` es ignorado.)

`PTRACE_SETSIGINFO` (desde Linux 2.3.99-pre6)

: Establecer información de señal: copiar una estructura `siginfo_t` desde la dirección `data` en el trazador hasta el trazador. Esto afectará solamente las señales que normalmente se entregarían al trazado y fueron capturadas por el trazador. Puede ser difícil decir estas señales normales de las señales sintéticas generadas por `ptrace()` mismo. (`addr` es ignorado.)

`PTRACE_PEEKSIGINFO` (desde Linux 3.10)

: Retrieve `siginfo_t` estructuras sin eliminar señales de una cola. `addr` apunta a una estructura `ptrace_peeksiginfo_args` que especifica la posición ordinal desde la cual debe comenzar la copia de señales, y el número de señales a copiar. `siginfo_t` estructuras se copian en el búfer apuntado por `data`. El valor de retorno contiene el número de señales copiadas (cero indica que no hay señal correspondiente a la posición especificada). Dentro de las estructuras de `siginfo` devueltas, el campo `si_code` incluye información (`__SI_CHLD`, `__SI_FAULT`, etc.) que no están expuestas de otra manera al espacio de usuario.

```
struct ptrace_peeksiginfo_args {

    u64 off;    /* Ordinal position in queue at which

                   to start copying signals */

    u32 flags;  /* PTRACE_PEEKSIGINFO_SHARED or 0 */

    s32 nr;     /* Number of signals to copy */
};
```

: Actualmente, sólo hay un indicador, `PTRACE_PEEKSIGINFO_SHARED`, para el dumping de señales de la cola de señal de todo el proceso. Si esta indicador no está fijada, las señales se leen desde la cola de porte del hilo especificado.

`PTRACE_GETSIGMASK` (desde Linux 3.11)

: Coloque una copia de la máscara de señales bloqueadas (ver `sigprocmask(2)`) en el búfer apuntado por `data`, que debe ser un puntero a un búfer de tipo `sigset_t`. El argumento `addr` contiene el tamaño del búfer apuntado por `data` (es decir, `sizeof(sigset_t)`).

`PTRACE_SETSIGMASK` (desde Linux 3.11)

: Cambia la máscara de señales bloqueadas (ver `sigprocmask(2)`) al valor especificado en el búfer apuntado por `data`, que debe ser un puntero a un búfer de tipo `sigset_t`. El argumento `addr` contiene el tamaño del búfer apuntado por `data` (es decir, `sizeof(sigset_t)`).

`PTRACE_SETOPTIONS` (desde Linux 2.4.6; ver `BUGS` para caveats)

: Establecer ptrace opciones de `data`. (`addr` es ignorado.) `data` se interpreta como una máscara de opciones, que se especifican por las siguientes indicadores:

`PTRACE_O_EXITKILL` (desde Linux 3.8)

: Enviar una señal `SIGKILL` al trazado si el trazador sale. Esta opción es útil para los carceleros ptrace que quieren asegurar que los trazos nunca puedan escapar del control del trazador.

`PTRACE_O_TRACECLONE` (desde Linux 2.5.46)

: Para el trazado en el siguiente `clone(2)` y comienza automáticamente a trazar el proceso clonado nuevo, que comenzará con un `SIGSTOP`, o `PTRACE_EVENT_STOP` si se utilizó `PTRACE_SEIZE`. A `waitpid(2)` por el trazador devolverá un valor `status` tal que

:

```


  status>>8 == (SIGTRAP | (PTRACE_EVENT_CLONE<<8))
```

: El `PID` del nuevo proceso se puede recuperar con `PTRACE_GETEVENTMSG`.

: Esta opción no puede coger `clone(2)` llamadas en todos los casos. Si el trazado llama `clone(2)` con el indicador `CLONE_VFORK`, `PTRACE_EVENT_VFORK` será entregado en lugar de `PTRACE_O_TRACEVFORK` se establece; de lo contrario si el trazado llama `clone(2)` con la señal de salida fijada a `SIGCHLD`, `PTRACE_EVENT_FORK` será entregado si `PTRACE_O_TRACEFORK` está establecido.

`PTRACE_O_TRACEEXEC` (desde Linux 2.5.46)

: Para el trazado en el siguiente `execve(2)`. A `waitpid(2)` por el trazador devolverá un valor `status` tal que

:

```


  status>>8 == (SIGTRAP | (PTRACE_EVENT_EXEC<<8))
```

: Si el hilo de ecología no es un líder del grupo de hilos, el ID de hilo se reiniciará en la identificación del líder del grupo de hilos antes de esta parada. Desde Linux 3.0, el antiguo ID de hilo se puede recuperar con `PTRACE_GETEVENTMSG`.

`PTRACE_O_TRACEEXIT` (desde Linux 2.5.60)

: Para el trazado en la salida. A `waitpid(2)` por el trazador devolverá un valor `status` tal que

:

```


  status>>8 == (SIGTRAP | (PTRACE_EVENT_EXIT<<8))
```

: El estado de salida del rastreo se puede recuperar con `PTRACE_GETEVENTMSG`.

: El trazado se detiene temprano durante la salida del proceso, cuando los registros están disponibles, permitiendo al rastreador ver dónde ocurrió la salida, mientras que la notificación de salida normal se hace después de que el proceso se termine de salir. Aunque el contexto está disponible, el trazador no puede evitar que la salida ocurra en este punto.

`PTRACE_O_TRACEFORK` (desde Linux 2.5.46)

: Para el trazado en el siguiente `fork(2)` y comienza automáticamente a trazar el proceso de nueva dirección, que comenzará con un `SIGSTOP`, o `PTRACE_EVENT_STOP` si se utilizó `PTRACE_SEIZE`. A `waitpid(2)` por el trazador devolverá un valor `status` tal que

:

```


  status>>8 == (SIGTRAP | (PTRACE_EVENT_FORK<<8))
```

: El `PID` del nuevo proceso se puede recuperar con `PTRACE_GETEVENTMSG`.

`PTRACE_O_TRACESYSGOOD` (desde Linux 2.4.6)

: Al entregar las trampas de llamadas al sistema, establecer bit 7 en el número de señal (es decir, entregar `SIGTRAP|0x80`). Esto hace fácil para el rastreador distinguir las trampas normales de los causados por una llamada al sistema.

`PTRACE_O_TRACEVFORK` (desde Linux 2.5.46)

: Para el trazado en el siguiente `vfork(2)` y comienza automáticamente a trazar el proceso nuevo vforked, que comenzará con un `SIGSTOP`, o `PTRACE_EVENT_STOP` si se utilizó `PTRACE_SEIZE`. A `waitpid(2)` por el trazador devolverá un valor `status` tal que

:

```


  status>>8 == (SIGTRAP | (PTRACE_EVENT_VFORK<<8))
```

: El `PID` del nuevo proceso se puede recuperar con `PTRACE_GETEVENTMSG`.

`PTRACE_O_TRACEVFORKDONE` (desde Linux 2.5.60)

: Parar el trazado en la finalización de la siguiente `vfork(2)`. A `waitpid(2)` por el trazador devolverá un valor `status` tal que

:

```


  status>>8 == (SIGTRAP | (PTRACE_EVENT_VFORK_DONE<<8))
```

: El `PID` del nuevo proceso puede (ya que Linux 2.6.18) ser recuperado con `PTRACE_GETEVENTMSG`.

`PTRACE_O_TRACESECCOMP` (desde Linux 3.5)

: Detén el trazado cuando se activa una regla `seccomp(2)` `SECCOMP_RET_TRACE`. A `waitpid(2)` por el trazador devolverá un valor `status` tal que

:

```


  status>>8 == (SIGTRAP | (PTRACE_EVENT_SECCOMP<<8))
```

: Si bien esto activa una parada `PTRACE_EVENT`, es similar a una parada de siscall-enter-stop. Para más información, consulte la nota en `PTRACE_EVENT_SECCOMP` abajo. Los datos del mensaje seccomp del evento (desde la porción `SECCOMP_RET_DATA` de la regla del filtro seccomp) pueden recuperarse con `PTRACE_GETEVENTMSG`.

`PTRACE_O_SUSPEND_SECCOMP` (desde Linux 4.3)

: Suspendiendo las protecciones seccomp del trazado. Esto aplica independientemente del modo, y puede ser utilizado cuando el trazado no ha instalado todavía los filtros seccomp. Es decir, un caso de uso válido es suspender las protecciones seccomp del trazado antes de que sean instalados por el trazado, dejar que el trazado instale los filtros, y luego aclarar esta indicador cuando los filtros deben ser reanudados. Para configurar esta opción se requiere que el trazador tenga la capacidad `CAP_SYS_ADMIN`, no tenga ninguna protección seccomp instalada, y no tenga `PTRACE_O_SUSPEND_SECCOMP` puesta en sí misma.

`PTRACE_GETEVENTMSG` (desde Linux 2.5.46)

: Recupera un mensaje (como `unsigned long`) sobre el evento ptrace que acaba de producirse y lo coloca en la dirección `data` del trazador. Para `PTRACE_EVENT_EXIT` es el estado de salida del proceso trazado. Para `PTRACE_EVENT_FORK`, `PTRACE_EVENT_VFORK`, `PTRACE_EVENT_VFORK_DONE` y `PTRACE_EVENT_CLONE` es el PID del nuevo proceso. Para `PTRACE_EVENT_SECCOMP` es el valor `SECCOMP_RET_DATA` del filtro `seccomp(2)` asociado a la regla activada. (Se ignora `addr`.)

`PTRACE_CONT`

: Reinicie el proceso de trazado detenido. Si `data` es nonzero, se interpreta como el número de una señal que se entrega al trazado; de lo contrario, no se entrega señal. Por ejemplo, el trazador puede controlar si una señal enviada al trazado es entregada o no. (`addr` es ignorada.)

`PTRACE_SYSCALL`

`PTRACE_SINGLESTEP`

: Reinicie el trazado detenido como para `PTRACE_CONT`, pero arregle el trazado para ser detenido en la siguiente entrada o salida de una llamada al sistema, o después de la ejecución de una sola instrucción, respectivamente. (El trazado también, como de costumbre, será detenido al recibir una señal.) Desde la perspectiva del trazador, el trazado parece haber sido detenido por la recepción de un `SIGTRAP`. Así, por `PTRACE_SYSCALL`, por ejemplo, la idea es inspeccionar los argumentos a la llamada al sistema en la primera parada, luego hacer otro `PTRACE_SYSCALL` e inspeccionar el valor de retorno de la llamada al sistema en la segunda parada. El argumento `data` se trata como para `PTRACE_CONT`. (`addr` es ignorado.)

`PTRACE_SET_SYSCALL` (desde Linux 2.6.16)

: Cuando en syscall-enter-stop, cambie el número de llamada al sistema que está a punto de ser ejecutado al número especificado en el argumento `data`. Se ignora el argumento `addr`. Esta operación se soporta actualmente sólo en el brazo (y el brazo 64, aunque sólo para compatibilidad con revés), pero la mayoría de otras arquitecturas tienen otros medios de lograrlo (generalmente cambiando el registro que el código de usuario pasó el número de llamada al sistema en).

`PTRACE_SYSEMU`

`PTRACE_SYSEMU_SINGLESTEP` (desde Linux 2.6.14)

: Para `PTRACE_SYSEMU`, continuar y detener la entrada a la siguiente llamada al sistema, que no será ejecutada. Vea la documentación en las paradas de la siscall abajo. `PTRACE_SYSEMU_SINGLESTEP`, hacer lo mismo pero también un solo paso si no una llamada al sistema. Esta llamada es utilizada por programas como el modo de usuario Linux que quieren emular todas las llamadas al sistema de trazado. `data` argumentación tratada `PTRACE_CONT`. El `addr` se ignoran los argumentos. Estas operaciones se apoyan actualmente sólo en x86.

`PTRACE_LISTEN` (desde Linux 3.4)

: Reinicie el trazado detenido, pero prevenga que se ejecute. El estado resultante del trazado es similar a un proceso que ha sido detenido por `SIGSTOP` (o otra señal de parada). Vea la subsección "grupo-detenido" para información adicional. `PTRACE_LISTEN` sólo trabaja en trazas adjuntas por `PTRACE_SEIZE`.

`PTRACE_KILL`

: Enviar el trazado a `SIGKILL` para terminarlo. (`addr` y `data` son ignorados.)

: Esta operación es deprecatada; no la use! En lugar de ello, enviar un `SIGKILL` directamente utilizando `kill(2)` o `tgkill(2)`. El problema con `PTRACE_KILL` es que requiere que el trazado esté en señal-entrega-de-stop, de lo contrario no puede funcionar (es decir, puede completar con éxito pero no matará el trazo). Por contraste, enviar un `SIGKILL` directamente no tiene tal limitación.

`PTRACE_INTERRUPT` (desde Linux 3.4)

: Detén un rastro. Si el trazado está corriendo o durmiendo en el espacio del núcleo y `PTRACE_SYSCALL` está en efecto, la llamada al sistema se interrumpe y se informa de la parada de salida de síscall. (La llamada al sistema interrumpida se reinicia cuando se reinicie el trazado.) Si el trazo ya fue detenido por una señal y `PTRACE_LISTEN` fue enviado a ella, el trazado se detiene con `PTRACE_EVENT_STOP` y `WSTOPSIG(status)` devuelve la señal de parada. Si cualquier otro ptrace-stop se genera al mismo tiempo (por ejemplo, si se envía una señal al trazado), ocurre este ptrace-stop. Si ninguna de las anteriores se aplica (por ejemplo, si el trazado se ejecuta en el espacio de usuario), se detiene con `PTRACE_EVENT_STOP` con `WSTOPSIG(status)` == `SIGTRAP`. `PTRACE_INTERRUPT` solo funciona en trazas adjuntas por `PTRACE_SEIZE`.

`PTRACE_ATTACH`

: Adjunte al proceso especificado en `pid`, haciendo que sea un trazado del proceso invocante. El trazado se envía a `SIGSTOP`, pero no necesariamente habrá parado al finalizar esta llamada; use `waitpid(2)` para esperar a que el trazado pare. Vea la subsección "Ataque y desprendimiento" para información adicional. (`addr` y `data` son ignorados.)

: La autorización para realizar un `PTRACE_ATTACH` se rige por un modo de acceso ptrace `PTRACE_MODE_ATTACH_REALCREDS` check; ver a continuación.

`PTRACE_SEIZE` (desde Linux 3.4)

: Adjuntar al proceso especificado en `pid`, haciendo que sea un trazado del proceso invocante. A diferencia `PTRACE_ATTACH`, `PTRACE_SEIZE` no para el proceso. Se informa de las paradas de grupos como `PTRACE_EVENT_STOP` y `WSTOPSIG(status)` Devuelve la señal de parada. Los niños automáticamente unidos se detienen con `PTRACE_EVENT_STOP` y `WSTOPSIG(status)` de retornos `SIGTRAP` en lugar de tener `SIGSTOP` señal entregada a ellos. `execve(2)` no ofrece un extra `SIGTRAP`. Sólo un proceso `PTRACE_SEIZE`d puede aceptar comandos `PTRACE_INTERRUPT` y `PTRACE_LISTEN`. El comportamiento "seized" que acaba de describir es heredado por niños que se adjuntan automáticamente utilizando `PTRACE_O_TRACEFORK`, `PTRACE_O_TRACEVFORK`, y `PTRACE_O_TRACECLONE`. `addr` debe ser cero. `data` contiene una máscara de bits de opciones ptrace para activar inmediatamente.

: La autorización para realizar un `PTRACE_SEIZE` se rige por un modo de acceso ptrace `PTRACE_MODE_ATTACH_REALCREDS` check; ver a continuación.

`PTRACE_SECCOMP_GET_FILTER` (desde Linux 4.4)

: Esta operación permite al rastreador dejar los filtros clásicos `BPF` del trazador.

: `addr` es un entero que especifica el índice del filtro que se va a depositar. El filtro más reciente instalado tiene el índice 0. Si `addr` es mayor que el número de filtros instalados, la operación falla con el error `ENOENT`.

: `data` es un puntero a un array `struct sock_filter` que es lo suficientemente grande para almacenar el programa `BPF`, o `NULL` si el programa no es para ser almacenado.

: En caso de éxito, el valor de retorno es el número de instrucciones en el programa `BPF`. Si `data` era `NULL`, entonces este valor de retorno se puede utilizar para tamaño correcto el array `struct sock_filter` aprobado en una llamada posterior.

: Esta operación falla con el error `EACCES` si el callador no tiene la capacidad `CAP_SYS_ADMIN` o si el callador está en estricto o filtro seccomp modo. Si el filtro a que se refiere `addr` no es un filtro clásico `BPF`, la operación falla con el error `EMEDIUMTYPE`.

: Esta operación está disponible si el núcleo fue configurado con las opciones `CONFIG_SECCOMP_FILTER` y `CONFIG_CHECKPOINT_RESTORE`.

`PTRACE_DETACH`

: Reinicie el trazado detenido como `PTRACE_CONT`, pero primero desprenda de él. Bajo Linux, un trazado puede ser separado de esta manera independientemente de cuál método se utilizó para iniciar el trazado. (`addr` es ignorado.)

`PTRACE_GET_THREAD_AREA` (desde Linux 2.6.0)

: Esta operación realiza una tarea similar a `get_thread_area(2)`. Lee la entrada `TLS` en el `GDT` cuyo índice se da en `addr`, colocando una copia de la entrada en el `struct user_desc` apuntada por `data`. (Al contraste con `get_thread_area(2)`, se ignora el `entry_number` de la `struct user_desc`).

`PTRACE_SET_THREAD_AREA` (desde Linux 2.6.0)

: Esta operación realiza una tarea similar a `set_thread_area(2)`. Establece el `TLS` entrada en el `GDT` cuyo índice se da en `addr`, asignando los datos suministrados en el `struct user_desc` a) `data`. (Por contraste con `set_thread_area(2)`, el `entry_number` de la `struct user_desc` es ignorado; en otras palabras, esto ptrace operación no se puede utilizar para asignar un libre `TLS` entrada.)

`PTRACE_GET_SYSCALL_INFO` (desde Linux 5.3)

: Retrever información sobre la llamada al sistema que causó la parada. La información se coloca en el búfer apuntado por el argumento `data`, que debe ser un puntero a un búfer de tipo `struct ptrace_syscall_info`. El argumento `addr` contiene el tamaño del búfer apuntado por el argumento `data` (es decir, `sizeof(struct ptrace_syscall_info)`).El valor de retorno contiene el número de bytes disponibles para ser escrito por el kernel. Si el tamaño de los datos que debe escribir el núcleo excede el tamaño especificado por el argumento `addr`, los datos de salida se truncan.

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

: Los campos `op`, `arch`, `instruction_pointer` y `stack_pointer` se definen para todo tipo de paradas de llamada al sistema ptrace. El resto de la estructura es un sindicato; se debe leer solamente los campos que son significativos para el tipo de parada de llamada al sistema especificado por el campo `op`.

: El campo `op` tiene uno de los siguientes valores (definidos en `<linux/ptrace.h>`) indicando qué tipo de parada ocurrió y qué parte de la unión se llena:

`PTRACE_SYSCALL_INFO_ENTRY`

: El componente `entry` del sindicato contiene información relacionada con una parada de entrada de llamadas al sistema.

`PTRACE_SYSCALL_INFO_EXIT`

: El componente `exit` del sindicato contiene información relacionada con una parada de salida de llamada al sistema.

`PTRACE_SYSCALL_INFO_SECCOMP`

: El componente `seccomp` del sindicato contiene información relativa a una parada `PTRACE_EVENT_SECCOMP`.

`PTRACE_SYSCALL_INFO_NONE`

: Ningún componente del sindicato contiene información relevante.

: En caso de paradas de entrada o salida de llamadas al sistema, los datos devueltos por `PTRACE_GET_SYSCALL_INFO` se limitan a escribir `PTRACE_SYSCALL_INFO_NONE` a menos que se establezca la opción `PTRACE_O_TRACESYSGOOD` antes de que se haya producido la parada de llamada al sistema correspondiente.

`PTRACE_SET_SYSCALL_INFO` (desde Linux 6.16)

: Modificar la información sobre la llamada al sistema que causó la parada. El argumento `data` es un puntero a `struct ptrace_syscall_info` que especifica la información de llamada al sistema para ser establecida. El argumento `addr` debe ser fijado a `sizeof(struct ptrace_syscall_info)`. Sólo los campos `nr`, `args` y `rval` pueden ser modificados.

### Muerte bajo ptrace

Cuando un proceso (posiblemente multitegido) recibe una señal de asesinato (una cuya disposición está fijada a `SIG_DFL` y cuya acción por defecto es matar el proceso), todos los hilos salen. Los rastros reportan su muerte a su trazador(s). La notificación de este evento se entrega a través de `waitpid(2)`.

Tenga en cuenta que la señal de asesinato causará primero la señal de entrega de señales (en un solo trazado), y sólo después de que sea inyectada por el trazador (o después de que fue enviado a un hilo que no se rastrea), la muerte de la señal sucederá en todos los trazos dentro de un proceso multiteleado. (El término "stop de entrega de señal" se explica a continuación.)

`SIGKILL` no genera señal-entrega y por lo tanto el trazador no puede suprimirlo. `SIGKILL` mata incluso dentro de las llamadas al sistema (syscall-exit-stop no se genera antes de la muerte por `SIGKILL`).El efecto neto es que `SIGKILL` siempre mata el proceso (todos sus hilos), incluso si algunos hilos del proceso son perforados.

Cuando el trazado llama `_exit(3)`, reporta su muerte a su trazador. Otros hilos no se ven afectados.

Cuando cualquier hilo ejecuta `exit_group(2)`, cada trazado en su grupo de hilos reporta su muerte a su trazador.

Si la opción `PTRACE_O_TRACEEXIT` está en, `PTRACE_EVENT_EXIT` sucederá antes de la muerte real. Esto se aplica a las salidas a través de `_exit(3)`, `exit_group(2)`, y las muertes de señal (excepto `SIGKILL`, dependiendo de la versión del kernel; ver `BUGS` abajo), y cuando los hilos se derriben en `execve(2)` en un proceso multihilodo.

El rastreador no puede asumir que el ptrace- hay muchos escenarios cuando el trazado puede morir mientras se detiene (como `SIGKILL`). Por lo tanto, el trazador debe estar preparado para manejar un `ESRCH` error en cualquier ptrace operación. Desafortunadamente, el mismo error es devuelto si el trazo existe pero no ptrace-stopped (para comandos que requieren un trazado detenido), o si no se rastrea por el proceso que emitió el ptrace Llama. El rastreador necesita seguir el estado de stop/running del trazado, e interpretar `ESRCH` como "el rastro murió inesperadamente" sólo si sabe que el trazado ha sido observado para entrar ptrace- Para. Tenga en cuenta que no hay garantía de que `waitpid(WNOHANG)` reportará fiablemente el estado de muerte del rastreo si un ptrace operación devuelta `ESRCH`. `waitpid(WNOHANG)` puede regresar 0 en lugar de eso. En otras palabras, el trazado puede ser "no totalmente muerto", pero ya negándose a las operaciones ptrace.

El trazador no puede asumir que el trazado siempre termina su vida informando `WIFEXITED(status)` o `WIFSIGNALED(status)`; hay casos en los que esto no ocurre. Por ejemplo, si un hilo distinto al líder del grupo de hilos hace un `execve(2)`, desaparece; su `PID` nunca será visto de nuevo, y cualquier posterior ptrace paradas será reportada bajo el líder del grupo de hilo `PID`.

### Estados desechados

Un trazado puede estar en dos estados: correr o detenerse. A los efectos de ptrace, un trazado que está bloqueado en una llamada al sistema (como `read(2)`, `pause(2)`, etc.) se considera que está funcionando, incluso si el trazado está bloqueado por mucho tiempo. El estado del trazado después `PTRACE_LISTEN` es un poco de un área gris: no está en ninguna ptrace- Parar (ptrace los comandos no funcionarán en él, y entregará `waitpid(2)` notificaciones), pero también puede considerarse "sujeto" porque no está ejecutando instrucciones (no está programada), y si estaba en la parada de grupo antes de que se tratara de `PTRACE_LISTEN`, no responderá a las señales hasta `SIGCONT` es recibido.

Hay muchos tipos de estados cuando se detiene el trazado, y en ptrace discusiones se conflan a menudo. Por lo tanto, es importante utilizar términos precisos.

En esta página manual, cualquier estado detenido en el que el trazado esté listo para aceptar comandos ptrace del trazador se llama `ptrace-stop`. Ptrace-stops puede ser subdividido más a `signal-delivery-stop`, `group-stop`, `syscall-stop`, `PTRACE_EVENT stops`, etc. Estos estados parados se describen en detalle a continuación.

Cuando el trazador entra en ptrace-stop, notifica su trazador utilizando `waitpid(2)` (o una de las otras llamadas al sistema "espera"). La mayoría de esta página manual asume que el trazador espera con:

```
pid = waitpid(pid_or_minus_1, &status, __WALL);
```

Los trazos con traza de ptrace se reportan como retornos con `pid` mayor que 0 y `WIFSTOPPED(status)` verdadero.

La indicador `__WALL` no incluye los indicadores `WSTOPPED` y `WEXITED`, sino que implica su funcionalidad.

No se recomienda configurar el indicador `WCONTINUED` cuando llame a `waitpid(2)`: el estado "continido" es el proceso y consumirla puede confundir al padre real del trazado.

El uso de el indicador `WNOHANG` puede causar `waitpid(2)` para volver 0 ("sin resultados de espera disponibles todavía") incluso si el rastreador sabe que debe haber una notificación. Ejemplo:

```
errno = 0;
ptrace(PTRACE_CONT, pid, 0L, 0L);
if (errno == ESRCH) {

    /* tracee is dead */

    r = waitpid(tracee, &status, __WALL | WNOHANG);

    /* r can still be 0 here! */
}
```

Existen los siguientes tipos de ptrace-stops: señal-entrega-stops, grupos-stops, `PTRACE_EVENT` stops, syscall-stops. Todos son reportados por `waitpid(2)` con `WIFSTOPPED(status)` true. Pueden ser diferenciados examinando el valor `status>>8`, y si hay ambigüedad en ese valor, consultando `PTRACE_GETSIGINFO`. (Nota: la macro `WSTOPSIG(status)` no se puede utilizar para realizar este examen, porque devuelve el valor `(status>>8) & 0xff`.)

### Signal-entreguey-stop

Cuando un proceso (posiblemente multitegido) recibe cualquier señal excepto `SIGKILL`, el núcleo selecciona un hilo arbitrario que maneja la señal. (Si la señal se genera con `tgkill(2)`, el hilo objetivo puede ser seleccionado explícitamente por el callador.) Si el hilo seleccionado se rastrea, entra en la parada de la señal. En este punto, la señal no se entrega al proceso, y puede ser suprimida por el trazador. Si el trazador no suprime la señal, pasa la señal al trazado en la siguiente operación de reinicio ptrace. Este segundo paso de la entrega de la señal se llama inyección de señal en esta página manual. Tenga en cuenta que si la señal está bloqueada, la señal-entrega no sucede hasta que la señal se desbloquea, con la excepción habitual de que `SIGSTOP` no se puede bloquear.

Signal-entreguey-stop es observado por el trazador como `waitpid(2)` retornando con `WIFSTOPPED(status)` true, con la señal devuelta por `WSTOPSIG(status)`. Si la señal es `SIGTRAP`, puede ser un tipo diferente de ptrace-stop; vea las secciones "Syscall-stops" y "execve" a continuación para obtener más detalles. Si `WSTOPSIG(status)` devuelve una señal de parada, esto puede ser un grupo a continuación.

### Inyección y supresión de la seña

Después de la señal-entrega-de-de-stop es observado por el trazador, el trazador debe reiniciar el trazo con la llamada

```
ptrace(PTRACE_restart, pid, 0, sig)
```

`PTRACE_restart` es una de las operaciones de re-reiniciación ptrace. Si `sig` es 0, entonces no se entrega una señal. De lo contrario, se entrega la señal `sig`. Esta operación se llama inyección de señal en esta página manual, para distinguirla de la parada de la señal.

El valor `sig` puede ser diferente del valor `WSTOPSIG(status)`: el trazador puede causar una señal diferente a ser inyectado.

Tenga en cuenta que una señal suprimida todavía causa que el sistema llame a regresar prematuramente. En este caso, las llamadas al sistema se reiniciarán: el trazador observará el trazado para reexecuar la llamada al sistema interrumpida (o `restart_syscall(2)` sistema requiere unas pocas llamadas al sistema que utilizan un mecanismo diferente para reiniciar) si el trazador utiliza `PTRACE_SYSCALL`. Incluso llamadas al sistema (como `poll(2)`) que no son reparables después de la señal se reinician después de que la señal se suprime; Sin embargo, existen errores del núcleo que causan que algunas llamadas al sistema fallan con `EINTR` aunque no se inyecta ninguna señal observable al trazo.

Restar ptrace comandos emitidos en ptrace-stops distintos de la señal-entrega-stop no están garantizados para inyectar una señal, incluso si `sig` no es cero. No se reporta error; un nozero `sig` simplemente puede ser ignorado. Los usuarios de Ptrace no deben intentar "crear una nueva señal" de esta manera: use `tgkill(2)` en su lugar.

El hecho de que las operaciones de inyección de señal pueden ser ignoradas al reiniciar el trazo después de ptrace paradas que no son de señal-entretenimiento es una causa de confusión entre los usuarios ptrace. Un escenario típico es que el trazador observa grupo-detenimiento, lo equivoca para la señal-entrega-detenimiento, reinicie el trazo con

```
ptrace(PTRACE_restart, pid, 0, stopsig)
```

con la intención de inyectar `stopsig`, pero `stopsig` es ignorada y el trazado sigue funcionando.

La señal `SIGCONT` tiene un efecto secundario de despertar (todos los hilos de) un proceso de agrupación. Este efecto secundario ocurre antes de la señal-entrega-de-stop. El trazador no puede suprimir este efecto secundario (sólo puede suprimir la inyección de señal, que sólo hace que el manipulador `SIGCONT` no sea ejecutado en el trazado, si se instala tal manejador). De hecho, despertar de la parada de grupo puede ser seguido por señal-entrega-para señal(s) excepto `SIGCONT`, si estaban pendientes cuando `SIGCONT` fue entregado. En otras palabras, `SIGCONT` puede no ser la primera señal observada por el rastreo después de que fue enviado.

Las señales de parada causan (todos los hilos de) un proceso para entrar en la parada de grupo. Este efecto secundario ocurre después de la inyección de señal, y por lo tanto puede ser suprimido por el rastreador.

En Linux 2.4 y antes, la señal `SIGSTOP` no puede ser inyectada.

`PTRACE_GETSIGINFO` se puede utilizar para recuperar una estructura `siginfo_t` que corresponde a la señal entregada. `PTRACE_SETSIGINFO` puede ser utilizado para modificarla. Si `PTRACE_SETSIGINFO` se ha utilizado para alterar `siginfo_t`, el campo `si_signo` y el parámetro `sig` en el comando de reinicio debe coincidir, de lo contrario el resultado no está definido.

### Grupo-detenimiento

Cuando un proceso (posiblemente multitegido) recibe una señal de parada, todos los hilos se detienen. Si algunos hilos se rastrean, entran en una parada de grupo. Tenga en cuenta que la señal de parada primero causará señal-entrega (en un solo trazado), y sólo después de que sea inyectada por el trazador (o después de que fue enviado a un hilo que no se rastrea), se iniciará el proceso de grupo en toda la traza. Como siempre, cada traza reporta su parada de grupo por separado al rastreador correspondiente.

Group-stop es observado por el trazador como `waitpid(2)` retornando con `WIFSTOPPED(status)` verdadero, con la señal de parada disponible a través de `WSTOPSIG(status)`. El mismo resultado es devuelto por algunas otras clases de ptrace-stops, por lo tanto la práctica recomendada es realizar la llamada

```
ptrace(PTRACE_GETSIGINFO, pid, 0, &siginfo)
```

La llamada puede evitarse si la señal no es `SIGSTOP`, `SIGTSTP`, `SIGTTIN`, o `SIGTTOU`; sólo estas cuatro señales están deteniendo señales. Si el trazador ve algo más, no puede ser un grupo-stop. De lo contrario, el trazador necesita llamar `PTRACE_GETSIGINFO`. Si `PTRACE_GETSIGINFO` falla con `EINVAL`, entonces es definitivamente un grupo-stop. (Otros códigos de fallo son posibles, como `ESRCH` ("no tal proceso") si un `SIGKILL` mató el trazo.)

Si se anexó el trazado utilizando `PTRACE_SEIZE`, la parada de grupo es indicada por `PTRACE_EVENT_STOP`: `status>>16 == PTRACE_EVENT_STOP`. Esto permite la detección de paradas de grupo sin necesidad de una llamada extra `PTRACE_GETSIGINFO`.

En Linux 2.6.38, después de que el trazador vea el trazado ptrace-stop y hasta que lo restablezca o lo mate, el trazador no correrá, y no enviará notificaciones (excepto `SIGKILL` muerte) al trazador, incluso si el trazador entra en otra llamada `waitpid(2)`.

El comportamiento del núcleo descrito en el párrafo anterior causa un problema con el manejo transparente de las señales de parada. Si el trazador reinicie el trazo después de la parada del grupo, la señal de parada es ignorada efectivamente, el trazador no permanece detenido, se ejecuta. Si el trazador no reinicia el trazado antes de entrar en el siguiente `waitpid(2)`, las señales futuras `SIGCONT` no se notificarán al trazador; esto causaría el efecto `SIGCONT`

Desde Linux 3.4, hay un método para superar este problema: en lugar de `PTRACE_CONT`, se puede utilizar un comando `PTRACE_LISTEN` para reiniciar un trazado de una manera en la que no se ejecuta, pero espera un nuevo evento que puede reportar a través de `waitpid(2)` (como cuando se reinicia por un `SIGCONT`).

### `PTRACE_EVENT` stops

Si el trazador establece opciones `PTRACE_O_TRACE_`*, el trazador entrará a ptrace-stops llamado `PTRACE_EVENT` paradas.

`PTRACE_EVENT` paradas son observadas por el trazador como `waitpid(2)` retornando con `WIFSTOPPED(status)`, y `WSTOPSIG(status)` devuelve `SIGTRAP` (o para `PTRACE_EVENT_STOP`, devuelve la señal de parada si traza está en una parada de grupo). Se establece un bit adicional en el byte superior de la palabra estado: el valor `status>>8` será

```
((PTRACE_EVENT_foo<<8) | SIGTRAP).
```

Existen los siguientes acontecimientos:

`PTRACE_EVENT_VFORK`

: Parar antes de regresar de `vfork(2)` o `clone(2)` con el indicador `CLONE_VFORK`. Cuando el trazado se mantenga después de esta parada, esperará a que el niño salga/exec antes de continuar su ejecución (en otras palabras, el comportamiento habitual en `vfork(2)`).

`PTRACE_EVENT_FORK`

: Para antes de regresar desde `fork(2)` o `clone(2)` con la señal de salida fijada a `SIGCHLD`.

`PTRACE_EVENT_CLONE`

: Para antes de regresar de `clone(2)`.

`PTRACE_EVENT_VFORK_DONE`

: Para antes de regresar de `vfork(2)` o `clone(2)` con el indicador `CLONE_VFORK`, pero después de que el niño desbloqueó este trazado al salir o alejándose.

Para las cuatro paradas descritas anteriormente, la parada se produce en el padre (es decir, el trazado), no en el hilo recién creado. `PTRACE_GETEVENTMSG` se puede utilizar para recuperar el nuevo ID del hilo.

`PTRACE_EVENT_EXEC`

: Para antes de volver desde `execve(2)`. Desde Linux 3.0, `PTRACE_GETEVENTMSG` devuelve el antiguo ID de hilo.

`PTRACE_EVENT_EXIT`

: Parar antes de la salida (incluyendo la muerte de `exit_group(2)`), la muerte de señal, o la salida causada por `execve(2)` en un proceso multihilo. `PTRACE_GETEVENTMSG` devuelve el estado de salida. Los registros pueden ser examinados (a diferencia de cuando ocurre la salida "real") El trazado sigue vivo; necesita ser `PTRACE_CONT`ed o `PTRACE_DETACH`ed para terminar la salida.

`PTRACE_EVENT_STOP`

: Parar inducido por `PTRACE_INTERRUPT` comando, o grupo-stop, o inicial ptrace-stop cuando se anexa un nuevo niño (sólo si se adjunta a `PTRACE_SEIZE`).

`PTRACE_EVENT_SECCOMP`

: Parar disparado por una regla `seccomp(2)` en la entrada de traza de syscall cuando `PTRACE_O_TRACESECCOMP` ha sido fijado por el trazador. Los datos de mensajes seccomp del evento (desde la porción `SECCOMP_RET_DATA` de la regla de filtro seccomp) se pueden recuperar con `PTRACE_GETEVENTMSG`.

`PTRACE_GETSIGINFO` en `PTRACE_EVENT` paradas devuelve `SIGTRAP` en `si_signo`, con `si_code` configurado a `(event<<8) | SIGTRAP`.

### Detenciones de Syscall

Si el trazado fue reiniciado por `PTRACE_SYSCALL` o `PTRACE_SYSEMU`, el trazado entra en syscall-enter-stop justo antes de entrar en cualquier llamada al sistema (que no será ejecutado si el reinicio estaba utilizando `PTRACE_SYSEMU`, independientemente de cualquier cambio hecho a los registros en este punto o cómo se reinicia el trazado después de esta parada). No importa qué método causó la parada de entrada de la siscall, si el trazador reinicie el trazo con `PTRACE_SYSCALL`, el trazado entra en la parada de salida de la siscall cuando la llamada al sistema se termina, o si se interrumpe por una señal. (Es decir, parada de la señal-entre-parada nunca ocurre entre parada de síscall y syscall-exit; sucede `after` syscall-exit-stop.). Si el trazado continúa utilizando cualquier otro método (incluyendo `PTRACE_SYSEMU`), no se produce syscall-exit-stop. Tenga en cuenta que todas las menciones `PTRACE_SYSEMU` aplican por igual a `PTRACE_SYSEMU_SINGLESTEP`.

Sin embargo, incluso si el trazado se seguía utilizando `PTRACE_SYSCALL`, no está garantizado que la próxima parada sea una síscall-exit-stop. Otras posibilidades son que el trazo puede parar en un `PTRACE_EVENT` parada (incluido seccomp paradas), salida (si entra `_exit(3)` o `exit_group(2)`), ser asesinado por `SIGKILL`, o morir silenciosamente (si es un líder del grupo de hilos, el `execve(2)` sucedió en otro hilo, y ese hilo no es trazado por el mismo trazador; esta situación se discute más adelante).

Syscall-enter-stop y syscall-exit-stop son observados por el trazador como `waitpid(2)` retornando con `WIFSTOPPED(status)` true, y `WSTOPSIG(status)` dando `SIGTRAP`. Si la opción `PTRACE_O_TRACESYSGOOD` fue establecida por el trazador, entonces `WSTOPSIG(status)` dará el valor `(SIGTRAP | 0x80)`.

Los paradores de Syscall se pueden distinguir desde la parada de señal-entrega con `SIGTRAP` consultando `PTRACE_GETSIGINFO` para los siguientes casos:

`si_code` <= 0

: `SIGTRAP` fue entregado como resultado de una acción de usuario-espacio, por ejemplo, una llamada al sistema (`tgkill(2)`, `kill(2)`, `sigqueue(3)`, etc.), caducidad de un temporizador `POSIX`, cambio de estado en una cola de mensaje `POSIX`, o terminación de una operación de I/O asincrónica.

`si_code` == `SI_KERNEL` (`0x80`)

: `SIGTRAP` fue enviado por el núcleo.

`si_code` == `SIGTRAP` o `si_code` == (`SIGTRAP`tención`0x80`)

: Esto es un parada de síscall.

Sin embargo, las paradas de syscall ocurren muy a menudo (mujer por llamada al sistema), y realizar `PTRACE_GETSIGINFO` para cada parada de syscall puede ser algo costoso.

Algunas arquitecturas permiten distinguir los casos mediante registros de examen. Por ejemplo, en x86, `rax` == -`ENOSYS` en syscall-enter-stop. Desde `SIGTRAP` (como cualquier otra señal) siempre sucede `after` syscall-exit-stop, y en este punto `rax` casi nunca contiene -`ENOSYS`, el `SIGTRAP` parece "sy en otras palabras, parece un "sy syscall-exit-stop" y puede ser detectado de esta manera. Pero tal detección es frágil y es mejor evitada.

Utilizando la opción `PTRACE_O_TRACESYSGOOD` es el método recomendado para distinguir las paradas de syscall de otros tipos de ptrace-stops, ya que es fiable y no incurre en una penalización de rendimiento.

Syscall-enter-stop y syscall-exit-stop son indistinguibles entre sí por el rastreador. El trazador necesita hacer un seguimiento de la secuencia de ptrace-stops para no malinterpretar el síscall-enter-stop como syscall-exit-stop o viceversa. En general, una parada de síscall-enter-stop siempre es seguida por syscall-exit-stop, `PTRACE_EVENT` stop, o la muerte del trazado; no se puede producir ningún otro tipo de ptrace-stop entre. Sin embargo, note que seccomp parada (ver abajo) puede causar síscall-exit-stops, sin antes syscall-entry-entry- Si seccomp está en uso, es necesario que se tome cuidado para no malinterpretar tales paradas como paradas de entrada de la siscall.

Si después de la parada de la síscall-enter, el trazador utiliza un comando de reiniciación que no sea `PTRACE_SYSCALL`, la parada de síscall-exit no se genera.

`PTRACE_GETSIGINFO` en syscall-stops devuelve `SIGTRAP` en `si_signo`, con `si_code` configurado a `SIGTRAP` o `(SIGTRAP|0x80)`.

### `PTRACE_EVENT_SECCOMP` stops (Linux 3.5 a Linux 4.7)

El comportamiento de `PTRACE_EVENT_SECCOMP` para y su interacción con otros tipos de paradas ptrace ha cambiado entre versiones del kernel. Esto documenta el comportamiento desde su introducción hasta Linux 4.7 (inclusive). El comportamiento en versiones posteriores del kernel se documenta en la siguiente sección.

Una parada `PTRACE_EVENT_SECCOMP` ocurre cuando se activa una regla `SECCOMP_RET_TRACE`. Esto es independiente de qué métodos se utilizaron para reiniciar la llamada al sistema. Notablemente, seccomp sigue funcionando incluso si el trazado fue reiniciado utilizando `PTRACE_SYSEMU` y esta llamada al sistema es desechada incondicionalmente.

Los reiniciamientos de esta parada se comportarán como si la parada hubiera ocurrido justo antes de la llamada al sistema en cuestión. En particular, tanto `PTRACE_SYSCALL` como `PTRACE_SYSEMU` normalmente causarán una posterior parada de entrada de síscall. Sin embargo, si después de la `PTRACE_EVENT_SECCOMP` el número de llamada al sistema es negativo, tanto la parada de entrada de síscall como la llamada al sistema se va a saltar. Esto significa que si el número de llamada al sistema es negativo después de una `PTRACE_EVENT_SECCOMP` y el trazado se reinicia utilizando `PTRACE_SYSCALL`, la siguiente parada observada será una parada de salida de síscall, en lugar de la parada de entrada de síscall que podría haber sido esperado.

### `PTRACE_EVENT_SECCOMP` paradas (desde Linux 4.8)

Empezando con Linux 4.8, la parada `PTRACE_EVENT_SECCOMP` fue reordenada para ocurrir entre syscall-entry-stop y syscall-exit-stop. Tenga en cuenta que seccomp ya no se ejecuta (y no `PTRACE_EVENT_SECCOMP` se informará) si la llamada al sistema se salta debido a `PTRACE_SYSEMU`.

Funcionalmente, una parada `PTRACE_EVENT_SECCOMP` es comparable a una parada de entrada a una llamada al sistema (esto es, continuar con `PTRACE_SYSCALL` provocará paradas de salida de llamada al sistema; se puede cambiar el número de llamada al sistema y cualquier otro registro modificado resulta asimismo visible para la llamada que se ejecutará). Obsérvese que puede haber habido una parada de entrada previa, pero no es obligatorio.

Después de una parada `PTRACE_EVENT_SECCOMP`, seccomp será repetida, con una regla `SECCOMP_RET_TRACE` que ahora funciona igual a `SECCOMP_RET_ALLOW`. Específicamente, esto significa que si los registros no se modifican durante la parada `PTRACE_EVENT_SECCOMP`, la llamada al sistema se permitirá entonces.

### `PTRACE_SINGLESTEP` stops

[Todavía no se han documentado los detalles de este tipo de paradas.]

### Información y reiniciación ptrace comandos

La mayoría de comandos ptrace (todos excepto `PTRACE_ATTACH`, `PTRACE_SEIZE`, `PTRACE_TRACEME`, `PTRACE_INTERRUPT`, y `PTRACE_KILL`) requieren que el trazado esté en una ptrace-stop, de lo contrario fallan con `ESRCH`.

Cuando el trazado está en ptrace-stop, el trazador puede leer y escribir datos al trazado utilizando comandos informativos. Estos comandos dejan el trazado en estado ptrace-stopped:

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

Tenga en cuenta que algunos errores no se reportan. Por ejemplo, establecer la información de la señal (`siginfo`) puede no tener ningún efecto en algunas ptrace-stops, sin embargo la llamada puede tener éxito (retorno 0 y no se establece `errno`); consulta `PTRACE_GETEVENTMSG` puede tener éxito y devolver algún valor aleatorio si la actual ptrace-stop no está documentada como devolver un mensaje de evento significativo.

La llamada

```
ptrace(PTRACE_SETOPTIONS, pid, 0, PTRACE_O_flags);
```

Las indicadores actuales del trazado son reemplazadas. Las indicadores son heredadas por nuevos trazos creados y "autoacoplados" a través de `PTRACE_O_TRACEFORK`, `PTRACE_O_TRACEVFORK`, o `PTRACE_O_TRACECLONE` opciones.

Otro grupo de comandos hace correr el trazado ptrace-stopped. Tienen el formulario:

```
ptrace(cmd, pid, 0, sig);
```

Donde `cmd` es `PTRACE_CONT`, `PTRACE_LISTEN`, `PTRACE_DETACH`, `PTRACE_SYSCALL`, `PTRACE_SINGLESTEP`, `PTRACE_SYSEMU`, o `PTRACE_SYSEMU_SINGLESTEP`Si el rastreo está en la parada de la señal, `sig` es la señal a ser inyectada (si no es cero). `sig` puede ser ignorado. (Cuando se reinicia un trazado de un ptrace-stop aparte de la señal-entrega-de-stop, la práctica recomendada es pasar siempre 0 en `sig`.)

### Adjunción y desprendimiento

Un hilo se puede adjuntar al trazador usando la llamada

```
ptrace(PTRACE_ATTACH, pid, 0, 0);
```

o

```
ptrace(PTRACE_SEIZE, pid, 0, PTRACE_O_flags);
```

`PTRACE_ATTACH` envía `SIGSTOP` a este hilo. Si el trazador quiere que este `SIGSTOP` no tenga efecto, necesita suprimirlo. Tenga en cuenta que si otras señales se envían simultáneamente a este hilo durante el agregado, el trazador puede ver el trazado entrar señal-entregar con otra señal(s) primero! La práctica habitual es reiniciar estas señales hasta que se vea `SIGSTOP`, luego suprimir `SIGSTOP` inyectable. El error de diseño aquí es que un ptrace adjunta y un comunicado simultáneo `SIGSTOP` puede correr y el concurrente `SIGSTOP` puede perderse.

Dado que adjuntar envía `SIGSTOP` y el trazador generalmente lo suprime, esto puede causar un callejo `EINTR` retorno de la llamada al sistema de ejecución actual en el trazado, como se describe en la sección "Inyección de señal y supresión".

Desde Linux 3.4, `PTRACE_SEIZE` se puede utilizar en lugar de `PTRACE_ATTACH`. `PTRACE_SEIZE` no para el proceso adjunto. Si necesita detenerlo después de adjuntar (o en cualquier otro momento) sin enviarle señales, utilice `PTRACE_INTERRUPT` comando.

La operación

```
ptrace(PTRACE_TRACEME, 0, 0, 0);
```

convierte el hilo invocante en un trazado. El hilo sigue funcionando (no es entrar ptrace-stop). Una práctica común es seguir el `PTRACE_TRACEME` con

```
raise(SIGSTOP);
```

y permitir que el padre (que es nuestro rastreador ahora) observe nuestra señal-entrega-de-de-de-ganancia.

Si están activadas las opciones `PTRACE_O_TRACEFORK`, `PTRACE_O_TRACEVFORK` o `PTRACE_O_TRACECLONE`, los hijos creados mediante, respectivamente, `vfork(2)` o `clone(2)` con `CLONE_VFORK`, `fork(2)` o `clone(2)` con la señal de salida `SIGCHLD`, y otras variantes de `clone(2)`, quedan automáticamente asociados al mismo trazador que trazaba a su padre. Se entrega `SIGSTOP` a los hijos, lo que hace que entren en una parada de entrega de señal después de salir de la llamada al sistema que los creó.

El desprendimiento del trazado se realiza por:

```
ptrace(PTRACE_DETACH, pid, 0, sig);
```

`PTRACE_DETACH` es una operación de reanudación; por ello requiere que el proceso trazado esté en ptrace-stop. Si está en una parada de entrega de señal, puede inyectarse una señal. En otro caso, el parámetro `sig` puede ignorarse silenciosamente.

Si el trazador se ejecuta cuando el trazador quiere desmontarlo, la solución habitual es enviar `SIGSTOP` (utilizando `tgkill(2)`, para asegurarse de que va al hilo correcto), esperar a que el trazado se detenga en señal-entrega-parada para `SIGSTOP` y luego desprenderlo (suprimir `SIGSTOP` inyectable). Un error de diseño es que esto puede correr con `SIGSTOP`s. Otra complicación es que el trazado puede entrar a otros ptrace-stops y necesita ser reinicializado y esperado de nuevo, hasta que se vea `SIGSTOP`. Sin embargo otra complicación es estar seguro de que el trazado no está ya ptrace-stopped, porque no hay entrega de señal mientras que es - ni siquiera `SIGSTOP`.

Si el trazador muere, todos los rastros se desprenden y se reinician automáticamente, a menos que estuvieran en la parada de grupo. Manejo de reinicio de la parada de grupo está actualmente en buggy, pero el comportamiento "como se planea" es dejar parada de traza y esperar a `SIGCONT`. Si el trazado se reinicia de la parada de la señal, la señal pendiente se inyecta.

### `execve(2)` debajo ptrace

Cuando un hilo en un proceso multiteleado llama `execve(2)`, el núcleo destruye todos los demás hilos en el proceso, y restablece el ID de hilo del hilo de la identificación del grupo de hilos (ID de proceso). (O, para poner las cosas de otra manera, cuando un proceso multitejido hace un proceso de `execve(2)`, al término de la llamada, parece como `execve(2)` ocurrido en el líder del grupo de hilos, independientemente de cuál hilo hizo el `execve(2)`.) Este restablecimiento del ID de hilo parece muy confuso rastreadores:

•

: Todos los demás hilos se detienen en `PTRACE_EVENT_EXIT` parada, si la opción `PTRACE_O_TRACEEXIT` fue activada. Luego todos los demás hilos excepto el líder del grupo de hilos reportan la muerte como si se salieran a través de `_exit(3)` con código de salida 0.

•

: El trazado de la execing cambia su ID de hilo mientras está en la `execve(2)`. (Recordar, bajo ptrace, el "pid" devuelto de `waitpid(2)`, o se introduje en ptrace llamadas, es el ID de hilo del trazado.) Es decir, el ID de hilo del trazado se reinicia como su ID de proceso, que es el mismo que el ID de hilo del líder del grupo de hilo.

•

: Luego ocurre una parada `PTRACE_EVENT_EXEC`, si la opción `PTRACE_O_TRACEEXEC` fue activada.

•

: Si el líder del grupo de hilos ha informado su parada `PTRACE_EVENT_EXIT` para este tiempo, parece al rastreador que el líder de hilo muerto "aparece de la nada". (Nota: el líder del grupo de hilos no reporta la muerte a través de `WIFEXITED(status)` hasta que hay al menos otro hilo en vivo. Esto elimina la posibilidad de que el trazador lo vea muriendo y luego reapareciendo.) Si el líder del grupo de hilos todavía estaba vivo, para el trazador esto puede parecer como si el líder del grupo de hilos regresa de una llamada diferente del sistema que entró, o incluso "retornado de una llamada al sistema, aunque no estaba en ninguna llamada al sistema". Si el líder del grupo de hilos no fue trazado (o fue trazado por un trazador diferente), entonces durante `execve(2)` aparecerá como si se ha convertido en un trazado del trazador del trazador de la execing.

Todos los efectos anteriores son los artefactos del cambio de identificación de hilo en el trazo.

La opción `PTRACE_O_TRACEEXEC` es la herramienta recomendada para tratar esta situación. Primero, permite `PTRACE_EVENT_EXEC` parada, que ocurre antes de `execve(2)` devoluciones. En esta parada, el trazador puede utilizar `PTRACE_GETEVENTMSG` para recuperar el identificador de hilos anterior del trazado. (Esta característica fue introducida en Linux 3.0.) En segundo lugar, la opción `PTRACE_O_TRACEEXEC` desables legado `SIGTRAP` generación en `execve(2)`.

Cuando el trazador recibe `PTRACE_EVENT_EXEC` notificación de parada, se garantiza que excepto este trazado y el líder del grupo de hilos, no hay otros hilos del proceso están vivos.

Al recibir la notificación de parada `PTRACE_EVENT_EXEC`, el trazador debe limpiar todas sus estructuras de datos internas describiendo los hilos de este proceso, y conservar sólo una estructura de datos —una que describe el único trazado que sigue funcionando, con

```
thread ID == thread group ID == process ID.
```

Ejemplo: dos hilos llaman `execve(2)` al mismo tiempo:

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

Si la opción `PTRACE_O_TRACEEXEC` no está en vigor para el trazado de la execing, y si el trazado fue `PTRACE_ATTACH`ed en lugar de `PTRACE_SEIZE`d, el kernel entrega un extra `SIGTRAP` al trazado después de `execve(2)` devoluciones. Esta es una señal ordinaria (similar a uno que puede ser generado por matar -`TRAP`), no un tipo especial de ptrace-stop. Empleando `PTRACE_GETSIGINFO` para esta señal devuelve `si_code` configurado a 0 (`SI_USER`). Esta señal puede ser bloqueada por máscara de señal, y por lo tanto puede ser entregada (much) más tarde.

Por lo general, el rastreador (por ejemplo, `strace(1)`) no quiere mostrar este extra post-execve `SIGTRAP` señal al usuario, y suprimiría su entrega al trazado (si `SIGTRAP` está listo `SIG_DFL`, es una señal de asesinato). Sin embargo, determinando `which` `SIGTRAP` para suprimir no es fácil. `PTRACE_O_TRACEEXEC` opción o uso `PTRACE_SEIZE` y así suprimir este extra `SIGTRAP` es el enfoque recomendado.

### Padre real

El ptrace `API` (ab) utiliza el estándar `UNIX` parent/child señaling sobre `waitpid(2)`. Esto solía hacer que el padre real del proceso dejara de recibir varias clases de notificaciones `waitpid(2)` cuando el proceso del niño es trazado por algún otro proceso.

Muchos de estos errores han sido fijos, pero a partir de Linux 2.6.38 varios todavía existen; ver `BUGS` abajo.

En Linux 2.6.38, se cree que lo siguiente funciona correctamente:

•

: salida/muerte por señal se reporta primero al trazador, entonces, cuando el trazador consume el resultado `waitpid(2)`, al padre real (a el padre real sólo cuando el proceso multitegido sale). Si el trazador y el padre real son el mismo proceso, el informe se envía sólo una vez.

## Valor de retorno

En caso de éxito, las operaciones `PTRACE_PEEK`* devuelven los datos solicitados (pero véase `NOTES`), la operación `PTRACE_SECCOMP_GET_FILTER` devuelve el número de instrucciones en el programa `BPF`, la operación `PTRACE_GET_SYSCALL_INFO` devuelve el número de bytes disponibles para ser escrito por el núcleo, y otras operaciones devuelven cero.

En caso de error, todas las operaciones vuelven -1, y `errno` se establece para indicar el error. Dado que el valor de retorno por una operación exitosa `PTRACE_PEEK`* puede ser -1, el callador debe limpiar `errno` antes de la llamada, y luego comprobarlo después para determinar si se produjo o no un error.

## Errores

`EBUSY`

: (i386 solamente) Hubo un error al asignar o liberar un registro de depuración.

`EFAULT`

: Hubo un intento de leer o escribir a un área inválida en la memoria del rastreador o del trazado, probablemente porque el área no fue mapeado o accesible. Desafortunadamente, bajo Linux, diferentes variaciones de esta falla volverán `EIO` o `EFAULT` más o menos arbitrariamente.

`EINVAL`

: Se intentó establecer una opción inválida.

`EIO`

: `op` es inválido, o se intentó leer o escribir a un área inválida en la memoria del rastreador o del trazado, o hubo una violación de la palabra alineación, o una señal inválida fue especificada durante una operación de reinicio.

`EPERM`

: El proceso especificado no puede ser rastreado, esto podría ser porque el trazador tiene privilegios insuficientes (la capacidad requerida es `CAP_SYS_PTRACE`); procesos no privilegiados no pueden rastrear procesos que no pueden enviar señales a o aquellos programas de set-user-ID/set-group-ID, por razones obvias. Alternativamente, el proceso puede ya ser rastreado, o (antes de Linux 2.6.26) ser `init(1)` (`PID` 1).

`ESRCH`

: El proceso especificado no existe, o no está siendo trazado por el llamante, o no se detiene (para operaciones que requieren un trazado detenido).

## Estándares

Ninguno.

## Historia

SVr4, 4.3BSD.

Antes de Linux 2.6.26, `init(1)`, el proceso con `PID` 1, no puede ser rastreado.

## Notas

Aunque los argumentos a `ptrace()` se interpretan según el prototipo dado, glibc declara actualmente `ptrace()` como una función variadica con sólo el argumento `op` fijado. Se recomienda siempre suministrar cuatro argumentos, incluso si la operación solicitada no los utiliza, estableciendo argumentos no utilizados/ignorados a `0L` o `(void `) 0*.

Un padre de traza sigue siendo el rastreador incluso si ese trazador llama `execve(2)`.

La distribución de los contenidos de la memoria y el área `USER` son bastante operativo-sistema-y arquitectura-específica. El offset suministrado, y los datos devueltos, puede no coincidir completamente con la definición de usuario struct.

El tamaño de una "palabra" se determina por la variante del sistema operativo (por ejemplo, para 32-bit Linux es 32 bits).

Esta página documenta la forma en que funciona la llamada `ptrace()` actualmente en Linux. Su comportamiento difiere significativamente en otros sabores de `UNIX`. En cualquier caso, el uso de `ptrace()` es altamente específico para el sistema operativo y la arquitectura.

### Control de modo de acceso de rastros

Varias partes del espacio-usuario del kernel `API` (no sólo `ptrace()`operaciones), requieren los llamados cheques "ptrace modo de acceso", cuyo resultado determina si se permite una operación (o, en algunos casos, causa una operación "read" para devolver datos sanitarios). Estos cheques se realizan en casos en que un proceso puede inspeccionar información sensible acerca, o en algunos casos modificar el estado de, otro proceso. Los cheques se basan en factores como las credenciales y capacidades de los dos procesos, ya sea el proceso "target" es vertible, y los resultados de los cheques realizados por cualquier módulo de seguridad Linux habilitado (`LSM`) —por ejemplo, SELinux, Yama o Smack— y por la computadora `LSM` (que siempre es invocada).

Antes de Linux 2.6.27, todos los controles de acceso eran de un tipo único. Desde Linux 2.6.27, se distinguen dos niveles de modo de acceso:

`PTRACE_MODE_READ`

: Para operaciones de "leer" u otras operaciones menos peligrosas, tales como: `get_robust_list(2)`; `kcmp(2)`; lectura `/proc/`pid`/auxv`, `/proc/`pid`/environ`, o `/proc/`pid`/stat`; o `readlink(2)` de la `/proc/`pid*`/ns`- Un archivo.

`PTRACE_MODE_ATTACH`

: Para operaciones de "escribir" u otras operaciones más peligrosas, como: ptrace adjuntar (`PTRACE_ATTACH`) a otro proceso o llamando a `process_vm_writev(2)`. (`PTRACE_MODE_ATTACH` fue efectivamente el predeterminado antes de Linux 2.6.27.)

Desde Linux 4.5, los cheques de modo de acceso anteriores se combinan (ORed) con uno de los siguientes modificadores:

`PTRACE_MODE_FSCREDS`

: Utilice el sistema de archivos de la llamada `UID` y `GID` (ver `credentials(7)`) o las capacidades efectivas para `LSM` cheques.

`PTRACE_MODE_REALCREDS`

: Utilice la verdadera `UID` y `GID` o las capacidades permitidas para `LSM` cheques. Esto fue efectivamente el predeterminado antes de Linux 4.5.

Debido a que combinar uno de los modificadores credenciales con uno de los modos de acceso mencionados es típico, algunas macros se definen en las fuentes del núcleo para las combinaciones:

`PTRACE_MODE_READ_FSCREDS`

: Definido como `PTRACE_MODE_READ | PTRACE_MODE_FSCREDS`.

`PTRACE_MODE_READ_REALCREDS`

: Definido como `PTRACE_MODE_READ | PTRACE_MODE_REALCREDS`.

`PTRACE_MODE_ATTACH_FSCREDS`

: Definido como `PTRACE_MODE_ATTACH | PTRACE_MODE_FSCREDS`.

`PTRACE_MODE_ATTACH_REALCREDS`

: Definido como `PTRACE_MODE_ATTACH | PTRACE_MODE_REALCREDS`.

Un modificador adicional puede ser ORed con el modo de acceso:

`PTRACE_MODE_NOAUDIT` (desde Linux 3.3)

: No audites este control de modo de acceso. Este modificador se emplea para los controles de modo de acceso ptrace (como cheques cuando se lee `/proc/`pid`/stat`) que meramente hacen que la salida sea filtrada o sanitada, en lugar de causar un error para ser devuelto al callador. En estos casos, el acceso al archivo no es una violación de seguridad y no hay razón para generar un registro de auditoría de seguridad.

Tenga en cuenta que todas las constantes `PTRACE_MODE_`* descritas en esta subsección son de núcleo interno y no visibles al espacio de usuario. Los nombres constantes se mencionan aquí para etiquetar los diversos tipos de controles de modo de acceso ptrace que se realizan para diversas llamadas de sistema y accesos a varios pseudofiles (por ejemplo, bajo `/proc`). Estos nombres se utilizan en otras páginas manuales para proporcionar un simple acceso para etiquetar los diferentes controles del kernel.

El algoritmo empleado para la comprobación del modo de acceso ptrace determina si el proceso invocante se permite realizar la acción correspondiente en el proceso de destino. (En el caso de la apertura de archivos `/proc/`pid, el "proceso de escalado" es el que abre el archivo, y el proceso con el correspondiente `PID` es el "proceso de objetivo".) El algoritmo es el siguiente:

(1)

: Si el hilo invocante y el hilo de destino están en el mismo grupo de hilos, el acceso siempre está permitido.

(2)

: Si el modo de acceso especifica `PTRACE_MODE_FSCREDS`, entonces, para el check in el siguiente paso, emplea el sistema de archivos del callador `UID` y `GID`. (Como se indica en `credentials(7)`, el sistema de archivos `UID` y `GID` casi siempre tienen los mismos valores que los IDs efectivos correspondientes.)

: De lo contrario, el modo de acceso especifica `PTRACE_MODE_REALCREDS`, así que utilice el verdadero `UID` y `GID` para los cheques en el siguiente paso. (La mayoría de API que verifican el callador `UID` y `GID` usan los IDs efectivos. Por razones históricas, el cheque `PTRACE_MODE_REALCREDS` utiliza los IDs reales en su lugar.)

(3)

: Negar acceso si `neither` de lo siguiente es cierto:

•

: Los ID de usuario real, eficaz y guardado del objetivo coinciden con el ID de usuario del callador, y los IDs de grupo reales, eficaces y guardados del objetivo coinciden con el ID de grupo del callador.

•

: El callador tiene la capacidad `CAP_SYS_PTRACE` en el espacio de nombres de usuario del objetivo.

(4)

: Negar acceso si el atributo "dumpable" del proceso de destino tiene un valor distinto a 1 (`SUID_DUMP_USER`; ver la discusión de `PR_SET_DUMPABLE` en `prctl(2)`), y el callador no tiene la capacidad `CAP_SYS_PTRACE` en el espacio de usuario del proceso de destino.

(5)

: La interfaz del kernel `LSM` `security_ptrace_access_check`() se invoca para ver si se permite el acceso ptrace. Los resultados dependen de la `LSM`(s). La implementación de esta interfaz en el commoncap `LSM` realiza los siguientes pasos:

(5.1)

: Si el modo de acceso incluye `PTRACE_MODE_FSCREDS`, utilice la capacidad `effective` del callador en el siguiente cheque; de lo contrario (el modo de acceso especifica `PTRACE_MODE_REALCREDS`, por lo tanto) utilice el conjunto de capacidad `permitted` del callador.

(5.2)

: Negar acceso si `neither` de lo siguiente es cierto:

•

: El callador y el proceso de destino están en el mismo espacio de nombres de usuario, y las capacidades del callador son un superconjunto de las capacidades `permitted` del proceso de destino.

•

: El callador tiene la capacidad `CAP_SYS_PTRACE` en el espacio de nombres de usuario del proceso de destino.

: Tenga en cuenta que el commoncap `LSM` no distingue entre `PTRACE_MODE_READ` y `PTRACE_MODE_ATTACH`.

(6)

: Si el acceso no se ha negado por ninguno de los pasos anteriores, entonces se permite el acceso.

### `/proc/sys/kernel/yama`ptrace_scope

En sistemas con el módulo Yama Linux Security (`LSM`) instalado (es decir, el núcleo fue configurado con `CONFIG_SECURITY_YAMA`), el archivo `/proc/sys/kernel/yama/ptrace_scope` (disponible desde Linux 3.4) puede utilizarse para restringir la capacidad de rastrear un proceso con `ptrace()` (y por lo tanto también la capacidad de utilizar herramientas como `strace(1)` y `gdb(1)`). El objetivo de estas restricciones es prevenir la escalada de ataques por la que un proceso comprometido puede ptrace-agregar a otros procesos sensibles (por ejemplo, un agente `GPG` o una sesión `SSH`) propiedad del usuario para obtener credenciales adicionales que puedan existir en memoria y así ampliar el alcance del ataque.

Más precisamente, el Yama `LSM` limita dos tipos de operaciones:

•

: Cualquier operación que realice una ptrace modo de acceso `PTRACE_MODE_ATTACH` cheque, por ejemplo, `ptrace()` `PTRACE_ATTACH`. (Ver la discusión "Comprobación del modo de acceso de la pista" arriba.)

•

: `ptrace()` `PTRACE_TRACEME`.

Un proceso que tiene la capacidad `CAP_SYS_PTRACE` puede actualizar el archivo `/proc/sys/kernel/yama/ptrace_scope` con uno de los siguientes valores:

0 ("clásicos ptrace permisos")

: No hay restricciones adicionales a operaciones que realicen `PTRACE_MODE_ATTACH` cheques (más allá de las impuestas por el commoncap y otros LSM).

: El uso de `PTRACE_TRACEME` no se cambia.

1 ("restricted ptrace") [valor predeterminado]

: Al realizar una operación que requiere un control `PTRACE_MODE_ATTACH`, el proceso invocante debe tener la capacidad `CAP_SYS_PTRACE` en el espacio de nombres de usuario del proceso de destino o debe tener una relación predefinida con el proceso de destino. Por defecto, la relación predefinida es que el proceso de destino debe ser un descendiente del destinatario.

: Un proceso de destino puede emplear la operación `prctl(2)` `PR_SET_PTRACER` para declarar un `PID` adicional que se permite realizar `PTRACE_MODE_ATTACH` operaciones en el objetivo. Vea el archivo fuente del kernel `Documentation/admin-guide/LSM/Yama.rst` para más detalles.

: El uso de `PTRACE_TRACEME` no se cambia.

2 ("admin-only attach")

: Sólo los procesos con la capacidad `CAP_SYS_PTRACE` en el espacio de nombres de usuario del proceso de destino pueden realizar operaciones `PTRACE_MODE_ATTACH` o rastrear niños que emplean `PTRACE_TRACEME`.

3 ("no adjuntar")

: Ningún proceso puede realizar `PTRACE_MODE_ATTACH` operaciones o rastrear niños que emplean `PTRACE_TRACEME`.

: Una vez que este valor ha sido escrito al archivo, no puede ser cambiado.

En cuanto a los valores 1 y 2, note que crear un nuevo espacio de nombres de usuario elimina eficazmente la protección ofrecida por Yama. Esto se debe a que un proceso en el espacio de nombres de usuario padre cuyo eficaz `UID` coincide con el `UID` del creador de un espacio de nombres de niños tiene todas las capacidades (incluyendo `CAP_SYS_PTRACE`) al realizar operaciones dentro del espacio de nombres de usuario (y otros descendientes de ese espacio de nombre). En consecuencia, cuando un proceso intenta utilizar los espacios de nombres de usuario para la propia sandbox, debilita inadvertidamente las protecciones ofrecidas por el Yama `LSM`.

### Diferencias de biblioteca/canal C

En el nivel de llamada al sistema, las operaciones `PTRACE_PEEKTEXT`, `PTRACE_PEEKDATA` y `PTRACE_PEEKUSER` tienen un `API` diferente: almacenan el resultado en la dirección especificada por el parámetro `data`, y el valor de retorno es el indicador de error. La función de envoltura glibc proporciona el `API` dado en `DESCRIPTION` arriba, con el resultado devuelto a través del valor de retorno de la función.

## Fallos

En hosts con encabezados Linux 2.6 kernel, `PTRACE_SETOPTIONS` se declara con un valor diferente al de Linux 2.4. Esto conduce a aplicaciones compiladas con encabezados Linux 2.6 del kernel fallando cuando se ejecutan en Linux 2.4. Esto se puede trabajar redefiniendo `PTRACE_SETOPTIONS` a `PTRACE_OLDSETOPTIONS`, si se define.

Las notificaciones para grupos se envían al trazador, pero no al padre real. Última confirmación en 2.6.38.6.

Si se rastrea un líder del grupo de hilos y sale llamando a `_exit(3)`, se realizará una parada `PTRACE_EVENT_EXIT` para ella (si se solicita), pero la notificación posterior `WIFEXITED` no se entregará hasta que salgan todos los demás hilos. Como se explicó anteriormente, si uno de los otros hilos llama `execve(2)`, la muerte del líder del grupo de hilos nunca será reportada. Si el hilo execedido no es rastreado por este trazador, `execve(2)` nunca sabrá que. Un posible trabajo es `PTRACE_DETACH` el líder del grupo de hilos en lugar de reiniciarlo en este caso. 2.6.38.6.

Una señal `SIGKILL` puede causar una parada `PTRACE_EVENT_EXIT` antes de la muerte de señal real. Esto puede ser cambiado en el futuro; `SIGKILL` está destinado a matar siempre inmediatamente tareas incluso bajo ptrace. Última confirmada en Linux 3.13.

Algunos sistemas llaman a regresar con `EINTR` si se envió una señal a un trazado, pero la entrega fue suprimida por el trazador. (Esta es una operación muy típica: es generalmente hecha por los depuradores en cada agregado, con el fin de no introducir un bogus `SIGSTOP`). En cuanto a Linux 3.2.9, las siguientes llamadas al sistema se afectan (esta lista probablemente no está completa): `epoll_wait(2)`, y `read(2)` de un `inotify(7)` Descriptor de archivos. El síntoma habitual de este fallo es que cuando se conecta a un proceso quiescente con el comando

```
strace -p <process-ID>
```

entonces, en lugar de la salida habitual y esperada de una línea, como

```
restart_syscall(<... resuming interrupted call ...>_
```

o

```
select(6, [5], NULL, [5], NULL_
```

('_' denota la posición del cursor), observas más de una línea. Por ejemplo:

```


    clock_gettime(CLOCK_MONOTONIC, {15370, 690928118}) = 0

    epoll_wait(4,_
```

Lo que no es visible aquí es que el proceso fue bloqueado `epoll_wait(2)` antes `strace(1)` ha sido apegado a ella. `epoll_wait(2)` para volver al espacio de usuario con el error `EINTR`. En este caso particular, el programa reaccionó a `EINTR` comprobando el tiempo actual, y luego ejecutando `epoll_wait(2)` (Programas que no esperan tal "sierra" `EINTR` errores pueden comportarse de una manera no deseada sobre una `strace(1)` adjunta.)

Contrariamente a las reglas normales, el envoltorio glibc para `ptrace()` puede establecer `errno` a cero.

## Véase también

`gdb(1)`, `ltrace(1)`, `strace(1)`, `clone(2)`, `execve(2)`, `fork(2)`, `gettid(2)`, `prctl(2)`, `seccomp(2)`, `sigaction(2)`, `tgkill(2)`, `vfork(2)`, `waitpid(2)`, `exec(3)`, `capabilities(7)`, `signal(7)`

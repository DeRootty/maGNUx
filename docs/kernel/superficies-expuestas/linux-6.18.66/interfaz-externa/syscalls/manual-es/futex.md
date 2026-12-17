# futex(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/futex.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2015, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: Permiso literal FREELY_REDISTRIBUTABLE (original adjunto: modificación y redistribución libres; sin SPDX declarado).

Fuente exacta: `man/man2/futex.2`; SHA-256 `ef2d871a1f7a42f9a667ca285362aab1e7ce69ddd4ff461761f251a42f14c7c8`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 10; segmentos con conservación literal por fragmentos: 4.

## Nombre

futex - bloqueo rápido del espacio-usuario

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <linux/futex.h>  /* Definition of FUTEX_* constants */
#include <sys/syscall.h>  /* Definition of SYS_* constants */
#include <unistd.h>
```

```
long syscall(SYS_futex, uint32_t *uaddr, int op, ...);
```

## Descripción

El `futex()` sistema llamada proporciona un método para esperar hasta que una determinada condición se haga realidad. Se utiliza típicamente como un edificio de bloqueo en el contexto de la sincronización de memoria compartida. futexes, la mayoría de las operaciones de sincronización se realizan en el espacio de usuario. Un programa de usuario-espacio emplea el `futex()` sistema sólo llama cuando es probable que el programa tiene que bloquear por un tiempo más largo hasta que la condición se hace realidad. `futex()` operaciones se pueden utilizar para despertar cualquier proceso o hilo esperando una condición particular.

A futex es un valor 32-bit –referido a abajo como una palabra futex—cuya dirección se suministra a la llamada `futex()` sistema. (Futexes 32 bits en tamaño en todas las plataformas, incluyendo 64-bit.) Todas las operaciones futex se rigen por este valor. Para compartir un futex entre procesos, el futex se coloca en una región de memoria compartida, creada usando (por ejemplo) `mmap(2)` o `shmat(2)`. (Así, la palabra futex puede tener diferentes direcciones virtuales en diferentes procesos, pero estas direcciones se refieren a la misma ubicación en la memoria física.) En un programa multihilo, es suficiente colocar la palabra futex en una variable global compartida por todos.

Al ejecutar una operación futex que solicita bloquear un hilo, el núcleo bloqueará sólo si la palabra futex tiene el valor que el hilo invocante suministrado (como uno de los argumentos de la llamada `futex()`) como el valor esperado de la palabra futex. La carga del valor de la palabra futex, la comparación de ese valor con el valor esperado, y el bloqueo real sucederá atómico y se ordenará totalmente con respecto a operaciones concurrentes realizadas por otros hilos en la misma palabra futex. Por lo tanto, la palabra futex se utiliza para conectar la sincronización en el espacio de usuario con la implementación de bloqueo por el núcleo. Analógicamente a una operación de comparación y cambio atómico que potencialmente cambia la memoria compartida, bloquear a través de un futex es una operación de comparación y bloqueo atómico.

Un uso de futexes es para implementar bloqueos. El estado de la bloqueo (es decir, adquirida o no adquirida) puede ser representado como un indicador atomicalmente accedida en memoria compartida. En el caso no deseado, un hilo puede acceder o modificar el estado de bloqueo con instrucciones atómicas, por ejemplo, cambiarlo de no adquirido a adquirido mediante una instrucción atómica de comparación y cambio. (Tales instrucciones se realizan enteramente en modo de usuario, y el kernel no mantiene información sobre el estado de bloqueo.) Por otro lado, un hilo puede ser incapaz de adquirir una bloqueo porque ya es adquirido por otro hilo. Luego puede pasar el indicador de la bloqueo como una palabra futex y el valor que representa el estado adquirido como el valor esperado a una operación de espera `futex()`. Esta operación `futex()` bloqueará si y sólo si la bloqueo sigue siendo adquirida (es decir, el valor en la palabra futex sigue igualando el "estado requerido"). Al liberar la bloqueo, un hilo tiene que restablecer el estado de bloqueo para no adquirir y luego ejecutar una operación futex que despierta los hilos bloqueados en el indicador de bloqueo utilizado como una palabra futex (esto puede ser optimizado para evitar innecesariamente despertar). Vea `futex(7)` para más detalles sobre cómo utilizar futexes.

Además de la funcionalidad básica de espera y despertura futex, hay más operaciones futex destinadas a apoyar casos de uso más complejos.

Tenga en cuenta que no es necesario inicializar ni destruir explícitamente futexes; el núcleo mantiene un futex (es decir, el artefacto de implementación interno del kernel) solo mientras que las operaciones como `FUTEX_WAIT(2const)` se están realizando en una palabra futex particular.

### Argumentos

El argumento `uaddr` apunta a la palabra futex. En todas las plataformas, futexes son números enteros de cuatro bytes que deben alinearse en un límite de cuatro bytes. La operación para realizar en el futex se especifica en el argumento `op`.

### Operaciones de Futex

El argumento `op` consiste en dos partes: un comando que especifica la operación a realizar, combinado mediante OR bit a bit con cero o más opciones que modifican el comportamiento de la operación. Las opciones que pueden ser incluidas en `op` son las siguientes:

`FUTEX_PRIVATE_FLAG` (desde Linux 2.6.22)

: Este bit de opción se puede utilizar con todas las operaciones futex. Le dice al núcleo que el futex es proceso-privado y no compartido con otro proceso (es decir, se está utilizando para sincronizar sólo entre hilos del mismo proceso). Esto permite al kernel hacer algunas optimizaciones adicionales de rendimiento.

: Como conveniencia, `<linux/futex.h>` define un conjunto de constantes con el sufijo `_PRIVATE` que son equivalentes de todas las operaciones enumeradas a continuación, pero con el `FUTEX_PRIVATE_FLAG` ORed en el valor constante. Por lo tanto, hay `FUTEX_WAIT_PRIVATE`, `FUTEX_WAKE_PRIVATE`, etc.

`FUTEX_CLOCK_REALTIME` (desde Linux 2.6.28)

: Esta opción sólo puede utilizarse con `FUTEX_WAIT_BITSET(2const)`, `FUTEX_WAIT_REQUEUE_PI(2const)`, (desde Linux 4.5) `FUTEX_WAIT(2const)`, y (desde Linux 5.14) `FUTEX_LOCK_PI2(2const)`operaciones.

: Si esta opción está establecida, el kernel mide la `timeout` contra el reloj `CLOCK_REALTIME`.

: Si esta opción no está establecida, el kernel mide la `timeout` contra el reloj `CLOCK_MONOTONIC`.

La operación especificada en `op` es una de las siguientes:

`FUTEX_WAIT(2const)`

`FUTEX_WAKE(2const)`

`FUTEX_FD(2const)`

`FUTEX_REQUEUE(2const)`

`FUTEX_CMP_REQUEUE(2const)`

`FUTEX_WAKE_OP(2const)`

`FUTEX_WAIT_BITSET(2const)`

`FUTEX_WAKE_BITSET(2const)`

### Prioridad-herencia futexes

Linux apoya la herencia prioritaria (PI) futexes para manejar problemas de inversión de prioridad que pueden encontrarse con bloqueos futex normales. La inversión de prioridad es el problema que ocurre cuando se bloquea una tarea de alta prioridad esperando adquirir una bloqueo realizada por una tarea de baja prioridad, mientras que las tareas de una prioridad intermedia previenen continuamente la tarea de baja prioridad de `CPU`. En consecuencia, la tarea de baja prioridad no progresa en la liberación del bloqueo, y la tarea de alta prioridad sigue bloqueada.

La herencia prioritaria es un mecanismo para abordar el problema de la inversión de prioridad. Con este mecanismo, cuando una tarea de alta prioridad se bloquea por una bloqueo que se realiza mediante una tarea de baja prioridad, la prioridad de la tarea de baja prioridad se eleva temporalmente a la de la tarea de alta prioridad, de modo que no se desprenda por ninguna tarea de nivel intermedio, y puede así avanzar hacia la liberación del bloqueo. Para ser eficaz, la herencia prioritaria debe ser transitiva, lo que significa que si una tarea de alta prioridad bloquea una bloqueo sostenida por una tarea de menor prioridad que se bloquea por una bloqueo que se mantiene en otra tarea de prioridad intermedia (y así sucesivamente, para cadenas de longitud arbitraria), entonces ambas tareas (o más generalmente, todas las tareas en una cadena de bloqueo) tienen sus prioridades elevadas para ser la misma tarea de alta prioridad.

Desde una perspectiva de usuario-espacio, lo que hace a futex PI-aware es un acuerdo de política (descrito abajo) entre el espacio de usuario y el núcleo sobre el valor de la palabra futex, junto con el uso de las operaciones PI-futex descritas a continuación. (A diferencia de las otras operaciones futex descritas anteriormente, las operaciones PI-futex están diseñadas para la implementación de mecanismos `IPC`).

Las operaciones PI-futex descritas a continuación difieren de las otras operaciones futex en que imponen política sobre el uso del valor de la palabra futex:

•

: Si no se adquiere la bloqueo, el valor de futex word será 0.

•

: Si se adquiere la bloqueo, el valor de la palabra futex será el ID de hilo (`TID`; véase `gettid(2)`) del hilo de propiedad.

•

: Si la bloqueo es propiedad y hay hilos que contender para la bloqueo, entonces el bit `FUTEX_WAITERS` se establecerá en el valor de la palabra futex; en otras palabras, este valor es:

```
FUTEX_WAITERS | TID
    
```

: (Nota que es inválida para una palabra PI futex para no tener propietario y `FUTEX_WAITERS` set.)

Con esta política en su lugar, una aplicación del espacio-usuario puede adquirir una bloqueo no solicitada o liberar una bloqueo utilizando instrucciones atómicas ejecutadas en modo de usuario (por ejemplo, una operación de comparación y cambio como `cmpxchg` en la arquitectura x86). Adquirir una bloqueo simplemente consiste en usar el comparado y el intercambio para establecer atómico el futex valor de palabra para el callador `TID` si su valor anterior era 0. Liberar una bloqueo requiere usar el comparador y cambiar para establecer el valor de futex word a 0 si el valor anterior era el esperado `TID`.

Si un futex ya es adquirido (es decir, tiene un valor no cero), los camareros deben emplear las operaciones `FUTEX_LOCK_PI(2const)` o `FUTEX_LOCK_PI2(2const)` para adquirir la bloqueo. Si otros hilos están esperando la bloqueo, entonces el bit `FUTEX_WAITERS` se establece en el valor futex; en este caso, el propietario de la bloqueo debe emplear la operación `FUTEX_UNLOCK_PI(2const)` para liberar la bloqueo.

En los casos en que los calladores se ven obligados al núcleo (es decir, requeridos para realizar una llamada `futex()`), se ocupan directamente de un llamado RT-mutex, un mecanismo de bloqueo del núcleo que implementa la semántica de prioridad necesaria de heredabilidad. Después de que se adquiere el RT-mutex, el valor futex se actualiza en consecuencia, antes de que el hilo invocante regrese al espacio de usuario.

Es importante señalar que el núcleo actualizará el valor de la palabra futex antes de regresar al espacio de usuario. (Esto impide la posibilidad de que el valor de la palabra futex termine en un estado inválido, como tener un propietario pero el valor es 0, o tener camareros pero no tener el conjunto `FUTEX_WAITERS` bit.)

Si futex tiene un RT-mutex asociado en el núcleo (es decir, hay camareros bloqueados) y el propietario del futex/RT-mutex muere inesperadamente, luego el núcleo limpia el RT-mutex y lo entrega al siguiente camarero. Esto a su vez requiere que el valor del espacio-usuario se actualice en consecuencia. Para indicar que esto es necesario, el kernel establece el `FUTEX_OWNER_DIED` en el futex palabra junto con el ID de hilo del nuevo propietario. El espacio de usuario puede detectar esta situación a través de la presencia del bit `FUTEX_OWNER_DIED` y luego es responsable de limpiar el estado de estancamiento dejado por el propietario muerto.

PI futexes se operan especificando uno de los valores que se enumeran a continuación en `op`. Tenga en cuenta que las operaciones PI futex deben ser utilizadas como operaciones emparejadas y están sujetas a algunos requisitos adicionales:

•

: `FUTEX_LOCK_PI(2const)`, `FUTEX_LOCK_PI2(2const)`, y `FUTEX_TRYLOCK_PI(2const)` par con `FUTEX_UNLOCK_PI(2const)`. `FUTEX_UNLOCK_PI(2const)` debe ser llamado sólo a futex propiedad del hilo invocante, según la definición de la política de valor, de lo contrario el error `EPERM` resultados.

•

: `FUTEX_WAIT_REQUEUE_PI(2const)` pares con `FUTEX_CMP_REQUEUE_PI(2const)`. Esto debe realizarse desde un no-PI futex a un PI diferente futex (o el error `EINVAL` resultados). Adicionalmente, el número de camareros a despertar debe ser 1 (o el error `EINVAL` resultados).

Las operaciones PI futex son las siguientes:

`FUTEX_LOCK_PI(2const)`

`FUTEX_LOCK_PI2(2const)`

`FUTEX_TRYLOCK_PI(2const)`

`FUTEX_UNLOCK_PI(2const)`

`FUTEX_CMP_REQUEUE_PI(2const)`

`FUTEX_WAIT_REQUEUE_PI(2const)`

El `FUTEX_WAIT_REQUEUE_PI(2const)` y `FUTEX_CMP_REQUEUE_PI(2const)` se añadieron a apoyar un caso de uso bastante específico: apoyo para la atención prioritaria de la heredencia `POSIX` variables de condición de hilos. La idea es que estas operaciones siempre deben ser emparejadas, para asegurar que el espacio de usuario y el núcleo permanezcan en sincronía. `FUTEX_WAIT_REQUEUE_PI(2const)` operación, la aplicación del espacio-usuario pre-especifique el objetivo de la requeue que tiene lugar en el `FUTEX_CMP_REQUEUE_PI(2const)` operación.

## Valor de retorno

En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

El valor de retorno del éxito depende de la operación.

## Errores

`EACCES`

: No lea el acceso a la memoria de una palabra futex.

`EFAULT`

: `uaddr` no apuntaba a una dirección de usuario-espacio válida.

`EINVAL`

: `uaddr` no apunta a un objeto válido, es decir, la dirección no es de cuatro bytes.

`EINVAL`

: Inválido argumento.

`ENOSYS`

: Operación inválida especificada en `op`.

`ENOSYS`

: La opción `FUTEX_CLOCK_REALTIME` se especificó en `op`, pero la operación acompañante no fue `FUTEX_WAIT_BITSET(2const)`, `FUTEX_WAIT_REQUEUE_PI(2const)`, ni `FUTEX_LOCK_PI2(2const)`.

## Estándares

Linux.

## Historia

Linux 2.6.0.

El soporte inicial futex se fusionó en Linux 2.5.7 pero con diferentes semántica de lo que se describió anteriormente. Una llamada al sistema de cuatro ejes con la semántica descrita en esta página fue introducida en Linux 2.5.40. Se agregó un quinto argumento en Linux 2.5.70, y se añadió un sexto argumento en Linux 2.6.7.

## Ejemplos

El programa que aparece a continuación demuestra el uso de futexes en un programa donde un proceso padre y un proceso infantil utilizan un par de futexes ubicado dentro de un mapeo anónimo compartido para sincronizar el acceso a un recurso compartido: el terminal. Los dos procesos cada escribe `nloops` (un argumento de línea de comandos que se destina a 5 si se omite) mensajes al terminal y emplea un protocolo de sincronización que asegura que alternan en escribir mensajes.

```
$ ./futex_demo;
Parent (18534) 0
Child  (18535) 0
Parent (18534) 1
Child  (18535) 1
Parent (18534) 2
Child  (18535) 2
Parent (18534) 3
Child  (18535) 3
Parent (18534) 4
Child  (18535) 4
```

### Código fuente del programa

```
/* futex_demo.c

   Usage: futex_demo [nloops]

                    (Default: 5)

   Demonstrate the use of futexes in a program where parent and child

   use a pair of futexes located inside a shared anonymous mapping to

   synchronize access to a shared resource: the terminal.  The two

   processes each write 'num-loops' messages to the terminal and employ

   a synchronization protocol that ensures that they alternate in

   writing messages.
*/
#define _GNU_SOURCE
#include <err.h>
#include <errno.h>
#include <linux/futex.h>
#include <stdatomic.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <sys/mman.h>
#include <sys/syscall.h>
#include <sys/time.h>
#include <sys/wait.h>
#include <unistd.h>
static uint32_t *futex1, *futex2, *iaddr;
static int
futex(uint32_t *uaddr, int op, uint32_t val,

      const struct timespec *timeout, uint32_t *uaddr2, uint32_t val3)
{

    return syscall(SYS_futex, uaddr, op, val,

                   timeout, uaddr2, val3);
}
/* Acquire the futex pointed to by 'futexp': wait for its value to

   become 1, and then set the value to 0.  */
static void
fwait(uint32_t *futexp)
{

    long            s;

    const uint32_t  one = 1;

    /* atomic_compare_exchange_strong(ptr, oldval, newval)

       atomically performs the equivalent of:

           if (*ptr == *oldval)

               *ptr = newval;

       It returns true if the test yielded true and *ptr was updated.  */

    for (;;) {

        /* Is the futex available? */

        if (atomic_compare_exchange_strong(futexp, &one, 0))

            break;      /* Yes */

        /* Futex is not available; wait.  */

        s = futex(futexp, FUTEX_WAIT, 0, NULL, NULL, 0);

        if (s == -1 && errno != EAGAIN)

            err(EXIT_FAILURE, "futex-FUTEX_WAIT");

    }
}
/* Release the futex pointed to by 'futexp': if the futex currently

   has the value 0, set its value to 1 and then wake any futex waiters,

   so that if the peer is blocked in fwait(), it can proceed.  */
static void
fpost(uint32_t *futexp)
{

    long            s;

    const uint32_t  zero = 0;

    /* atomic_compare_exchange_strong() was described

       in comments above.  */

    if (atomic_compare_exchange_strong(futexp, &zero, 1)) {

        s = futex(futexp, FUTEX_WAKE, 1, NULL, NULL, 0);

        if (s  == -1)

            err(EXIT_FAILURE, "futex-FUTEX_WAKE");

    }
}
int
main(int argc, char *argv[])
{

    pid_t         childPid;

    unsigned int  nloops;

    setbuf(stdout, NULL);

    nloops = (argc > 1) ? atoi(argv[1]) : 5;

    /* Create a shared anonymous mapping that will hold the futexes.

       Since the futexes are being shared between processes, we

       subsequently use the "shared" futex operations (i.e., not the

       ones suffixed "_PRIVATE").  */

    iaddr = mmap(NULL, sizeof(*iaddr) * 2, PROT_READ | PROT_WRITE,

                 MAP_ANONYMOUS | MAP_SHARED, -1, 0);

    if (iaddr == MAP_FAILED)

        err(EXIT_FAILURE, "mmap");

    futex1 = &iaddr[0];

    futex2 = &iaddr[1];

    *futex1 = 0;        /* State: unavailable */

    *futex2 = 1;        /* State: available */

    /* Create a child process that inherits the shared anonymous

       mapping.  */

    childPid = fork();

    if (childPid == -1)

        err(EXIT_FAILURE, "fork");

    if (childPid == 0) {        /* Child */

        for (unsigned int j = 0; j < nloops; j++) {

            fwait(futex1);

            printf("Child  (%jd) %u\n", (intmax_t) getpid(), j);

            fpost(futex2);

        }

        exit(EXIT_SUCCESS);

    }

    /* Parent falls through to here.  */

    for (unsigned int j = 0; j < nloops; j++) {

        fwait(futex2);

        printf("Parent (%jd) %u\n", (intmax_t) getpid(), j);

        fpost(futex1);

    }

    wait(NULL);

    exit(EXIT_SUCCESS);
}
```

## Véase también

`get_robust_list(2)`, `restart_syscall(2)`, `pthread_mutexattr_getprotocol(3)`, `futex(7)`, `sched(7)`

Los siguientes archivos fuente del núcleo:

•

: `Documentation/locking/pi-futex.rst`

•

: `Documentation/locking/futex-requeue-pi.rst`

•

: `Documentation/locking/rt-mutex.rst`

•

: `Documentation/locking/rt-mutex-design.rst`

•

: `Documentation/robust-futex-ABI.rst`

Franke, H., Russell, R. y Kirwood, M., 2002.

[*Fuss, Futexes and Furwocks: Fast Userlevel Locking in Linux*](http://kernel.org/doc/ols/2002/ols2002-pages-479-495.pdf) (desde los procedimientos del Simposio de Ottawa Linux 2002).

Hart, D., 2009. [*A futex overview and update*](http://lwn.net/Articles/360699/).

Hart, D. y Guniguntala, D., 2009. [*Requeue-PI: Making glibc Condvars PI-Aware*](http://lwn.net/images/conf/rtlws11/papers/proc/p10.pdf) (desde los procedimientos del Taller Linux 2009 en tiempo real).

Drepper, U., 2011. [*Futexes Are Tricky*](http://www.akkadia.org/drepper/futex.pdf).

Biblioteca de ejemplo de Futex, [futex-\*.tar.bz2](https://mirrors.kernel.org/pub/linux/kernel/people/rusty/).

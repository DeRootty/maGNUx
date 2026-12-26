# futex(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/futex.2) · [Fuentes](../fuentes-man-pages.md)

**Cotejo directo por el asistente el 20-12-2026.** Traducción automática inicial del 17-12-2026. [Informe del lote](auditoria-semantica/cotejo-directo-055.md). Quedan pendientes la revisión humana y la validación en Linux 6.18.66. Pueden persistir errores. Para decisiones de autorización o ABI debe consultarse el original.

Autoría: Copyright 2015, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: Permiso literal FREELY_REDISTRIBUTABLE (original adjunto: modificación y redistribución libres; sin SPDX declarado).

Fuente exacta: `man/man2/futex.2`; SHA-256 `ef2d871a1f7a42f9a667ca285362aab1e7ce69ddd4ff461761f251a42f14c7c8`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 10; segmentos con conservación literal por fragmentos: 4.

## Nombre

`futex` - bloqueo rápido en el espacio de usuario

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

La llamada al sistema `futex()` permite esperar hasta que se cumpla una condición. Se suele utilizar para bloquear un hilo en mecanismos de sincronización mediante memoria compartida. Con los futex, la mayoría de las operaciones de sincronización se realizan en el espacio de usuario. Para esperar, el programa solo recurre a `futex()` cuando prevé que tendrá que permanecer bloqueado durante un tiempo prolongado. Otras operaciones de `futex()` permiten despertar a los procesos o hilos que esperan una condición determinada.

Un futex es un valor de 32 bits, denominado en adelante *palabra futex*, cuya dirección se pasa a `futex()`. Tiene 32 bits en todas las plataformas, incluso en los sistemas de 64 bits. Este valor rige todas las operaciones sobre el futex. Para compartirlo entre procesos, se coloca en una región de memoria compartida creada, por ejemplo, con `mmap(2)` o `shmat(2)`. Así, la palabra puede tener direcciones virtuales distintas en cada proceso, pero todas remiten a la misma ubicación en la memoria física. En un programa multihilo basta con situarla en una variable global compartida por todos los hilos.

Cuando una operación solicita bloquear un hilo, el núcleo solo lo bloquea si la palabra futex contiene el valor esperado que el hilo ha pasado como argumento a `futex()`. La lectura de la palabra, la comparación con el valor esperado y el bloqueo efectivo forman una operación atómica. Esta operación queda totalmente ordenada con respecto a las operaciones concurrentes que otros hilos realizan sobre la misma palabra. Así, la palabra futex vincula la sincronización en el espacio de usuario con el bloqueo que realiza el núcleo. Del mismo modo que una operación atómica de comparación e intercambio puede modificar la memoria compartida, la espera mediante un futex constituye una operación atómica de comparación y bloqueo.

Los futex permiten implementar cerrojos. Un indicador en memoria compartida al que se accede de forma atómica puede representar el estado del cerrojo, libre o adquirido. Cuando no hay contención, un hilo puede consultar o modificar ese estado mediante instrucciones atómicas. Por ejemplo, una instrucción de comparación e intercambio permite pasar de libre a adquirido de forma atómica. Estas instrucciones se ejecutan íntegramente en modo de usuario y el núcleo no conserva información sobre el estado del cerrojo.

Si otro hilo ya tiene el cerrojo, el hilo que intenta adquirirlo puede solicitar una operación de espera de `futex()`. Para ello utiliza el indicador del cerrojo como palabra futex y especifica como valor esperado el que representa el estado adquirido. La operación bloquea al hilo si y solo si el cerrojo sigue adquirido, es decir, si la palabra aún contiene ese valor. Para liberar el cerrojo, el propietario debe marcarlo primero como libre y después ejecutar una operación de futex que despierte a los hilos bloqueados en ese indicador. Es posible optimizar este procedimiento para evitar despertares innecesarios. Véase `futex(7)` para más detalles.

Además de las operaciones básicas de espera y activación de hilos, existen otras para casos más complejos.

Los futex no requieren inicialización ni destrucción explícitas en el núcleo. El núcleo solo mantiene la representación interna de un futex mientras se realizan operaciones como `FUTEX_WAIT(2const)` sobre la palabra correspondiente.

### Argumentos

El argumento `uaddr` apunta a la palabra futex. En todas las plataformas es un entero de cuatro bytes cuya dirección debe ser múltiplo de cuatro. El argumento `op` indica qué operación se debe realizar.

### Operaciones sobre futex

El argumento `op` combina mediante una operación OR bit a bit la orden que selecciona la operación y cero o más opciones que modifican su comportamiento. Se admiten las siguientes opciones.

`FUTEX_PRIVATE_FLAG` (desde Linux 2.6.22)

: Este bit se puede usar con todas las operaciones de futex. Indica al núcleo que el futex es privado del proceso y que solo se utiliza para sincronizar hilos de ese mismo proceso. Esto permite al núcleo aplicar optimizaciones adicionales.

: La cabecera `<linux/futex.h>` facilita el uso de esta opción mediante constantes con el sufijo `_PRIVATE`. Sus valores ya incorporan `FUTEX_PRIVATE_FLAG` mediante una operación OR bit a bit con la orden correspondiente. Dos ejemplos son `FUTEX_WAIT_PRIVATE` y `FUTEX_WAKE_PRIVATE`.

`FUTEX_CLOCK_REALTIME` (desde Linux 2.6.28)

: Según este apartado del original, la opción solo puede utilizarse con `FUTEX_WAIT_BITSET(2const)`, `FUTEX_WAIT_REQUEUE_PI(2const)`, `FUTEX_WAIT(2const)` (desde Linux 4.5) y `FUTEX_LOCK_PI2(2const)` (desde Linux 5.14).

: Con la opción activada, el núcleo mide el tiempo de espera `timeout` según el reloj `CLOCK_REALTIME`. Si se omite, utiliza `CLOCK_MONOTONIC`.

La orden especificada en `op` puede ser una de las siguientes.

`FUTEX_WAIT(2const)`

`FUTEX_WAKE(2const)`

`FUTEX_FD(2const)`

`FUTEX_REQUEUE(2const)`

`FUTEX_CMP_REQUEUE(2const)`

`FUTEX_WAKE_OP(2const)`

`FUTEX_WAIT_BITSET(2const)`

`FUTEX_WAKE_BITSET(2const)`

### Futex con herencia de prioridad

Linux admite futex con herencia de prioridad (PI) para resolver problemas de inversión de prioridad que pueden surgir con los cerrojos ordinarios basados en futex. La inversión se produce cuando una tarea de prioridad alta queda bloqueada a la espera de un cerrojo en poder de una tarea de prioridad baja y otras tareas de prioridad intermedia desalojan continuamente de la CPU a esta última. La tarea de prioridad baja no consigue avanzar hasta liberar el cerrojo y la de prioridad alta permanece bloqueada.

La herencia de prioridad eleva temporalmente la prioridad de la tarea que posee el cerrojo hasta igualar la de la tarea de prioridad alta que espera por él. Así, las tareas de prioridad intermedia no pueden desalojar a la propietaria y esta puede avanzar hasta liberar el cerrojo. Para que el mecanismo sea eficaz, la herencia debe ser transitiva. Si la propietaria espera a su vez otro cerrojo en poder de una tercera tarea, ambas heredan la prioridad alta. Lo mismo se aplica a todas las tareas de una cadena de cerrojos de cualquier longitud.

Desde el espacio de usuario, un futex admite herencia de prioridad cuando el programa y el núcleo siguen las mismas reglas para interpretar la palabra futex y se utilizan las operaciones PI descritas a continuación. Estas operaciones se diseñaron para implementar mecanismos muy concretos de comunicación entre procesos (IPC).

Las operaciones PI imponen las siguientes reglas sobre el valor de la palabra futex.

- Si el cerrojo está libre, el valor debe ser `0`.
- Si está adquirido, la palabra debe contener el identificador de hilo (TID, véase `gettid(2)`) del propietario.
- Si tiene propietario y otros hilos compiten por adquirirlo, también debe estar activo el bit `FUTEX_WAITERS`. El valor resultante es el siguiente.

```
FUTEX_WAITERS | TID
    
```

En un futex PI no es válido tener activo `FUTEX_WAITERS` sin que haya propietario.

Con estas reglas, una aplicación puede adquirir un cerrojo libre o liberarlo mediante instrucciones atómicas en modo de usuario, como `cmpxchg` en x86. Para adquirirlo, la operación de comparación e intercambio escribe el TID del hilo invocante en la palabra futex si su valor anterior era `0`. Para liberarlo, escribe `0` si el valor anterior coincidía con el TID esperado.

Si el futex ya está adquirido y su valor es distinto de cero, los hilos en espera deben usar `FUTEX_LOCK_PI(2const)` o `FUTEX_LOCK_PI2(2const)` para adquirir el cerrojo. Cuando hay otros hilos en espera, el bit `FUTEX_WAITERS` está activo. En ese caso, el propietario debe liberar el cerrojo mediante `FUTEX_UNLOCK_PI(2const)`.

Cuando los hilos tienen que entrar en el núcleo mediante una llamada a `futex()`, operan directamente sobre un mecanismo de exclusión mutua del núcleo denominado *RT-mutex*, que implementa la herencia de prioridad requerida. Una vez adquirido el RT-mutex, el núcleo actualiza la palabra futex antes de devolver el control al hilo en el espacio de usuario.

Es esencial que la actualización preceda al regreso al espacio de usuario. Así se evitan estados incoherentes, como que la palabra valga `0` pese a haber un propietario o que haya hilos en espera sin que esté activo `FUTEX_WAITERS`.

Si el futex tiene asociado un RT-mutex en el núcleo porque hay hilos bloqueados en espera y el propietario de ambos termina inesperadamente, el núcleo limpia el RT-mutex y se lo entrega al siguiente hilo en espera. También debe actualizar el valor en el espacio de usuario. Para señalar lo ocurrido, el núcleo activa el bit `FUTEX_OWNER_DIED` en la palabra futex junto con el TID del nuevo propietario. El programa puede detectar esa situación mediante `FUTEX_OWNER_DIED` y es responsable de sanear el estado que dejó el propietario anterior.

Para operar sobre un futex PI se especifica en `op` uno de los valores enumerados más abajo. Las operaciones deben emparejarse y cumplir estos requisitos adicionales.

- `FUTEX_LOCK_PI(2const)`, `FUTEX_LOCK_PI2(2const)` y `FUTEX_TRYLOCK_PI(2const)` se emparejan con `FUTEX_UNLOCK_PI(2const)`. Solo se puede llamar a `FUTEX_UNLOCK_PI(2const)` si el hilo invocante es propietario del futex según las reglas anteriores. En caso contrario se produce `EPERM`.
- `FUTEX_WAIT_REQUEUE_PI(2const)` se empareja con `FUTEX_CMP_REQUEUE_PI(2const)`. Los hilos deben trasladarse desde la cola de un futex sin PI a la de otro futex distinto con PI. De lo contrario se produce `EINVAL`. El número de hilos que se solicita despertar debe ser exactamente `1`. Cualquier otro valor produce `EINVAL`.

Las operaciones de futex con herencia de prioridad son las siguientes.

`FUTEX_LOCK_PI(2const)`

`FUTEX_LOCK_PI2(2const)`

`FUTEX_TRYLOCK_PI(2const)`

`FUTEX_UNLOCK_PI(2const)`

`FUTEX_CMP_REQUEUE_PI(2const)`

`FUTEX_WAIT_REQUEUE_PI(2const)`

Las operaciones `FUTEX_WAIT_REQUEUE_PI(2const)` y `FUTEX_CMP_REQUEUE_PI(2const)` se incorporaron para dar soporte a las variables de condición de los hilos POSIX con herencia de prioridad. Deben utilizarse siempre juntas para mantener sincronizados el espacio de usuario y el núcleo. Por eso, al ejecutar `FUTEX_WAIT_REQUEUE_PI(2const)`, la aplicación especifica de antemano el destino del traslado de hilos que realizará `FUTEX_CMP_REQUEUE_PI(2const)`.

## Valor de retorno

En caso de error, la llamada devuelve `-1` y establece `errno` para indicar la causa.

En caso de éxito, el valor devuelto depende de la operación.

## Errores

`EACCES`

: No se dispone de permiso de lectura sobre la memoria que contiene la palabra futex.

`EFAULT`

: `uaddr` no apuntaba a una dirección válida del espacio de usuario.

`EINVAL`

: `uaddr` no apunta a un objeto válido porque la dirección no está alineada a un múltiplo de cuatro bytes.

`EINVAL`

: Se proporcionó un argumento no válido.

`ENOSYS`

: La operación especificada en `op` no es válida.

`ENOSYS`

: Se especificó `FUTEX_CLOCK_REALTIME` en `op` y la operación que lo acompañaba no era `FUTEX_WAIT_BITSET(2const)`, `FUTEX_WAIT_REQUEUE_PI(2const)` ni `FUTEX_LOCK_PI2(2const)`.

> **Nota de la revisión.** El original incluye `FUTEX_WAIT` desde Linux 4.5 en la lista de operaciones compatibles con `FUTEX_CLOCK_REALTIME` del apartado «Operaciones sobre futex», pero lo omite en la lista de excepciones de `ENOSYS`. Se conservan ambas formulaciones. Queda pendiente comprobar esta combinación en Linux 6.18.66.

## Estándares

Linux.

## Historia

Linux 2.6.0.

Linux 2.5.7 incorporó el soporte inicial para futex con una semántica distinta de la descrita aquí. Linux 2.5.40 introdujo una llamada al sistema de cuatro argumentos con la semántica de esta página. Linux 2.5.70 añadió un quinto argumento y Linux 2.6.7, un sexto.

## Ejemplos

El programa siguiente muestra cómo un proceso padre y su hijo utilizan dos futex situados en un mapeo anónimo compartido para sincronizar el acceso al terminal. Cada proceso escribe `nloops` mensajes. El argumento de línea de órdenes `nloops` vale `5` por defecto. El protocolo de sincronización garantiza que los procesos se turnen al escribir. Una ejecución puede producir la siguiente salida.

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

Archivos del árbol de fuentes del núcleo

- `Documentation/locking/pi-futex.rst`

- `Documentation/locking/futex-requeue-pi.rst`

- `Documentation/locking/rt-mutex.rst`

- `Documentation/locking/rt-mutex-design.rst`

- `Documentation/robust-futex-ABI.rst`

Franke, H., Russell, R. y Kirwood, M., 2002.

[*Fuss, Futexes and Furwocks: Fast Userlevel Locking in Linux*](http://kernel.org/doc/ols/2002/ols2002-pages-479-495.pdf) (actas del Ottawa Linux Symposium de 2002).

Hart, D., 2009. [*A futex overview and update*](http://lwn.net/Articles/360699/).

Hart, D. y Guniguntala, D., 2009. [*Requeue-PI: Making glibc Condvars PI-Aware*](http://lwn.net/images/conf/rtlws11/papers/proc/p10.pdf) (actas del Real-Time Linux Workshop de 2009).

Drepper, U., 2011. [*Futexes Are Tricky*](http://www.akkadia.org/drepper/futex.pdf).

Biblioteca de ejemplo para futex, [futex-\*.tar.bz2](https://mirrors.kernel.org/pub/linux/kernel/people/rusty/).

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->

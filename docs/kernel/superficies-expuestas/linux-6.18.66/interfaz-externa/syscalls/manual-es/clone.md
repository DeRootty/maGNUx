# clone(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/clone.2) · [Fuentes](../fuentes-man-pages.md)

**Cotejo directo por el asistente el 20-12-2026.** Traducción automática inicial del 17-12-2026. [Informe del lote](auditoria-semantica/cotejo-directo-050.md). Quedan pendientes la revisión humana y la validación en Linux 6.18.66. Pueden persistir errores. Para decisiones de autorización o ABI debe consultarse el original.

Autoría: Copyright 1992, Drew Eckhardt <drew@cs.colorado.edu>; Copyright 2001-2019, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [GPL-1.0-or-later](licencias/GPL-1.0-or-later.txt)

Fuente exacta: `man/man2/clone.2`; SHA-256 `2940e7d867ba1f6b7d166caf9e38bc257b390920ca3c78f558c125d02a9ab1db`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 13; segmentos con conservación literal por fragmentos: 9.

## Nombre

`clone, clone3` - crear un proceso hijo

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
/* Prototype for the glibc wrapper function */
```

```
#define _GNU_SOURCE
#include <sched.h>
```

```
int clone(typeof(int (void *_Nullable)) *fn,
          void *stack,
          int flags,
          void *_Nullable arg, ...
          /* pid_t *_Nullable parent_tid,
             void *_Nullable tls,
             pid_t *_Nullable child_tid */ );
```

```
/* For the prototype of the raw clone() system call, see VERSIONS.  */
```

```
#include <linux/sched.h>    /* Definition of struct clone_args */
#include <sched.h>          /* Definition of CLONE_* constants */
#include <sys/syscall.h>    /* Definition of SYS_* constants */
#include <unistd.h>
```

```
long syscall(SYS_clone3, struct clone_args *cl_args, size_t size);
```

**Nota.** glibc no ofrece una función envoltorio para `clone3()`, por lo que hay que utilizar `syscall(2)`.

## Descripción

Estas llamadas al sistema crean un proceso nuevo (el hijo) de modo similar a `fork(2)`. Permiten controlar con más precisión que `fork(2)` qué partes del contexto de ejecución comparten el proceso que realiza la llamada y el hijo. Por ejemplo, se puede decidir si comparten el espacio de direcciones virtuales, la tabla de descriptores de archivo y la tabla de manejadores de señales. También permiten situar al nuevo proceso en espacios de nombres separados (véase `namespaces(7)`).

En esta página, «proceso que llama» suele corresponder a «proceso padre». Véanse, no obstante, las descripciones de `CLONE_PARENT` y `CLONE_THREAD`.

Se describen las siguientes interfaces.

- La función envoltorio `clone()` de glibc y la llamada al sistema subyacente. El texto principal describe la función de glibc. Hacia el final se detallan las diferencias con la llamada directa al sistema.
- La llamada al sistema `clone3()`, más reciente.

En lo que sigue, «la llamada de clonación» se refiere a los aspectos comunes a todas estas interfaces.

### La función envoltorio `clone()`

Cuando se crea un proceso hijo con la función envoltorio `clone()`, el hijo comienza a ejecutarse invocando la función a la que apunta `fn`. Con `fork(2)`, el hijo continúa a partir del punto de la llamada a `fork(2)`. El argumento `arg` se pasa a la función `fn`.

Cuando `fn(arg)` retorna, el hijo termina. **El entero que devuelve `fn` es el estado de salida del hijo.** El hijo también puede terminar explícitamente llamando a `_exit(3)` o al recibir una señal mortal.

El argumento `stack` indica dónde se encuentra la pila del hijo. Como el hijo y el proceso que llama pueden compartir memoria, el hijo no puede ejecutarse en la misma pila que el proceso que llama. Este debe reservar memoria para la pila del hijo y pasar a `clone()` un puntero a esa zona. En todos los procesadores que ejecutan Linux, salvo los HP PA, la pila crece hacia direcciones menores. Por ello, `stack` suele apuntar a la dirección más alta de la zona reservada para la pila del hijo. `clone()` no permite comunicar al núcleo el tamaño de esa zona.

Los demás argumentos de `clone()` se describen más adelante.

### `clone3()`

La llamada al sistema `clone3()` ofrece toda la funcionalidad de la interfaz anterior `clone()` y la amplía. La API deja espacio para más bits de indicadores, separa con mayor claridad el uso de los distintos argumentos y permite especificar el tamaño de la zona de pila del hijo.

Al igual que `fork(2)`, `clone3()` retorna tanto en el padre como en el hijo. Devuelve 0 en el hijo y el PID del hijo en el padre.

El argumento `cl_args` de `clone3()` apunta a una estructura de esta forma.

```
struct clone_args {

    u64 flags;        /* Flags bit mask */

    u64 pidfd;        /* Where to store PID file descriptor

                         (int *) */

    u64 child_tid;    /* Where to store child TID,

                         in child's memory (pid_t *) */

    u64 parent_tid;   /* Where to store child TID,

                         in parent's memory (pid_t *) */

    u64 exit_signal;  /* Signal to deliver to parent on

                         child termination */

    u64 stack;        /* Pointer to lowest byte of stack */

    u64 stack_size;   /* Size of stack */

    u64 tls;          /* Location of new TLS */

    u64 set_tid;      /* Pointer to a pid_t array

                         (since Linux 5.5) */

    u64 set_tid_size; /* Number of elements in set_tid

                         (since Linux 5.5) */

    u64 cgroup;       /* File descriptor for target cgroup

                         of child (since Linux 5.7) */
};
```

El argumento `size` de `clone3()` debe inicializarse con el tamaño de esta estructura. Su presencia permite ampliar `clone_args` en el futuro.

El campo `cl_args.stack` apunta al byte de menor dirección de la zona de pila del hijo y `cl_args.stack_size` indica su tamaño en bytes. Si se especifica `CLONE_VM` (véase más adelante), es obligatorio reservar e indicar explícitamente una pila. En caso contrario, se pueden indicar `NULL` y 0, respectivamente, para que el hijo utilice la misma zona de pila que el padre dentro de su propio espacio de direcciones virtuales.

Los demás campos de `cl_args` se describen más adelante.

### Correspondencia entre los argumentos de `clone()` y `clone3()`

`clone()` recibe los argumentos por separado. `clone3()` los agrupa en la estructura `clone_args` descrita anteriormente, que permite transmitir toda la información de `clone()` y datos adicionales.

| Argumento de `clone()` | Campo de `cl_args` en `clone3()` | Observaciones |
|---|---|---|
| `flags & ~0xff` | `flags` | Para la mayoría de los indicadores. Véanse los detalles más adelante. |
| `parent_tid` | `pidfd` | Véase `CLONE_PIDFD`. |
| `child_tid` | `child_tid` | Véase `CLONE_CHILD_SETTID`. |
| `parent_tid` | `parent_tid` | Véase `CLONE_PARENT_SETTID`. |
| `flags & 0xff` | `exit_signal` | |
| `stack` | `stack` | |
| — | `stack_size` | |
| `tls` | `tls` | Véase `CLONE_SETTLS`. |
| — | `set_tid` | Se detalla más adelante. |
| — | `set_tid_size` | |
| — | `cgroup` | Véase `CLONE_INTO_CGROUP`. |

### Señal de terminación del hijo

Cuando termina el hijo se puede enviar una señal al padre. La señal se indica en el byte menos significativo de `flags` para `clone()` o en `cl_args.exit_signal` para `clone3()`. Si se indica un valor distinto de `SIGCHLD`, el padre debe especificar `__WALL` o `__WCLONE` al esperar al hijo con `wait(2)`. Si se indica cero, no se envía señal al padre cuando termina el hijo.

### El vector `set_tid`

Por omisión, el núcleo elige el siguiente PID secuencial para el proceso nuevo en cada espacio de nombres de PID en el que esté presente. Al crear un proceso con `clone3()` se puede utilizar el vector `set_tid`, disponible desde Linux 5.5, para elegir PID concretos en algunos de esos espacios o en todos ellos.

Para elegir el PID únicamente en el espacio de nombres de PID actual o en el recién creado (si `flags` contiene `CLONE_NEWPID`), el primer elemento de `set_tid` debe contener el PID deseado y `set_tid_size` debe valer 1.

Para elegir valores en varios espacios, `set_tid` puede contener varias entradas. La primera fija el PID en el espacio de nombres más interno. Las siguientes contienen los PID de los correspondientes espacios antecesores, en orden ascendente de parentesco. `set_tid_size` indica en cuántos espacios de nombres se desea fijar un PID y no puede superar el número de espacios de nombres de PID anidados en ese momento.

Supóngase que se quiere crear un proceso con los siguientes PID en una jerarquía de espacios de nombres.

| Nivel del espacio de nombres de PID | PID solicitado | Posición |
|---|---|---|
| 0 | 31496 | Espacio más externo |
| 1 | 42 | |
| 2 | 7 | Espacio más interno |

El vector se configura del siguiente modo.

```
set_tid[0] = 7;
set_tid[1] = 42;
set_tid[2] = 31496;
set_tid_size = 3;
```

Si solo se necesitan PID determinados en los dos espacios más internos, basta con lo siguiente.

```
set_tid[0] = 7;
set_tid[1] = 42;
set_tid_size = 2;
```

En los espacios exteriores a esos dos, el núcleo elige el PID de la forma habitual.

El uso de `set_tid` exige `CAP_SYS_ADMIN` o, desde Linux 5.9, `CAP_CHECKPOINT_RESTORE` en **todos** los espacios de nombres de usuario propietarios de los espacios de nombres de PID de destino.

Solo se puede elegir un PID mayor que 1 en un espacio de nombres de PID si en él ya existe un proceso `init` (un proceso con PID 1). De lo contrario, la entrada de ese espacio de nombres debe valer 1.

### La máscara de indicadores

Tanto `clone()` como `clone3()` admiten una máscara de bits que modifica su comportamiento y permite especificar qué comparten el proceso que llama y su hijo. En esta página se denomina máscara `flags` al argumento `flags` de `clone()` o al campo `cl_args.flags` de `clone3()`.

La máscara se forma mediante el OR bit a bit de cero o más de las constantes siguientes. Salvo donde se indique lo contrario, los indicadores están disponibles y tienen el mismo efecto en ambas interfaces.

#### `CLONE_CHILD_CLEARTID` (desde Linux 2.5.49)

Al terminar el hijo, pone a cero el identificador de hilo en la dirección de la memoria del hijo indicada por `child_tid` en `clone()` o por `cl_args.child_tid` en `clone3()` y realiza una operación de despertar sobre el futex de esa dirección. La llamada al sistema `set_tid_address(2)` permite cambiar la dirección. Las bibliotecas de hilos utilizan este mecanismo.

#### `CLONE_CHILD_SETTID` (desde Linux 2.5.49)

Guarda el identificador de hilo del hijo en la dirección de la memoria del hijo indicada por `child_tid` en `clone()` o por `cl_args.child_tid` en `clone3()`. La escritura termina antes de que la llamada de clonación devuelva el control al espacio de usuario **en el hijo**. En cambio, cuando la llamada retorna en el padre, la escritura podría no haber terminado. Esto es relevante si se utiliza también `CLONE_VM`.

#### `CLONE_CLEAR_SIGHAND` (desde Linux 5.5)

Por omisión, el hilo hijo hereda las disposiciones de las señales del padre. Con este indicador, todas las señales que el padre maneja y que no tienen la disposición `SIG_IGN` recuperan en el hijo su disposición predeterminada (`SIG_DFL`).

Combinar este indicador con `CLONE_SIGHAND` carece de sentido y está prohibido.

#### `CLONE_DETACHED` (histórico)

Durante parte de la serie de desarrollo Linux 2.5, `CLONE_DETACHED` impedía que el padre recibiera una señal al terminar el hijo. Más adelante, `CLONE_THREAD` incorporó ese comportamiento. Cuando se publicó Linux 2.6.0, `CLONE_DETACHED` ya no tenía efecto. Desde Linux 2.6.2 tampoco es necesario especificarlo junto con `CLONE_THREAD`.

El indicador sigue definido, aunque `clone()` suele ignorarlo. Véanse las excepciones en `CLONE_PIDFD`.

#### `CLONE_FILES` (desde Linux 2.0)

Con `CLONE_FILES`, el proceso que llama y el hijo comparten la tabla de descriptores de archivo. Todo descriptor creado por uno de los procesos también es válido en el otro. Si uno cierra un descriptor o cambia sus indicadores mediante la operación `F_SETFD` de `fcntl(2)`, el cambio también afecta al otro. Si un proceso que comparte la tabla llama a `execve(2)`, obtiene una copia de la tabla y deja de compartirla.

Sin `CLONE_FILES`, el hijo hereda una copia de todos los descriptores abiertos en el proceso que llama en el momento de la clonación. Las operaciones posteriores de apertura, cierre o cambio de indicadores de descriptor que realice cualquiera de los dos procesos no afectan al otro. Sin embargo, los descriptores duplicados del hijo apuntan a las mismas **descripciones de archivo abierto** que los correspondientes descriptores del proceso que llama. Por ello comparten las posiciones en los archivos y los indicadores de estado de los archivos (véase `open(2)`).

#### `CLONE_FS` (desde Linux 2.0)

Con `CLONE_FS`, el proceso que llama y el hijo comparten la información del sistema de archivos. Esto incluye la raíz del sistema de archivos, el directorio de trabajo actual y la máscara `umask`. Las llamadas a `chroot(2)`, `chdir(2)` o `umask(2)` de cualquiera de los dos afectan también al otro.

Sin `CLONE_FS`, el hijo utiliza una copia de la información del proceso que llama en el momento de la clonación. Las llamadas posteriores a `chroot(2)`, `chdir(2)` o `umask(2)` de uno de los procesos no afectan al otro.

#### `CLONE_INTO_CGROUP` (desde Linux 5.7)

Por omisión, el hijo se sitúa en el mismo grupo de control de versión 2 (cgroup v2) que el padre. `CLONE_INTO_CGROUP` permite crearlo en otro cgroup v2. El indicador solo tiene efecto en los grupos de control de versión 2.

Para elegir otro grupo se especifica `CLONE_INTO_CGROUP` en `cl_args.flags` y se pasa en `cl_args.cgroup` un descriptor de archivo que haga referencia a un cgroup v2. Puede obtenerse abriendo el directorio de ese grupo con `O_RDONLY` u `O_PATH`. Se aplican todas las restricciones habituales para situar procesos en un cgroup v2, descritas en `cgroups(7)`.

Entre los posibles usos figuran los siguientes.

- Un gestor de servicios puede iniciar cada servicio directamente en un grupo dedicado distinto del grupo del padre. Así se evitan las fluctuaciones en la contabilidad de recursos que produciría crear primero al hijo en el grupo del padre y moverlo después al grupo de destino. Crearlo directamente en el grupo de destino también cuesta considerablemente menos que trasladarlo tras su creación.
- Se pueden crear procesos hijos congelados desde el principio situándolos en un grupo congelado. Véase en `cgroups(7)` la descripción del controlador de congelación.
- Las aplicaciones con hilos e incluso las implementaciones de hilos que utilizan grupos de control para limitar cada hilo por separado pueden definir una distribución fija de grupos y crear después cada hilo directamente en su grupo de destino.

#### `CLONE_IO` (desde Linux 2.6.25)

Con `CLONE_IO`, el nuevo proceso comparte el contexto de entrada/salida (E/S) del proceso que llama. Sin él, dispone de su propio contexto de E/S, como ocurre con `fork(2)`.

El contexto de E/S es la unidad que utiliza el planificador de disco para representar la planificación de las operaciones de E/S de un proceso. El planificador trata como una sola entidad a los procesos que comparten contexto, de modo que comparten el tiempo de disco. Algunos planificadores permiten que dos procesos con el mismo contexto intercalen sus accesos al disco. Cuando varios hilos realizan operaciones de E/S en nombre de un mismo proceso, por ejemplo con `aio_read(3)`, conviene emplear `CLONE_IO` para mejorar el rendimiento.

Si el núcleo se ha configurado sin `CONFIG_BLOCK`, este indicador no tiene efecto.

#### `CLONE_NEWCGROUP` (desde Linux 4.6)

Crea el proceso en un nuevo espacio de nombres de grupos de control. Si se omite, el proceso se crea en el mismo espacio de nombres de grupos de control que el proceso que llama, como con `fork(2)`. Véase `cgroup_namespaces(7)`.

Solo un proceso privilegiado (`CAP_SYS_ADMIN`) puede utilizar `CLONE_NEWCGROUP`.

#### `CLONE_NEWIPC` (desde Linux 2.6.19)

Crea el proceso en un nuevo espacio de nombres de IPC. Si se omite, comparte el espacio de nombres de IPC del proceso que llama, como con `fork(2)`. Véase `ipc_namespaces(7)`.

Solo un proceso privilegiado (`CAP_SYS_ADMIN`) puede utilizar `CLONE_NEWIPC`. No se puede combinar con `CLONE_SYSVSEM`.

#### `CLONE_NEWNET` (desde Linux 2.6.24)

La implementación de este indicador se completó hacia Linux 2.6.29.

Crea el proceso en un nuevo espacio de nombres de red. Si se omite, comparte el espacio de nombres de red del proceso que llama, como con `fork(2)`. Véase `network_namespaces(7)`.

Solo un proceso privilegiado (`CAP_SYS_ADMIN`) puede utilizar `CLONE_NEWNET`.

#### `CLONE_NEWNS` (desde Linux 2.4.19)

El hijo comienza a ejecutarse en un nuevo espacio de nombres de montaje que se inicializa con una copia del espacio del padre. Sin `CLONE_NEWNS`, el hijo permanece en el mismo espacio de nombres de montaje que el padre. Véanse `namespaces(7)` y `mount_namespaces(7)`.

Solo un proceso privilegiado (`CAP_SYS_ADMIN`) puede utilizar `CLONE_NEWNS`. No se permite combinarlo con `CLONE_FS` en la misma llamada de clonación.

#### `CLONE_NEWPID` (desde Linux 2.6.24)

Crea el proceso en un nuevo espacio de nombres de PID. Si se omite, comparte el espacio de nombres de PID del proceso que llama, como con `fork(2)`. Véanse `namespaces(7)` y `pid_namespaces(7)`.

Solo un proceso privilegiado (`CAP_SYS_ADMIN`) puede utilizar `CLONE_NEWPID`. No se puede combinar con `CLONE_THREAD`.

#### `CLONE_NEWUSER`

Este indicador empezó a tener efecto en `clone()` en Linux 2.6.23. Linux 3.5 incorporó la semántica actual de `clone()` para este indicador y Linux 3.8 incorporó los últimos cambios necesarios para poder utilizar plenamente los espacios de nombres de usuario.

Crea el proceso en un nuevo espacio de nombres de usuario. Si se omite, comparte el espacio de nombres de usuario del proceso que llama, como con `fork(2)`. Véanse `namespaces(7)` y `user_namespaces(7)`.

Antes de Linux 3.8, para usar `CLONE_NEWUSER` se exigían las tres capacidades `CAP_SYS_ADMIN`, `CAP_SETUID` y `CAP_SETGID`. Desde Linux 3.8 no hacen falta privilegios para crear un espacio de nombres de usuario.

El indicador es incompatible con `CLONE_THREAD` y con `CLONE_PARENT`. Por motivos de seguridad tampoco se puede combinar con `CLONE_FS`.

#### `CLONE_NEWUTS` (desde Linux 2.6.19)

Crea el proceso en un nuevo espacio de nombres UTS. Sus identificadores se inicializan copiando los del espacio UTS del proceso que llama. Si se omite, el proceso comparte el espacio de nombres UTS del proceso que llama, como con `fork(2)`. Véase `uts_namespaces(7)`.

Solo un proceso privilegiado (`CAP_SYS_ADMIN`) puede utilizar `CLONE_NEWUTS`.

#### `CLONE_PARENT` (desde Linux 2.3.12)

Con `CLONE_PARENT`, el padre del hijo nuevo, según `getppid(2)`, será el mismo que el del proceso que realiza la llamada. Sin este indicador, el padre del hijo será el proceso que realiza la llamada, como en `fork(2)`.

La señal que se genera al terminar el hijo se envía al padre identificado por `getppid(2)`. Por tanto, con `CLONE_PARENT`, el destinatario es el padre del proceso que hizo la llamada.

Ni el proceso `init` global (PID 1 en el espacio de nombres de PID inicial) ni los procesos `init` de otros espacios de nombres de PID pueden usar `CLONE_PARENT` en sus llamadas de clonación. Esta restricción evita crear árboles de procesos con varias raíces y procesos zombis cuyo estado de terminación nadie podría recoger en el espacio de nombres de PID inicial.

#### `CLONE_PARENT_SETTID` (desde Linux 2.5.49)

Guarda el identificador de hilo del hijo en la dirección de la memoria del padre indicada por `parent_tid` en `clone()` o por `cl_args.parent_tid` en `clone3()`. En Linux 2.5.32 a 2.5.48, el indicador `CLONE_SETTID` cumplía esta función. La escritura termina antes de que la llamada de clonación devuelva el control al espacio de usuario.

#### `CLONE_PID` (de Linux 2.0 a Linux 2.5.15)

Creaba al hijo con el mismo identificador de proceso que el proceso que hacía la llamada. El original señala que tenía poca utilidad fuera de la experimentación con el sistema. Desde Linux 2.3.21, solo el proceso de arranque del sistema (PID 0) podía especificarlo. El indicador desapareció por completo de las fuentes del núcleo en Linux 2.5.16. Después, el núcleo ignoraba el bit sin avisar si aparecía en la máscara `flags`. Mucho más tarde se reutilizó el bit para `CLONE_PIDFD`.

#### `CLONE_PIDFD` (desde Linux 5.2)

Asigna un descriptor de archivo de PID que hace referencia al hijo y lo guarda en una dirección especificada de la memoria del padre. El nuevo descriptor lleva activado el indicador de cierre al ejecutar otro programa (*close-on-exec*). Los usos de estos descriptores se describen en `pidfd_open(2)`.

- En `clone3()`, la dirección de destino se indica mediante `cl_args.pidfd`.
- En `clone()`, se indica mediante `parent_tid`. Como este argumento se utiliza para devolver el descriptor de PID, `clone()` no permite combinar `CLONE_PIDFD` con `CLONE_PARENT_SETTID`.

Desde Linux 6.9, si se combina `CLONE_PIDFD` con `CLONE_THREAD`, el descriptor de PID obtenido identifica un hilo concreto. Si se omite `CLONE_THREAD`, identifica al líder del grupo de hilos.

`clone()` devuelve un error si se combina el indicador obsoleto `CLONE_DETACHED` con `CLONE_PIDFD`. En `clone3()` basta especificar `CLONE_DETACHED` para que se produzca un error. Este comportamiento permite reutilizar en el futuro el bit de `CLONE_DETACHED` para ampliar la funcionalidad de los descriptores de PID.

#### `CLONE_PTRACE` (desde Linux 2.2)

Si se especifica `CLONE_PTRACE` y se está rastreando el proceso que llama, también se rastrea al hijo (véase `ptrace(2)`).

#### `CLONE_SETTLS` (desde Linux 2.5.32)

Establece el descriptor de almacenamiento local del hilo (TLS, *Thread Local Storage*) en el valor de `tls`.

La interpretación de `tls` y su efecto dependen de la arquitectura.

- En x86 se interpreta como `struct user_desc *` (véase `set_thread_area(2)`).
- En x86-64 es el nuevo valor del registro de base de `%fs` (véase el argumento `ARCH_SET_FS` de `arch_prctl(2)`).
- En arquitecturas con un registro dedicado al TLS, es el nuevo valor de ese registro.

El uso de este indicador requiere conocimientos detallados. Por regla general debería reservarse para las bibliotecas que implementan hilos.

#### `CLONE_SIGHAND` (desde Linux 2.0)

Con `CLONE_SIGHAND`, el proceso que llama y el hijo comparten la tabla de manejadores de señales. Si uno usa `sigaction(2)` para cambiar el comportamiento asociado a una señal, el cambio también afecta al otro. Sin embargo, cada proceso conserva su propia máscara de señales y su propio conjunto de señales pendientes. Así, uno puede bloquear o desbloquear señales con `sigprocmask(2)` sin afectar al otro.

Sin `CLONE_SIGHAND`, el hijo hereda una copia de los manejadores de señales del proceso que llama en el momento de la clonación. Las llamadas posteriores a `sigaction(2)` de un proceso no afectan al otro.

Desde Linux 2.6.0, si se especifica `CLONE_SIGHAND`, la máscara `flags` debe incluir también `CLONE_VM`.

#### `CLONE_STOPPED` (desde Linux 2.6.0)

Con este indicador, el hijo comenzaba detenido como si hubiera recibido `SIGSTOP`. Para reanudarlo había que enviarle `SIGCONT`.

El indicador se declaró obsoleto en Linux 2.6.25 y se eliminó por completo en Linux 2.6.38. A partir de entonces el núcleo lo ignoraba sin avisar ni devolver un error. En Linux 4.6 se reutilizó el bit para `CLONE_NEWCGROUP`.

#### `CLONE_SYSVSEM` (desde Linux 2.5.10)

Con `CLONE_SYSVSEM`, el hijo y el proceso que llama comparten una única lista de valores de ajuste de semáforos de System V (`semadj`, véase `semop(2)`). La lista acumula los valores `semadj` de todos los procesos que la comparten. Los ajustes de los semáforos solo se aplican cuando el último proceso que comparte la lista termina o deja de compartirla mediante `unshare(2)`. Sin este indicador, el hijo tiene su propia lista `semadj`, inicialmente vacía.

#### `CLONE_THREAD` (desde Linux 2.4.0)

Con `CLONE_THREAD`, el hijo se incorpora al grupo de hilos del proceso que llama. Para facilitar la lectura, en el resto de esta explicación de `CLONE_THREAD` se llama «hilo» a cada proceso de un grupo de hilos.

Linux 2.4 incorporó los grupos de hilos para admitir el modelo de hilos POSIX, en el que varios hilos comparten un único PID. Internamente, ese PID compartido es el identificador del grupo de hilos (TGID). Desde Linux 2.4, `getpid(2)` devuelve el TGID de quien llama.

Los hilos de un grupo se distinguen por sus identificadores de hilo (TID), únicos en todo el sistema. Quien crea un hilo recibe su TID como resultado de la función. Cada hilo puede consultar su propio TID con `gettid(2)`.

Si la llamada de clonación omite `CLONE_THREAD`, el hilo resultante se sitúa en un grupo nuevo cuyo TGID coincide con el TID del hilo. Ese hilo es el líder del grupo nuevo.

Un hilo creado con `CLONE_THREAD` tiene el mismo proceso padre que el proceso que realizó la llamada de clonación, como con `CLONE_PARENT`. Por tanto, `getppid(2)` devuelve el mismo valor para todos los hilos del grupo. Cuando termina un hilo creado con `CLONE_THREAD`, el hilo que lo creó no recibe `SIGCHLD` ni otra señal de terminación. Tampoco se puede obtener el estado de ese hilo mediante `wait(2)`. Se dice que el hilo está desvinculado (*detached*).

Cuando han terminado todos los hilos del grupo, se envía `SIGCHLD` u otra señal de terminación al proceso padre del grupo.

Si cualquier hilo del grupo llama a `execve(2)`, terminan todos los hilos salvo el líder del grupo y el nuevo programa se ejecuta en el líder.

Si un hilo crea un hijo mediante `fork(2)`, cualquier hilo del grupo puede esperar a ese hijo mediante `wait(2)`.

Desde Linux 2.5.35, especificar `CLONE_THREAD` obliga a incluir también `CLONE_SIGHAND` en la máscara `flags`. A su vez, desde Linux 2.6.0, `CLONE_SIGHAND` exige `CLONE_VM`.

Las disposiciones y las acciones de las señales se aplican al proceso completo. Si se entrega a un hilo una señal sin manejador, la acción correspondiente afecta a todos los miembros del grupo, ya sea terminar, detenerse, continuar o ignorar la señal.

Cada hilo posee su propia máscara de señales, que se establece mediante `sigprocmask(2)`.

Una señal puede dirigirse a un proceso o a un hilo.

- Una señal dirigida al proceso tiene como destino un grupo de hilos (un TGID). Se entrega a un hilo elegido arbitrariamente entre los que no bloquean la señal. Puede proceder del núcleo por un motivo distinto de una excepción de hardware o haberse enviado mediante `kill(2)` o `sigqueue(3)`.
- Una señal dirigida a un hilo se entrega a ese hilo concreto. Puede haberse enviado mediante `tgkill(2)` o `pthread_sigqueue(3)` o deberse a que el hilo ejecutó una instrucción de máquina que provocó una excepción de hardware. Por ejemplo, un acceso no válido a memoria puede provocar `SIGSEGV` y una excepción de coma flotante puede provocar `SIGFPE`.

`sigpending(2)` devuelve la unión de las señales pendientes dirigidas al proceso y las pendientes para el hilo que llama.

Si se entrega al grupo una señal dirigida al proceso y el grupo ha instalado un manejador para ella, el manejador se invoca en **un solo hilo**, elegido arbitrariamente entre los que no la han bloqueado. Si varios hilos del grupo esperan aceptar la misma señal mediante `sigwaitinfo(2)`, el núcleo elige arbitrariamente uno de ellos para recibirla.

#### `CLONE_UNTRACED` (desde Linux 2.5.46)

Con `CLONE_UNTRACED`, un proceso que realiza el rastreo no puede imponer `CLONE_PTRACE` a este hijo.

#### `CLONE_VFORK` (desde Linux 2.2)

Con `CLONE_VFORK` se suspende la ejecución del proceso que llama hasta que el hijo libera sus recursos de memoria virtual mediante `execve(2)` o `_exit(3)`, como con `vfork(2)`.

Sin `CLONE_VFORK`, tanto el proceso que llama como el hijo pueden ser seleccionados por el planificador tras la llamada. La aplicación no debe presuponer ningún orden concreto de ejecución.

#### `CLONE_VM` (desde Linux 2.0)

Con `CLONE_VM`, el proceso que llama y el hijo se ejecutan en el mismo espacio de memoria. Las escrituras de cualquiera de los dos son visibles para el otro. Las operaciones que establecen o eliminan correspondencias de memoria mediante `mmap(2)` o `munmap(2)` en cualquiera de ellos afectan también al otro.

Sin `CLONE_VM`, el hijo se ejecuta en una copia independiente del espacio de memoria del proceso que llama en el momento de la clonación. Al igual que con `fork(2)`, si uno escribe en memoria o establece o elimina correspondencias de archivos, esas operaciones no afectan al otro.

Si se especifica `CLONE_VM` y se omite `CLONE_VFORK`, se desactiva en el hijo toda pila alternativa de señales que se hubiera establecido con `sigaltstack(2)`.

## Valor de retorno

En caso de éxito, el hilo que realiza la llamada recibe el identificador de hilo del hijo. En caso de fallo se devuelve `-1` en el contexto de quien llama, no se crea ningún hijo y se asigna a `errno` el valor que indica el error.

## Errores

| Error | Causa |
|---|---|
| `E2BIG` (solo `clone3()`) | El núcleo no admite parte de la funcionalidad solicitada. El argumento `size` supera el tamaño admitido por el núcleo y la parte de la estructura que excede ese tamaño contiene valores distintos de cero. |
| `E2BIG` (solo `clone3()`) | El argumento `size` supera el tamaño de página. |
| `EACCES` (solo `clone3()`) | Se indicó `CLONE_INTO_CGROUP` en `cl_args.flags`, pero no se cumplen las restricciones de `cgroups(7)` para situar al hijo en el cgroup v2 indicado por `cl_args.cgroup`. |
| `EAGAIN` | Ya hay demasiados procesos en ejecución. Véase `fork(2)`. |
| `EBUSY` (solo `clone3()`) | Se indicó `CLONE_INTO_CGROUP` en `cl_args.flags` y el descriptor de `cl_args.cgroup` identifica un cgroup v2 que tiene activado un controlador de dominio. |
| `EEXIST` (solo `clone3()`) | Al menos uno de los PID indicados en `set_tid` ya existe en el espacio de nombres de PID correspondiente. |
| `EINVAL` | La máscara `flags` combina `CLONE_SIGHAND` y `CLONE_CLEAR_SIGHAND`. |
| `EINVAL` (desde Linux 2.6.0) | `flags` incluye `CLONE_SIGHAND` sin `CLONE_VM`. |
| `EINVAL` (desde Linux 2.5.35) | `flags` incluye `CLONE_THREAD` sin `CLONE_SIGHAND`. |
| `EINVAL` | `flags` incluye `CLONE_THREAD` y el proceso actual había llamado a `unshare(2)` con `CLONE_NEWPID` o había usado `setns(2)` para volver a asociarse a un espacio de nombres de PID. |
| `EINVAL` | `flags` combina `CLONE_FS` y `CLONE_NEWNS`. |
| `EINVAL` (desde Linux 3.9) | `flags` combina `CLONE_NEWUSER` y `CLONE_FS`. |
| `EINVAL` | `flags` combina `CLONE_NEWIPC` y `CLONE_SYSVSEM`. |
| `EINVAL` | `flags` incluye `CLONE_NEWPID` junto con `CLONE_THREAD`, `CLONE_PARENT` o ambos. |
| `EINVAL` | `flags` combina `CLONE_NEWUSER` y `CLONE_THREAD`. |
| `EINVAL` (desde Linux 2.6.32) | Se especificó `CLONE_PARENT` y quien llama es un proceso `init`. |
| `EINVAL` | La función envoltorio `clone()` de glibc devuelve este error si `fn` o `stack` vale `NULL`. |
| `EINVAL` | `flags` incluye `CLONE_NEWIPC`, pero el núcleo no se configuró con las dos opciones necesarias, `CONFIG_SYSVIPC` y `CONFIG_IPC_NS`. |
| `EINVAL` | `flags` incluye `CLONE_NEWNET`, pero el núcleo se configuró sin `CONFIG_NET_NS`. |
| `EINVAL` | `flags` incluye `CLONE_NEWPID`, pero el núcleo se configuró sin `CONFIG_PID_NS`. |
| `EINVAL` | `flags` incluye `CLONE_NEWUSER`, pero el núcleo se configuró sin `CONFIG_USER_NS`. |
| `EINVAL` | `flags` incluye `CLONE_NEWUTS`, pero el núcleo se configuró sin `CONFIG_UTS_NS`. |
| `EINVAL` | La alineación de `stack` no es adecuada para esta arquitectura. Por ejemplo, en aarch64 debe ser múltiplo de 16. |
| `EINVAL` (solo `clone3()`) | `flags` incluye `CLONE_DETACHED`. |
| `EINVAL` (solo `clone()`) | `flags` combina `CLONE_PIDFD` y `CLONE_DETACHED`. |
| `EINVAL` (antes de Linux 6.9) | `flags` combina `CLONE_PIDFD` y `CLONE_THREAD`. |
| `EINVAL` (solo `clone()`) | `flags` combina `CLONE_PIDFD` y `CLONE_PARENT_SETTID`. |
| `EINVAL` (solo `clone3()`) | `set_tid_size` supera el número de espacios de nombres de PID anidados. |
| `EINVAL` (solo `clone3()`) | Alguno de los PID indicados en `set_tid` no era válido. |
| `EINVAL` (solo `clone3()`) | `flags` incluye `CLONE_THREAD` o `CLONE_PARENT` y se especificó una señal en `exit_signal`. |
| `EINVAL` (solo AArch64, Linux 4.6 y anteriores) | `stack` no estaba alineado a un límite de 128 bits. |
| `ENOMEM` | No se pudo reservar memoria suficiente para la estructura de tarea del hijo o para copiar las partes del contexto de quien llama que debían duplicarse. |
| `ENOSPC` (desde Linux 3.7) | Se indicó `CLONE_NEWPID` en `flags` y se habría superado el límite de profundidad de anidamiento de los espacios de nombres de PID. Véase `pid_namespaces(7)`. |
| `ENOSPC` (desde Linux 4.9, antes `EUSERS`) | Se indicó `CLONE_NEWUSER` en `flags` y se habría superado el límite de espacios de nombres de usuario anidados. Véase `user_namespaces(7)`. Entre Linux 3.11 y Linux 4.8 se devolvía `EUSERS` en este caso. |
| `ENOSPC` (desde Linux 4.9) | Un valor de `flags` solicitaba crear un espacio de nombres de usuario y se habría superado el límite definido por el archivo correspondiente de `/proc/sys/user`. Véase `namespaces(7)`. |
| `EOPNOTSUPP` (solo `clone3()`) | Se indicó `CLONE_INTO_CGROUP` en `cl_args.flags` y el descriptor de `cl_args.cgroup` identifica un cgroup v2 en estado `domain invalid`. |
| `EPERM` | Un proceso sin privilegios (sin `CAP_SYS_ADMIN`) especificó `CLONE_NEWCGROUP`, `CLONE_NEWIPC`, `CLONE_NEWNET`, `CLONE_NEWNS`, `CLONE_NEWPID` o `CLONE_NEWUTS`. |
| `EPERM` | Un proceso distinto del proceso 0 especificó `CLONE_PID`. Este error solo se da en Linux 2.5.15 y anteriores. |
| `EPERM` | Se indicó `CLONE_NEWUSER` en `flags` y el UID efectivo o el GID efectivo de quien llama carece de correspondencia en el espacio de nombres padre. Véase `user_namespaces(7)`. |
| `EPERM` (desde Linux 3.9) | Se indicó `CLONE_NEWUSER` en `flags` y quien llama se encuentra en un entorno `chroot`. Su directorio raíz no coincide con el directorio raíz del espacio de nombres de montaje al que pertenece. |
| `EPERM` (solo `clone3()`) | `set_tid_size` era mayor que cero y quien llama carece de `CAP_SYS_ADMIN` en uno o más de los espacios de nombres de usuario propietarios de los espacios de nombres de PID correspondientes. |
| `ERESTARTNOINTR` (desde Linux 2.6.17) | Una señal interrumpió la llamada al sistema y esta se reiniciará. Solo se puede observar durante un rastreo. |
| `EUSERS` (Linux 3.11 a Linux 4.8) | Se indicó `CLONE_NEWUSER` en `flags` y se habría superado el límite de espacios de nombres de usuario anidados. Véase la explicación de `ENOSPC` anterior. |

## Versiones

La función envoltorio `clone()` de glibc modifica la memoria a la que apunta `stack` **antes** de invocar la llamada al sistema `clone()` para preparar correctamente la pila del hijo. Por tanto, si se utiliza `clone()` para crear hijos recursivamente, no se debe reutilizar como pila del hijo el búfer de la pila del padre.

En i386 se debe invocar `clone()` directamente mediante `int $0x80` y evitar la vía de vsyscall.

### Diferencias entre la biblioteca de C y el núcleo

La llamada directa al sistema `clone()` se parece más a `fork(2)` porque el hijo continúa ejecutándose a partir del punto de la llamada. Por ello se omiten los argumentos `fn` y `arg` de la función envoltorio `clone()`.

La llamada directa al sistema `clone()` admite `NULL` en `stack`, a diferencia de la función de glibc. `clone3()` también admite `NULL` en `cl_args.stack`. En ese caso, el hijo utiliza una copia de la pila del padre. La copia en escritura garantiza al hijo copias separadas de las páginas de la pila cuando cualquiera de los procesos la modifica. Para que esto funcione correctamente se debe omitir `CLONE_VM`. Si el hijo comparte la memoria del padre por haberse indicado `CLONE_VM`, la duplicación por copia en escritura no se produce y es muy probable que el resultado sea caótico.

El orden de los argumentos de la llamada directa también es distinto y varía según la arquitectura.

En x86-64 y algunas otras arquitecturas, entre ellas sh, tile y alpha, la interfaz de la llamada directa es la siguiente.

```
long clone(unsigned long flags, void *stack,
           int *parent_tid, int *child_tid,
           unsigned long tls);
```

En x86-32 y otras arquitecturas habituales, entre ellas score, ARM, ARM 64, PA-RISC, arc, Power PC, xtensa y MIPS, se invierte el orden de los dos últimos argumentos.

```
long clone(unsigned long flags, void *stack,
          int *parent_tid, unsigned long tls,
          int *child_tid);
```

En cris y s390 se invierte el orden de los dos primeros argumentos.

```
long clone(void *stack, unsigned long flags,
           int *parent_tid, int *child_tid,
           unsigned long tls);
```

En microblaze se proporciona un argumento adicional.

```
long clone(unsigned long flags, void *stack,
           int stack_size,         /* Size of stack */
           int *parent_tid, int *child_tid,
           unsigned long tls);
```

### blackfin, m68k y sparc

Las convenciones de paso de argumentos en blackfin, m68k y sparc difieren de las anteriores. Para más detalles, consúltense las fuentes del núcleo y de glibc.

## Estándares

Linux.

## Historia

`clone3()` se incorporó en Linux 5.3.

### Linux 2.4 y anteriores

En la serie Linux 2.4.x, `CLONE_THREAD` generalmente no hacía que el hilo nuevo tuviese el mismo padre que el proceso que llamaba. Sin embargo, de Linux 2.4.7 a Linux 2.4.18, `CLONE_THREAD` implicaba `CLONE_PARENT`, como en Linux 2.6.0 y posteriores.

En Linux 2.4 y anteriores, `clone()` no recibía los argumentos `parent_tid`, `tls` y `child_tid`.

### ia64

En ia64 se utilizaba una interfaz distinta, `__clone2(2)`.

## Notas

Uno de los usos de estas llamadas al sistema es implementar hilos, es decir, varios flujos de control de un programa que se ejecutan de forma concurrente en un espacio de direcciones compartido.

La llamada al sistema `kcmp(2)` permite comprobar si dos procesos comparten recursos como la tabla de descriptores de archivo, las operaciones de reversión de los semáforos de System V o el espacio de direcciones virtuales.

Durante una llamada de clonación no se ejecutan los manejadores registrados mediante `pthread_atfork(3)`.

## Fallos

Desde la versión 2.3.4 hasta la 2.24, ambas inclusive, la biblioteca de C de GNU incluía una función envoltorio de `getpid(2)` que guardaba los PID en caché. Esta caché dependía de la función envoltorio `clone()` de glibc. Por limitaciones de la implementación, en determinadas circunstancias la caché quedaba desactualizada.

En particular, si se entregaba una señal al hijo inmediatamente después de la llamada a `clone()` y la función envoltorio aún no había podido actualizar la caché del hijo, una llamada a `getpid(2)` desde el manejador de esa señal podía devolver el PID del proceso que había hecho la llamada («el padre»).

Queda fuera de esta explicación el caso de un hijo creado con `CLONE_THREAD`. En ese caso, `getpid(2)` debe devolver el mismo valor en el hijo y en el proceso que llamó a `clone()`, pues ambos pertenecen al mismo grupo de hilos. El problema de la caché desactualizada tampoco se da cuando `flags` incluye `CLONE_VM`.

Para obtener el PID real, a veces era necesario recurrir a código como el siguiente.

```
#include <syscall.h>
pid_t mypid;
mypid = syscall(SYS_getpid);
```

Debido a este problema y a los demás descritos en `getpid(2)`, glibc 2.25 eliminó la caché de PID.

## Ejemplos

El siguiente programa utiliza `clone()` para crear un hijo que se ejecuta en un espacio de nombres UTS independiente. El hijo cambia el nombre del equipo en su espacio UTS. A continuación, tanto el padre como el hijo muestran el nombre del equipo, lo que permite observar que los nombres difieren entre ambos espacios UTS. Véase un ejemplo de uso del programa en `setns(2)`.

El programa reserva la memoria de la pila del hijo con `mmap(2)` en vez de `malloc(3)` por dos motivos.

- `mmap(2)` reserva un bloque que comienza en un límite de página y cuyo tamaño es múltiplo del tamaño de página. Esto facilita colocar al final de la pila una página de guarda (una página con protección `PROT_NONE`) mediante `mprotect(2)`.
- El indicador `MAP_STACK` permite solicitar una correspondencia apropiada para una pila. Por el momento carece de efecto en Linux, pero existe y tiene efecto en otros sistemas, por lo que conviene incluirlo por portabilidad.

### Código fuente del programa

```
#define _GNU_SOURCE
#include <err.h>
#include <sched.h>
#include <signal.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <sys/mman.h>
#include <sys/types.h>
#include <sys/utsname.h>
#include <sys/wait.h>
#include <unistd.h>
static int              /* Start function for cloned child */
childFunc(void *arg)
{

    struct utsname uts;

    /* Change hostname in UTS namespace of child.  */

    if (sethostname(arg, strlen(arg)) == -1)

        err(EXIT_FAILURE, "sethostname");

    /* Retrieve and display hostname.  */

    if (uname(&uts) == -1)

        err(EXIT_FAILURE, "uname");

    printf("uts.nodename in child:  %s\n", uts.nodename);

    /* Keep the namespace open for a while, by sleeping.

       This allows some experimentation--for example, another

       process might join the namespace.  */

    sleep(200);

    return 0;           /* Child terminates now */
}
#define STACK_SIZE (1024 * 1024)    /* Stack size for cloned child */
int
main(int argc, char *argv[])
{

    char            *stack;         /* Start of stack buffer */

    char            *stackTop;      /* End of stack buffer */

    pid_t           pid;

    struct utsname  uts;

    if (argc < 2) {

        fprintf(stderr, "Usage: %s <child-hostname>\n", argv[0]);

        exit(EXIT_SUCCESS);

    }

    /* Allocate memory to be used for the stack of the child.  */

    stack = mmap(NULL, STACK_SIZE, PROT_READ | PROT_WRITE,

                 MAP_PRIVATE | MAP_ANONYMOUS | MAP_STACK, -1, 0);

    if (stack == MAP_FAILED)

        err(EXIT_FAILURE, "mmap");

    stackTop = stack + STACK_SIZE;  /* Assume stack grows downward */

    /* Create child that has its own UTS namespace;

       child commences execution in childFunc().  */

    pid = clone(childFunc, stackTop, CLONE_NEWUTS | SIGCHLD, argv[1]);

    if (pid == -1)

        err(EXIT_FAILURE, "clone");

    if (munmap(stack, STACK_SIZE))

        err(EXIT_FAILURE, "munmap");

    printf("clone() returned %jd\n", (intmax_t) pid);

    /* Parent falls through to here */

    sleep(1);           /* Give child time to change its hostname */

    /* Display hostname in parent's UTS namespace.  This will be

       different from hostname in child's UTS namespace.  */

    if (uname(&uts) == -1)

        err(EXIT_FAILURE, "uname");

    printf("uts.nodename in parent: %s\n", uts.nodename);

    if (waitpid(pid, NULL, 0) == -1)    /* Wait for child */

        err(EXIT_FAILURE, "waitpid");

    printf("child has terminated\n");

    exit(EXIT_SUCCESS);
}
```

## Véase también

`fork(2)`, `futex(2)`, `getpid(2)`, `gettid(2)`, `kcmp(2)`, `mmap(2)`, `pidfd_open(2)`, `set_thread_area(2)`, `set_tid_address(2)`, `setns(2)`, `tkill(2)`, `unshare(2)`, `wait(2)`, `capabilities(7)`, `namespaces(7)`, `pthreads(7)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->

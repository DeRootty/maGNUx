# clone(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/clone.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 1992, Drew Eckhardt <drew@cs.colorado.edu>; Copyright 2001-2019, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [GPL-1.0-or-later](licencias/GPL-1.0-or-later.txt)

Fuente exacta: `man/man2/clone.2`; SHA-256 `2940e7d867ba1f6b7d166caf9e38bc257b390920ca3c78f558c125d02a9ab1db`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 13; segmentos con conservación literal por fragmentos: 9.

## Nombre

`clone, clone3` - crear un proceso infantil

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

`Note`: glibc no proporciona envoltura para `clone3()`, necesitando el uso de `syscall(2)`.

## Descripción

Estos llamados del sistema crean un nuevo proceso ("niños"), de una manera similar a `fork(2)`.

En contraste con `fork(2)`, estas llamadas al sistema proporcionan un control más preciso sobre qué elementos de ejecución se comparten entre el proceso invocante y el proceso infantil. Por ejemplo, utilizando estas llamadas al sistema, el callador puede controlar si los dos procesos comparten el espacio de dirección virtual, la tabla de descriptores de archivos y la tabla de manipuladores de señal.Estos llamados del sistema también permiten que el nuevo proceso de niños se coloque en `namespaces(7)`.

Tenga en cuenta que en esta página manual, "proceso de escalado" normalmente corresponde a "proceso de padres". Pero vea las descripciones de `CLONE_PARENT` y `CLONE_THREAD` a continuación.

Esta página describe las siguientes interfaces:

•

: La función glibc `clone()` envolvper y la llamada al sistema subyacente en la que se basa. El texto principal describe la función del envoltorio; las diferencias para la llamada al sistema crudo se describen hacia el final de esta página.

•

: La nueva llamada al sistema `clone3()`.

En el resto de esta página, se utiliza la terminología "la llamada clon" al notar detalles que se aplican a todas estas interfaces.

### Función de envoltura `clone()`

Cuando el proceso infantil se crea con la función de envoltura `clone()`, comienza la ejecución llamando a la función señalada por el argumento `fn`. (Esto difiere de `fork(2)`, donde la ejecución continúa en el niño desde el punto de la llamada `fork(2)`.) El argumento `arg` se transmite como el argumento de la función `fn`.

Cuando la función `fn``arg`) devuelve, el proceso del niño termina. El número de teléfono devuelto por `fn` es el estado de salida para el proceso del niño. El proceso del niño también puede terminar explícitamente llamando a `_exit(3)` o después de recibir una señal fatal.

El `stack` argumentación especifica la ubicación de la pila utilizada por el proceso del niño. Dado que el proceso del niño y el proceso invocante puede compartir la memoria, no es posible que el proceso del niño se ejecute en la misma pila que el proceso invocante. El proceso invocante debe por lo tanto establecer espacio de memoria para el apilamiento del niño y pasar un puntero a este espacio para `clone()`. Las estacas crecen hacia abajo en todos los procesadores que ejecutan Linux (excepto los procesadores HP PA), por lo que `stack` usualmente apunta a la dirección más alta del espacio de memoria establecido para el pilar del niño. Tenga en cuenta que `clone()` no proporciona un medio por el cual el callador puede informar al núcleo del tamaño del área de la pila.

Los argumentos restantes a `clone()` se discuten a continuación.

### `clone3()`

La llamada al sistema `clone3()` proporciona un superconjunto de la funcionalidad de la interfaz `clone()` más antigua. También proporciona una serie de mejoras `API`, incluyendo: espacio para bits adicionales de indicadores; separación limpia en el uso de diversos argumentos; y la capacidad de especificar el tamaño de la zona de pila del niño.

Como con `fork(2)`, `clone3()` regresa tanto en el padre como en el niño. Devuelve 0 en el proceso del niño y devuelve el `PID` del niño en el padre.

El argumento `cl_args` de `clone3()` es una estructura del siguiente formulario:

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

El argumento `size` que se suministra a `clone3()` debe ser inicializado al tamaño de esta estructura. (La existencia del argumento `size` permite futuras extensiones a la estructura `clone_args`.)

La pila para el proceso del niño se especifica a través de `cl_args.stack`, que apunta al byte más bajo del área de la pila, y `cl_args.stack_size`, que especifica el tamaño de la pila en bytes. En el caso donde el `CLONE_VM` indicador (ver abajo) se especifica, una pila debe ser asignada explícitamente y especificada. De lo contrario, estos dos campos pueden ser especificados como `NULL` y 0, lo que hace que el niño use el mismo área de apilamiento que el padre (en el propio espacio de dirección virtual del niño).

Los campos restantes en el argumento `cl_args` se discuten a continuación.

### Equivalencia entre `clone()` y `clone3()` argumentos

A diferencia de la interfaz `clone()` más antigua, donde se transmiten argumentos individualmente, en la nueva interfaz `clone3()` los argumentos se empaquetan en la estructura `clone_args` mostrada anteriormente. Esta estructura permite un superconjunto de la información transmitida a través de los argumentos `clone()`.

En el cuadro siguiente se muestra la equivalencia entre los argumentos de `clone()` y los campos en el argumento `clone_args` suministrado a `clone3()`:

|  |  |  |
| --- | --- | --- |
| `clone()` | `clone3()` | Notas |
|  | `cl_args` field |
| `flags & ~0xff` | `flags` | Para la mayoría de los indicadores; detalles a continuación |
| `parent_tid` | `pidfd` | Véase `CLONE_PIDFD` |
| `child_tid` | `child_tid` | Véase `CLONE_CHILD_SETTID` |
| `parent_tid` | `parent_tid` | Véase `CLONE_PARENT_SETTID` |
| `flags & 0xff` | `exit_signal` |
| `stack` | `stack` |
| --- | `stack_size` |
| `tls` | `tls` | Véase `CLONE_SETTLS` |
| --- | `set_tid` | A continuación se presentan los detalles |
| --- | `set_tid_size` |
| --- | `cgroup` | Véase `CLONE_INTO_CGROUP` |

### La señal de terminación del niño

Cuando el proceso del niño termina, se puede enviar una señal al padre. La señal de terminación se especifica en el byte bajo de `flags` (`clone()`) o en `cl_args.exit_signal` (`clone3()`). Si esta señal se especifica como cualquier otra cosa que `SIGCHLD`, entonces el proceso padre debe especificar las opciones `__WALL` o `__WCLONE` cuando espera para el niño con `wait(2)`. Si no hay señal terminada, entonces no se especifica el proceso cero.

### El array `set_tid`

Por defecto, el núcleo elige el siguiente `PID` secuencial para el nuevo proceso en cada uno de los espacios de nombres `PID` donde está presente. Al crear un proceso con `clone3()`, el array `set_tid` (disponible desde Linux 5.5) se puede utilizar para seleccionar PIDs específicos para el proceso en algunos o todos los espacios de nombres `PID` donde está presente. Si el `PID` del proceso recién creado debe ser fijado sólo para el actual `PID` namespace o en el nuevo `PID` namespace (si `flags` contiene `CLONE_NEWPID`) el primer elemento en el array `set_tid` debe ser el `PID` deseado y `set_tid_size` necesita ser 1.

Si el `PID` del proceso recién creado debe tener un valor determinado en múltiples `PID` namespaces, entonces el array `set_tid` puede tener múltiples entradas. La primera entrada define el `PID` en el espacio de nombres más anidado `PID` y cada una de las siguientes entradas contiene el `PID` en el ancestro correspondiente `PID` namespace. El número de `PID` namespaces en los que se debe configurar un `PID` es definido por `set_tid_size` que no puede ser mayor que el número de espacios de nombres actualmente anidados `PID`.

Para crear un proceso con los siguientes PIDs en una jerarquía `PID` namespace:

|  |  |  |
| --- | --- | --- |
| `PID` NS level | Solicitada `PID` | Notas |
| 0 | 31496 | Más allá `PID` espacio de nombres |
| 1 | 42 |
| 2 | 7 | Innermost `PID` namespace |

Establecer el array para:

```
set_tid[0] = 7;
set_tid[1] = 42;
set_tid[2] = 31496;
set_tid_size = 3;
```

Si sólo los PID en los dos espacios de nombres más interiores `PID` necesitan ser especificados, establecer el array a:

```
set_tid[0] = 7;
set_tid[1] = 42;
set_tid_size = 2;
```

El `PID` en los espacios de nombres `PID` fuera de los dos espacios de nombres más íntimos `PID` es seleccionado de la misma manera que cualquier otro `PID` es seleccionado.

La función `set_tid` requiere `CAP_SYS_ADMIN` o (desde Linux 5.9) `CAP_CHECKPOINT_RESTORE` en todos los espacios de nombres de usuario del objetivo `PID` namespaces.

Los usuarios pueden elegir solamente un `PID` mayor que 1 en un espacio de nombres dado `PID` si un proceso `init` (es decir, un proceso con `PID` 1) ya existe en ese espacio de nombres. De lo contrario, la entrada `PID` para este `PID` namespace debe ser 1.

### Las indicadores máscara

Tanto `clone()` como `clone3()` permiten una máscara de bits de indicadores que modifique su comportamiento y permite al callador especificar lo que se comparte entre el proceso invocante y el proceso infantil. Esta máscara de bits —el argumento `flags` de `clone()` o el campo `cl_args.flags` pasado a `clone3()`— se denomina la máscara `flags` en el resto de esta página.

La máscara `flags` se especifica como un bitwise OR de cero o más de las constantes enumeradas a continuación. Excepto como se indica a continuación, estas indicadores están disponibles (y tienen el mismo efecto) tanto en `clone()` como en `clone3()`.

`CLONE_CHILD_CLEARTID` (desde Linux 2.5.49)

: Limpiar (cero) el ID de hilo infantil en la ubicación señalada por `child_tid` (`clone()`) o `cl_args.child_tid` (`clone3()`) en memoria infantil cuando el niño sale, y hacer un despertar en la futex a esa dirección. La dirección involucrada puede ser cambiada por la llamada al sistema `set_tid_address(2)`. Esto se utiliza por las bibliotecas de hilo.

`CLONE_CHILD_SETTID` (desde Linux 2.5.49)

: Almacene el ID de hilo infantil en la ubicación señalada por `child_tid` (`clone()`) o `cl_args.child_tid` (`clone3()`) en la memoria del niño. La operación de la tienda completa antes de que la llamada clone devuelve el control al espacio de usuario en el proceso del niño. (Nota que la operación de la tienda no haya finalizado antes de que la llamada de clones regrese en el proceso, que es relevante si el indicador `CLONE_VM` también está empleada).

`CLONE_CLEAR_SIGHAND` (desde Linux 5.5)

: Por defecto, las disposiciones de señal en el hilo de los niños son las mismas que en el padre. Si esta indicador se especifica, entonces todas las señales que se manejan en el padre (y no se fijan a `SIG_IGN`) se reasientan a sus disposiciones predeterminadas (`SIG_DFL`) en el niño.

: Especificar esta indicador junto con `CLONE_SIGHAND` es no sensible y desabrochada.

`CLONE_DETACHED` (histórica)

: Durante un tiempo (durante la serie de desarrollo Linux 2.5) hubo un indicador `CLONE_DETACHED`, que hizo que el padre no recibira una señal cuando el niño terminó. En última instancia, el efecto de esta indicador fue subsumido bajo el indicador `CLONE_THREAD` y para el momento en que se lanzó Linux 2.6.0, esta indicador no tuvo efecto. Desde Linux 2.6.2, la necesidad de dar esta indicador junto con `CLONE_THREAD` desapareció.

: Esta indicador todavía está definida, pero generalmente se ignora cuando se llama `clone()`. Sin embargo, vea la descripción de `CLONE_PIDFD` para algunas excepciones.

`CLONE_FILES` (desde Linux 2.0)

: Si `CLONE_FILES` se establece, el proceso invocante y el proceso del niño comparten la misma tabla de descriptor de archivo. Cualquier descriptor de archivo creado por el proceso invocante o por el proceso del niño también es válido en el otro proceso. De manera similar, si uno de los procesos cierra un descriptor de archivos, o cambia sus indicadores asociadas (utilizando el archivo `fcntl(2)` `F_SETFD` operación), el otro proceso también se ve afectado. Si un proceso que comparte una tabla descriptor de archivos `execve(2)`, su tabla descriptor de archivos se duplica (sin compartir).

: Si `CLONE_FILES` no está establecido, el proceso del niño hereda una copia de todos los descriptores de archivos abiertos en el proceso invocante en el momento de la llamada clon. Las operaciones posteriores que abren o cierran los descriptores de archivos, o cambian los indicadores descriptores de archivos, realizadas por el proceso invocante o el proceso del niño no afectan al otro proceso. No obstante, cabe señalar que los descriptores de archivos duplicados del niño se refieren a las mismas descripciones de archivos abiertas que los descriptores de archivo correspondientes en el proceso invocante, y por lo tanto comparten offsets de archivos y indicadores de estado de archivo (véase `open(2)`).

`CLONE_FS` (desde Linux 2.0)

: Si se establece `CLONE_FS`, el callador y el proceso infantil comparten la misma información del sistema de archivos. Esto incluye la raíz del sistema de archivos, el directorio de trabajo actual y el umask. Cualquier llamada a `chroot(2)`, `chdir(2)`, o `umask(2)` realizada por el proceso invocante o el proceso de niño también afecta al otro proceso.

: Si `CLONE_FS` no está establecido, el proceso infantil funciona en una copia de la información del sistema de archivos del proceso invocante en el momento de la llamada clon. Llama a `chroot(2)`, `chdir(2)`, o `umask(2)` realizada más tarde por uno de los procesos no afectan el otro proceso.

`CLONE_INTO_CGROUP` (desde Linux 5.7)

: Por defecto, un proceso infantil se coloca en la misma versión 2 cgroup como su padre. La indicador `CLONE_INTO_CGROUP` permite que el proceso del niño se cree en una versión diferente 2 cgroup. (Nota que `CLONE_INTO_CGROUP` tiene efecto sólo para la versión 2 cgroups.)

: Para colocar el proceso del niño en un grupo diferente, el callador especifica `CLONE_INTO_CGROUP` in in ingles `cl_args.flags` y pasa un descriptor de archivos que se refiere a una versión 2 cgroup en el `cl_args.cgroup` campo. (Este descriptor de archivos se puede obtener mediante la apertura de un directorio cgroup v2 utilizando cualquiera `O_RDONLY` o el `O_PATH` indicador.) Tenga en cuenta que todas las restricciones habituales (descritas en `cgroups(7)`) en la colocación de un proceso en una versión 2 Cgroup aplica.

: Entre los casos de uso posible para `CLONE_INTO_CGROUP` se encuentran los siguientes:

•

: El hecho de que un gestor de servicios despachara directamente nuevos servicios en grupos dedicados, eliminando el sistema de contabilidad que se produciría si el proceso de niño se creó por primera vez en el mismo grupo que el padre y luego se trasladó al grupo de destino. Además, el desperdicio del proceso de los niños directamente en un grupo de destino es significativamente más barato que el traslado del proceso de los niños al grupo de destino.

•

: La indicador `CLONE_INTO_CGROUP` también permite la creación de procesos infantiles congelados al escurrirlos en un grupo congelado. (Ver `cgroups(7)` para una descripción del controlador congelador.)

•

: Para aplicaciones en hilo (o incluso implementaciones de hilos que hacen uso de grupos para limitar los hilos individuales), es posible establecer un diseño de grupo fijo antes de desbarrar cada hilo directamente en su grupo de destino.

`CLONE_IO` (desde Linux 2.6.25)

: Si se establece `CLONE_IO`, el nuevo proceso comparte un contexto I/O con el proceso de convocatoria. Si esta indicador no está fijada, entonces (como con `fork(2)`) el nuevo proceso tiene su propio contexto I/O.

: El contexto I/O es el alcance I/O del programador de disco (es decir, lo que el programador I/O utiliza para programar modelos de la I/O del proceso). Si los procesos comparten el mismo contexto I/O, se tratan como uno por el programador I/O. Como consecuencia, se obtienen para compartir tiempo de disco. Para algunos programadores I/O, si dos procesos comparten un contexto I/O permitido, se acceden a su disco. Si varios hilos están haciendo I/O en nombre del mismo proceso (`aio_read(3)`, por ejemplo), deben emplear `CLONE_IO` para mejorar el rendimiento de I/O.

: Si el núcleo no está configurado con la opción `CONFIG_BLOCK`, esta indicador es un no-op.

`CLONE_NEWCGROUP` (desde Linux 4.6)

: Crea el proceso en un nuevo espacio de nombres de grupo. Si esta indicador no está fijada, entonces (como con `fork(2)`) el proceso se crea en los mismos espacios de nombres de grupo que el proceso invocante.

: Para más información sobre los espacios de nombres de grupos, consulte `cgroup_namespaces(7)`.

: Sólo un proceso privilegiado (`CAP_SYS_ADMIN`) puede emplear `CLONE_NEWCGROUP`.

`CLONE_NEWIPC` (desde Linux 2.6.19)

: Si se establece `CLONE_NEWIPC`, entonces crear el proceso en un nuevo `IPC` namespace. Si esta indicador no está fijada, entonces (como con `fork(2)`), el proceso se crea en el mismo `IPC` namespace como el proceso invocante.

: Para más información sobre `IPC` namespaces, consulte `ipc_namespaces(7)`.

: Sólo un proceso privilegiado (`CAP_SYS_ADMIN`) puede emplear `CLONE_NEWIPC`. Esta indicador no puede ser especificada junto con `CLONE_SYSVSEM`.

`CLONE_NEWNET` (desde Linux 2.6.24)

: (La implementación de esta indicador fue completada solamente por Linux 2.6.29.)

: Si `CLONE_NEWNET` está establecido, entonces crear el proceso en un nuevo espacio de nombres de red. Si esta indicador no está fijada, entonces (como con `fork(2)`) el proceso se crea en el mismo espacio de nombres de red como el proceso invocante.

: Para más información sobre los espacios de red, consulte `network_namespaces(7)`.

: Sólo un proceso privilegiado (`CAP_SYS_ADMIN`) puede emplear `CLONE_NEWNET`.

`CLONE_NEWNS` (desde Linux 2.4.19)

: Si se establece `CLONE_NEWNS`, el niño clonado se inicia en un nuevo espacio de nombres de montaje, inicializado con una copia del espacio de nombres del padre. Si `CLONE_NEWNS` no está establecido, el niño vive en el mismo espacio de nombres de montaje que el padre.

: Para más información sobre los espacios de montaje, consulte `namespaces(7)` y `mount_namespaces(7)`.

: Sólo un proceso privilegiado (`CAP_SYS_ADMIN`) puede emplear `CLONE_NEWNS`. No se permite especificar tanto `CLONE_NEWNS` como `CLONE_FS` en la misma llamada de clon.

`CLONE_NEWPID` (desde Linux 2.6.24)

: Si se establece `CLONE_NEWPID`, entonces crear el proceso en un nuevo `PID` namespace. Si esta indicador no está fijada, entonces (como con `fork(2)`) el proceso se crea en el mismo `PID` namespace como el proceso invocante.

: Para más información sobre `PID` namespaces, consulte `namespaces(7)` y `pid_namespaces(7)`.

: Sólo un proceso privilegiado (`CAP_SYS_ADMIN`) puede emplear `CLONE_NEWPID`. Esta indicador no puede ser especificada junto con `CLONE_THREAD`.

`CLONE_NEWUSER`

: (Esta indicador se convirtió en significativa para `clone()` en Linux 2.6.23, la corriente `clone()` semantics se fusionó en Linux 3.5, y las piezas finales para hacer los espacios de usuario completamente utilizables fueron fusionadas en Linux 3.8.)

: Si se establece `CLONE_NEWUSER`, entonces crear el proceso en un nuevo espacio de nombres de usuario. Si esta indicador no está fijada, entonces (como con `fork(2)`) el proceso se crea en el mismo espacio de nombres de usuario como el proceso invocante.

: Para más información sobre los espacios de nombres de usuario, consulte `namespaces(7)` y `user_namespaces(7)`.

: Antes de Linux 3.8, el uso de `CLONE_NEWUSER` requiere que el callador tenga tres capacidades: `CAP_SYS_ADMIN`, `CAP_SETUID`, y `CAP_SETGID`. Empezando con Linux 3.8, no se necesitan privilegios para crear un espacio de nombres de usuario.

: Esta indicador no puede especificarse en conjunto con `CLONE_THREAD` o `CLONE_PARENT`. Por razones de seguridad, `CLONE_NEWUSER` no puede ser especificado en conjunto con `CLONE_FS`.

`CLONE_NEWUTS` (desde Linux 2.6.19)

: Si se establece `CLONE_NEWUTS`, entonces crear el proceso en un nuevo `UTS` namespace, cuyos identificadores se inicializan duplicando los identificadores del `UTS` namespace del proceso invocante. Si esta indicador no está fijada, entonces (como con `fork(2)`) el proceso se crea en el mismo `UTS` namespace como el proceso invocante.

: Para más información sobre `UTS` namespaces, consulte `uts_namespaces(7)`.

: Sólo un proceso privilegiado (`CAP_SYS_ADMIN`) puede emplear `CLONE_NEWUTS`.

`CLONE_PARENT` (desde Linux 2.3.12)

: Si se establece `CLONE_PARENT`, el padre del nuevo niño (como lo devuelve `getppid(2)`) será el mismo que el del proceso invocante.

: Si `CLONE_PARENT` no está establecido, entonces (como con `fork(2)`) el padre del niño es el proceso invocante.

: Tenga en cuenta que es el proceso padre, tal como lo devuelve `getppid(2)`, que se indica cuando el niño termina, de modo que si se establece `CLONE_PARENT`, entonces se señale al padre del proceso invocante, en lugar del proceso invocante en sí mismo.

: La indicador `CLONE_PARENT` no puede ser utilizada en llamadas clonadas por el proceso global de entrada (`PID` 1 en el espacio inicial `PID` namespace) y procesos de entrada en otros `PID` namespaces. Esta restricción impide la creación de árboles de proceso multirraídos, así como la creación de zombies no reabsibles en el espacio inicial `PID` namespace.

`CLONE_PARENT_SETTID` (desde Linux 2.5.49)

: Almacene el ID de hilo infantil en la ubicación señalada por `parent_tid` (`clone()`) o `cl_args.parent_tid` (`clone3()`) en la memoria del padre. (En Linux 2.5.32-2.5.48 había un indicador `CLONE_SETTID` que hizo esto.) La operación de la tienda completa antes de que la llamada clone devuelve el control al espacio de usuario.

`CLONE_PID` (Linux 2.0 a Linux 2.5.15)

: Si `CLONE_PID` está establecido, el proceso infantil se crea con el mismo proceso ID que el proceso invocante. Esto es bueno para hackear el sistema, pero de otra manera no mucho uso. Desde Linux 2.3.21 en adelante, esta indicador podría ser especificada sólo por el proceso de arranque del sistema (`PID` 0). La indicador desapareció completamente de las fuentes del kernel en Linux 2.5.16. Posteriormente, el kernel ignoraba este bit si se especificaba en el `flags`. Mucho más tarde, el mismo bit fue reciclado para su uso como el indicador `CLONE_PIDFD`.

`CLONE_PIDFD` (desde Linux 5.2)

: Si se especifica esta indicador, se asigna un descriptor de archivo `PID` que se refiere al proceso del niño y se coloca en una ubicación especificada en la memoria del padre. La indicador de cierre-on-exec se establece en este nuevo descriptor de archivo. `PID` descriptores de archivos se pueden utilizar para los propósitos descritos en `pidfd_open(2)`.

•

: Al utilizar `clone3()`, el descriptor de archivos `PID` se coloca en la ubicación señalada por `cl_args.pidfd`.

•

: Al utilizar `clone()`, el descriptor de archivos `PID` se coloca en la ubicación señalada por `parent_tid`. Como el argumento `parent_tid` se utiliza para devolver el descriptor de archivos `PID`, `CLONE_PIDFD` no se puede utilizar con `CLONE_PARENT_SETTID` al llamar `clone()`.

: Si `CLONE_PIDFD` se especifica junto con `CLONE_THREAD`, el descriptor de archivos obtenido `PID` se refiere a un hilo específico, en lugar de un líder de grupo de hilos si `CLONE_THREAD` no se especifica. Esta función está disponible desde Linux 6.9.

: Si el indicador obsoleta `CLONE_DETACHED` se especifica junto a `CLONE_PIDFD` cuando se llama `clone()`, se devuelve un error. Un error también resulta si `CLONE_DETACHED` se especifica al llamar `clone3()`. Este comportamiento de error garantiza que la parte correspondiente a `CLONE_DETACHED` se puede reutilizar para más funciones descriptor de archivos `PID` en el futuro.

`CLONE_PTRACE` (desde Linux 2.2)

: Si se especifica `CLONE_PTRACE`, y se está rastreando el proceso invocante, entonces rastrea al niño también (ver `ptrace(2)`).

`CLONE_SETTLS` (desde Linux 2.5.32)

: El descriptor `TLS` (Tread Local Storage) se establece a `tls`.

: La interpretación de `tls` y el efecto resultante es dependiente de la arquitectura. En x86, `tls` se interpreta como un *estructura `user_desc` \(ver `set_thread_area(2)`). En x86-64 es el nuevo valor que se establecerá para el registro base de %fs (ver elARCH`_SET_FS`** argumento a `arch_prctl(2)`). En arquitecturas con un registro dedicado `TLS`, es el nuevo valor de ese registro.

: El uso de esta indicador requiere conocimientos detallados y generalmente no debe utilizarse excepto en las bibliotecas que implementan el hilodo.

`CLONE_SIGHAND` (desde Linux 2.0)

: Si se establece `CLONE_SIGHAND`, el proceso invocante y el proceso infantil comparten la misma tabla de manipuladores de señal. Si el proceso invocante o el proceso infantil llama a `sigaction(2)` para cambiar el comportamiento asociado con una señal, el comportamiento también se cambia en el otro proceso. Sin embargo, el proceso invocante y los procesos infantiles todavía tienen máscaras de señal y conjuntos de señales pendientes. Así, uno de ellos puede bloquear o desbloquear señales usando `sigprocmask(2)` sin afectar el otro proceso.

: Si `CLONE_SIGHAND` no está establecido, el proceso del niño hereda una copia de los manipuladores de señal del proceso invocante en el momento de la llamada clon. Llama a `sigaction(2)` realizada más tarde por uno de los procesos no tienen efecto en el otro proceso.

: Desde Linux 2.6.0, la máscara `flags` también debe incluir `CLONE_VM` si se especifica `CLONE_SIGHAND`.

`CLONE_STOPPED` (desde Linux 2.6.0)

: Si se establece `CLONE_STOPPED`, el niño se detiene inicialmente (como si se le envió una señal `SIGSTOP`), y debe ser reanudado enviando una señal `SIGCONT`.

: Esta indicador fue `deprecated` desde Linux 2.6.25 hacia adelante, y fue `removed` en conjunto en Linux 2.6.38. Desde entonces, el núcleo ignora silenciosamente sin error. Empezando con Linux 4.6, el mismo bit fue reutilizado para el indicador `CLONE_NEWCGROUP`.

`CLONE_SYSVSEM` (desde Linux 2.5.10)

: Si `CLONE_SYSVSEM` se establece, entonces el niño y el proceso invocante comparten una sola lista de ajuste de semaforo del sistema V (`semadj`) valores (ver `semop(2)`). En este caso, la lista compartida se acumula `semadj` valores en todos los procesos que comparten la lista, y los ajustes semaforos se realizan sólo cuando el último proceso que comparte la lista termina (o deja de compartir la lista usando la lista) `unshare(2)`). Si esta indicador no está fijada, entonces el niño tiene una `semadj` lista que está inicialmente vacía.

`CLONE_THREAD` (desde Linux 2.4.0)

: Si se establece `CLONE_THREAD`, el niño se coloca en el mismo grupo de hilos que el proceso invocante. Para hacer el resto de la discusión de `CLONE_THREAD` más legible, el término "tele" se utiliza para referirse a los procesos dentro de un grupo de hilos.

: Los grupos de thread fueron una característica agregada en Linux 2.4 para apoyar la noción `POSIX` de hilos de un conjunto de hilos que comparten un solo `PID`. Internamente, este compartido `PID` es el llamado identificador de grupo de hilos (`TGID`) para el grupo de hilos. Desde Linux 2.4, llama a `getpid(2)` devolver el `TGID` del callador.

: Los hilos dentro de un grupo pueden distinguirse por sus IDs de hilo únicas (`TID`). Un nuevo hilo `TID` está disponible como resultado de la función devuelto al callador, y un hilo puede obtener su propio `TID` utilizando `gettid(2)`.

: Cuando se hace una llamada de clonación sin especificar `CLONE_THREAD`, el hilo resultante se coloca en un nuevo grupo de hilos cuyo `TGID` es el mismo que el hilo `TID`. Este hilo es el `leader` del nuevo grupo de hilos.

: Un nuevo hilo creado con `CLONE_THREAD` tiene el mismo proceso padre que el proceso que hizo la llamada clon (es decir, como `CLONE_PARENT`Así que eso llama `getppid(2)` devolver el mismo valor para todos los hilos en un grupo de hilos. `CLONE_THREAD` el hilo termina, el hilo que lo creó no es enviado un `SIGCHLD` (o otra señal de terminación); ni puede obtenerse el estado de tal hilo utilizando `wait(2)`. (Se dice que el hilo es `detached`.)

: Después de que todos los hilos en un grupo de hilos terminen el proceso padre del grupo de hilos se envía una señal `SIGCHLD` (o otra terminación).

: Si alguno de los hilos en un grupo de hilos realiza un `execve(2)`, entonces todos los hilos que no sean el líder del grupo de hilos se terminan, y el nuevo programa se ejecuta en el líder del grupo de hilos.

: Si uno de los hilos en un grupo de hilos crea un niño usando `fork(2)`, entonces cualquier hilo en el grupo puede `wait(2)` para ese niño.

: Desde Linux 2.5.35, la máscara `flags` también debe incluir `CLONE_SIGHAND` si se especifica `CLONE_THREAD` (y notar que, ya que Linux 2.6.0, `CLONE_SIGHAND` también requiere `CLONE_VM` ser incluido).

: Las disposiciones y acciones de la señal son a nivel de proceso: si una señal sin manipular se entrega a un hilo, entonces afectará (terminar, detener, continuar, ser ignorado en) todos los miembros del grupo de hilos.

: Cada hilo tiene su propia máscara de señal, según lo establecido por `sigprocmask(2)`.

: Una señal puede ser dirigida por procesos o redirigida por hilos. Una señal dirigida por procesos es dirigida a un grupo de hilos (es decir, a `TGID`), y se entrega a un hilo seleccionado arbitrariamente de entre aquellos que no están bloqueando la señal. Una señal puede ser dirigida por procesos porque fue generada por el núcleo por razones distintas a una excepción hardware, o porque fue enviada utilizando `kill(2)` o `sigqueue(3)`. Una señal puede ser el hilo dirigido porque fue enviado usando `tgkill(2)` o `pthread_sigqueue(3)`, o porque el hilo ejecutó una instrucción de lenguaje de máquina que provocó una excepción de hardware (por ejemplo, acceso de memoria inválido que activa `SIGSEGV` o una excepción de punto flotante que activa `SIGFPE`).

: Una llamada a `sigpending(2)` devuelve un conjunto de señal que es la unión de las señales de proceso pendientes y las señales que están pendientes para el hilo invocante.

: Si una señal dirigida por el proceso se envía a un grupo de hilos, y el grupo de hilos ha instalado un manipulador para la señal, entonces el manipulador se invoca en exactamente uno, miembro seleccionado arbitrariamente del grupo de hilos que no ha bloqueado la señal. Si varios hilos en un grupo están esperando aceptar la misma señal utilizando `sigwaitinfo(2)`, el kernel seleccionará arbitrariamente uno de estos hilos para recibir la señal.

`CLONE_UNTRACED` (desde Linux 2.5.46)

: Si se especifica `CLONE_UNTRACED`, entonces un proceso de localización no puede obligar a `CLONE_PTRACE` en este proceso infantil.

`CLONE_VFORK` (desde Linux 2.2)

: Si se establece `CLONE_VFORK`, la ejecución del proceso de convocatoria se suspende hasta que el niño ponga sus recursos de memoria virtual mediante una llamada a `execve(2)` o `_exit(3)` (como con `vfork(2)`).

: Si `CLONE_VFORK` no está establecido, entonces tanto el proceso invocante como el niño son programables después de la llamada, y una solicitud no debe depender de la ejecución que ocurra en ningún orden particular.

`CLONE_VM` (desde Linux 2.0)

: Si se establece `CLONE_VM`, el proceso invocante y el proceso infantil se ejecutan en el mismo espacio de memoria. En particular, los escritos de memoria realizados por el proceso invocante o por el proceso infantil también son visibles en el otro proceso. Además, cualquier mapeo de memoria o desenmascaramiento realizado con `mmap(2)` o `munmap(2)` por el niño o el proceso invocante también afecta al otro proceso.

: Si `CLONE_VM` no está establecido, el proceso infantil se ejecuta en una copia separada del espacio de memoria del proceso invocante en el momento de la llamada clon. La memoria escribe o registra mapas de archivos/reuniones realizados por uno de los procesos no afectan al otro, como con `fork(2)`.

: Si se especifica el indicador `CLONE_VM` y no se especifica el indicador `CLONE_VFORK`, entonces cualquier pila de señal alternativa que fue establecida por `sigaltstack(2)` se despeja en el proceso del niño.

## Valor de retorno

En caso de éxito, la identificación de hilo del proceso infantil se devuelve en el hilo de ejecución del callador. Al fallar, -1 es devuelto en el contexto del callador, no se crea ningún proceso infantil, y `errno` se establece para indicar el error.

## Errores

`E2BIG` (`clone3()` only)

: El núcleo no soporta alguna funcionalidad solicitada en esta llamada `clone3()`: El argumento de tamaño es mayor que lo que soporta el núcleo, y hay valores no cero en la estructura después del tamaño soportado por el núcleo.

`E2BIG` (`clone3()` only)

: El argumento de tamaño es mayor que el tamaño de la página.

`EACCES` (`clone3()` only)

: `CLONE_INTO_CGROUP` se especificó en `cl_args.flags`, pero las restricciones (descritas en `cgroups(7)`) sobre la colocación del proceso infantil en la versión 2 cgroup a que se refiere `cl_args.cgroup` no se cumplen.

`EAGAIN`

: Demasiados procesos ya se están ejecutando; ver `fork(2)`.

`EBUSY` (`clone3()` only)

: `CLONE_INTO_CGROUP` se especificó en `cl_args.flags`, pero el descriptor de fichero especificado en `cl_args.cgroup` se refiere a una versión 2 cgroup en la que se habilita un controlador de dominio.

`EEXIST` (`clone3()` only)

: Uno (o más) de los PIDs especificados en `set_tid` ya existe en el correspondiente `PID` namespace.

`EINVAL`

: Tanto `CLONE_SIGHAND` como `CLONE_CLEAR_SIGHAND` fueron especificados en la máscara `flags`.

`EINVAL`

: `CLONE_SIGHAND` fue especificado en la máscara `flags`, pero `CLONE_VM` no fue. (Desde Linux 2.6.0.)

`EINVAL`

: `CLONE_THREAD` fue especificado en la máscara `flags`, pero `CLONE_SIGHAND` no fue. (Desde Linux 2.5.35.)

`EINVAL`

: `CLONE_THREAD` fue especificado en la máscara `flags`, pero el proceso actual previamente llamado `unshare(2)` con el indicador `CLONE_NEWPID` o utilizado `setns(2)` para reasociarse con un espacio de nombres `PID`.

`EINVAL`

: Tanto `CLONE_FS` como `CLONE_NEWNS` fueron especificados en la máscara `flags`.

`EINVAL` (desde Linux 3.9)

: Tanto `CLONE_NEWUSER` como `CLONE_FS` fueron especificados en la máscara `flags`.

`EINVAL`

: Tanto `CLONE_NEWIPC` como `CLONE_SYSVSEM` fueron especificados en la máscara `flags`.

`EINVAL`

: `CLONE_NEWPID` y uno (o ambos) de `CLONE_THREAD` o `CLONE_PARENT` fueron especificados en la máscara `flags`.

`EINVAL`

: `CLONE_NEWUSER` y `CLONE_THREAD` fueron especificados en la máscara `flags`.

`EINVAL` (desde Linux 2.6.32)

: `CLONE_PARENT` fue especificado, y el callador es un proceso de entrada.

`EINVAL`

: Regresado por la función glibc `clone()` wrapper cuando `fn` o `stack` se especifica como `NULL`.

`EINVAL`

: `CLONE_NEWIPC` se especificó en la máscara `flags`, pero el núcleo no fue configurado con las opciones `CONFIG_SYSVIPC` y `CONFIG_IPC_NS`.

`EINVAL`

: `CLONE_NEWNET` se especificó en la máscara `flags`, pero el núcleo no fue configurado con la opción `CONFIG_NET_NS`.

`EINVAL`

: `CLONE_NEWPID` se especificó en la máscara `flags`, pero el núcleo no fue configurado con la opción `CONFIG_PID_NS`.

`EINVAL`

: `CLONE_NEWUSER` se especificó en la máscara `flags`, pero el núcleo no fue configurado con la opción `CONFIG_USER_NS`.

`EINVAL`

: `CLONE_NEWUTS` se especificó en la máscara `flags`, pero el núcleo no fue configurado con la opción `CONFIG_UTS_NS`.

`EINVAL`

: `stack` no está alineado a un límite adecuado para esta arquitectura. Por ejemplo, en aarch64, `stack` debe ser un múltiplo de 16.

`EINVAL` (`clone3()` only)

: `CLONE_DETACHED` fue especificado en la máscara `flags`.

`EINVAL` (`clone()` only)

: `CLONE_PIDFD` fue especificado junto con `CLONE_DETACHED` en la máscara `flags`.

`EINVAL` (antes Linux 6.9)

: `CLONE_PIDFD` fue especificado junto con `CLONE_THREAD` en la máscara `flags`.

`EINVAL` (`clone()` only)

: `CLONE_PIDFD` fue especificado junto con `CLONE_PARENT_SETTID` en la máscara `flags`.

`EINVAL` (`clone3()` only)

: `set_tid_size` es mayor que el número de espacios de nombres anidados `PID`.

`EINVAL` (`clone3()` only)

: Uno de los PID especificados en `set_tid` era un inválido.

`EINVAL` (`clone3()` only)

: `CLONE_THREAD` o `CLONE_PARENT` se especificó en la máscara `flags`, pero se especificó una señal en `exit_signal`.

`EINVAL` (AArch64 solamente, Linux 4.6 y anterior)

: `stack` no se alineaba a un límite 128-bit.

`ENOMEM`

: No puede asignar suficiente memoria para asignar una estructura de tarea para el niño, o para copiar aquellas partes del contexto del callador que necesitan ser copiadas.

`ENOSPC` (desde Linux 3.7)

: `CLONE_NEWPID` se especificó en la máscara `flags`, pero el límite en la profundidad de anidación de `PID` namespaces habría sido excedido; véase `pid_namespaces(7)`.

`ENOSPC` (desde Linux 4.9; de antemano `EUSERS`)

: `CLONE_NEWUSER` se especificó en el `flags` Máscara, y la llamada causaría que el límite en el número de espacios de nombres de usuario anidados fuera superado. `user_namespaces(7)`.

: Desde Linux 3.11 a Linux 4.8, el error diagnosticado en este caso fue `EUSERS`.

`ENOSPC` (desde Linux 4.9)

: Uno de los valores en la máscara `flags` especifica la creación de un nuevo espacio de nombres de usuario, pero hacerlo habría causado que se excediera el límite definido por el archivo correspondiente en `/proc/sys/user`. Para más detalles, véase `namespaces(7)`.

`EOPNOTSUPP` (`clone3()` only)

: `CLONE_INTO_CGROUP` fue especificado en `cl_args.flags`, pero el descriptor de fichero especificado en `cl_args.cgroup` se refiere a una versión 2 cgroup que está en el estado de dominio inválido.

`EPERM`

: `CLONE_NEWCGROUP`, `CLONE_NEWIPC`, `CLONE_NEWNET`, `CLONE_NEWNS`, `CLONE_NEWPID`, o `CLONE_NEWUTS` fue especificado por un proceso no privilegiado (proceso sin `CAP_SYS_ADMIN`).

`EPERM`

: `CLONE_PID` fue especificado por un proceso que no sea el proceso 0. (Este error se produce sólo en Linux 2.5.15 y antes.)

`EPERM`

: `CLONE_NEWUSER` se especificó en la máscara `flags`, pero ya sea el ID de usuario eficaz o el ID de grupo efectivo del callador no tiene una asignación en el espacio de nombres de los padres (ver `user_namespaces(7)`).

`EPERM` (desde Linux 3.9)

: `CLONE_NEWUSER` fue especificado en la máscara `flags` y el callador está en un entorno chroot (es decir, el directorio raíz del callador no coincide con el directorio raíz del espacio de nombres de montaje en el que reside).

`EPERM` (`clone3()` only)

: `set_tid_size` era mayor que cero, y el callador carece de la capacidad `CAP_SYS_ADMIN` en uno o más de los espacios de nombres de usuario que poseen los correspondientes `PID` namespaces.

`ERESTARTNOINTR` (desde Linux 2.6.17)

: La llamada al sistema fue interrumpida por una señal y se reiniciará. (Esto sólo se puede ver durante un rastro.)

`EUSERS` (Linux 3.11 a Linux 4.8)

: `CLONE_NEWUSER` se especificó en la máscara `flags`, y el límite en el número de espacios de nombres de usuario anidados sería superado. Vea la discusión del error `ENOSPC` arriba.

## Versiones

La función glibc `clone()` wrapper hace algunos cambios en la memoria apuntada por `stack` (cambios necesarios para configurar la pila correctamente para el niño) `before` invocando la llamada al sistema `clone()`. Así, en los casos en que `clone()` se utiliza para crear niños recursivamente, no use el búfer empleado para la pila de los padres como la pila del niño.

En i386, `clone()` no debe ser llamado a través de vsyscall, sino directamente a través de `int $0x80`.

### Diferencias de biblioteca/canal C

La llamada al sistema `clone()` cruda corresponde más de cerca a `fork(2)` en que la ejecución en el niño continúa desde el punto de la llamada. Como tal, se omiten los argumentos `fn` y `arg` de la función de envoltura `clone()`.

En contraste con el envoltorio glibc, el crudo `clone()` sistema llamada acepta `NULL` como un `stack` argumentación (y `clone3()` de la misma manera `cl_args.stack` para ser `NULL`). En este caso, el niño utiliza un duplicado de la pila del padre. (Semántica de copia-en-escritura asegura que el niño obtiene copias separadas de las páginas de la pila cuando cualquiera de los procesos modifica la pila.) En este caso, para una correcta operación, el niño obtiene copias separadas de las páginas de la pila. `CLONE_VM` no debe especificarse la opción. (Si el niño `shares` la memoria del padre debido al uso de el indicador `CLONE_VM`, entonces no se produce una duplicación de copia a escritura y es probable que el caos resulte.)

El orden de los argumentos también difiere en la llamada de la sistema crudo, y hay variaciones en los argumentos a través de las arquitecturas, como se detalla en los párrafos siguientes.

La interfaz de llamada de sistema crudo en x86-64 y algunas otras arquitecturas (incluyendo sh, tile y alpha) es:

```
long clone(unsigned long flags, void *stack,
           int *parent_tid, int *child_tid,
           unsigned long tls);
```

En x86-32, y varias otras arquitecturas comunes (incluyendo la puntuación, `ARM`, `ARM` 64, PA-`RISC`, arc, Power PC, xtensa y `MIPS`), se revierte el orden de los dos últimos argumentos:

```
long clone(unsigned long flags, void *stack,
          int *parent_tid, unsigned long tls,
          int *child_tid);
```

En las arquitecturas nítidas y s390, se revierte el orden de los dos primeros argumentos:

```
long clone(void *stack, unsigned long flags,
           int *parent_tid, int *child_tid,
           unsigned long tls);
```

En la arquitectura de microblaze se suministra un argumento adicional:

```
long clone(unsigned long flags, void *stack,
           int stack_size,         /* Size of stack */
           int *parent_tid, int *child_tid,
           unsigned long tls);
```

### negro, m68k, y sparc

Las convenciones de argumentación sobre la aleta negra, m68k y sparc son diferentes de las descripciones anteriores. Para más detalles, consulte la fuente del núcleo (y glibc).

## Estándares

Linux.

## Historia

`clone3()`

: Linux 5.3.

### Linux 2.4 y antes

En la serie Linux 2.4.x, `CLONE_THREAD` generalmente no hace que el padre del nuevo hilo sea el mismo que el padre del proceso invocante. Sin embargo, desde Linux 2.4.7 a Linux 2.4.18 el indicador `CLONE_THREAD` implicó el indicador `CLONE_PARENT` (como en Linux 2.6.0 y más tarde).

En Linux 2.4 y antes, `clone()` no toma argumentos `parent_tid`, `tls`, y `child_tid`.

### ia64

En ia64 se utilizó una interfaz diferente: `__clone2(2)`.

## Notas

Un uso de estas llamadas al sistema es implementar los hilos: múltiples flujos de control en un programa que se ejecutan simultáneamente en un espacio de dirección compartido.

La llamada al sistema `kcmp(2)` puede utilizarse para comprobar si dos procesos comparten varios recursos como una tabla descriptor de archivos, las operaciones de deshacer de semaforo del sistema V o un espacio virtual de dirección.

Los manipuladores registrados usando `pthread_atfork(3)` no se ejecutan durante una llamada de clonación.

## Fallos

`GNU` C versiones de la biblioteca 2.3.4 hasta e incluyendo 2.24 contenía una función de envoltura para `getpid(2)` que realizaba caché de PIDs. Este caché dependía del soporte en el envoltorio glibc para `clone()`, pero las limitaciones en la implementación significaban que el caché no estaba actualizado en algunas circunstancias. En particular, si se entrega una señal al niño inmediatamente después de la llamada `clone()`, entonces una llamada a `getpid(2)` en un manejador para la señal podría devolver el `PID` del proceso invocante ("el padre"), si el envoltorio clonado no hubiera tenido aún la oportunidad de actualizar el caché `PID` en el niño. (Esta discusión ignora el caso en que se creó el niño usando `CLONE_THREAD`, cuando `getpid(2)` debe devolver el mismo valor en el niño y en el proceso que se llama `clone()`, ya que el callador y el niño están en el mismo grupo de hilos. El problema de estalla-cache también no ocurre si el argumento `flags` incluye `CLONE_VM`.) Para obtener la verdad, a veces fue necesario usar código como el siguiente:

```
#include <syscall.h>
pid_t mypid;
mypid = syscall(SYS_getpid);
```

Debido al problema de estalla-cache, así como otros problemas observados en `getpid(2)`, la función de caché `PID` fue eliminada en glibc 2.25.

## Ejemplos

El siguiente programa demuestra el uso de `clone()` crear un proceso infantil que se ejecute en un proceso separado `UTS` espacio de nombres. El niño cambia el nombre de host en su `UTS` namespace. Tanto el padre como el niño luego muestran el nombre de host del sistema, haciendo posible ver que el nombre de host difiere en el `UTS` por ejemplo del uso de este programa, vea `setns(2)`.

Dentro del programa de muestra, asignamos la memoria que se utilizará para la pila del niño utilizando `mmap(2)` en lugar de `malloc(3)` por las siguientes razones:

•

: `mmap(2)` asigna un bloque de memoria que comienza en un límite de página y es un múltiplo del tamaño de la página. Esto es útil si queremos establecer una página de guardia (una página con protección `PROT_NONE`) al final de la pila utilizando `mprotect(2)`.

•

: Podemos especificar el indicador `MAP_STACK` para solicitar una asignación que sea adecuada para una pila. Por el momento, esta indicador es una no-op en Linux, pero existe y tiene efecto en algunos otros sistemas, por lo que debemos incluirla para portabilidad.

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

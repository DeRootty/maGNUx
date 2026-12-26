# userfaultfd(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/userfaultfd.2) · [Fuentes](../fuentes-man-pages.md)

**Cotejo directo completo por asistente, 22-12-2026 (CD-20261222-117). Revisión semántica humana pendiente.** Traducción inicial automática del 17-12-2026; cotejada y rectificada frente al original roff, conservando los bloques literales. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original. [Registro del cotejo](auditoria-semantica/cotejo-directo-117.md).

Autoría: Copyright 2016, International Business Machines Corp.; Copyright 2017, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/userfaultfd.2`; SHA-256 `b11b11e570081a69077914e51e8d9bc1c7fa50c30a2883d2a38539c0738203a1`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 12; segmentos con conservación literal por fragmentos: 5.

> **Nota editorial de alcance:** la fuente atribuye las funcionalidades RWP a Linux 7.2. Se conservan por fidelidad al original, sin atribuirlas a Linux 6.18.66. Los nombres de campos y constantes que presentan discrepancias en la fuente se señalan en el registro del cotejo; no se modifican los bloques originales.

## Nombre

`userfaultfd` — crea un descriptor de archivo para gestionar fallos de página en el espacio de usuario

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <fcntl.h>             /* Definition of O_* constants */
#include <sys/syscall.h>       /* Definition of SYS_* constants */
#include <linux/userfaultfd.h> /* Definition of UFFD_* constants */
#include <unistd.h>
```

```
int syscall(SYS_userfaultfd, int flags);
```

*Nota:* glibc no proporciona una función envolvente para `userfaultfd()`, por lo que es necesario utilizar `syscall(2)`.

## Descripción

`userfaultfd()` crea un nuevo objeto userfaultfd que puede utilizarse para delegar la gestión de fallos de página a una aplicación del espacio de usuario y devuelve un descriptor de archivo que hace referencia al nuevo objeto. El nuevo objeto userfaultfd se configura mediante `ioctl(2)`.

Una vez configurado el objeto userfaultfd, la aplicación puede utilizar `read(2)` para recibir notificaciones de userfaultfd. Las lecturas de userfaultfd pueden ser bloqueantes o no bloqueantes, según el valor de `flags` empleado al crear el userfaultfd o según las llamadas posteriores a `fcntl(2)`.

Los siguientes valores pueden combinarse mediante una operación OR bit a bit en `flags` para modificar el comportamiento de `userfaultfd()`:

`O_CLOEXEC`

: Habilita el indicador de cierre al ejecutar un nuevo programa (close-on-exec) para el nuevo descriptor de archivo userfaultfd. Véase la descripción del indicador `O_CLOEXEC` en `open(2)`.

`O_NONBLOCK`

: Habilita el funcionamiento no bloqueante del objeto userfaultfd. Véase la descripción del indicador `O_NONBLOCK` en `open(2)`.

`UFFD_USER_MODE_ONLY`

: Es un indicador específico de userfaultfd que se introdujo en Linux 5.11. Cuando se establece, el objeto userfaultfd solo puede gestionar fallos de página originados en el espacio de usuario en las regiones registradas. Cuando se desencadena un fallo originado en el núcleo en un rango registrado con este userfaultfd, se entrega una señal `SIGBUS`.

Cuando se cierra el último descriptor de archivo que hace referencia a un objeto userfaultfd, se anula el registro de todos los rangos de memoria registrados con el objeto y se descartan los eventos no leídos.

Userfaultfd admite varios modos de registro:

`UFFDIO_REGISTER_MODE_MISSING` (desde Linux 4.10)

: Al registrar con el modo `UFFDIO_REGISTER_MODE_MISSING`, el espacio de usuario recibe una notificación de fallo de página cuando se accede a una página ausente. Se detiene la ejecución del hilo que ha provocado el fallo hasta que este se resuelva desde el espacio de usuario mediante una operación ioctl `UFFDIO_COPY` o `UFFDIO_ZEROPAGE`.

`UFFDIO_REGISTER_MODE_MINOR` (desde Linux 5.13)

: Al registrar con el modo `UFFDIO_REGISTER_MODE_MINOR`, el espacio de usuario recibe una notificación de fallo de página cuando se produce un fallo menor, es decir, cuando existe una página de respaldo en la caché de páginas, pero aún no existen las entradas de la tabla de páginas. Se detiene la ejecución del hilo que ha provocado el fallo hasta que este se resuelva desde el espacio de usuario mediante una operación ioctl `UFFDIO_CONTINUE`.

`UFFDIO_REGISTER_MODE_WP` (desde Linux 5.7)

: Al registrar con el modo `UFFDIO_REGISTER_MODE_WP`, el espacio de usuario recibe una notificación de fallo de página cuando se escribe en una página protegida contra escritura. Se detiene la ejecución del hilo que ha provocado el fallo hasta que el espacio de usuario retire la protección contra escritura de la página mediante una operación ioctl `UFFDIO_WRITEPROTECT`.

`UFFDIO_REGISTER_MODE_RWP` (desde Linux 7.2)

: Al registrar con el modo `UFFDIO_REGISTER_MODE_RWP`, el espacio de usuario recibe una notificación de fallo de página ante cualquier acceso —lectura o escritura— a una página presente dentro del rango. De manera predeterminada, se detiene la ejecución del hilo que ha provocado el fallo hasta que el espacio de usuario retire la protección mediante una operación ioctl `UFFDIO_RWPROTECT`; si se negoció `UFFD_FEATURE_RWP_ASYNC`, el núcleo restablece el acceso en el lugar y el hilo que ha provocado el fallo continúa sin bloquearse.

: `UFFDIO_REGISTER_MODE_RWP` y `UFFDIO_REGISTER_MODE_WP` no pueden combinarse en el mismo rango; un intento de registro con ambos bits establecidos falla con `EINVAL`. Véase el apartado «Modo de protección contra lectura y escritura de userfaultfd» más adelante.

Se pueden habilitar varios modos a la vez para el mismo rango de memoria.

Desde Linux 4.14, una notificación de fallo de página de userfaultfd puede incorporar de forma selectiva información sobre el identificador del hilo que provocó el fallo. Es necesario habilitar explícitamente esta funcionalidad mediante el bit `UFFD_FEATURE_THREAD_ID` al inicializar el contexto userfaultfd. De manera predeterminada, no se comunica el identificador del hilo.

### Uso

El mecanismo userfaultfd está concebido para permitir que un hilo de un programa multihilo realice la paginación en el espacio de usuario para los demás hilos del proceso. Cuando se produce un fallo de página en una de las regiones registradas en el objeto userfaultfd, el hilo que ha provocado el fallo queda en espera y se genera un evento que puede leerse por medio del descriptor de archivo userfaultfd. El hilo encargado de gestionar los fallos lee eventos de este descriptor y los atiende mediante las operaciones descritas en `ioctl_userfaultfd(2)`. Al atender los eventos de fallo de página, el hilo gestor puede provocar el despertar del hilo en espera.

Es posible que los hilos que provocan los fallos y los que los gestionan se ejecuten en el contexto de procesos distintos. En este caso, los hilos pueden pertenecer a programas diferentes, y el programa que ejecuta los hilos que provocan los fallos no cooperará necesariamente con el programa que gestiona los fallos de página. En este modo no cooperativo, el proceso que monitoriza userfaultfd y gestiona los fallos de página debe conocer los cambios en la disposición de la memoria virtual del proceso que provoca los fallos, para evitar la corrupción de memoria.

Desde Linux 4.11, userfaultfd también puede notificar a los hilos encargados de gestionar los fallos los cambios en la disposición de la memoria virtual del proceso que provoca los fallos. Además, si dicho proceso invoca `fork(2)`, los objetos userfaultfd asociados al proceso padre pueden duplicarse en el proceso hijo, y se notificará al monitor userfaultfd (mediante `UFFD_EVENT_FORK`, descrito más adelante) el descriptor de archivo asociado a los objetos userfault creados para el proceso hijo; esto permite que el monitor userfaultfd realice la paginación en el espacio de usuario para dicho proceso hijo. A diferencia de los fallos de página, que tienen que ser síncronos y requieren un despertar explícito o implícito, todos los demás eventos se entregan de forma asíncrona y el proceso no cooperativo reanuda su ejecución en cuanto el gestor userfaultfd ejecuta `read(2)`. El gestor userfaultfd debe sincronizar cuidadosamente las llamadas a `UFFDIO_COPY` con el procesamiento de eventos.

El modelo asíncrono actual de entrega de eventos es óptimo para implementaciones monohilo de gestores userfaultfd no cooperativos.

Desde Linux 5.7, userfaultfd permite el seguimiento síncrono de páginas modificadas mediante el nuevo modo de registro de protección contra escritura. Antes de utilizarlo se debe comprobar el bit de funcionalidad `UFFD_FEATURE_PAGEFAULT_FLAG_WP`. De forma similar al modo original de páginas ausentes de userfaultfd, el modo de protección contra escritura genera una notificación userfaultfd cuando se escribe en la página protegida. El usuario debe resolver el fallo de página retirando la protección de la página que lo provocó y despertando al hilo afectado para que continúe. Véase el apartado «Modo de protección contra escritura de userfaultfd».

Desde Linux 7.2, userfaultfd puede realizar el seguimiento mediante protección contra lectura y escritura, que intercepta todos los accesos (de lectura o escritura) a una página presente dentro de un rango registrado. Antes de utilizar esta funcionalidad debe comprobarse el bit `UFFD_FEATURE_RWP` y, de forma opcional, negociarse `UFFD_FEATURE_RWP_ASYNC` para que el núcleo restablezca automáticamente los permisos de la página al producirse un fallo sin entregar una notificación. Este modo está destinado al seguimiento del conjunto de trabajo (working set) por gestores de memoria de máquinas virtuales e invocantes similares; después, las páginas frías pueden expulsarse mediante interfaces independientes del núcleo. Véase el apartado «Modo de protección contra lectura y escritura de userfaultfd».

### Funcionamiento de userfaultfd

Después de crear el objeto userfaultfd con `userfaultfd()`, la aplicación debe habilitarlo mediante la operación `UFFDIO_API` de `ioctl(2)`. Esta operación permite una negociación en dos pasos entre el núcleo y el espacio de usuario para determinar qué versión de la API y qué funcionalidades admite el núcleo, y después habilitar las funcionalidades que desea el espacio de usuario. Esta operación debe realizarse antes de cualquiera de las demás operaciones `ioctl(2)` descritas más adelante (en caso contrario, estas fallan con el error `EINVAL`).

Tras una operación `UFFDIO_API` exitosa, la aplicación registra rangos de direcciones de memoria mediante la operación `UFFDIO_REGISTER` de `ioctl(2)`. Una vez completada satisfactoriamente una operación `UFFDIO_REGISTER`, el núcleo remite a la aplicación del espacio de usuario los fallos de página que se produzcan en el rango de memoria solicitado y cumplan el modo definido al registrarlo. La aplicación puede entonces utilizar diversas operaciones `ioctl(2)` (por ejemplo, `UFFDIO_COPY`, `UFFDIO_ZEROPAGE` o `UFFDIO_CONTINUE`) para resolver el fallo de página.

Desde Linux 4.14, si la aplicación establece el bit de funcionalidad `UFFD_FEATURE_SIGBUS` mediante la operación `UFFDIO_API` de `ioctl(2)`, no se remite ninguna notificación de fallo de página al espacio de usuario. En su lugar, se entrega una señal `SIGBUS` al proceso que provoca el fallo. Con esta funcionalidad, userfaultfd puede utilizarse con fines de robustez para interceptar simplemente cualquier acceso a zonas dentro del rango de direcciones registrado en las que no haya páginas asignadas, sin tener que escuchar eventos de userfaultfd. No se necesita un monitor userfaultfd para gestionar dichos accesos a la memoria. Por ejemplo, esta funcionalidad puede ser útil para aplicaciones que deseen impedir que el núcleo asigne páginas automáticamente y rellene huecos en archivos dispersos cuando se accede a un hueco mediante un mapeo de memoria.

La funcionalidad `UFFD_FEATURE_SIGBUS` se hereda implícitamente a través de `fork(2)` cuando se utiliza en combinación con `UFFD_FEATURE_FORK` (nombre tal como figura en el original).

Los detalles de las distintas operaciones `ioctl(2)` se encuentran en `ioctl_userfaultfd(2)`.

Desde Linux 4.11 pueden habilitarse eventos distintos de los fallos de página durante la operación `UFFDIO_API`.

Hasta Linux 4.11, userfaultfd solo puede utilizarse con mapeos de memoria privados anónimos. Desde Linux 4.11, userfaultfd también puede utilizarse con hugetlbfs y mapeos de memoria compartida.

### Modo de protección contra escritura de userfaultfd (desde Linux 5.7)

Desde Linux 5.7, userfaultfd admite el modo de protección contra escritura para memoria anónima. Antes de utilizar esta funcionalidad, el usuario debe comprobar su disponibilidad mediante la operación ioctl `UFFDIO_API`, consultando el bit de funcionalidad `UFFD_FEATURE_PAGEFAULT_FLAG_WP`.

Desde Linux 5.19, el modo de protección contra escritura también se admite en los tipos de memoria shmem y hugetlbfs. Puede detectarse mediante el bit de funcionalidad `UFFD_FEATURE_WP_HUGETLBFS_SHMEM`.

Para registrar con el modo de protección contra escritura de userfaultfd, el usuario debe iniciar la operación ioctl `UFFDIO_REGISTER` con el modo `UFFDIO_REGISTER_MODE_WP` establecido. Obsérvese que es válido monitorizar el mismo rango de memoria con varios modos. Por ejemplo, el usuario puede efectuar `UFFDIO_REGISTER` con el modo establecido en `UFFDIO_REGISTER_MODE_MISSING | UFFDIO_REGISTER_MODE_WP`. Cuando solo está registrado `UFFDIO_REGISTER_MODE_WP`, el espacio de usuario no recibe ninguna notificación al escribir en una página ausente. En cambio, recibe una notificación de fallo de página por protección contra escritura únicamente cuando se escribe en una página existente pero protegida contra escritura.

Una vez completada la operación ioctl `UFFDIO_REGISTER` con el modo `UFFDIO_REGISTER_MODE_WP` establecido, el usuario puede proteger contra escritura cualquier memoria existente dentro del rango mediante la operación ioctl `UFFDIO_WRITEPROTECT`, donde `uffdio_writeprotect.mode` debe establecerse en `UFFDIO_WRITEPROTECT_MODE_WP`.

Cuando se produce un evento de protección contra escritura, el espacio de usuario recibe una notificación de fallo de página con el indicador `UFFD_PAGEFAULT_FLAG_WP` establecido en `uffd_msg.pagefault.flags`. Nota: dado que solo las escrituras pueden desencadenar este tipo de fallo, las notificaciones de protección contra escritura siempre tienen establecido el bit `UFFD_PAGEFAULT_FLAG_WRITE` junto con el bit `UFFD_PAGEFAULT_FLAG_WP`.

Para resolver un fallo de página por protección contra escritura, el usuario debe iniciar otra operación ioctl `UFFDIO_WRITEPROTECT`, cuyo `uffd_msg.pagefault.flags` debe tener desactivado el indicador `UFFDIO_WRITEPROTECT_MODE_WP` para la página o el rango que ha provocado el fallo (campo tal como figura en el original; véase el registro del cotejo).

### Modo de fallo menor de userfaultfd (desde Linux 5.13)

Desde Linux 5.13, userfaultfd admite el modo de fallo menor. En este modo, los mensajes de fallo no se producen por fallos mayores (en los que la página estaba ausente), sino por fallos menores, en los que existe una página en la caché de páginas pero aún no están presentes las entradas de la tabla de páginas. Antes de utilizar esta funcionalidad, el usuario debe comprobar su disponibilidad mediante la operación ioctl `UFFDIO_API` con los bits de funcionalidad apropiados establecidos: `UFFD_FEATURE_MINOR_HUGETLBFS` desde Linux 5.13, o `UFFD_FEATURE_MINOR_SHMEM` desde Linux 5.14.

Para registrar con el modo de fallo menor de userfaultfd, el usuario debe iniciar la operación ioctl `UFFDIO_REGISTER` con el modo `UFFD_REGISTER_MODE_MINOR` establecido (nombre tal como figura en el original).

Cuando se produce un fallo menor, el espacio de usuario recibe una notificación de fallo de página cuyo campo `uffd_msg.pagefault.flags` tiene establecido el indicador `UFFD_PAGEFAULT_FLAG_MINOR`.

Para resolver un fallo de página menor, el gestor debe decidir si primero es necesario modificar el contenido de la página existente. En caso afirmativo, debe hacerlo directamente mediante un segundo mapeo de la misma página de respaldo, no registrado en userfaultfd (por ejemplo, mapeando dos veces el archivo shmem o hugetlbfs). Una vez que se considera que la página está «actualizada», el fallo puede resolverse iniciando una operación ioctl `UFFDIO_CONTINUE`, que instala las entradas de la tabla de páginas y, de manera predeterminada, despierta al hilo o hilos que provocaron el fallo.

El modo de fallo menor solo admite memoria respaldada por hugetlbfs (desde Linux 5.13) y por shmem (desde Linux 5.14).

### Modo de protección contra lectura y escritura de userfaultfd (desde Linux 7.2)

Desde Linux 7.2, userfaultfd admite el modo de protección contra lectura y escritura. A diferencia del modo de protección contra escritura, todos los accesos —de lectura o escritura— a una página protegida generan una notificación userfaultfd. Funciona con mapeos anónimos, shmem y hugetlbfs.

Antes de utilizar este modo, el usuario debe comprobar la disponibilidad de esta funcionalidad mediante la operación ioctl `UFFDIO_API`, consultando el bit `UFFD_FEATURE_RWP`. Véase `UFFDIO_API(2const)` para conocer la secuencia de detección recomendada.

Para registrar con el modo de protección contra lectura y escritura de userfaultfd, el usuario debe iniciar la operación ioctl `UFFDIO_REGISTER` con el modo `UFFDIO_REGISTER_MODE_RWP` establecido. `UFFDIO_REGISTER_MODE_RWP` no puede combinarse con `UFFDIO_REGISTER_MODE_WP`; sin embargo, puede combinarse con `UFFDIO_REGISTER_MODE_MISSING` cuando el invocante desea también notificaciones al incorporar páginas nuevas.

Tras el registro, el usuario puede proteger contra lectura y escritura cualquier memoria existente dentro del rango mediante la operación ioctl `UFFDIO_RWPROTECT`, donde `uffdio_rwprotect.mode` se establece en `UFFDIO_RWPROTECT_MODE_RWP`. La protección contra lectura y escritura solo afecta a las páginas que ya están presentes en el rango; las direcciones sin páginas presentes siguen sin tenerlas y, al primer acceso, siguen la vía normal de tratamiento de páginas ausentes.

En los mapeos anónimos, la protección se conserva durante la recuperación de páginas para liberar memoria (reclaim; el marcador acompaña a la entrada de intercambio, swap) y la migración. En los mapeos shmem y respaldados por archivos, la protección se pierde cuando se recupera la memoria de la página de respaldo y el invocante debe volver a activarla. Tampoco se conserva la protección durante operaciones que descartan explícitamente la página subyacente: `MADV_DONTNEED` en memoria anónima, perforación de huecos (hole-punch) en shmem o truncamiento de un mapeo de archivo. Los invocantes deben volver a activar la protección del rango con `UFFDIO_RWPROTECT` después de cualquiera de dichas operaciones.

Cuando se produce un fallo de acceso a una página protegida, el espacio de usuario recibe una notificación de fallo de página cuyo campo `uffd_msg.pagefault.flags` tiene establecido el bit `UFFD_PAGEFAULT_FLAG_RWP`.

Para resolver un fallo de página por protección contra lectura y escritura, el usuario inicia otra operación ioctl `UFFDIO_RWPROTECT` cuyo campo `uffdio_rwprotect.mode` tiene desactivado el indicador `UFFDIO_RWPROTECT_MODE_RWP`. Esto restablece los permisos originales de la VMA (área de memoria virtual) en las páginas afectadas y despierta a los hilos bloqueados (a menos que también esté establecido `UFFDIO_RWPROTECT_MODE_DONTWAKE`).

Si se negoció `UFFD_FEATURE_RWP_ASYNC` junto con `UFFD_FEATURE_RWP`, el núcleo resuelve directamente los fallos de acceso sin entregar una notificación: los permisos de la página se restablecen automáticamente y el hilo que provocó el fallo continúa. Los invocantes pueden reconstruir posteriormente a qué páginas se ha accedido inspeccionando el bit `PAGE_IS_ACCESSED` devuelto por la operación ioctl `PAGEMAP_SCAN`, descrita en `ioctl_userfaultfd(2)` y en `Documentation/admin-guide/mm/pagemap.rst` del código fuente del núcleo Linux (referencias tal como figuran en el original).

El modo asíncrono puede alternarse en tiempo de ejecución mediante la operación ioctl `UFFDIO_SET_MODE`, que permite que un único userfaultfd cambie entre detección asíncrona y expulsión síncrona sin volver a registrar el rango.

### Lectura de la estructura userfaultfd

Cada llamada a `read(2)` sobre el descriptor de archivo userfaultfd devuelve una o más estructuras `uffd_msg`, cada una de las cuales describe un evento de fallo de página o un evento necesario para el uso no cooperativo de userfaultfd:

```
struct uffd_msg {

    __u8  event;            /* Type of event */

    ...

    union {

        struct {

            __u64 flags;    /* Flags describing fault */

            __u64 address;  /* Faulting address */

            union {

                __u32 ptid; /* Thread ID of the fault */

            } feat;

        } pagefault;

        struct {            /* Since Linux 4.11 */

            __u32 ufd;      /* Userfault file descriptor

                               of the child process */

        } fork;

        struct {            /* Since Linux 4.11 */

            __u64 from;     /* Old address of remapped area */

            __u64 to;       /* New address of remapped area */

            __u64 len;      /* Original mapping size */

        } remap;

        struct {            /* Since Linux 4.11 */

            __u64 start;    /* Start address of removed area */

            __u64 end;      /* End address of removed area */

        } remove;

        ...

    } arg;

    /* Padding fields omitted */
} __packed;
```

Si hay varios eventos disponibles y el búfer suministrado es lo suficientemente grande, `read(2)` devuelve tantos eventos como quepan en él. Si el búfer suministrado a `read(2)` es menor que el tamaño de la estructura `uffd_msg`, la llamada a `read(2)` falla con el error `EINVAL`.

Los campos establecidos en la estructura `uffd_msg` son los siguientes:

`event`

: Tipo de evento. Según el tipo de evento, distintos campos de la unión `arg` representan los detalles necesarios para procesarlo. Los eventos distintos de los fallos de página solo se generan cuando la funcionalidad correspondiente está habilitada durante la negociación de la API mediante la operación `UFFDIO_API` de `ioctl(2)`.

: Los siguientes valores pueden aparecer en el campo `event`:

`UFFD_EVENT_PAGEFAULT` (desde Linux 4.3)

: Evento de fallo de página. Los detalles del fallo de página están disponibles en el campo `pagefault`.

`UFFD_EVENT_FORK` (desde Linux 4.11)

: Se genera cuando el proceso que provoca los fallos invoca `fork(2)` (o `clone(2)` sin el indicador `CLONE_VM`). Los detalles del evento están disponibles en el campo `fork`.

`UFFD_EVENT_REMAP` (desde Linux 4.11)

: Se genera cuando el proceso que provoca los fallos invoca `mremap(2)`. Los detalles del evento están disponibles en el campo `remap`.

`UFFD_EVENT_REMOVE` (desde Linux 4.11)

: Se genera cuando el proceso que provoca los fallos invoca `madvise(2)` con la indicación `MADV_DONTNEED` o `MADV_REMOVE`. Los detalles del evento están disponibles en el campo `remove`.

`UFFD_EVENT_UNMAP` (desde Linux 4.11)

: Se genera cuando el proceso que provoca los fallos elimina el mapeo de un rango de memoria, bien explícitamente mediante `munmap(2)` o bien implícitamente durante `mmap(2)` o `mremap(2)`. Los detalles del evento están disponibles en el campo `remove`.

`pagefault.address`

: Dirección que desencadenó el fallo de página.

`pagefault.flags`

: Máscara de bits de indicadores que describen el evento. Para `UFFD_EVENT_PAGEFAULT` pueden aparecer los siguientes indicadores:

`UFFD_PAGEFAULT_FLAG_WP`

: Si está establecido este indicador, el fallo se debe a protección contra escritura.

`UFFD_PAGEFAULT_FLAG_MINOR`

: Si está establecido este indicador, el fallo es menor.

`UFFD_PAGEFAULT_FLAG_RWP` (desde Linux 7.2)

: Si está establecido este indicador, el fallo se debe a protección contra lectura y escritura.

`UFFD_PAGEFAULT_FLAG_WRITE`

: Si está establecido este indicador, el fallo se debe a una escritura.

Si no está establecido ninguno de los indicadores `UFFD_PAGEFAULT_FLAG_WP`, `UFFD_PAGEFAULT_FLAG_MINOR` ni `UFFD_PAGEFAULT_FLAG_RWP`, el fallo se debe a una página ausente.

`pagefault.feat.pid`

: Identificador del hilo que desencadenó el fallo de página (nombre de campo tal como aparece en la descripción original, aunque en la estructura mostrada arriba figura `ptid`).

`fork.ufd`

: Descriptor de archivo asociado al objeto userfault creado para el proceso hijo creado por `fork(2)`.

`remap.from`

: Dirección original del rango de memoria que se volvió a mapear mediante `mremap(2)`.

`remap.to`

: Nueva dirección del rango de memoria que se volvió a mapear mediante `mremap(2)`.

`remap.len`

: Tamaño original del rango de memoria que se volvió a mapear mediante `mremap(2)`.

`remove.start`

: Dirección inicial del rango de memoria que se liberó mediante `madvise(2)` o cuyo mapeo se eliminó.

`remove.end`

: Dirección final del rango de memoria que se liberó mediante `madvise(2)` o cuyo mapeo se eliminó.

Una llamada a `read(2)` sobre un descriptor de archivo userfaultfd puede fallar con los siguientes errores:

`EINVAL`

: El objeto userfaultfd aún no se ha habilitado mediante la operación `UFFDIO_API` de `ioctl(2)`.

Si el indicador `O_NONBLOCK` está activado en la descripción de archivo abierto asociada, el descriptor userfaultfd puede monitorizarse mediante `poll(2)`, `select(2)` y `epoll(7)`. Cuando hay eventos disponibles, el descriptor indica que está listo para lectura. Si `O_NONBLOCK` no está activado, `poll(2)` indica siempre la condición `POLLERR`, y `select(2)` indica que el descriptor está listo tanto para lectura como para escritura.

## Valor de retorno

En caso de éxito, `userfaultfd()` devuelve un nuevo descriptor de archivo que hace referencia al objeto userfaultfd. En caso de error, se devuelve -1 y se establece `errno` para indicar el error.

## Errores

`EINVAL`

: Se especificó un valor no admitido en `flags`.

`EMFILE`

: Se ha alcanzado el límite por proceso del número de descriptores de archivo abiertos.

`ENFILE`

: Se ha alcanzado el límite de todo el sistema en cuanto al número total de archivos abiertos.

`ENOMEM`

: No se disponía de suficiente memoria del núcleo.

`EPERM` (desde Linux 5.2)

: El invocante no es privilegiado (no posee la capacidad `CAP_SYS_PTRACE` en el espacio de nombres de usuario inicial) y `/proc/sys/vm/unprivileged_userfaultfd` tiene el valor 0.

## Estándares

Linux.

## Historia

Linux 4.3.

En Linux 4.11 se añadió soporte para hugetlbfs, las áreas de memoria compartida y los eventos distintos de los fallos de página.

El modo de protección contra lectura y escritura (`UFFDIO_REGISTER_MODE_RWP`, `UFFD_FEATURE_RWP`, `UFFDIO_RWPROTECT`) se añadió en Linux 7.2, junto con `UFFD_FEATURE_RWP_ASYNC` y el mecanismo de alternancia de modo en tiempo de ejecución `UFFDIO_SET_MODE`.

## Notas

El mecanismo userfaultfd puede utilizarse como alternativa a las técnicas tradicionales de paginación en el espacio de usuario basadas en el uso de la señal `SIGSEGV` y `mmap(2)`. También puede utilizarse para implementar la restauración diferida (lazy restore) en mecanismos de punto de control y restauración (checkpoint/restore), así como la migración poscopia (post-copy), para permitir una ejecución (casi) ininterrumpida al transferir máquinas virtuales y contenedores Linux de un host a otro.

## Fallos

Si está habilitada `UFFD_FEATURE_EVENT_FORK` y una llamada al sistema de la familia `fork(2)` es interrumpida por una señal o falla, podría crearse un descriptor userfaultfd obsoleto. En ese caso, se entrega un evento `UFFD_EVENT_FORK` espurio al monitor userfaultfd.

## Ejemplos

El programa siguiente demuestra el uso del mecanismo userfaultfd. El programa crea dos hilos, uno de los cuales actúa como gestor de fallos de página del proceso para las páginas de una región de paginación bajo demanda inicializada a cero que se crea mediante `mmap(2)`.

El programa recibe un argumento de la línea de órdenes: el número de páginas que se crearán en un mapeo cuyos fallos de página se gestionarán mediante userfaultfd. Después de crear un objeto userfaultfd, el programa crea un mapeo anónimo privado del tamaño especificado y registra el rango de direcciones de dicho mapeo mediante la operación `UFFDIO_REGISTER` de `ioctl(2)`. El programa crea a continuación un segundo hilo que realizará la tarea de gestionar los fallos de página.

El hilo principal recorre después las páginas del mapeo, leyendo bytes de páginas sucesivas. Puesto que todavía no se ha accedido a las páginas, el primer acceso a un byte de cada página desencadena un evento de fallo de página en el descriptor de archivo userfaultfd.

El segundo hilo gestiona cada uno de los eventos de fallo de página; permanece en un bucle procesando la entrada del descriptor de archivo userfaultfd. En cada iteración del bucle, el segundo hilo llama primero a `poll(2)` para comprobar el estado del descriptor y después lee un evento del descriptor de archivo. Todos estos eventos deberían ser eventos `UFFD_EVENT_PAGEFAULT`, que el hilo gestiona copiando una página de datos en la región que provocó el fallo mediante la operación `UFFDIO_COPY` de `ioctl(2)`.

A continuación se muestra un ejemplo de la salida que se observa al ejecutar el programa:

```
$ ./userfaultfd_demo 3;
Address returned by mmap() = 0x7fd30106c000
fault_handler_thread():

    poll() returns: nready = 1; POLLIN = 1; POLLERR = 0

    UFFD_EVENT_PAGEFAULT event: flags = 0; address = 7fd30106c00f

        (uffdio_copy.copy returned 4096)
Read address 0x7fd30106c00f in main(): A
Read address 0x7fd30106c40f in main(): A
Read address 0x7fd30106c80f in main(): A
Read address 0x7fd30106cc0f in main(): A
fault_handler_thread():

    poll() returns: nready = 1; POLLIN = 1; POLLERR = 0

    UFFD_EVENT_PAGEFAULT event: flags = 0; address = 7fd30106d00f

        (uffdio_copy.copy returned 4096)
Read address 0x7fd30106d00f in main(): B
Read address 0x7fd30106d40f in main(): B
Read address 0x7fd30106d80f in main(): B
Read address 0x7fd30106dc0f in main(): B
fault_handler_thread():

    poll() returns: nready = 1; POLLIN = 1; POLLERR = 0

    UFFD_EVENT_PAGEFAULT event: flags = 0; address = 7fd30106e00f

        (uffdio_copy.copy returned 4096)
Read address 0x7fd30106e00f in main(): C
Read address 0x7fd30106e40f in main(): C
Read address 0x7fd30106e80f in main(): C
Read address 0x7fd30106ec0f in main(): C
```

### Código fuente del programa

```
/* userfaultfd_demo.c

   Licensed under the GNU General Public License version 2 or later.
*/
#define _GNU_SOURCE
#include <err.h>
#include <errno.h>
#include <fcntl.h>
#include <inttypes.h>
#include <linux/userfaultfd.h>
#include <poll.h>
#include <pthread.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <sys/ioctl.h>
#include <sys/mman.h>
#include <sys/syscall.h>
#include <unistd.h>
static int page_size;
static void *
fault_handler_thread(void *arg)
{

    long  uffd;   /* userfaultfd file descriptor */

    static int      fault_cnt = 0; /* Number of faults so far handled */

    static char     *page = NULL;

    static struct uffd_msg  msg;  /* Data read from userfaultfd */

    uffd = (long) arg;

    /* Create a page that will be copied into the faulting region.  */

    if (page == NULL) {

        page = mmap(NULL, page_size, PROT_READ | PROT_WRITE,

                    MAP_PRIVATE | MAP_ANONYMOUS, -1, 0);

        if (page == MAP_FAILED)

            err(EXIT_FAILURE, "mmap");

    }

    /* Loop, handling incoming events on the userfaultfd

       file descriptor.  */

    for (;;) {

        int                 nready;

        ssize_t             nread;

        struct pollfd       pollfd;

        struct uffdio_copy  uffdio_copy;

        /* See what poll() tells us about the userfaultfd.  */

        pollfd.fd = uffd;

        pollfd.events = POLLIN;

        nready = poll(&pollfd, 1, -1);

        if (nready == -1)

            err(EXIT_FAILURE, "poll");

        printf("\nfault_handler_thread():\n");

        printf("    poll() returns: nready = %d; "

               "POLLIN = %d; POLLERR = %d\n", nready,

               (pollfd.revents & POLLIN) != 0,

               (pollfd.revents & POLLERR) != 0);

        /* Read an event from the userfaultfd.  */

        nread = read(uffd, &msg, sizeof(msg));

        if (nread == 0) {

            printf("EOF on userfaultfd!\n");

            exit(EXIT_FAILURE);

        }

        if (nread == -1)

            err(EXIT_FAILURE, "read");

        /* We expect only one kind of event; verify that assumption.  */

        if (msg.event != UFFD_EVENT_PAGEFAULT) {

            fprintf(stderr, "Unexpected event on userfaultfd\n");

            exit(EXIT_FAILURE);

        }

        /* Display info about the page-fault event.  */

        printf("    UFFD_EVENT_PAGEFAULT event: ");

        printf("flags = %w64x; ", msg.arg.pagefault.flags);

        printf("address = %w64x\n", msg.arg.pagefault.address);

        /* Copy the page pointed to by 'page' into the faulting

           region.  Vary the contents that are copied in, so that it

           is more obvious that each fault is handled separately.  */

        memset(page, 'A' + fault_cnt % 20, page_size);

        fault_cnt++;

        uffdio_copy.src = (unsigned long) page;

        /* We need to handle page faults in units of pages(!).

           So, round faulting address down to page boundary.  */

        uffdio_copy.dst = (unsigned long) msg.arg.pagefault.address &

                                           ~(page_size - 1);

        uffdio_copy.len = page_size;

        uffdio_copy.mode = 0;

        uffdio_copy.copy = 0;

        if (ioctl(uffd, UFFDIO_COPY, &uffdio_copy) == -1)

            err(EXIT_FAILURE, "ioctl-UFFDIO_COPY");

        printf("        (uffdio_copy.copy returned %w64d)\n",

               uffdio_copy.copy);

    }
}
int
main(int argc, char *argv[])
{

    int        s;

    char       *addr;   /* Start of region handled by userfaultfd */

    long       uffd;    /* userfaultfd file descriptor */

    size_t     size, i;  /* Size of region handled by userfaultfd */

    pthread_t  thr;     /* ID of thread that handles page faults */

    struct uffdio_api       uffdio_api;

    struct uffdio_register  uffdio_register;

    if (argc != 2) {

        fprintf(stderr, "Usage: %s num-pages\n", argv[0]);

        exit(EXIT_FAILURE);

    }

    page_size = sysconf(_SC_PAGE_SIZE);

    size = strtoull(argv[1], NULL, 0) * page_size;

    /* Create and enable userfaultfd object.  */

    uffd = syscall(SYS_userfaultfd, O_CLOEXEC | O_NONBLOCK);

    if (uffd == -1)

        err(EXIT_FAILURE, "userfaultfd");

    /* NOTE: Two-step feature handshake is not needed here, since this

       example doesn't require any specific features.

       Programs that *do* should call UFFDIO_API twice: once with

       `features = 0` to detect features supported by this kernel, and

       again with the subset of features the program actually wants to

       enable.  */

    uffdio_api.api = UFFD_API;

    uffdio_api.features = 0;

    if (ioctl(uffd, UFFDIO_API, &uffdio_api) == -1)

        err(EXIT_FAILURE, "ioctl-UFFDIO_API");

    /* Create a private anonymous mapping.  The memory will be

       demand-zero paged--that is, not yet allocated.  When we

       actually touch the memory, it will be allocated via

       the userfaultfd.  */

    addr = mmap(NULL, size, PROT_READ | PROT_WRITE,

                MAP_PRIVATE | MAP_ANONYMOUS, -1, 0);

    if (addr == MAP_FAILED)

        err(EXIT_FAILURE, "mmap");

    printf("Address returned by mmap() = %p\n", addr);

    /* Register the memory range of the mapping we just created for

       handling by the userfaultfd object.  In mode, we request to track

       missing pages (i.e., pages that have not yet been faulted in).  */

    uffdio_register.range.start = (unsigned long) addr;

    uffdio_register.range.len = size;

    uffdio_register.mode = UFFDIO_REGISTER_MODE_MISSING;

    if (ioctl(uffd, UFFDIO_REGISTER, &uffdio_register) == -1)

        err(EXIT_FAILURE, "ioctl-UFFDIO_REGISTER");

    /* Create a thread that will process the userfaultfd events.  */

    s = pthread_create(&thr, NULL, fault_handler_thread, (void *) uffd);

    if (s != 0) {

        errc(EXIT_FAILURE, s, "pthread_create");

    }

    /* Main thread now touches memory in the mapping, touching

       locations 1024 bytes apart.  This will trigger userfaultfd

       events for all pages in the region.  */

    i = 0xf;    /* Ensure that faulting address is not on a page

                   boundary, in order to test that we correctly

                   handle that case in fault_handling_thread().  */

    while (i < size) {

        char  c;

        c = addr[i];

        printf("Read address %p in %s(): ", addr + i, __func__);

        printf("%c\n", c);

        i += 1024;

        usleep(100000);         /* Slow things down a little */

    }

    exit(EXIT_SUCCESS);
}
```

## Véase también

`fcntl(2)`, `ioctl(2)`, `ioctl_userfaultfd(2)`, `madvise(2)`, `mmap(2)`

`Documentation/admin-guide/mm/userfaultfd.rst` en el árbol de código fuente del núcleo Linux.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->

# userfaultfd(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/userfaultfd.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2016, International Business Machines Corp.; Copyright 2017, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/userfaultfd.2`; SHA-256 `b11b11e570081a69077914e51e8d9bc1c7fa50c30a2883d2a38539c0738203a1`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 12; segmentos con conservación literal por fragmentos: 5.

## Nombre

`userfaultfd` - crear un descriptor de archivos para manejar fallas de página en el espacio de usuario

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

`Note`: glibc no proporciona envoltura para `userfaultfd()`, necesitando el uso de `syscall(2)`.

## Descripción

`userfaultfd()` crea un nuevo objeto de usuario que se puede utilizar para la delegación de la manipulación de página por defecto a una aplicación de espacio-usuario, y devuelve un descriptor de archivos que se refiere al nuevo objeto. El nuevo objeto de usuario se configura utilizando `ioctl(2)`.

Una vez configurado el objeto de usuariofaultfd, la aplicación puede utilizar `read(2)` para recibir notificaciones de usuariofaultfd. Las lecturas de userfaultfd pueden ser bloqueadas o no bloqueantes, dependiendo del valor de `flags` utilizado para la creación de la llamada de usuario o llamadas posteriores a `fcntl(2)`.

Los siguientes valores pueden ser combinado mediante OR bit a bit en `flags` para cambiar el comportamiento de `userfaultfd()`:

`O_CLOEXEC`

: Habilitar el indicador de cerca en el archivo descriptor. Ver la descripción de el indicador `O_CLOEXEC` en `open(2)`.

`O_NONBLOCK`

: Permite la operación de no bloqueo para el objeto userfaultfd. Vea la descripción de el indicador `O_NONBLOCK` en `open(2)`.

`UFFD_USER_MODE_ONLY`

: Esta es un indicador de usuario específica que se introdujo en Linux 5.11. Cuando se establece, el objeto de usuario por defecto sólo podrá manejar fallos de página originados desde el espacio de usuario en las regiones registradas. Cuando se activa una falla originada por el núcleo en el rango registrado con este userfaultfd, se entregará una señal `SIGBUS`.

Cuando el último descriptor de archivo que se refiere a un objeto de usuario por defecto está cerrado, todos los rangos de memoria que fueron registrados con el objeto son sin registro y los eventos no leídos son desbordados.

Userfaultfd admite varios modos de registro:

`UFFDIO_REGISTER_MODE_MISSING` (desde Linux 4.10)

: Cuando se registre con `UFFDIO_REGISTER_MODE_MISSING` mode, el espacio-usuario recibirá una notificación por página cuando se accede a una página que falta. El hilo defectuoso se detendrá de la ejecución hasta que la falla de la página se resuelva desde el espacio-usuario por `UFFDIO_COPY` o un `UFFDIO_ZEROPAGE` ioctl.

`UFFDIO_REGISTER_MODE_MINOR` (desde Linux 5.13)

: Cuando se registre con `UFFDIO_REGISTER_MODE_MINOR` modo, el espacio-usuario recibirá una notificación por página cuando se produce una falta de página menor. Es decir, cuando una página de respaldo está en la caché de página, pero las entradas de tabla de página aún no existen. El hilo defectuoso será detenido de la ejecución hasta que la falla de la página se resuelva desde el espacio-usuario por un `UFFDIO_CONTINUE` ioctl.

`UFFDIO_REGISTER_MODE_WP` (desde Linux 5.7)

: Cuando se registre con `UFFDIO_REGISTER_MODE_WP` mode, el espacio-usuario recibirá una notificación por página cuando se escribe una página protegida por escrito. El hilo defectuoso será detenido de la ejecución hasta que el espacio-usuario escriba-desprotege la página usando un `UFFDIO_WRITEPROTECT` ioctl.

`UFFDIO_REGISTER_MODE_RWP` (desde Linux 7.2)

: Cuando se registre con `UFFDIO_REGISTER_MODE_RWP` modo, el espacio de usuario recibirá una notificación por página por defecto sobre cualquier acceso —leer o escribir— a una página presente dentro del rango. Por defecto, el hilo defectuoso será detenido de ejecución hasta que el espacio de usuario retire la protección utilizando un ioctl `UFFDIO_RWPROTECT`; si se negoció `UFFD_FEATURE_RWP_ASYNC`, el núcleo restablece el acceso en su lugar y el hilo defectuado continúa sin bloquear.

: `UFFDIO_REGISTER_MODE_RWP` y `UFFDIO_REGISTER_MODE_WP` no pueden combinarse en la misma gama; intentar registrarse con ambos bits set falla con `EINVAL`. Ver la sección "Userfaultfd read-write-protect" a continuación.

Múltiples modos pueden ser habilitados al mismo tiempo para el mismo rango de memoria.

Desde Linux 4.14, una notificación por defecto de página por usuario puede insertar selectivamente información de identificación de hilo en la notificación. Es necesario habilitar esta función explícitamente utilizando el bit `UFFD_FEATURE_THREAD_ID` cuando se inicializa el contexto de la falla de usuario. Por defecto, la presentación de informes de identificación de hilo está deshabilitada.

### Usage

El mecanismo de usuariofaultfd está diseñado para permitir un hilo en un programa multihilo para realizar la paging del espacio-usuario para los otros hilos en el proceso. Cuando se produce una falla de página para una de las regiones registradas al objeto userfaultfd, el hilo de falla se pone a dormir y se genera un evento que se puede leer a través del descriptor de archivos de userfaultfd. `ioctl_userfaultfd(2)`. Al prestar servicios a los eventos de falla de la página, el hilo de manipulación de fallas puede desencadenar un despertar para el hilo de dormir.

Es posible que los hilos de falla y los hilos de manipulación de fallas funcionen en el contexto de diferentes procesos. En este caso, estos hilos pueden pertenecer a diferentes programas, y el programa que ejecuta los hilos de falla no cooperará necesariamente con el programa que maneja los fallos de la página. En tal modo no cooperativo, el proceso que monitoriza fallos de usuario y maneja fallas de la página necesita ser consciente de los cambios en el diseño virtual.

Como Linux 4.11, userfaultfd también puede notificar los hilos de manipulación de fallas sobre cambios en el diseño de memoria virtual del proceso de defectuación. Además, si el proceso de defectuación invoca `fork(2)`, los objetos de usuario predeterminados asociados con el padre pueden ser duplicados en el proceso de niño creado y el monitor predeterminado se notificará (a través de `UFFD_EVENT_FORK` descrito a continuación) sobre el descriptor de archivo asociado al usuario a diferencia de las fallas de página que tienen que ser sincronizadas y requieren un despertar explícito o implícito, todos los demás eventos se entregan de forma asincrónica y el proceso no cooperativo se reanudará la ejecución tan pronto como el administrador de la falla de usuario ejecuta `read(2)`. El gestor de la falla de usuario debe sincronizar cuidadosamente llamadas a `UFFDIO_COPY` con el procesamiento de eventos.

El modelo asincrónico actual de la entrega de eventos es óptimo para las implementaciones de gestores de usuario no cooperativo de hilo.

Como Linux 5.7, userfaultfd es capaz de hacer un seguimiento sucio de página sincronizada utilizando el nuevo modo de registro de protección de escritura. Uno debe comprobar contra la característica bit `UFFD_FEATURE_PAGEFAULT_FLAG_WP` antes de usar esta función. Similar al modo de falta de usuario original, el modo de protección de escritura generará una notificación de usuario predeterminado cuando la página protegida está escrita. El usuario necesita resolver la falla de la página desprotegiendo el hilo defectuado y continuando la falla. Para más información, consulte la sección "Modo de protección de escritura por defecto de usuario".

Desde Linux 7.2, userfaultfd puede hacer seguimiento de protección de lectura-escritura, que atrapa cada acceso (leer o escribir) a una página presente dentro de un rango registrado. Uno debe comprobar en contra de la característica bit `UFFD_FEATURE_RWP` antes de usar esta característica, y opcionalmente negociar `UFFD_FEATURE_RWP_ASYNC` para tener permisos de página de auto-restore del núcleo sin enviar una notificación. Este modo está destinado a un seguimiento de inicio de trabajo por parte de los administradores de memoria VM y las páginas de llamadas independientes Para más información, consulte la sección "Modo de protección de lectura por defecto de Userfaultfd".

### Operación de Usuarios por defecto

Después de que el objeto userfaultfd se crea con `userfaultfd()`, la aplicación debe habilitarlo utilizando la operación `UFFDIO_API` `ioctl(2)`. Esta operación permite un apretón de manos de dos pasos entre el núcleo y el espacio de usuario para determinar qué versión `API` y características soporta el núcleo, y luego para habilitar esas características desea espacio de usuario. Esta operación debe realizarse antes de cualquiera de las otras operaciones `ioctl(2)` descritas a continuación (o esas operaciones fallan con el error `EINVAL`).

Después de un éxito `UFFDIO_API` operación, la aplicación luego registra rangos de direcciones de memoria utilizando el `UFFDIO_REGISTER` `ioctl(2)` después de la terminación exitosa de una `UFFDIO_REGISTER` operación, una falla de página que se produzca en el rango de memoria solicitado y que satisfaga el modo definido en el tiempo de registro, será remitida por el kernel a la aplicación del espacio-usuario. La aplicación puede entonces utilizar varios (por ejemplo, `UFFDIO_COPY`, `UFFDIO_ZEROPAGE`, o `UFFDIO_CONTINUE`) `ioctl(2)` operaciones para resolver la falla de la página.

Desde Linux 4.14, si la aplicación establece la función `UFFD_FEATURE_SIGBUS` utilizando la `UFFDIO_API` `ioctl(2)`, no se enviará notificación por defecto a la página al espacio de usuario. En lugar de ello, se entrega una señal `SIGBUS` al proceso de defectuación. Con esta función, el usuario puede ser utilizado para fines de robustez para simplemente capturar cualquier acceso a áreas dentro del rango de dirección registrado que no tienen páginas asignadas, sin tener que escuchar eventos de usuariofault. No se necesitará ningún monitor de usuario por defecto para tratar estos accesos de memoria. Por ejemplo, esta función puede ser útil para aplicaciones que quieran evitar que el núcleo se asignen automáticamente páginas y orificios de llenado en archivos de escaso cuando el agujero se accede a través de un mapeo de memoria.

La función `UFFD_FEATURE_SIGBUS` es heredada implícitamente a través de `fork(2)` si se utiliza en combinación con `UFFD_FEATURE_FORK`.

Los detalles de las diversas operaciones `ioctl(2)` se pueden encontrar en `ioctl_userfaultfd(2)`.

Desde Linux 4.11, eventos distintos a la página-predeterminada pueden habilitarse durante la operación `UFFDIO_API`.

Hasta Linux 4.11, userfaultfd se puede utilizar sólo con asignaciones anónimas de memoria privada. Desde Linux 4.11, userfaultfd también se puede utilizar con enormestlbfs y asignaciones de memoria compartidas.

### Modo de protección de escritura por defecto de usuario (desde Linux 5.7)

Desde Linux 5.7, userfaultfd admite el modo de protección de escritura para memoria anónima. El usuario necesita comprobar la disponibilidad de esta característica utilizando `UFFDIO_API` ioctl contra la característica bit `UFFD_FEATURE_PAGEFAULT_FLAG_WP` antes de usar esta función.

Desde Linux 5.19, el modo de protección de escritura también fue soportado en los tipos de memoria de shmem y bigtlbfs. Se puede detectar con la característica bit `UFFD_FEATURE_WP_HUGETLBFS_SHMEM`.

Para registrarse con el modo de protección de escritura por defecto del usuario, el usuario necesita iniciar el `UFFDIO_REGISTER` ioctl con el modo `UFFDIO_REGISTER_MODE_WP` set. Tenga en cuenta que es legal monitorear el mismo rango de memoria con múltiples modos. Por ejemplo, el usuario puede hacer `UFFDIO_REGISTER` con el modo establecido a `UFFDIO_REGISTER_MODE_MISSING | UFFDIO_REGISTER_MODE_WP`. Cuando sólo hay `UFFDIO_REGISTER_MODE_WP` registrado, el espacio de usuario no recibirá ninguna notificación cuando se escribe una página perdida. En cambio, el espacio-usuario recibirá una notificación por página de protección de escritura sólo cuando una página existente pero protegida por escrito se escribió.

Después de que el `UFFDIO_REGISTER` ioctl completó con `UFFDIO_REGISTER_MODE_WP` mode set, el usuario puede escribir-proteger cualquier memoria existente dentro del rango usando el ioctl `UFFDIO_WRITEPROTECT` donde `uffdio_writeprotect.mode` debe ser configurado a `UFFDIO_WRITEPROTECT_MODE_WP`.

Cuando ocurra un evento de protección de escritura, el espacio-usuario recibirá una notificación por página por defecto cuyo `uffd_msg.pagefault.flags` estará con `UFFD_PAGEFAULT_FLAG_WP` flag set. Nota: ya que solo los escritos pueden desencadenar este tipo de falla, las notificaciones de protección de escritura siempre tendrán el bit `UFFD_PAGEFAULT_FLAG_WRITE` junto con el bit `UFFD_PAGEFAULT_FLAG_WP`.

Para resolver una falla de página de protección de escritura, el usuario debe iniciar otro `UFFDIO_WRITEPROTECT` ioctl, cuyo `uffd_msg.pagefault.flags` debe tener el indicador `UFFDIO_WRITEPROTECT_MODE_WP` despejada en la página o rango defectuoso.

### Modo de falla menor de Usuario (desde Linux 5.13)

Desde Linux 5.13, userfaultfd admite el modo de falla menor. En este modo, los mensajes de falla no se producen para fallas importantes (donde la página estaba desaparecida), sino para fallas menores, donde existe una página en el caché de la página, pero las entradas de la tabla de página aún no están presentes. El usuario necesita comprobar la disponibilidad de esta característica utilizando la `UFFDIO_API` ioctl con los bits de características adecuados establecidos antes de usar esta característica: `UFFD_FEATURE_MINOR_HUGETLBFS` desde Linux 5.13, o `UFFD_FEATURE_MINOR_SHMEM` desde Linux 5.14.

Para registrarse con el modo de falla menor de usuario, el usuario necesita iniciar el `UFFDIO_REGISTER` ioctl con el modo `UFFD_REGISTER_MODE_MINOR` set.

Cuando se produce una falta menor, el espacio-usuario recibirá una notificación por página por defecto cuyo `uffd_msg.pagefault.flags` tendrá el conjunto de indicador `UFFD_PAGEFAULT_FLAG_MINOR`.

Para resolver un defecto de página menor, el manejador debe decidir si el contenido de la página existente debe ser modificado primero. Si es así, esto debe hacerse en el lugar a través de un segundo, mapa no registrado por usuariofd a la misma página de respaldo (por ejemplo, mediante la asignación del archivo shmem o bigtlbfs dos veces). Una vez que la página se considera "hasta la fecha", la falla puede resolverse iniciando un ioctl `UFFDIO_CONTINUE`, que instala las entradas de la tabla de página y (por defecto) despierta el hilo de fallas.

El modo de falla menor admite sólo la memoria de gran cantidad (ya que Linux 5.13) y la memoria de shmem (desde Linux 5.14).

### Modo de protección de lectura por defecto (desde Linux 7.2)

Desde Linux 7.2, userfaultfd admite el modo de protección de lectura-escritura. A diferencia del modo de protección de escritura, cada acceso —leer o escribir— a una página protegida genera una notificación de usuario por defecto. Funciona en mapas anónimos, shmem y bigtlbfs.

El usuario necesita comprobar la disponibilidad de esta función utilizando el `UFFDIO_API` ioctl contra el bit de la función `UFFD_FEATURE_RWP` antes de usar este modo. Ver `UFFDIO_API(2const)` para la secuencia de descubrimiento recomendada.

Para registrarse con el modo de protección de lectura de la página de usuario, el usuario necesita iniciar el `UFFDIO_REGISTER` ioctl con el modo `UFFDIO_REGISTER_MODE_RWP` set. `UFFDIO_REGISTER_MODE_RWP` no se puede combinar con `UFFDIO_REGISTER_MODE_WP`; sin embargo, se puede combinar con `UFFDIO_REGISTER_MODE_MISSING` cuando el callador también quiere notificaciones para las poblaciones de página frescas.

Después de la inscripción, el usuario puede leer-escribir-proteger cualquier memoria existente dentro del rango utilizando el `UFFDIO_RWPROTECT` ioctl donde `uffdio_rwprotect.mode` se establece a `UFFDIO_RWPROTECT_MODE_RWP`. La protección de lectura-escritura sólo afecta a páginas que actualmente están pobladas en el rango; las direcciones no pobladas permanecen impopuladas y caen a través del camino normal de página perdido en el primer acceso.

Para los mapas anónimos, la protección se conserva en la página de recuperación (los paseos marcadores en la entrada de intercambio) y la migración. Para mapas con shmem y archivos respaldados, la protección se disminuye cuando la página de respaldo es reclamada y debe ser re-armada por el llamante. La protección tampoco se conserva en operaciones que dejan explícitamente la página subyacente: `MADV_DONTNEED` en memoria anónima, agujero-punch en shmem, truncation de un archivo de mapeo. Los californadores deben re-arm el rango con `UFFDIO_RWPROTECT` después de cualquier operación de este tipo.

Cuando una falla de acceso ocurre en contra de una página protegida, el espacio del usuario recibirá una notificación por página por defecto cuyo campo `uffd_msg.pagefault.flags` tiene el conjunto `UFFD_PAGEFAULT_FLAG_RWP` bit.

Para resolver una falla de página de protección de lectura, el usuario inicia otro `UFFDIO_RWPROTECT` ioctl cuyo `uffdio_rwprotect.mode` tiene el indicador `UFFDIO_RWPROTECT_MODE_RWP` despejada. Esto restaura los permisos originales `VMA` en las páginas afectadas y despierta cualquier hilo bloqueado (a menos que `UFFDIO_RWPROTECT_MODE_DONTWAKE` también está establecido).

Si `UFFD_FEATURE_RWP_ASYNC` fue negociado junto a `UFFD_FEATURE_RWP`, el núcleo resuelve fallos de acceso en su lugar sin enviar una notificación: los permisos de página se restauran automáticamente y el hilo de falla continúa. Los calladores pueden posteriormente reconstruir qué páginas fueron tocadas inspeccionando el bit `PAGE_IS_ACCESSED` devuelto por el `PAGEMAP_SCAN` ioctl descrito en `ioctl_userfaultfd(2)` y `Documentation/admin-guide/mm/pagemap.rst` en la fuente Linux.

El modo asinc puede ser removido en tiempo de ejecución utilizando el `UFFDIO_SET_MODE` ioctl, que permite un solo conmutador de usuario por defecto entre detección de asinc y desalojo sincrónico sin reinscribir el rango.

### Lectura de la estructura de usuariofaultfd

Cada `read(2)` del descriptor de ficheros de userfaultfd devuelve una o más estructuras `uffd_msg`, cada una de las cuales describe un evento de página o un evento requerido para el uso de la falla de usuario no cooperativo:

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

Si hay varios eventos disponibles y el búfer suministrado es lo suficientemente grande, `read(2)` devuelve tantos eventos como se ajusten en el búfer suministrado. Si el búfer suministrado a `read(2)` es más pequeño que el tamaño de la estructura `uffd_msg`, el `read(2)` falla con el error `EINVAL`.

Los campos establecidos en la estructura `uffd_msg` son los siguientes:

`event`

: El tipo de evento. Dependiendo del tipo de evento, diferentes campos del sindicato `arg` representan los detalles necesarios para el procesamiento del evento. Los eventos no por página se generan sólo cuando la característica apropiada se habilita durante `API` apretón de manos con `UFFDIO_API` `ioctl(2)`.

: Los siguientes valores pueden aparecer en el campo `event`:

`UFFD_EVENT_PAGEFAULT` (desde Linux 4.3)

: Un evento por página. Los detalles por página se pueden encontrar en el campo `pagefault`.

`UFFD_EVENT_FORK` (desde Linux 4.11)

: Generado cuando el proceso de defectuación invoca `fork(2)` (o `clone(2)` sin el indicador `CLONE_VM`). Los detalles del evento están disponibles en el campo `fork`.

`UFFD_EVENT_REMAP` (desde Linux 4.11)

: Generado cuando el proceso de defectuación invoca `mremap(2)`. Los detalles del evento están disponibles en el campo `remap`.

`UFFD_EVENT_REMOVE` (desde Linux 4.11)

: Generado cuando el proceso de defectuación invoca `madvise(2)` con `MADV_DONTNEED` o `MADV_REMOVE` consejos. Los detalles del evento están disponibles en el campo `remove`.

`UFFD_EVENT_UNMAP` (desde Linux 4.11)

: Generado cuando el proceso de defectuación unmaps un rango de memoria, ya sea explícitamente utilizando `munmap(2)` o implícitamente durante `mmap(2)` o `mremap(2)`. Los detalles del evento están disponibles en el campo `remove`.

`pagefault.address`

: La dirección que provocó la falla de la página.

`pagefault.flags`

: Una máscara de indicadores que describen el evento. Para `UFFD_EVENT_PAGEFAULT`, la siguiente indicador puede aparecer:

`UFFD_PAGEFAULT_FLAG_WP`

: Si esta indicador está lista, entonces la culpa fue una falla de protección de escritura.

`UFFD_PAGEFAULT_FLAG_MINOR`

: Si esta indicador está fijada, entonces la culpa fue una falta menor.

`UFFD_PAGEFAULT_FLAG_RWP` (desde Linux 7.2)

: Si esta indicador está fijada, entonces la culpa fue una falla de protección de lectura.

`UFFD_PAGEFAULT_FLAG_WRITE`

: Si esta indicador está lista, entonces la culpa fue una falla de escritura.

Si no se fijan `UFFD_PAGEFAULT_FLAG_WP`, `UFFD_PAGEFAULT_FLAG_MINOR`, ni `UFFD_PAGEFAULT_FLAG_RWP`, entonces la culpa fue una falta perdida.

`pagefault.feat.pid`

: El ID de hilo que provocó la falla de la página.

`fork.ufd`

: El descriptor de archivos asociado con el objeto de usuario creado para el niño creado por `fork(2)`.

`remap.from`

: La dirección original del rango de memoria que fue rematada utilizando `mremap(2)`.

`remap.to`

: La nueva dirección del rango de memoria que fue rematada utilizando `mremap(2)`.

`remap.len`

: El tamaño original del rango de memoria que fue rematado utilizando `mremap(2)`.

`remove.start`

: La dirección de inicio del rango de memoria que fue liberado utilizando `madvise(2)` o sin etiquetar

`remove.end`

: La dirección final del rango de memoria que fue liberado utilizando `madvise(2)` o sin etiquetar

A `read(2)` en un descriptor de archivos de userfaultfd puede fallar con los siguientes errores:

`EINVAL`

: El objeto userfaultfd aún no ha sido habilitado usando la operación `UFFDIO_API` `ioctl(2)`

Si el indicador `O_NONBLOCK` está habilitada en la descripción de archivo abierta asociada, el descriptor de archivos de userfaultfd puede ser monitoreado con `poll(2)`, `select(2)`, y `epoll(7)`. Cuando hay eventos disponibles, el descriptor de archivos indica como legible. Si el indicador `O_NONBLOCK` no está habilitada, entonces `poll(2)` (siempre) indica que el archivo tiene una condición `POLLERR`, y `select(2)` indica el archivo des

## Valor de retorno

En caso de éxito, `userfaultfd()` devuelve un nuevo descriptor de archivos que se refiere al objeto userfaultfd. En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

## Errores

`EINVAL`

: Se especificó un valor no compatible en `flags`.

`EMFILE`

: Se ha alcanzado el límite de procesamiento por número de descriptores de archivos abiertos

`ENFILE`

: Se ha alcanzado el límite de todo el sistema en el número total de archivos abiertos.

`ENOMEM`

: La memoria del núcleo insuficiente estaba disponible.

`EPERM` (desde Linux 5.2)

: El callador no es privilegiado (no tiene la capacidad `CAP_SYS_PTRACE` en el espacio de nombres de usuario inicial), y `/proc/sys/vm/unprivileged_userfaultfd` tiene el valor 0.

## Estándares

Linux.

## Historia

Linux 4.3.

Se agregó soporte para enormes tlbfs y áreas de memoria compartidas y eventos no por página en Linux 4.11

El modo de protección de lectura-escritura (`UFFDIO_REGISTER_MODE_RWP`, `UFFD_FEATURE_RWP`, `UFFDIO_RWPROTECT`) se agregó en Linux 7.2, junto con `UFFD_FEATURE_RWP_ASYNC` y el modo de ejecución `UFFDIO_SET_MODE`.

## Notas

El mecanismo de usuariofaultfd puede utilizarse como alternativa a las técnicas tradicionales de pavimentación de espacio-usuario basadas en el uso de la señal `SIGSEGV` y `mmap(2)`. También se puede utilizar para implementar la restauración perezosa para mecanismos de control/restore, así como la migración post-copia para permitir (cercamente) ejecución sin interrupción al transferir máquinas virtuales y contenedores Linux de un host a otro.

## Fallos

Si la `UFFD_FEATURE_EVENT_FORK` está habilitada y una llamada al sistema de la familia `fork(2)` es interrumpida por una señal o falló, se puede crear un descriptor de usuario predeterminado de establo. En este caso, se entregará un espurio `UFFD_EVENT_FORK` al monitor de usuario.

## Ejemplos

El programa que aparece a continuación muestra el uso del mecanismo de usuariofaultfd. El programa crea dos hilos, uno de los cuales actúa como el manejador de página por defecto para el proceso, para las páginas en una región de página cero creada utilizando `mmap(2)`.

El programa toma un argumento de línea de comandos, que es el número de páginas que se crearán en un mapeo cuyos fallos de página se manejarán a través de userfaultfd. Después de crear un objeto de usuariofaultfd, el programa crea un mapeo privado anónimo del tamaño especificado y registra el rango de dirección de ese mapeo utilizando la operación `UFFDIO_REGISTER` `ioctl(2)`.

El hilo principal luego camina a través de las páginas de los bytes de tracción de mapas de páginas sucesivas. Debido a que las páginas no han sido accedidas, el primer acceso de un byte en cada página activará un evento de página por defecto en el descriptor de archivos de userfaultfd.

Cada uno de los eventos por página se maneja por el segundo hilo, que se sienta en una entrada de procesamiento de bucle del descriptor de archivo de userfaultfd. En cada iteración de bucle, el segundo hilo primero llama `poll(2)` para comprobar el estado del descriptor de archivos, y luego lee un evento del descriptor de archivo. Todos estos eventos deben ser `UFFD_EVENT_PAGEFAULT` eventos, que el hilo maneja copiando una página de datos en la región de fallas utilizando la `UFFDIO_COPY` `ioctl(2)` operación.

Lo siguiente es un ejemplo de lo que vemos al ejecutar el programa:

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

`Documentation/admin-guide/mm/userfaultfd.rst` en el árbol fuente del núcleo Linux

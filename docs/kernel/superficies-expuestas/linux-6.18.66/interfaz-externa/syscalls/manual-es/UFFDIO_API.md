# UFFDIO_API(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/UFFDIO_API.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2016, International Business Machines Corp.; Copyright 2016, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/UFFDIO_API.2const`; SHA-256 `c56b36e159aaef7074691d4ac73d79e4f44dff09634fa5c60ea0eaed5d0c4287`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 12; segmentos con conservación literal por fragmentos: 0.

## Nombre

`UFFDIO_API` - habilitar el funcionamiento del usuariofaultfd y realizar `API` handshake

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <linux/userfaultfd.h>  /* Definition of UFFD* constants */
#include <sys/ioctl.h>
```

```
int ioctl(int fd, UFFDIO_API, struct uffdio_api *argp);
```

```
#include <linux/userfaultfd.h>
```

```

```

```
struct uffdio_api {
    __u64 api;       /* Requested API version (input) */
    __u64 features;  /* Requested features (input/output) */
    __u64 ioctls;    /* Available ioctl() operations (output) */
};
```

## Descripción

Activar el funcionamiento del usuariofaultfd y realizar `API`handhake.

El campo `api` denota la versión `API` solicitada por la aplicación. El núcleo verifica que puede apoyar la versión solicitada `API`, y establece los campos `features` y `ioctls` para introducir máscaras que representan todas las características disponibles y las operaciones genéricas `ioctl(2)` disponibles.

Antes de Linux 4.11, el campo `features` debe ser inicializado a cero antes de la llamada a `UFFDIO_API`, y cero (es decir, no hay bits de características) se coloca en el campo `features` por el kernel al regreso de `ioctl(2)`.

Desde Linux 4.11, userfaultfd soporta funciones que deben ser activadas explícitamente. Para habilitar cualquiera de las características, es necesario establecer los bits de función correspondientes en `features` cuando se emite el `UFFDIO_API` ioctl.

Por razones históricas, se necesita un usuario temporal para probar lo que el usuario predeterminado cuenta con el núcleo soporta. La aplicación necesita crear un usuario temporal predeterminado, emitir un `UFFDIO_API` ioctl con `features` establecido a cero. Después de que el `UFFDIO_API` ioctl regrese con éxito, `features` debe contener todas las funciones de usuario que el kernel soporta. El usuario temporal cerrado después de que el probe sea seguro.

Si la aplicación establece bits de características sin soporte, el núcleo se dará cero a la estructura de `uffdio_api` devuelta y devolver `EINVAL`.

Los bits de características siguientes pueden ser fijados:

`UFFD_FEATURE_EVENT_FORK` (desde Linux 4.11)

: Cuando esta función está habilitada, los objetos de usuario predeterminados asociados con un proceso de padre se duplican en el proceso del niño durante `fork(2)` y se entrega un evento `UFFD_EVENT_FORK` al monitor de usuariofaultfd

`UFFD_FEATURE_EVENT_REMAP` (desde Linux 4.11)

: Si esta característica está habilitada, cuando el proceso de defectuación invoque `mremap(2)`, el monitor de usuariofaultfd recibirá un evento de tipo `UFFD_EVENT_REMAP`.

`UFFD_FEATURE_EVENT_REMOVE` (desde Linux 4.11)

: Si esta función está habilitada, cuando el proceso de defectuación llame a `madvise(2)` con el valor de consejo `MADV_DONTNEED` o `MADV_REMOVE` para liberar un área de memoria virtual el monitor de usuario por defecto recibirá un evento de tipo `UFFD_EVENT_REMOVE`.

`UFFD_FEATURE_EVENT_UNMAP` (desde Linux 4.11)

: Si esta función está habilitada, cuando el proceso de defectuación desmapa la memoria virtual explícitamente con `munmap(2)`, o implícitamente durante `mmap(2)` o `mremap(2)`, el monitor de usuario desprevendrá un evento de tipo `UFFD_EVENT_UNMAP`.

`UFFD_FEATURE_MISSING_HUGETLBFS` (desde Linux 4.11)

: Si se establece este bit de características, el núcleo admite la inscripción de rangos de usuariofaultfd en áreas de memoria virtual de bigtlbfs

`UFFD_FEATURE_MISSING_SHMEM` (desde Linux 4.11)

: Si se establece esta característica bit, el kernel admite registrar rangos de usuariofaultfd en áreas de memoria compartidas. Esto incluye todas las APIs de memoria compartida del kernel: memoria compartida del sistema V, `tmpfs(5)`, asignaciones compartidas de `/dev/zero`, `mmap(2)` con el conjunto de indicador `MAP_SHARED`, `memfd_create(2)`, etc.

`UFFD_FEATURE_SIGBUS` (desde Linux 4.14)

: Si se establece esta función, no se entregarán eventos por página (`UFFD_EVENT_PAGEFAULT`). En lugar de ello, se enviará una señal `SIGBUS` al proceso de defectuación. Las aplicaciones que utilicen esta función no requerirán el uso de un monitor de usuario por defecto para procesar los accesos de memoria a las regiones registradas con userfaultfd.

`UFFD_FEATURE_THREAD_ID` (desde Linux 4.14)

: Si se establece esta característica bit, `uffd_msg.pagefault.feat.ptid` se establecerá en el ID de hilo defectuada para cada mensaje predeterminado de página.

`UFFD_FEATURE_PAGEFAULT_FLAG_WP` (desde Linux 5.10)

: Si se establece esta característica bit, el usuariofaultfd soporta fallas de protección de escritura para memoria anónima. (Nota que el soporte de shmem / bigtlbfs se indica por una característica separada.)

`UFFD_FEATURE_MINOR_HUGETLBFS` (desde Linux 5.13)

: Si se establece este bit de características, el núcleo admite registrar rangos de usuario por defecto en modo menor en áreas de memoria respaldadas por enormestlbfs.

`UFFD_FEATURE_MINOR_SHMEM` (desde Linux 5.14)

: Si se establece este bit de características, el núcleo admite registrar rangos de usuario por defecto en modo menor en áreas de memoria respaldadas por el shmem.

`UFFD_FEATURE_EXACT_ADDRESS` (desde Linux 5.18)

: Si se establece este bit de características, `uffd_msg.pagefault.address` se establecerá en la dirección exacta de página por defecto que fue reportada por el hardware, y no enmascarará el offset dentro de la página. Tenga en cuenta que las versiones antiguas de Linux pueden indicar la dirección exacta, aunque el bit de la característica no esté fijado.

`UFFD_FEATURE_WP_HUGETLBFS_SHMEM` (desde Linux 5.19)

: Si se establece esta característica bit, el usuariofaultfd soporta fallas de protección de escritura para la memoria de enormestlbfs y shmem / tmpfs.

`UFFD_FEATURE_WP_UNPOPULATED` (desde Linux 6.4)

: Si se establece esta característica bit, el núcleo manejará memoria anónima de la misma manera que la memoria de archivo, permitiendo al usuario escribir-protect entradas de tabla de página no pobladas.

`UFFD_FEATURE_POISON` (desde Linux 6.6)

: Si se establece esta característica bit, el núcleo admite la resolución de fallos con el ioctl `UFFDIO_POISON`.

`UFFD_FEATURE_WP_ASYNC` (desde Linux 6.7)

: Si se establece este bit de características, las fallas de protección de escritura se resolverían asincrónicamente por el núcleo.

`UFFD_FEATURE_MOVE` (desde Linux 6.8)

: Si se establece esta característica bit, el núcleo admite la resolución de fallos con el ioctl `UFFDIO_MOVE`.

`UFFD_FEATURE_RWP` (desde Linux 7.2)

: Si se establece este bit de características, el núcleo admite el seguimiento de la protección de lectura y escritura, y el modo de registro `UFFDIO_REGISTER_MODE_RWP` y el ioctl `UFFDIO_RWPROTECT` están disponibles.

`UFFD_FEATURE_RWP_ASYNC` (desde Linux 7.2)

: Si se establece esta característica bit, el núcleo resolverá las fallas de protección de lectura en su lugar sin enviar una notificación, restaurará automáticamente los permisos de página y permitirá que el hilo defectuoso continúe. Esta parte requiere `UFFD_FEATURE_RWP` que se establezca en la misma llamada `UFFDIO_API`. El modo async también puede ser removido en tiempo de ejecución utilizando el `UFFDIO_SET_MODE(2const)` ioctl.

El campo `argp->ioctls` devuelto puede contener los siguientes bits:

`1 << _UFFDIO_API`

: La operación `UFFDIO_API` es compatible.

`1 << _UFFDIO_REGISTER`

: La operación `UFFDIO_REGISTER` es compatible.

`1 << _UFFDIO_UNREGISTER`

: La operación `UFFDIO_UNREGISTER` es compatible.

`1 << _UFFDIO_SET_MODE` (desde Linux 7.2)

: La operación `UFFDIO_SET_MODE` es compatible. Se trata de un ioctl de nivel de descriptor y se reporta una vez por userfaultfd, independiente de cualquier rango registrado.

## Valor de retorno

En caso de éxito, 0 es devuelto.

En caso de error, -1 es devuelto y `errno` se establece para indicar el error.

## Errores

`EFAULT`

: `argp` se refiere a una dirección que está fuera del espacio de dirección accesible del proceso invocante.

`EINVAL`

: La versión `API` solicitada en el campo `api` no es compatible con este kernel, o el campo `features` pasado al kernel incluye bits de características que no son compatibles con la versión actual del kernel.

`EINVAL`

: Una llamada anterior `UFFDIO_API` ya ha habilitado una o más características para este usuariofaultfd. Llamar a `UFFDIO_API` dos veces, la primera vez sin conjunto de características, se permite explícitamente según el apretón de manos de detección de dos pasos.

`EPERM`

: La función `UFFD_FEATURE_EVENT_FORK` fue habilitada, pero el proceso invocante no tiene la capacidad `CAP_SYS_PTRACE`.

## Estándares

Linux.

## Historia

Linux 4.3.

## Advertencias

Si se produce un error, el núcleo puede cero la estructura `uffdio_api` proporcionada. El callador debe tratar su contenido como no especificado, y reiniciarlo antes de volver a intentar otra llamada `UFFDIO_API`.

## Fallos

Para detectar las características de usuario disponibles y habilitar algún subconjunto de esas características, el descriptor de archivo de userfaultfd debe cerrarse después de la primera operación `UFFDIO_API` que las consultas cuentan con disponibilidad y reapertura antes de la segunda operación `UFFDIO_API` que permite realmente las características deseadas.

## Ejemplos

Vea `userfaultfd(2)`.

## Véase también

`ioctl(2)`, `ioctl_userfaultfd(2)`, `mmap(2)`, `userfaultfd(2)`

`linux.git/Documentation/admin-guide/mm/userfaultfd.rst`

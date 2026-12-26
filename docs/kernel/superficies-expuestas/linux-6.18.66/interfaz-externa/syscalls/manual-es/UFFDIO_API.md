# UFFDIO_API(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/UFFDIO_API.2const) · [Fuentes](../fuentes-man-pages.md)

**Cotejo directo completo por asistente, 22-12-2026 (CD-20261222-111). Revisión semántica humana pendiente.** Traducción inicial automática del 17-12-2026; cotejada y rectificada frente al original roff, conservando los bloques literales. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original. [Registro del cotejo](auditoria-semantica/cotejo-directo-111.md).

Autoría: Copyright 2016, International Business Machines Corp.; Copyright 2016, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/UFFDIO_API.2const`; SHA-256 `c56b36e159aaef7074691d4ac73d79e4f44dff09634fa5c60ea0eaed5d0c4287`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 12; segmentos con conservación literal por fragmentos: 0.

## Nombre

`UFFDIO_API` — habilitar el funcionamiento de userfaultfd y realizar la negociación de la API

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

Habilita el funcionamiento de userfaultfd y realiza la negociación de la API.

El campo `api` designa la versión de la API solicitada por la aplicación. El núcleo verifica que puede admitir la versión de la API solicitada y establece los campos `features` e `ioctls` a máscaras de bits que representan todas las características disponibles y las operaciones genéricas `ioctl(2)` disponibles.

Antes de Linux 4.11, el campo `features` debe inicializarse a cero antes de la llamada a `UFFDIO_API`, y el núcleo coloca un cero (es decir, ningún bit de característica) en el campo `features` al retornar de `ioctl(2)`.

Desde Linux 4.11, userfaultfd admite características que deben habilitarse explícitamente. Para habilitar cualquiera de ellas, deben establecerse los bits de característica correspondientes en `features` al realizar la operación ioctl `UFFDIO_API`.

Por razones históricas se necesita un userfaultfd temporal para sondear qué características de userfaultfd admite el núcleo. La aplicación debe crear un userfaultfd temporal y realizar una operación ioctl `UFFDIO_API` con `features` establecido a cero. Una vez que la operación ioctl `UFFDIO_API` retorna satisfactoriamente, `features` debe contener todas las características de userfaultfd que admite el núcleo. El userfaultfd temporal puede cerrarse sin riesgo después del sondeo.

Si la aplicación establece bits de características no admitidas, el núcleo pondrá a cero la estructura `uffdio_api` devuelta y devolverá `EINVAL`.

Pueden establecerse los siguientes bits de características:

`UFFD_FEATURE_EVENT_FORK` (desde Linux 4.11)

: Cuando se habilita esta característica, los objetos userfaultfd asociados a un proceso padre se duplican en el proceso hijo durante `fork(2)` y se entrega un evento `UFFD_EVENT_FORK` al monitor de userfaultfd.

`UFFD_FEATURE_EVENT_REMAP` (desde Linux 4.11)

: Si se habilita esta característica, cuando el proceso que provoca el fallo invoca `mremap(2)`, el monitor de userfaultfd recibe un evento de tipo `UFFD_EVENT_REMAP`.

`UFFD_FEATURE_EVENT_REMOVE` (desde Linux 4.11)

: Si se habilita esta característica, cuando el proceso que provoca el fallo llama a `madvise(2)` con el valor de recomendación `MADV_DONTNEED` o `MADV_REMOVE` para liberar un área de memoria virtual, el monitor de userfaultfd recibe un evento de tipo `UFFD_EVENT_REMOVE`.

`UFFD_FEATURE_EVENT_UNMAP` (desde Linux 4.11)

: Si se habilita esta característica, cuando el proceso que provoca el fallo elimina un mapeo de memoria virtual, ya sea explícitamente mediante `munmap(2)` o implícitamente durante `mmap(2)` o `mremap(2)`, el monitor de userfaultfd recibe un evento de tipo `UFFD_EVENT_UNMAP`.

`UFFD_FEATURE_MISSING_HUGETLBFS` (desde Linux 4.11)

: Si se establece este bit de característica, el núcleo admite registrar rangos de userfaultfd en áreas de memoria virtual de hugetlbfs.

`UFFD_FEATURE_MISSING_SHMEM` (desde Linux 4.11)

: Si se establece este bit de característica, el núcleo admite registrar rangos de userfaultfd en áreas de memoria compartida. Esto incluye todas las API de memoria compartida del núcleo: memoria compartida System V, `tmpfs(5)`, mapeos compartidos de `/dev/zero`, `mmap(2)` con el indicador `MAP_SHARED` establecido, `memfd_create(2)`, etc.

`UFFD_FEATURE_SIGBUS` (desde Linux 4.14)

: Si se establece este bit de característica, no se entregará ningún evento de fallo de página (`UFFD_EVENT_PAGEFAULT`). En su lugar se enviará una señal `SIGBUS` al proceso que provoca el fallo. Las aplicaciones que utilicen esta característica no necesitarán un monitor de userfaultfd para procesar los accesos a memoria en las regiones registradas con userfaultfd.

`UFFD_FEATURE_THREAD_ID` (desde Linux 4.14)

: Si se establece este bit de característica, `uffd_msg.pagefault.feat.ptid` se establecerá al identificador del hilo que ha sufrido el fallo para cada mensaje de fallo de página.

`UFFD_FEATURE_PAGEFAULT_FLAG_WP` (desde Linux 5.10)

: Si se establece este bit de característica, userfaultfd admite fallos por protección contra escritura en memoria anónima. (Nótese que la compatibilidad con shmem/hugetlbfs se indica mediante una característica separada).

`UFFD_FEATURE_MINOR_HUGETLBFS` (desde Linux 5.13)

: Si se establece este bit de característica, el núcleo admite registrar rangos de userfaultfd en modo minor (fallos menores) en áreas de memoria respaldadas por hugetlbfs.

`UFFD_FEATURE_MINOR_SHMEM` (desde Linux 5.14)

: Si se establece este bit de característica, el núcleo admite registrar rangos de userfaultfd en modo minor en áreas de memoria respaldadas por shmem.

`UFFD_FEATURE_EXACT_ADDRESS` (desde Linux 5.18)

: Si se establece este bit de característica, `uffd_msg.pagefault.address` se establecerá a la dirección exacta del fallo de página comunicada por el hardware, sin enmascarar el desplazamiento dentro de la página. Nótese que las versiones antiguas de Linux también podrían indicar la dirección exacta, aunque el bit de característica no esté establecido.

`UFFD_FEATURE_WP_HUGETLBFS_SHMEM` (desde Linux 5.19)

: Si se establece este bit de característica, userfaultfd admite fallos por protección contra escritura en memoria hugetlbfs y shmem/tmpfs.

`UFFD_FEATURE_WP_UNPOPULATED` (desde Linux 6.4)

: Si se establece este bit de característica, el núcleo tratará la memoria anónima del mismo modo que la memoria respaldada por archivos, permitiendo al usuario proteger contra escritura entradas no pobladas de las tablas de páginas.

`UFFD_FEATURE_POISON` (desde Linux 6.6)

: Si se establece este bit de característica, el núcleo admite resolver fallos mediante la operación ioctl `UFFDIO_POISON`.

`UFFD_FEATURE_WP_ASYNC` (desde Linux 6.7)

: Si se establece este bit de característica, los fallos por protección contra escritura serían resueltos de forma asíncrona por el núcleo.

`UFFD_FEATURE_MOVE` (desde Linux 6.8)

: Si se establece este bit de característica, el núcleo admite resolver fallos mediante la operación ioctl `UFFDIO_MOVE`.

`UFFD_FEATURE_RWP` (desde Linux 7.2)

: Si se establece este bit de característica, el núcleo admite el seguimiento de la protección de lectura y escritura, y pasan a estar disponibles el modo de registro `UFFDIO_REGISTER_MODE_RWP` y la operación ioctl `UFFDIO_RWPROTECT`.

`UFFD_FEATURE_RWP_ASYNC` (desde Linux 7.2)

: Si se establece este bit de característica, el núcleo resolverá los fallos por protección de lectura y escritura en el propio lugar, sin entregar una notificación, restaurando automáticamente los permisos de página y permitiendo que continúe el hilo que ha sufrido el fallo. Este bit requiere que `UFFD_FEATURE_RWP` esté establecido en la misma llamada a `UFFDIO_API`. El modo asíncrono también puede activarse o desactivarse en tiempo de ejecución mediante la operación ioctl `UFFDIO_SET_MODE(2const)`.

El campo devuelto `argp->ioctls` puede contener los siguientes bits:

`1 << _UFFDIO_API`

: Se admite la operación `UFFDIO_API`.

`1 << _UFFDIO_REGISTER`

: Se admite la operación `UFFDIO_REGISTER`.

`1 << _UFFDIO_UNREGISTER`

: Se admite la operación `UFFDIO_UNREGISTER`.

`1 << _UFFDIO_SET_MODE` (desde Linux 7.2)

: Se admite la operación `UFFDIO_SET_MODE`. Es una operación ioctl a nivel de descriptor de archivo, y se comunica una vez por cada userfaultfd, con independencia de cualquier rango registrado.

## Valor de retorno

En caso de éxito se devuelve 0.

En caso de error se devuelve -1 y se establece `errno` para indicar el error.

## Errores

`EFAULT`

: `argp` hace referencia a una dirección que está fuera del espacio de direcciones accesible del proceso llamante.

`EINVAL`

: La versión de la API solicitada en el campo `api` no es admitida por este núcleo, o el campo `features` pasado al núcleo incluye bits de características que no admite la versión actual del núcleo.

`EINVAL`

: Una llamada anterior a `UFFDIO_API` ya habilitó una o más características para este userfaultfd. Se permite explícitamente llamar a `UFFDIO_API` dos veces, la primera sin ninguna característica establecida, de acuerdo con la negociación de detección de características en dos pasos.

`EPERM`

: Se habilitó la característica `UFFD_FEATURE_EVENT_FORK`, pero el proceso llamante no posee la capacidad `CAP_SYS_PTRACE`.

## Estándares

Linux.

## Historia

Linux 4.3.

## Advertencias

Si se produce un error, el núcleo puede poner a cero la estructura `uffdio_api` proporcionada. El llamante debe considerar su contenido como no especificado y reinicializarla antes de volver a intentar otra llamada a `UFFDIO_API`.

## Fallos

Para detectar las características disponibles de userfaultfd y habilitar un subconjunto de ellas, debe cerrarse el descriptor de archivo de userfaultfd tras la primera operación `UFFDIO_API` que consulta la disponibilidad de las características, y volver a abrirse antes de la segunda operación `UFFDIO_API` que habilita efectivamente las características deseadas.

## Ejemplos

Véase `userfaultfd(2)`.

## Véase también

`ioctl(2)`, `ioctl_userfaultfd(2)`, `mmap(2)`, `userfaultfd(2)`

`linux.git/Documentation/admin-guide/mm/userfaultfd.rst`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->

# capget(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/capget.2) · [Fuentes](../fuentes-man-pages.md)

**Cotejo directo por el asistente el 18-12-2026.** Traducción automática inicial del 17-12-2026. [Informe del lote](auditoria-semantica/cotejo-directo-030.md). Quedan pendientes la revisión humana y la validación en Linux 6.18.66. Pueden persistir errores. Para decisiones de autorización o ABI debe consultarse el original.

Autoría: Copyright, Andrew Morgan <morgan@kernel.org>; Copyright 2006-2008, Michael Kerrisk <tmk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [GPL-1.0-or-later](licencias/GPL-1.0-or-later.txt)

Fuente exacta: `man/man2/capget.2`; SHA-256 `e2bd9b1c43506c7c71bdbd38c62a6640f7e86a59191219d93c7b34380fa9b330`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 9; segmentos con conservación literal por fragmentos: 2.

## Nombre

`capget`, `capset` — consultar y establecer las capacidades de uno o varios hilos

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <linux/capability.h> /* Definition of CAP_* and
                                 _LINUX_CAPABILITY_* constants */
#include <sys/syscall.h>      /* Definition of SYS_* constants */
#include <unistd.h>
```

```
int syscall(SYS_capget, cap_user_header_t hdrp,
            cap_user_data_t datap);
int syscall(SYS_capset, cap_user_header_t hdrp,
            const cap_user_data_t datap);
```

**Nota.** glibc no proporciona funciones envoltorio para estas llamadas al sistema, por lo que es necesario utilizar `syscall(2)`.

## Descripción

Estas dos llamadas al sistema constituyen la interfaz directa del núcleo para consultar y modificar las capacidades de los hilos. Son específicas de Linux. Es probable que la API del núcleo cambie y que cada revisión amplíe estas interfaces, en particular el formato de los tipos `cap_user_*_t`. Los programas antiguos seguirán funcionando.

Siempre que sea posible, las aplicaciones deben utilizar las interfaces portables `cap_set_proc(3)` y `cap_get_proc(3)`. Véanse las notas.

### Detalles de la implementación actual

Con la salvedad anterior, las estructuras del núcleo se definen de la siguiente manera.

```
#define _LINUX_CAPABILITY_VERSION_1  0x19980330
#define _LINUX_CAPABILITY_U32S_1     1

        /* V2 added in Linux 2.6.25; deprecated */
#define _LINUX_CAPABILITY_VERSION_2  0x20071026
#define _LINUX_CAPABILITY_U32S_2     2

        /* V3 added in Linux 2.6.26 */
#define _LINUX_CAPABILITY_VERSION_3  0x20080522
#define _LINUX_CAPABILITY_U32S_3     2
typedef struct __user_cap_header_struct {

   __u32 version;

   int pid;
} *cap_user_header_t;
typedef struct __user_cap_data_struct {

   __u32 effective;

   __u32 permitted;

   __u32 inheritable;
} *cap_user_data_t;
```

Los campos `effective`, `permitted` e `inheritable` son máscaras de bits de las capacidades definidas en `capabilities(7)`. Los valores `CAP_*` son índices de bit. Para incorporar una capacidad a la máscara mediante OR bit a bit, hay que desplazar un bit a la posición correspondiente. Para declarar las estructuras que se pasan a la llamada al sistema deben utilizarse los nombres `struct __user_cap_header_struct` y `struct __user_cap_data_struct`, ya que los nombres definidos mediante `typedef` designan punteros.

Los núcleos anteriores a Linux 2.6.25 prefieren conjuntos de capacidades de 32 bits con la versión `_LINUX_CAPABILITY_VERSION_1`. Linux 2.6.25 incorporó conjuntos de 64 bits con `_LINUX_CAPABILITY_VERSION_2`. Para corregir un problema de la API, Linux 2.6.26 introdujo `_LINUX_CAPABILITY_VERSION_3`.

Los conjuntos de 64 bits utilizan `datap[0]` y `datap[1]`. Los de 32 bits solo utilizan `datap[0]`.

El comportamiento de estas llamadas varía ligeramente en los núcleos que admiten capacidades de archivo (capacidades del VFS). Esta función se incorporó como opción en Linux 2.6.24 y pasó a ser obligatoria en Linux 2.6.33.

Con `capget()` se pueden consultar las capacidades de cualquier proceso indicando su identificador de proceso en `hdrp->pid`. Para más detalles sobre los datos, véase `capabilities(7)`.

### Con capacidades del VFS

El VFS utiliza un atributo extendido de archivo (véase `xattr(7)`) para asociar capacidades a los ejecutables. Este modelo de privilegios deja obsoleto el mecanismo del núcleo que permitía a un proceso modificar de forma asíncrona las capacidades de otro. En estos núcleos, `capset()` solo admite en `hdrp->pid` el valor 0 o, de forma equivalente, el valor devuelto por `gettid(2)`.

### Sin capacidades del VFS

En núcleos antiguos que carecen de esta función, un hilo con la capacidad `CAP_SETPCAP` puede utilizar `capset()` para modificar tanto sus propias capacidades como las de otros hilos.

Si `hdrp->pid` es 0, la llamada actúa sobre el hilo que la invoca. En otro caso, actúa sobre el hilo identificado por ese campo. Para un proceso de un solo hilo se puede indicar el identificador de proceso tradicional. Para un hilo de un proceso con varios hilos se necesita un identificador de hilo como el que devuelve `gettid(2)`.

En estos núcleos, `capset()` admite además dos casos especiales para `pid`.

- Con `-1`, el cambio afecta a todos los hilos excepto al que llama y a `init(1)`.
- Con un valor inferior a `-1`, el cambio afecta a todos los miembros del grupo de procesos cuyo identificador es `-pid`.

## Valor de retorno

En caso de éxito se devuelve 0. En caso de error se devuelve -1 y se establece `errno` para indicar el error.

Si se indica una versión no admitida, las llamadas fallan con `EINVAL` y escriben en `hdrp->version` el valor `_LINUX_CAPABILITY_VERSION_?` que prefiere el núcleo. Así se puede averiguar qué versión del formato de capacidades prefiere el núcleo actual.

## Errores

- `EFAULT`. Dirección de memoria incorrecta. `hdrp` no puede ser `NULL`. Solo se permite que `datap` sea `NULL` cuando se intenta averiguar qué versión del formato de capacidades prefiere el núcleo.
- `EINVAL`. Uno de los argumentos no es válido.
- `EPERM`. Se intentó añadir una capacidad al conjunto permitido o activar en el conjunto efectivo una capacidad ausente del conjunto permitido.
- `EPERM`. Se intentó añadir una capacidad al conjunto heredable y se cumplía alguna de estas condiciones.
  - La capacidad quedaba fuera del conjunto límite (*bounding set*) del hilo que llama.
  - La capacidad faltaba en el conjunto permitido del hilo y este carecía de `CAP_SETPCAP` en su conjunto efectivo.
- `EPERM`. El hilo intentó modificar con `capset()` las capacidades de otro hilo sin privilegios suficientes. En núcleos con capacidades del VFS esta operación siempre está prohibida. En los que carecen de ellas se requiere `CAP_SETPCAP`. Debido a un fallo anterior a Linux 2.6.11, un hilo sin esta capacidad también podía recibir este error al intentar cambiar sus propias capacidades si indicaba en `pid` un valor distinto de 0 (el devuelto por `getpid(2)`) en vez de 0.
- `ESRCH`. El hilo indicado no existe.

## Estándares

Linux.

## Notas

La biblioteca [libcap](https://kernel.googlesource.com/pub/scm/libs/libcap/libcap.git/) proporciona la interfaz portable para consultar y modificar capacidades.

**Nota editorial de navegación (26-12-2026):** el enlace histórico del original de man-pages 6.20, `http://git.kernel.org/cgit/linux/kernel/git/morgan/libcap.git`, devolvió HTTP 404. Se conserva literalmente aquí y en el original; el enlace operativo apunta al espejo del repositorio upstream de libcap identificado en su [README histórico de libcap 2.53](https://kernel.googlesource.com/pub/scm/linux/kernel/git/morgan/libcap/+/refs/tags/libcap-2.53/README). No se cambia el significado de la referencia ni se certifica una versión del software.

## Véase también

`clone(2)`, `gettid(2)`, `capabilities(7)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->

# capget(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/capget.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright, Andrew Morgan <morgan@kernel.org>; Copyright 2006-2008, Michael Kerrisk <tmk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [GPL-1.0-or-later](licencias/GPL-1.0-or-later.txt)

Fuente exacta: `man/man2/capget.2`; SHA-256 `e2bd9b1c43506c7c71bdbd38c62a6640f7e86a59191219d93c7b34380fa9b330`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 9; segmentos con conservación literal por fragmentos: 2.

## Nombre

`capget, capset` - set/get capabilities of thread(s)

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

`Note`: glibc no proporciona envolturas para estas llamadas al sistema, lo que requiere el uso de `syscall(2)`.

## Descripción

Estas dos llamadas de sistema son la interfaz de núcleo bruto para obtener y configurar capacidades de hilo. No sólo son estas llamadas específicas de sistema a Linux, pero el kernel `API` es probable que cambie y use estas llamadas de sistema (en particular el formato de los tipos `cap_user_`_t*) está sujeto a extensión con cada revisión del kernel, pero los programas antiguos seguirán funcionando.

Las interfaces portátiles son `cap_set_proc(3)` y `cap_get_proc(3)`; si es posible, debe utilizar esas interfaces en aplicaciones; véase `NOTES`.

### Datos actuales

Ahora que se le ha advertido, algunos detalles del kernel actual. Las estructuras se definen como sigue.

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

Los campos `effective`, `permitted` y `inheritable` son máscaras de bit de las capacidades definidas en `capabilities(7)`. Tenga en cuenta que los valores `CAP_`* son índices de bits y necesitan ser desviados antes de ORing en los campos de bits. Para definir las estructuras para pasar a la llamada al sistema, usted tiene que utilizar los nombres `struct __user_cap_header_struct` y `struct __user_cap_data_struct` porque los tipos son sólo punteros.

Los kernels anteriores a Linux 2.6.25 prefieren 32-bit con la versión `_LINUX_CAPABILITY_VERSION_1`. Linux 2.6.25 agregó 64-bit conjuntos de capacidades, con la versión `_LINUX_CAPABILITY_VERSION_2`. Sin embargo, hubo un `API` glitch, y Linux 2.6.26 agregó `_LINUX_CAPABILITY_VERSION_3` para solucionar el problema.

Tenga en cuenta que las capacidades 64-bit utilizan `datap[0]` y `datap[1]`, mientras que las capacidades 32-bit solo utilizan `datap[0]`.

En los núcleos que soportan las capacidades de archivo (apoyo de capacidades`VFS`), estas llamadas al sistema se comportan ligeramente de forma diferente. Este soporte se agregó como opción en Linux 2.6.24, y se fijó (no opcional) en Linux 2.6.33.

Para `capget()`llamadas, se puede probar las capacidades de cualquier proceso especificando su ID de proceso con el valor de campo `hdrp->pid`.

Para más información sobre los datos, consulte `capabilities(7)`.

### Con `VFS` soporte de capacidades

`VFS` capacidades emplean un atributo extendido de archivo (ver `xattr(7)`) para permitir que las capacidades se anexen a ejecutables. Este modelo de privilegio obsoleta el soporte del kernel para un proceso estableciendo asincrónicamente las capacidades de otro. Es decir, en los núcleos que tienen soporte de capacidades `VFS`, al llamar `capset()`, los únicos valores permitidos para `hdrp->pid` son 0 o, equivalentemente, el valor de retorno por `gettid(2)`.

### Sin `VFS` soporte de capacidades

En núcleos antiguos que no proporcionan `VFS` Apoyo a las capacidades `capset()` si el que llama tiene el `CAP_SETPCAP` la capacidad, ser utilizado para cambiar no sólo las propias capacidades del callador, sino también las capacidades de otros hilos. La llamada funciona en las capacidades del hilo especificado por el `pid` de la `hdrp` cuando eso no es cero, o en las capacidades del hilo invocante si `pid` es 0. Si `pid` se refiere a un proceso de un solo hilo, entonces `pid` puede ser especificado como un ID de proceso tradicional; operar en un hilo de un proceso multihilo requiere un ID de hilo del tipo devuelto por `gettid(2)`. Para `capset()`, `pid` también puede ser: -1, lo que significa realizar el cambio en todos los hilos excepto el callador y `init(1)`; o un valor inferior a -1, en cuyo caso el cambio se aplica a todos los miembros del grupo de proceso cuyo ID es `-pid`.

## Valor de retorno

En caso de éxito, se devuelve cero. En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

Las llamadas fallan con el error `EINVAL`, y se establece el campo `version` de `hdrp` al valor preferido del kernel de `_LINUX_CAPABILITY_VERSION_?` cuando se especifica un valor `version` no soportado. De esta manera, se puede probar cuál es la revisión de la capacidad preferida actual.

## Errores

`EFAULT`

: Mala dirección de memoria. `hdrp` no debe ser `NULL`. `datap` puede ser `NULL` sólo cuando el usuario está tratando de determinar el formato de versión de la capacidad preferida soportado por el kernel.

`EINVAL`

: Uno de los argumentos fue inválido.

`EPERM`

: Se intentó añadir una capacidad al conjunto permitido, o establecer una capacidad en el conjunto efectivo que no está en el conjunto permitido.

`EPERM`

: Se intentó añadir una capacidad al conjunto hereditario, y tampoco:

•

: esa capacidad no estaba en el conjunto de atado del callador; o

•

: la capacidad no estaba en el set permitido del callador y el callador carecía de la capacidad `CAP_SETPCAP` en su conjunto efectivo.

`EPERM`

: El callador intentó usar `capset()` para modificar las capacidades de un hilo aparte de sí mismo, pero carecía de privilegio suficiente. `VFS` capacidades, esto nunca se permite. Para los núcleos que faltan `VFS` apoyo, el `CAP_SETPCAP` (Un error en los núcleos antes de Linux 2.6.11 significa que este error también podría ocurrir si un hilo sin esta capacidad trató de cambiar sus propias capacidades especificando el `pid` el valor de retorno por el `getpid(2)`) en lugar de 0.)

`ESRCH`

: No hay tal hilo.

## Estándares

Linux.

## Notas

La interfaz portátil a las funciones de consulta y configuración de la capacidad es proporcionada por la biblioteca `libcap` y está disponible aquí:

<`http://git.kernel.org/cgit/linux/kernel/git/morgan/libcap.git`>

## Véase también

`clone(2)`, `gettid(2)`, `capabilities(7)`

# mount_setattr(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/mount_setattr.2) · [Fuentes](../fuentes-man-pages.md)

**Cotejo directo por el asistente el 20-12-2026.** Traducción automática inicial del 17-12-2026. [Informe del lote y comprobaciones del ejemplo](auditoria-semantica/cotejo-directo-070.md). Quedan pendientes la revisión humana y la validación en Linux 6.18.66. Para decisiones de autorización o ABI debe consultarse el original.

Autoría: Copyright 2021, Christian Brauner <brauner@kernel.org>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/mount_setattr.2`; SHA-256 `1581b5f9dc67256418e6e720153e6ea555ad0b1f72bc9dd027c7ff243424c37b`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 11; segmentos con conservación literal por fragmentos: 4.

## Nombre

`mount_setattr` - cambiar las propiedades de un montaje o árbol de montajes

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <fcntl.h>       /* Definition of AT_* constants */
#include <sys/mount.h>
```

```
int mount_setattr(int dirfd, const char *path, unsigned int flags,
                  struct mount_attr *attr, size_t size);
```

## Descripción

`mount_setattr()` forma parte del conjunto de llamadas de Linux que gestionan montajes mediante descriptores de archivo.

Permite cambiar las propiedades de un montaje o de todo un árbol de montajes. Si `path` es una ruta relativa, se interpreta tomando como base el directorio al que apunta el descriptor `dirfd`. Si `dirfd` tiene el valor especial `AT_FDCWD`, la base es el directorio de trabajo actual del proceso que llama. Si `path` es la cadena vacía y `flags` incluye `AT_EMPTY_PATH`, se modifican las propiedades del montaje identificado por `dirfd`. Véase en `openat(2)` la explicación de la utilidad de `dirfd`.

Para admitir ampliaciones futuras, `mount_setattr()` usa una estructura extensible (`struct mount_attr`). Las ampliaciones que no consistan en indicadores se implementarán añadiendo campos al final de la estructura. Cuando un campo nuevo vale cero, el núcleo actúa como si ese campo no existiera. Por ello, **es obligatorio inicializar la estructura a cero**. Véase «Extensibilidad» en «Notas».

Por lo general, se debe pasar `sizeof(struct mount_attr)` en `size`. Si el núcleo admite una versión ampliada de `struct mount_attr` y la aplicación no necesita las funciones nuevas, puede pasar la estructura ampliada junto con el tamaño de una versión anterior. Así, el núcleo evita copiar la parte final que no se utiliza. Cada ampliación que cambie el tamaño de `struct mount_attr` dará lugar a una definición de la forma `MOUNT_ATTR_SIZE_VER` seguida del número de versión. Por ejemplo, `MOUNT_ATTR_SIZE_VER0` indica el tamaño de la versión inicial.

El argumento `flags` permite modificar la resolución de la ruta y el alcance de la operación. Se admiten los siguientes valores.

`AT_EMPTY_PATH`

: Si `path` es la cadena vacía, modifica las propiedades del montaje al que se refiere el propio `dirfd`.

`AT_RECURSIVE`

: Modifica las propiedades de todo el árbol de montajes.

`AT_SYMLINK_NOFOLLOW`

: Si el último componente de la ruta es un enlace simbólico, no lo sigue.

`AT_NO_AUTOMOUNT`

: Evita activar montajes automáticos.

El argumento `attr` de `mount_setattr()` apunta a una estructura `mount_attr`, descrita en `mount_attr(2type)`.

Los campos `attr_set` y `attr_clr` indican qué propiedades se deben activar y desactivar, respectivamente, en el montaje o árbol de montajes.

El núcleo primero desactiva los indicadores de `attr_clr` y después activa los de `attr_set`. Considérese la siguiente configuración.

```
struct mount_attr attr = {

    .attr_clr = MOUNT_ATTR_NOEXEC | MOUNT_ATTR_NODEV,

    .attr_set = MOUNT_ATTR_RDONLY | MOUNT_ATTR_NOSUID,
};
```

Equivale a realizar las siguientes operaciones.

```
unsigned int current_mnt_flags = mnt->mnt_flags;
/*

 * Clear all flags set in .attr_clr,

 * clearing MOUNT_ATTR_NOEXEC and MOUNT_ATTR_NODEV.

 */
current_mnt_flags &= ~attr->attr_clr;
/*

 * Now set all flags set in .attr_set,

 * applying MOUNT_ATTR_RDONLY and MOUNT_ATTR_NOSUID.

 */
current_mnt_flags |= attr->attr_set;
mnt->mnt_flags = current_mnt_flags;
```

El montaje o árbol de montajes queda en modo de solo lectura, con la restricción sobre programas con los bits set-user-ID y set-group-ID. Se permite ejecutar programas y acceder a dispositivos.

> **Nota de cotejo.** El resumen del ejemplo en el original habla de bloquear la ejecución de programas con esos bits. La definición de `MOUNT_ATTR_NOSUID` que sigue precisa que se ignora su efecto y el de las capacidades del archivo. La prohibición de ejecutar programas corresponde a `MOUNT_ATTR_NOEXEC`, que aquí se desactiva.

Una vez aplicados los cambios, la operación es idempotente. Repetirla con los mismos indicadores en `attr_clr` y `attr_set` deja los atributos en el mismo estado.

Los campos `attr_set` y `attr_clr` admiten los siguientes atributos, con las restricciones que se indican en cada caso.

`MOUNT_ATTR_RDONLY`

: En `attr_set`, pone el montaje en modo de solo lectura. En `attr_clr`, retira ese atributo si estaba activo.

`MOUNT_ATTR_NOSUID`

: En `attr_set`, hace que al ejecutar programas en este montaje se ignoren los bits set-user-ID y set-group-ID y las capacidades de los archivos. En `attr_clr`, elimina esta restricción si estaba activa.

`MOUNT_ATTR_NODEV`

: En `attr_set`, impide el acceso a dispositivos a través de este montaje. En `attr_clr`, elimina esa restricción.

`MOUNT_ATTR_NOEXEC`

: En `attr_set`, impide ejecutar programas en este montaje. En `attr_clr`, elimina esa restricción.

`MOUNT_ATTR_NOSYMFOLLOW`

: En `attr_set`, impide seguir enlaces simbólicos en este montaje. En `attr_clr`, elimina esa restricción.

`MOUNT_ATTR_NODIRATIME`

: En `attr_set`, impide actualizar la marca de tiempo del último acceso a los directorios del montaje. En `attr_clr`, elimina esa restricción. `MOUNT_ATTR_NODIRATIME` puede combinarse con otros ajustes de tiempo de acceso y está implícito en `noatime`. Los demás ajustes de tiempo de acceso se excluyen entre sí.

`MOUNT_ATTR__ATIME`

: La máscara `MOUNT_ATTR__ATIME` delimita los bits que codifican los modos de actualización del tiempo de acceso. Los valores que se describen a continuación forman una enumeración que incluye el cero. Aunque no son indicadores independientes como `MOUNT_ATTR_NOEXEC`, se pasan en `attr_set` y `attr_clr` por coherencia con `fsmount(2)`, que introdujo esta convención.

: Para cambiar de modo hay que indicar el valor deseado en `attr_set` e incluir la máscara completa `MOUNT_ATTR__ATIME` en `attr_clr`. El núcleo comprueba que en `attr_clr` estén activados todos los bits de la máscara o ninguno. Si la máscara está ausente de `attr_clr`, el núcleo comprueba que `attr_set` tampoco tenga activado ningún bit de ese campo.

`MOUNT_ATTR_RELATIME`

: Al acceder a un archivo a través de este montaje, se actualiza la marca del último acceso (`atime`) solo si su valor actual es anterior o igual a la hora de la última modificación del archivo (`mtime`) o a la del último cambio de estado (`ctime`).

: Para seleccionar este modo en el montaje o árbol de montajes, indique `MOUNT_ATTR_RELATIME` en `attr_set` y `MOUNT_ATTR__ATIME` en `attr_clr`.

`MOUNT_ATTR_NOATIME`

: Suprime la actualización del tiempo de acceso para todos los tipos de archivo de este montaje.

: Para seleccionar este modo en el montaje o árbol de montajes, indique `MOUNT_ATTR_NOATIME` en `attr_set` y `MOUNT_ATTR__ATIME` en `attr_clr`.

`MOUNT_ATTR_STRICTATIME`

: Actualiza siempre la marca del último acceso (`atime`) al acceder a los archivos de este montaje.

: Para seleccionar este modo en el montaje o árbol de montajes, indique `MOUNT_ATTR_STRICTATIME` en `attr_set` y `MOUNT_ATTR__ATIME` en `attr_clr`.

`MOUNT_ATTR_IDMAP`

: En `attr_set`, crea un montaje con mapeo de identificadores. Se toma el mapeo del espacio de nombres de usuario indicado por `userns_fd` y se asocia al montaje.

: Una vez aplicado el mapeo de identificadores, no se admite cambiarlo. Por ello, especificar `MOUNT_ATTR_IDMAP` en `attr_clr` es inválido.

: Véase «Montajes con mapeo de identificadores» en «Notas».

El campo `propagation` fija el tipo de propagación del montaje o árbol de montajes. El valor cero conserva el tipo actual. Para modificarlo se elige uno de los valores siguientes.

`MS_PRIVATE`

: Convierte todos los montajes afectados en privados.

`MS_SHARED`

: Convierte todos los montajes afectados en compartidos.

`MS_SLAVE`

: Convierte todos los montajes afectados en dependientes.

`MS_UNBINDABLE`

: Convierte todos los montajes afectados en montajes no enlazables (unbindable).

Para más información sobre estos tipos de propagación, véase `mount_namespaces(7)`.

## Valor de retorno

En caso de éxito, `mount_setattr()` devuelve cero. En caso de error, devuelve -1 y establece `errno` para indicar la causa.

## Errores

`EBADF`

: `path` es una ruta relativa y `dirfd` no es `AT_FDCWD` ni un descriptor de archivo válido.

`EBADF`

: `userns_fd` no es un descriptor de archivo válido.

`EBUSY`

: Se intentó activar `MOUNT_ATTR_RDONLY` mientras aún había archivos abiertos para escritura en el montaje.

`EBUSY`

: Se intentó crear un montaje con mapeo de identificadores mediante `MOUNT_ATTR_IDMAP` y `userns_fd` mientras aún había archivos abiertos para escritura en el montaje.

`EINVAL`

: La ruta indicada por `dirfd` y `path` en la llamada a `mount_setattr()` no corresponde a un punto de montaje.

`EINVAL`

: `flags` contiene un valor no admitido.

`EINVAL`

: El campo `attr_set` de `mount_attr` contiene un valor no admitido.

`EINVAL`

: El campo `attr_clr` de `mount_attr` contiene un valor no admitido.

`EINVAL`

: El campo `propagation` de `mount_attr` contiene un valor no admitido.

`EINVAL`

: Se indicó más de uno de los valores `MS_SHARED`, `MS_SLAVE`, `MS_PRIVATE` y `MS_UNBINDABLE` en el campo `propagation` de `mount_attr`.

`EINVAL`

: Se indicó un modo de actualización del tiempo de acceso en `attr_set` sin incluir `MOUNT_ATTR__ATIME` en `attr_clr`.

`EINVAL`

: Se especificó `MOUNT_ATTR_IDMAP` en `attr_clr`.

`EINVAL`

: El valor del descriptor indicado en `userns_fd` supera `INT_MAX`.

`EINVAL`

: `userns_fd` es un descriptor válido, pero no se refiere a un espacio de nombres de usuario.

`EINVAL`

: El sistema de archivos subyacente no admite montajes con mapeo de identificadores.

`EINVAL`

: El montaje al que se pretende aplicar el mapeo de identificadores no es un montaje separado (detached).

> **Nota de cotejo.** La aclaración de esta entrada en el original dice que el montaje no ha sido visible antes en un espacio de nombres de montaje. Esa es precisamente una condición exigida en «Notas» para el montaje separado. La aclaración contradice el motivo del error.

`EINVAL`

: En `attr_clr` solo se activó una parte de los bits de la máscara `MOUNT_ATTR__ATIME`.

`EINVAL`

: El montaje se encuentra fuera del espacio de nombres de montaje del proceso que llama.

`EINVAL`

: El sistema de archivos subyacente se montó en un espacio de nombres de montaje que pertenece a un espacio de nombres de usuario distinto del inicial.

`ENOENT`

: La ruta estaba vacía o alguno de sus componentes no existía.

`ENOMEM`

: Al cambiar la propagación a `MS_SHARED`, cada montaje que aún carezca de identificador de grupo de pares necesita uno nuevo. No hubo memoria suficiente para reservar las estructuras internas necesarias.

`ENOSPC`

: Al cambiar la propagación a `MS_SHARED`, cada montaje que aún carezca de identificador de grupo de pares necesita uno nuevo. La asignación falló porque el núcleo agotó los identificadores disponibles.

`EPERM`

: En alguno de los montajes estaba activo y bloqueado al menos uno de los indicadores `MOUNT_ATTR_NOATIME`, `MOUNT_ATTR_NODEV`, `MOUNT_ATTR_NODIRATIME`, `MOUNT_ATTR_NOEXEC`, `MOUNT_ATTR_NOSUID` o `MOUNT_ATTR_RDONLY`. Estos atributos se bloquean en las siguientes situaciones.

- Al crear un montaje o árbol de montajes, la propagación cruza espacios de nombres de usuario, es decir, llega a un espacio de nombres de montaje que pertenece a otro espacio de nombres de usuario. El núcleo bloquea esos indicadores para proteger las propiedades sensibles.
- Se crean juntos un espacio de nombres de montaje y otro de usuario, por ejemplo, mediante `CLONE_NEWUSER | CLONE_NEWNS` en `unshare(2)`, `clone(2)` o `clone3(2)`. Los indicadores quedan bloqueados en el nuevo espacio de nombres de montaje. Como este pertenece al nuevo espacio de nombres de usuario, sin el bloqueo un proceso con privilegios en ese espacio de usuario podría alterar propiedades sensibles. Por ejemplo, podría volver a montar para lectura y escritura un montaje marcado como de solo lectura.

`EPERM`

: `userns_fd` es un descriptor válido, pero se refiere al espacio de nombres de usuario inicial.

`EPERM`

: Se intentó añadir un mapeo de identificadores a un montaje que ya tenía uno.

`EPERM`

: El proceso que llama carece de `CAP_SYS_ADMIN` en el espacio de nombres de usuario inicial.

## Estándares

Linux.

## Historia

Linux 5.12, glibc 2.36.

## Notas

### Montajes con mapeo de identificadores

Un montaje con mapeo de identificadores permite cambiar de manera local y temporal la propiedad que se observa para todos los archivos situados bajo ese montaje. El cambio es local porque solo se percibe al acceder a través de ese montaje concreto. Los demás usuarios y los otros puntos donde se expone el sistema de archivos quedan al margen del cambio. Es temporal porque dura lo que dura el montaje.

Cada vez que se accede al sistema de archivos a través de un montaje de este tipo, se aplica su mapeo a los identificadores de usuario y grupo asociados con los objetos del sistema de archivos. Esto incluye los identificadores de los inodos y los que figuran en las siguientes claves de atributos extendidos (`xattr(7)`).

- `security.capability`, cuando las capacidades del sistema de archivos se almacenan o devuelven en el formato `VFS_CAP_REVISION_3`, que guarda junto a ellas un identificador de usuario raíz (véase `capabilities(7)`).
- `system.posix_acl_access` y `system.posix_acl_default`, cuando se guardan identificadores de usuario o grupo en entradas `ACL_USER` o `ACL_GROUP`.

Para crear un montaje con mapeo de identificadores deben cumplirse todas las condiciones siguientes.

1. El proceso que llama debe tener la capacidad `CAP_SYS_ADMIN` en el espacio de nombres de usuario en el que se montó el sistema de archivos.
2. El sistema de archivos subyacente debe admitir montajes con mapeo de identificadores. La tabla recoge los sistemas y versiones que enumera el original.
3. El montaje debe carecer de un mapeo de identificadores previo. Una vez aplicado, no se puede modificar.
4. No debe haber archivos abiertos para escritura en el montaje.
5. Debe tratarse de un montaje separado, creado con `open_tree(2)` y `OPEN_TREE_CLONE`, que aún no haya sido visible en ningún espacio de nombres de montaje. Es decir, todavía no se habrá incorporado a la jerarquía del sistema de archivos mediante una llamada como `move_mount(2)`.

| Sistema de archivos | Compatibilidad desde Linux |
| --- | --- |
| `xfs(5)` | 5.12 |
| `ext4(5)` | 5.12 |
| `FAT` | 5.12 |
| `btrfs(5)` | 5.15 |
| `ntfs3` | 5.15 |
| `f2fs` | 5.18 |
| `erofs` | 5.19 |
| `overlayfs` | 5.19 para las capas inferiores y superiores con mapeo de identificadores |
| `squashfs` | 6.2 |
| `tmpfs` | 6.3 |
| `cephfs` | 6.7 |
| `hugetlbfs` | 6.9 |

Se pueden crear mapeos para identificadores de usuario, grupo y proyecto. Un mapeo establece la correspondencia de un intervalo de identificadores de usuario o grupo con otro intervalo o con el mismo. En los archivos de mapeo, cada entrada consta de tres números separados por espacios en blanco. Los dos primeros indican el identificador de usuario o grupo inicial en cada uno de los dos espacios de nombres de usuario. El tercero indica cuántos identificadores abarca el intervalo.

Por ejemplo, la entrada de usuario `1000 1001 1` hace corresponder el identificador de usuario 1000 del espacio de nombres del proceso que llama con el 1001 de su espacio de nombres de usuario antecesor. Como la longitud del intervalo es 1, solo se mapea el identificador 1000.

Se pueden especificar hasta 340 mapeos por cada tipo de identificador. Cuando un identificador de usuario o grupo carece de correspondencia, los archivos que le pertenecen aparecen con el identificador de desbordamiento de usuario o de grupo, respectivamente.

Para más información sobre la configuración de los mapeos, véase `user_namespaces(7)`.

Lo habitual es que el espacio de nombres de usuario que se pasa en `userns_fd` junto con `MOUNT_ATTR_IDMAP` en `attr_set` sea el de un contenedor. También puede ser un espacio de nombres de usuario asociado a la sesión de un usuario, como ocurre con los directorios personales portables de `systemd-homed.service(8)`. Se puede crear incluso un espacio de nombres de usuario dedicado exclusivamente al mapeo de identificadores de un montaje.

Entre los usos de estos montajes se encuentran los siguientes.

- Compartir archivos o sistemas de archivos entre varios usuarios o equipos, especialmente en situaciones complejas. Por ejemplo, `systemd-homed.service(8)` permite trasladar el directorio personal a un dispositivo de almacenamiento externo y usarlo en equipos que asignan al usuario identificadores de usuario y grupo distintos. Así es posible incluso asignar identificadores aleatorios al iniciar sesión.
- Compartir archivos o sistemas de archivos del anfitrión con contenedores sin privilegios sin tener que cambiar la propiedad de forma permanente con `chown(2)`.
- Aplicar un mapeo de identificadores al sistema de archivos raíz de un contenedor. Se evita el cambio permanente de propiedad con `chown(2)`, cuyo coste puede ser prohibitivo en sistemas de archivos raíz grandes.
- Compartir archivos o sistemas de archivos entre contenedores cuyos intervalos de identificadores mapeados no se solapan.
- Comprobar permisos de control de acceso discrecional (`DAC`) en sistemas de archivos que carecen del concepto de propietario.
- Cambiar de forma eficiente la propiedad visible en cada montaje. En conjuntos de archivos grandes, el cambio es instantáneo porque basta una sola llamada a `mount_setattr()` para todos los archivos. Resulta especialmente útil para cambiar la propiedad de todo el sistema de archivos raíz de una máquina virtual o de un contenedor.
- Tener en cuenta la propiedad actual. El mapeo determina exactamente a qué identificador debe corresponder cada identificador de usuario o grupo de origen. Por sí sola, `chown(2)` se limita a asignar los identificadores de usuario y grupo indicados, con independencia de la propiedad anterior.
- Limitar el cambio de propiedad a montajes concretos y al tiempo durante el que existan. Un cambio con `chown(2)` tiene alcance global y permanente.

### Atributos de montaje y parámetros del sistema de archivos

Algunos atributos de montaje, asociados tradicionalmente a las opciones de `mount(8)`, tienen un parámetro equivalente del sistema de archivos con un efecto aparentemente similar para el usuario. Por ejemplo, la opción `-o ro` de `mount(8)` puede referirse al parámetro de solo lectura del sistema de archivos o al atributo de solo lectura del montaje. Ambos hacen que los montajes afectados sean de solo lectura, pero difieren en su alcance.

Cada objeto de montaje tiene sus propios atributos. Así, varios montajes derivados de una misma instancia de un sistema de archivos pueden tener atributos distintos. Los parámetros de la instancia, llamados «indicadores del superbloque» por los desarrolladores del núcleo, se aplican a todos los montajes derivados de esa instancia.

Con `mount(2)` la distinción entre ambos tipos de opciones era poco clara. Las interfaces más recientes separan ambas tareas. `mount_setattr()` configura atributos de montaje y `fsconfig(2)` configura parámetros del sistema de archivos.

### Extensibilidad

Para admitir futuras ampliaciones, `mount_setattr()` exige que la aplicación de espacio de usuario indique el tamaño de la estructura `mount_attr` que entrega. Como los campos nuevos se añaden siempre al final, cada ampliación aumenta el tamaño. Por eso `size` sirve de número de versión implícito y permite mantener la compatibilidad con versiones anteriores y posteriores. Este diseño se parece al de `perf_setattr(2)`, `perf_event_open(2)`, `clone3(2)` y `openat2(2)`.

Sea `usize` el tamaño de la estructura que declara la aplicación y `ksize` el tamaño que admite el núcleo. Hay tres casos.

- Si `ksize` es igual a `usize`, las versiones coinciden y el núcleo puede utilizar `attr` tal como lo recibe.
- Si `ksize` es mayor que `usize`, el núcleo admite campos que la aplicación desconoce. Interpreta como ceros los campos omitidos. Como el valor cero en cada campo añadido carece de efecto, se mantiene la compatibilidad con aplicaciones anteriores.
- Si `ksize` es menor que `usize`, la aplicación conoce campos que el núcleo no admite. El núcleo puede ignorarlos si todos valen cero. Si alguno tiene un valor distinto de cero, la llamada devuelve -1 y establece `errno` en `E2BIG`. Así se admite el uso de estructuras de versiones posteriores cuando no se necesitan sus ampliaciones.

Las nuevas cabeceras del sistema pueden añadir campos a `struct mount_attr`. Para evitar errores imprevistos en tiempo de ejecución al recompilar con esas cabeceras, las aplicaciones deben inicializar la estructura a cero. La forma más sencilla es usar un inicializador designado.

```
struct mount_attr attr = {

    .attr_set = MOUNT_ATTR_RDONLY,

    .attr_clr = MOUNT_ATTR_NODEV
};
```

Otra posibilidad es poner a cero la estructura mediante `memset(3)` o una función similar.

```
struct mount_attr attr;
memset(&attr, 0, sizeof(attr));
attr.attr_set = MOUNT_ATTR_RDONLY;
attr.attr_clr = MOUNT_ATTR_NODEV;
```

Para averiguar qué ampliaciones admite el núcleo en ejecución, una aplicación puede realizar una búsqueda binaria sobre `size` con una estructura en la que cada byte tenga un valor distinto de cero. Se busca el mayor tamaño que no produzca el error `E2BIG`.

## Ejemplos

```
/*

 * This program allows the caller to create a new detached mount

 * and set various properties on it.

 */
#define _GNU_SOURCE
#include <err.h>
#include <fcntl.h>
#include <getopt.h>
#include <sys/mount.h>
#include <sys/types.h>
#include <stdbool.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <unistd.h>
static const struct option longopts[] = {

    {"map-mount",       required_argument,  NULL,  'a'},

    {"recursive",       no_argument,        NULL,  'b'},

    {"read-only",       no_argument,        NULL,  'c'},

    {"block-setid",     no_argument,        NULL,  'd'},

    {"block-devices",   no_argument,        NULL,  'e'},

    {"block-exec",      no_argument,        NULL,  'f'},

    {"no-access-time",  no_argument,        NULL,  'g'},

    { NULL,             0,                  NULL,   0 },
};
int
main(int argc, char *argv[])
{

    int                fd_userns = -1;

    int                fd_tree;

    int                index = 0;

    int                ret;

    bool               recursive = false;

    const char         *source;

    const char         *target;

    struct mount_attr  *attr = &(struct mount_attr){};

    while ((ret = getopt_long_only(argc, argv, "",

                                   longopts, &index)) != -1) {

        switch (ret) {

        case 'a':

            fd_userns = open(optarg, O_RDONLY | O_CLOEXEC);

            if (fd_userns == -1)

                err(EXIT_FAILURE, "open(%s)", optarg);

            break;

        case 'b':

            recursive = true;

            break;

        case 'c':

            attr->attr_set |= MOUNT_ATTR_RDONLY;

            break;

        case 'd':

            attr->attr_set |= MOUNT_ATTR_NOSUID;

            break;

        case 'e':

            attr->attr_set |= MOUNT_ATTR_NODEV;

            break;

        case 'f':

            attr->attr_set |= MOUNT_ATTR_NOEXEC;

            break;

        case 'g':

            attr->attr_set |= MOUNT_ATTR_NOATIME;

            attr->attr_clr |= MOUNT_ATTR__ATIME;

            break;

        default:

            errx(EXIT_FAILURE, "Invalid argument specified");

        }

    }

    if ((argc - optind) < 2)

        errx(EXIT_FAILURE, "Missing source or target mount point");

    source = argv[optind];

    target = argv[optind + 1];

    /* In the following, -1 as the 'dirfd' argument ensures that

       open_tree() fails if 'source' is not an absolute pathname.  */

    fd_tree = open_tree(-1, source,

                        OPEN_TREE_CLONE | OPEN_TREE_CLOEXEC |

                        AT_EMPTY_PATH | (recursive ? AT_RECURSIVE : 0));

    if (fd_tree == -1)

        err(EXIT_FAILURE, "open(%s)", source);

    if (fd_userns >= 0) {

        attr->attr_set  |= MOUNT_ATTR_IDMAP;

        attr->userns_fd = fd_userns;

    }

    ret = mount_setattr(fd_tree, "",

                        AT_EMPTY_PATH | (recursive ? AT_RECURSIVE : 0),

                        attr, sizeof(struct mount_attr));

    if (ret == -1)

        err(EXIT_FAILURE, "mount_setattr");

    close(fd_userns);

    /* In the following, -1 as the 'to_dirfd' argument ensures that

       open_tree() fails if 'target' is not an absolute pathname.  */

    ret = move_mount(fd_tree, "", -1, target,

                     MOVE_MOUNT_F_EMPTY_PATH);

    if (ret == -1)

        err(EXIT_FAILURE, "move_mount() to %s", target);

    close(fd_tree);

    exit(EXIT_SUCCESS);
}
```

## Véase también

`newgidmap(1)`, `newuidmap(1)`, `clone(2)`, `mount(2)`, `unshare(2)`, `proc(5)`, `capabilities(7)`, `mount_namespaces(7)`, `user_namespaces(7)`, `xattr(7)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->

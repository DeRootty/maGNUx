# mount_setattr(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/mount_setattr.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2021, Christian Brauner <brauner@kernel.org>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/mount_setattr.2`; SHA-256 `1581b5f9dc67256418e6e720153e6ea555ad0b1f72bc9dd027c7ff243424c37b`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 11; segmentos con conservación literal por fragmentos: 4.

## Nombre

`mount_setattr` - cambiar las propiedades de un árbol de montaje o montaje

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

La llamada al sistema `mount_setattr()` forma parte de la suite de instalaciones de montaje basadas en archivos descriptores en Linux.

`mount_setattr()` cambia las propiedades de montaje de un monte o de un árbol de montaje completo. `path` es relativo, entonces se interpreta en relación con el directorio a que se refiere el descriptor del archivo `dirfd`Si `dirfd` es el valor especial `AT_FDCWD`Entonces `path` se interpreta en relación con el directorio de trabajo actual del proceso invocante. `path` es la cuerda vacía y `AT_EMPTY_PATH` se especifica en `flags`, entonces las propiedades de montaje del montaje identificadas por `dirfd` han cambiado. (Ver `openat(2)` para una explicación de por qué el argumento `dirfd` es útil.)

El `mount_setattr()` sistema llamada utiliza una estructura extensible (`struct mount_attr`) para permitir futuras extensiones. Cualquier extensión no plana a `mount_setattr()` se implementará como nuevos campos anexados a esta estructura, con un valor cero en un nuevo campo que resulta en el comportamiento del núcleo como si ese campo de extensión no estuviera presente. Por lo tanto, el callador debe rellenar cero esta estructura en inicialización. `NOTES` para más detalles.

El `size` argumentación debe ser especificado como `sizeof(struct mount_attr)`. Sin embargo, si el callador está utilizando un núcleo que admite un `struct mount_attr`, pero el callador no tiene la intención de hacer uso de estas características, es posible pasar el tamaño de una versión anterior de la estructura junto con la estructura extendida. Esto permite al kernel no copiar partes posteriores de la estructura que no se utilizan de todos modos. Con cada extensión que cambia el tamaño de `struct mount_attr`, el núcleo expondrá una definición de la forma `MOUNT_ATTR_SIZE_VER`*Número. Por ejemplo, la macro para el tamaño de la versión inicial de struct `mount_attr`* es `MOUNT_ATTR_SIZE_VER0`.

El argumento `flags` puede utilizarse para alterar el comportamiento de resolución de patname. Los valores soportados son:

`AT_EMPTY_PATH`

: Si `path` es la cadena vacía, cambia las propiedades de montaje en `dirfd`.

`AT_RECURSIVE`

: Cambia las propiedades de montaje de todo el árbol de montaje.

`AT_SYMLINK_NOFOLLOW`

: No sigas los enlaces simbólicos que siguen.

`AT_NO_AUTOMOUNT`

: No actives automontes.

El argumento `attr` de `mount_setattr()` es un puntero a una estructura `mount_attr`, descrito en `mount_attr(2type)`.

Los miembros `attr_set` y `attr_clr` se utilizan para especificar las propiedades de montaje que se supone que se deben configurar o limpiar para un árbol de montaje o montaje. Las indicadores establecidas en `attr_set` permiten una propiedad en un árbol de montaje o montaje, y los indicadores establecidas en `attr_clr` eliminar una propiedad de un árbol de montaje o montaje.

Al cambiar las propiedades de montaje, el núcleo primero despejará los indicadores especificadas en el campo `attr_clr`, y luego establecerá los indicadores especificadas en el campo `attr_set`. Por ejemplo, estos ajustes:

```
struct mount_attr attr = {

    .attr_clr = MOUNT_ATTR_NOEXEC | MOUNT_ATTR_NODEV,

    .attr_set = MOUNT_ATTR_RDONLY | MOUNT_ATTR_NOSUID,
};
```

son equivalentes a los siguientes pasos:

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

Como resultado de este cambio, el árbol de montaje o montaje (a) es sólo lectura; (b) bloquea la ejecución de programas de set-user-ID y set-group-ID; (c) permite la ejecución de programas; y (d) permite el acceso a dispositivos.

Se garantiza que se identifiquen múltiples cambios con el mismo conjunto de indicadores solicitadas en `attr_clr` y `attr_set` después de que se hayan aplicado los cambios.

Los siguientes atributos de montaje se pueden especificar en los campos `attr_set` o `attr_clr`:

`MOUNT_ATTR_RDONLY`

: Si se establece en `attr_set`, hace que el montaje sólo lectura. Si se establece en `attr_clr`, elimina el ajuste de sólo lectura si se establece en el montaje.

`MOUNT_ATTR_NOSUID`

: Si se establece en `attr_set`, el montaje no debe honrar los bits de configuración-ID y set-group-ID y las capacidades de archivo al ejecutar programas. Si se establece en `attr_clr`, se aclara el set-user-ID, set-group-ID y la restricción de la capacidad de archivo si se establece en este montaje.

`MOUNT_ATTR_NODEV`

: Si se establece en `attr_set`, previene el acceso a dispositivos en este montaje. Si se establece en `attr_clr`, elimina la restricción que impidió el acceso a dispositivos en este montaje.

`MOUNT_ATTR_NOEXEC`

: Si se establece en `attr_set`, previene ejecutar programas en este montaje. Si se establece en `attr_clr`, elimina la restricción que impidió ejecutar programas en este montaje.

`MOUNT_ATTR_NOSYMFOLLOW`

: Si se establece en `attr_set`, previene seguir enlaces simbólicos en este montaje. Si se establece en `attr_clr`, elimina la restricción que impidió seguir enlaces simbólicos en este montaje.

`MOUNT_ATTR_NODIRATIME`

: Si se establece en `attr_set`, impide actualizar el tiempo de acceso de los directorios de este montaje. Si se establece en `attr_clr`, elimina la restricción que impedía actualizarlo. `MOUNT_ATTR_NODIRATIME` puede combinarse con otros ajustes de tiempo de acceso y está implícito en el ajuste noatime. Todos los demás ajustes de tiempo de acceso son mutuamente excluyentes.

`MOUNT_ATTR__ATIME` - cambio de configuración de acceso

: Los valores de tiempo de acceso que se enumeran a continuación son una enumeración que incluye el valor cero, expresado en los bits definidos por la máscara `MOUNT_ATTR__ATIME`. Aunque estos bits son una enumeración (en contraste con las otras indicadores de montaje como `MOUNT_ATTR_NOEXEC`), se pasan en `attr_set` y `attr_clr` para la consistencia con `fsmount(2)`, que introdujo este comportamiento.

: Tenga en cuenta que, dado que los valores de tiempo de acceso son una enumeración en lugar de valores bit, un callador que desea pasar a un entorno de acceso diferente no puede simplemente especificar el ajuste de tiempo de acceso en `attr_set`, sino también incluir `MOUNT_ATTR__ATIME` en el campo `attr_clr`. El núcleo verificará que `MOUNT_ATTR__ATIME` no está parcialmente establecido en `attr_clr` (es decir, todos los bits en el campo `MOUNT_ATTR__ATIME` bits están ya sea establecidos o claros), y que `attr_set` no tiene ningún bits de acceso fijado si `MOUNT_ATTR__ATIME` no está establecido en `attr_clr`.

`MOUNT_ATTR_RELATIME`

: Cuando un archivo se accede a través de esta montura, actualice el último tiempo de acceso del archivo (a veces) sólo si el valor actual de la hora es inferior o igual a la última hora de modificación del archivo (mtime) o el último tiempo de cambio de estado (ctime).

: Para habilitar este ajuste de tiempo de acceso en un árbol de montaje o montaje, `MOUNT_ATTR_RELATIME` debe ser establecido en `attr_set` y `MOUNT_ATTR__ATIME` debe ser establecido en el campo `attr_clr`.

`MOUNT_ATTR_NOATIME`

: No actualice los tiempos de acceso para (todos los tipos de) archivos en esta montura.

: Para habilitar este ajuste de tiempo de acceso en un árbol de montaje o montaje, `MOUNT_ATTR_NOATIME` debe ser establecido en `attr_set` y `MOUNT_ATTR__ATIME` debe ser establecido en el campo `attr_clr`.

`MOUNT_ATTR_STRICTATIME`

: Siempre actualiza la última hora de acceso (a veces) cuando se accede a los archivos en esta montura.

: Para habilitar este ajuste de tiempo de acceso en un árbol de montaje o montaje, `MOUNT_ATTR_STRICTATIME` debe ser establecido en `attr_set` y `MOUNT_ATTR__ATIME` debe ser establecido en el campo `attr_clr`.

`MOUNT_ATTR_IDMAP`

: Si se establece en `attr_set`, crea un montaje con ID. El mapeo de ID se toma desde el espacio de nombres de usuario especificado en `userns_fd` y se adjunta al montaje.

: Puesto que no se admite para cambiar el mapeo de ID de un montaje después de haber sido identificado, es inválido especificar `MOUNT_ATTR_IDMAP` en `attr_clr`.

: Para más detalles, consulte la subsección "Monturas con tapas IP" bajo `NOTES`.

El campo `propagation` se utiliza para especificar el tipo de propagación del árbol de montaje o montaje. Este campo tiene el valor cero, lo que significa dejar el tipo de propagación sin cambios, o tiene uno de los siguientes valores:

`MS_PRIVATE`

: Convierte todas las monturas en monturas privadas.

`MS_SHARED`

: Convierte todas las monturas en monturas compartidas.

`MS_SLAVE`

: Convierte todas las monturas en monturas dependientes.

`MS_UNBINDABLE`

: Convierte todos los montajes en montajes no enlazables (unbindable).

Para más detalles sobre los tipos de propagación mencionados, consulte `mount_namespaces(7)`.

## Valor de retorno

En caso de éxito, `mount_setattr()` devuelve cero. En caso de error, -1 es devuelto y `errno` se establece para indicar el error.

## Errores

`EBADF`

: `path` es relativa pero `dirfd` no es `AT_FDCWD` ni un descriptor de archivos válido.

`EBADF`

: `userns_fd` no es un descriptor de archivos válido.

`EBUSY`

: El callador intentó cambiar el montaje a `MOUNT_ATTR_RDONLY`, pero el montaje todavía tiene archivos abiertos para escribir.

`EBUSY`

: El callador trató de crear un montaje con ID de critura `MOUNT_ATTR_IDMAP` y especificar `userns_fd`, pero el montaje todavía mantiene los archivos abiertos para escribir.

`EINVAL`

: El nombre de ruta especificado a través de los argumentos `dirfd` y `path` a `mount_setattr()` no es un punto de montaje.

`EINVAL`

: Se estableció un valor no compatible en `flags`.

`EINVAL`

: Se especificó un valor no soportado en el campo `attr_set` de `mount_attr`.

`EINVAL`

: Se especificó un valor no soportado en el campo `attr_clr` de `mount_attr`.

`EINVAL`

: Se especificó un valor no soportado en el campo `propagation` de `mount_attr`.

`EINVAL`

: Más de uno de `MS_SHARED`, `MS_SLAVE`, `MS_PRIVATE`, o `MS_UNBINDABLE` fue establecido en el campo `propagation` de `mount_attr`.

`EINVAL`

: Se especificó un ajuste de tiempo de acceso en el campo `attr_set` sin que `MOUNT_ATTR__ATIME` se estableciera en el campo `attr_clr`.

`EINVAL`

: `MOUNT_ATTR_IDMAP` fue especificado en `attr_clr`.

`EINVAL`

: Se especificó un valor descriptor de ficheros en `userns_fd` que supera `INT_MAX`.

`EINVAL`

: Un valor descriptor de archivos válido se especificó en `userns_fd`, pero el descriptor de archivos no se refería a un espacio de nombres de usuario.

`EINVAL`

: El sistema de archivos subyacente no admite monturas con ID.

`EINVAL`

: El montaje que se debe identificar no es un montaje separado; es decir, el montaje no ha sido visible previamente en un espacio de montaje.

`EINVAL`

: Se especificó un ajuste parcial de tiempo de acceso en `attr_clr` en lugar de `MOUNT_ATTR__ATIME` siendo establecido.

`EINVAL`

: El montaje está situado fuera del espacio de nombres de montaje del invocante.

`EINVAL`

: El sistema de archivos subyacente se ha montado en un espacio de nombres de montaje que es propiedad de un espacio de nombres de usuario no inicial

`ENOENT`

: Un nombre de ruta estaba vacío o tenía un componente inexistente.

`ENOMEM`

: Al cambiar la propagación de montaje a `MS_SHARED`, se necesita asignar un nuevo ID de grupo par para todos los montajes sin un conjunto de ID de grupo par. Esta asignación falló porque no había suficiente memoria para asignar las estructuras internas pertinentes.

`ENOSPC`

: Al cambiar la propagación de montaje a `MS_SHARED`, se necesita asignar un nuevo ID de grupo par para todos los montajes sin un conjunto de ID de grupo par. Esta asignación falló porque el kernel se ha quedado sin IDs.

`EPERM`

: Uno de los montajes tenía al menos uno de `MOUNT_ATTR_NOATIME`, `MOUNT_ATTR_NODEV`, `MOUNT_ATTR_NODIRATIME`, `MOUNT_ATTR_NOEXEC`, `MOUNT_ATTR_NOSUID`, o `MOUNT_ATTR_RDONLY` set y el indicador está bloqueada. Los atributos de montaje se bloquean en un montaje si:

•

: Se crea un nuevo árbol de montaje o montaje que causa la propagación de montaje en los espacios de nombres de usuario (es decir, la propagación a un espacio de nombres de montaje propiedad de un espacio de nombres de usuario diferente). El núcleo bloqueará los indicadores mencionadas para evitar que estas propiedades sensibles sean alteradas.

•

: Se crea un nuevo par de espacios de nombres de montaje y de usuario. Esto sucede, por ejemplo, al especificar `CLONE_NEWUSER | CLONE_NEWNS` en `unshare(2)`, `clone(2)` o `clone3(2)`. Los indicadores mencionados quedan bloqueados en el nuevo espacio de nombres de montaje para impedir que se alteren propiedades sensibles. Dado que el nuevo espacio de nombres de montaje pertenece al nuevo espacio de nombres de usuario, un proceso invocante privilegiado en el nuevo espacio de nombres de usuario podría, en ausencia de ese bloqueo, alterar propiedades sensibles del montaje (por ejemplo, remontar para lectura y escritura un montaje marcado como de solo lectura en ese nuevo espacio de nombres de montaje).

`EPERM`

: Un valor descriptor de archivo válido se especificó en `userns_fd`, pero el descriptor de archivo se refiere al espacio de nombres de usuario inicial.

`EPERM`

: Se intentó agregar un mapeo de identificación a un montaje que ya está identificado.

`EPERM`

: El callador no tiene `CAP_SYS_ADMIN` en el espacio de nombres de usuario inicial.

## Estándares

Linux.

## Historia

Linux 5.12, glibc 2.36.

## Notas

### Montajes con tarjeta de identificación

Crear un montaje con ID permite cambiar la propiedad de todos los archivos ubicados bajo un montaje. Por lo tanto, los montajes con ID permiten cambiar la propiedad de una manera temporal y localizada. Es un cambio localizado porque los cambios de propiedad son visibles sólo a través de un montaje específico. Todos los demás usuarios y lugares donde el sistema de archivos está expuesto no son afectados. Es un cambio temporal porque los cambios de propiedad están ligados a la vida útil del montaje.

Cada vez que los usuarios interactúan con el sistema de archivos a través de un montaje con ID, el mapeo de ID del montaje se aplicará a los IDs de usuario y grupo asociados con objetos del sistema de archivos. Esto abarca los IDs de usuario y grupo asociados con inodes y también las siguientes teclas `xattr(7)`:

•

: `security.capability`, cada vez que las capacidades del sistema de archivos se almacenan o devuelven en el formato `VFS_CAP_REVISION_3`, que almacena un ID de usuario raíz junto con las capacidades (ver `capabilities(7)`).

•

: `system.posix_acl_access` y `system.posix_acl_default`, siempre que los IDs de usuario o IDs de grupo se almacenan en `ACL_USER` o `ACL_GROUP` entradas.

Las siguientes condiciones deben cumplirse para crear un montaje con ID:

•

: El callador debe tener la capacidad `CAP_SYS_ADMIN` en el espacio de nombres de usuario en el sistema de archivos montado.

•

: El sistema de archivos subyacente debe soportar monturas con ID. Actualmente, los siguientes sistemas de archivos soportan monturas con ID:

•

: `xfs(5)` (desde Linux 5.12)

•

: `ext4(5)` (desde Linux 5.12)

•

: `FAT` (desde Linux 5.12)

•

: `btrfs(5)` (desde Linux 5.15)

•

: `ntfs3` (desde Linux 5.15)

•

: `f2fs` (desde Linux 5.18)

•

: `erofs` (desde Linux 5.19)

•

: `overlayfs` (bajo y superior capas cubiertas por IP soportadas desde Linux 5.19)

•

: `squashfs` (desde Linux 6.2)

•

: `tmpfs` (desde Linux 6.3)

•

: `cephfs` (desde Linux 6.7)

•

: `hugetlbfs` (desde Linux 6.9)

•

: El montaje no debe ser ya identificado. Esto implica también que el mapeo de identificación de un montaje no puede ser alterado.

•

: El monte no debe tener ningún escritor.

•

: El montaje debe ser un montaje separado; es decir, debe haber sido creado llamando a `open_tree(2)` con el indicador `OPEN_TREE_CLONE` y no debe haber sido ya visible en un espacio de nombres de montaje. (Para poner las cosas de otra manera: el montaje no debe haber sido acoplado a la jerarquía del sistema de archivos con una llamada de sistema como `move_mount(2)`.)

Se pueden crear asignaciones de identificación para IDs de usuario, IDs de grupo y IDs de proyecto. Un mapeo de ID es esencialmente una asignación de una gama de IDs de usuario o grupo en otra o la misma gama de IDs de usuario o grupo. Los mapeos de ID se escriben para mapear archivos como tres números separados por espacio blanco. Los dos primeros números especifican el ID de usuario inicial o grupo en cada uno de los dos espacios de nombres de usuario. Por ejemplo, una asignación para IDs de usuario como "1000 1001 1" indicaría que el ID de usuario 1000 en el espacio de nombres de usuario del callador se asigna al ID de usuario 1001 en su espacio de nombres de usuario del antepasado. Puesto que el rango de mapa es 1, solo se mapea el ID de usuario 1000.

Es posible especificar hasta 340 asignaciones de ID para cada tipo de mapeo de ID. Si no se mapean los IDs de usuario o ID de grupo, todos los archivos de propiedad de ese usuario o ID de grupo no registrado aparecerán como propiedad del ID de usuario de desbordamiento o ID de grupo de desbordamiento respectivamente.

En `user_namespaces(7)` se pueden encontrar más detalles sobre la configuración de las asignaciones de identificación.

En el caso común, el espacio de nombres de usuario pasó en `userns_fd` (junto con `MOUNT_ATTR_IDMAP` en `attr_set`) para crear un montaje con ID será el espacio de nombres de usuario de un contenedor. En otros escenarios será un espacio de nombres de usuario dedicado asociado con la sesión de inicio de un usuario como es el caso de directorios portátiles en `systemd-homed.service(8)`). También está perfectamente bien crear un espacio de nombres de usuario dedicado para el nombre de ID

Los montajes con ID pueden ser útiles en los siguientes escenarios y en una variedad de otros escenarios:

•

: Compartir archivos o sistemas de archivos entre múltiples usuarios o múltiples máquinas, especialmente en escenarios complejos. Por ejemplo, los montajes con ID se utilizan para implementar directorios portátiles en `systemd-homed.service(8)`, donde permiten a los usuarios mover su directorio de inicio a un dispositivo de almacenamiento externo y utilizarlo en múltiples ordenadores donde se les asignan diferentes IDs de usuario y IDs de grupo. Esto hace posible asignar IDs de usuario aleatorios e IDs de grupo a la hora de inicio de sesión.

•

: Compartir archivos o sistemas de archivos del host con contenedores no privilegiados. Esto permite a un usuario evitar tener que cambiar de propiedad permanentemente a través de `chown(2)`.

•

: ID mapping a container root filesystem. Los usuarios no necesitan cambiar la propiedad permanentemente a través de `chown(2)`. Especialmente para grandes sistemas de archivos raíz, utilizando `chown(2)` puede ser prohibitivamente caro.

•

: Compartir archivos o sistemas de archivos entre contenedores con cartografías de identificación no superpuestas.

•

: Implementar acceso discrecional (`DAC`) chequeo de permisos para sistemas de ficheros que carecen de un concepto de propiedad.

•

: En contraste con `chown(2)`, cambiar la propiedad de grandes conjuntos de archivos es instantánea con monturas con ID. Esto es especialmente útil cuando la propiedad de un sistema de archivos raíz completo de una máquina o contenedor virtual se va a cambiar como se mencionó anteriormente. Con monturas con ID-mapped, una llamada única `mount_setattr()` sistema será suficiente para cambiar la propiedad de todos los archivos.

•

: Teniendo en cuenta la propiedad actual. Los mapeos de ID especifican precisamente a qué se supone que se debe asignar un ID de usuario o grupo. Esto contrasta con la llamada al sistema `chown(2)` que no puede por sí misma tomar la propiedad actual de los archivos que cambia en cuenta. Simplemente cambia la propiedad a la identificación de usuario especificada y ID de grupo.

•

: Cambios de propiedad restringidos local y temporalmente. Los montajes con mapeo de identificadores (ID-mapped) posibilitan cambiar la propiedad localmente, restringiendo los cambios a montajes concretos, y temporalmente, pues solo se aplican mientras existe el montaje. En cambio, modificar la propiedad mediante `chown(2)` la cambia global y permanentemente.

### Atributos de montaje y parámetros de sistema de archivos

Algunos atributos de montaje (tradicionalmente asociados con opciones de estilo `mount(8)`) tienen un parámetro de sistema de archivos de hermanos con comportamiento superficialmente similar al usuario. Por ejemplo, la opción `-o ro` a `mount(8)` puede referirse al parámetro "read-only" del sistema de archivos, o el atributo de montaje "read-only". Ambos resultados en objetos de montaje se vuelven sólo lectura, pero tienen diferentes comportamientos.

La distinción entre estos dos tipos de opción es que los atributos de objetos de montaje se aplican por objeto de montaje (que permiten diferentes objetos de montaje derivados de una instancia de sistema de archivos dada para tener diferentes atributos), mientras que los parámetros de instancia de sistema de ficheros ("marcas de bloqueo" en la parlanza de desarrollador de núcleo) se aplican a todos los objetos de montaje derivados de la misma instancia del sistema de archivos.

Al utilizar `mount(2)`, la línea entre estos dos tipos de opciones de montaje se borró. Sin embargo, con `mount_setattr()` y `fsconfig(2)`, la distinción se hace mucho más clara. Los atributos de montaje se configuran con `mount_setattr()`, mientras que los parámetros de sistema de archivos se configuran utilizando `fsconfig(2)`.

### Extensibilidad

Para permitir la extensibilidad futura, `mount_setattr()` requiere la aplicación de espacio-usuario para especificar el tamaño de la estructura `mount_attr` que está pasando. Al proporcionar esta información, es posible que `mount_setattr()` proporcione tanto hacia adelante como hacia atrás-compatibilidad, con `size` actuando como un número de versión implícita. (Porque los nuevos campos de extensión siempre serán anexados, el tamaño de la estructura siempre aumentará.) Este diseño de extensibilidad es muy similar a otras llamadas al sistema como `perf_setattr(2)`, `perf_event_open(2)`, `clone3(2)` y `openat2(2)`.

Deje que `usize` sea el tamaño de la estructura especificado por la aplicación de espacio-usuario, y permita que `ksize` sea el tamaño de la estructura que el núcleo soporta, entonces hay tres casos a considerar:

•

: Si `ksize` es igual a `usize`, entonces no hay desajuste de la versión y `attr` se puede utilizar verbatim.

•

: Si `ksize` es mayor que `usize`, entonces hay algunos campos de extensión que el kernel soporta que la aplicación del espacio-usuario no es consciente. Debido a que un valor cero en cualquier campo de extensión añadido significa un no-op, el kernel trata todos los campos de extensión no proporcionados por la aplicación del espacio-usuario como tener valores cero. Esto proporciona compatibilidad atrasada.

•

: Si `ksize` es más pequeño que `usize`, entonces hay algunos campos de extensión que la aplicación usuario-espacio es consciente de pero que el kernel no soporta. Debido a que cualquier campo de extensión debe tener sus valores cero significan un no-op, el núcleo puede ignorar con seguridad los campos de extensión no soportados si son todos cero. Si cualquier campo de extensión no compatible es no-cero, entonces -1 es devuelto y `errno` está listo `E2BIG`Esto proporciona compatibilidad con los avances.

Debido a que la definición de `struct mount_attr` puede cambiar en el futuro (con nuevos campos que se agregan cuando se actualizan los encabezados del sistema), las aplicaciones del espacio-usuario deben cambiar cero-fill `struct mount_attr` para asegurar que recompilar el programa con nuevos encabezados no resultará en errores espurios en el tiempo de ejecución. La forma más simple es utilizar un inicializador designado:

```
struct mount_attr attr = {

    .attr_set = MOUNT_ATTR_RDONLY,

    .attr_clr = MOUNT_ATTR_NODEV
};
```

Alternativamente, la estructura puede ser llenada de cero usando `memset(3)` o funciones similares:

```
struct mount_attr attr;
memset(&attr, 0, sizeof(attr));
attr.attr_set = MOUNT_ATTR_RDONLY;
attr.attr_clr = MOUNT_ATTR_NODEV;
```

Una aplicación de espacio-usuario que desea determinar qué extensiones soporta el núcleo de funcionamiento puede hacerlo mediante la realización de una búsqueda binaria en `size` con una estructura que tiene cada byte nonzero (para encontrar el valor más grande que no produce un error de `E2BIG`).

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

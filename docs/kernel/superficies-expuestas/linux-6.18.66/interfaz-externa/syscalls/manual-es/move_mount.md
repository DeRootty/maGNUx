# move_mount(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/move_mount.2) · [Fuentes](../fuentes-man-pages.md)

**Cotejo directo por el asistente el 20-12-2026.** Traducción automática inicial del 17-12-2026. [Informe del lote y discrepancia de los indicadores de automontaje](auditoria-semantica/cotejo-directo-071.md). Quedan pendientes la revisión humana y la validación en ejecución en Linux 6.18.66. Para decisiones de autorización o ABI deben consultarse el original y la interfaz del núcleo.

Autoría: Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/move_mount.2`; SHA-256 `86be836d95697e9c4a130c1a8b3ddb8dafdf4e0d3342e24280181dde7a042647`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 10; segmentos con conservación literal por fragmentos: 0.

## Nombre

`move_mount` - mover un objeto de montaje o incorporarlo al sistema de archivos

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <fcntl.h>          /* Definition of AT_* constants */
#include <sys/mount.h>
```

```
int move_mount(int from_dirfd, const char *from_path,
               int to_dirfd, const char *to_path,
               unsigned int flags);
```

## Descripción

`move_mount()` forma parte del conjunto de llamadas de Linux que gestionan montajes mediante descriptores de archivo.

`move_mount()` mueve el objeto de montaje identificado por `from_dirfd` y `from_path` a la ruta indicada por `to_dirfd` y `to_path`. El origen puede ser un punto de montaje existente en el espacio de nombres de montaje actual o un objeto de montaje separado creado mediante `fsmount(2)` o mediante `open_tree(2)` con `OPEN_TREE_CLONE`.

Para acceder al objeto de montaje de origen o al punto de montaje de destino no se requieren permisos sobre el propio objeto. Si se proporciona una ruta, se necesita permiso de ejecución (búsqueda) en todos los directorios que se recorren al resolver `from_path` o `to_path`.

El proceso que llama debe tener la capacidad `CAP_SYS_ADMIN` para mover o incorporar un objeto de montaje.

Como las llamadas al sistema de la familia `*at()`, `move_mount()` combina cada ruta con su descriptor. El par `from_dirfd` y `from_path` identifica el origen. El par `to_dirfd` y `to_path` identifica el destino. Las reglas siguientes se aplican por separado a cada par.

- Si la ruta es absoluta, se ignora el descriptor correspondiente.
- Si la ruta es relativa y el descriptor tiene el valor especial `AT_FDCWD`, se toma como base el directorio de trabajo actual del proceso que llama, como en `open(2)`.
- Si la ruta es relativa y se proporciona un descriptor de directorio, se toma como base ese directorio. En este caso debe haberse abierto para lectura (`O_RDONLY`) o con el indicador `O_PATH`.
- Si la ruta es una cadena vacía y `flags` incluye el indicador `MOVE_MOUNT_*_EMPTY_PATH` correspondiente, la operación se realiza directamente sobre el descriptor. En este caso puede hacer referencia a cualquier tipo de archivo, incluidos los directorios.

Véase en `openat(2)` la explicación de la utilidad de los argumentos `*_dirfd`.

El argumento `flags` controla aspectos de la resolución de las rutas de origen y destino, además de otras propiedades de la operación. Se forma combinando cero o más de las constantes siguientes mediante una operación OR bit a bit.

`MOVE_MOUNT_F_EMPTY_PATH`

: Si `from_path` es una cadena vacía, la operación se aplica al archivo al que se refiere `from_dirfd`. Este descriptor puede haberse obtenido mediante `open(2)`, `fsmount(2)` u `open_tree(2)` y puede referirse a cualquier tipo de archivo. Si `from_dirfd` vale `AT_FDCWD`, `move_mount()` actúa sobre el directorio de trabajo actual del proceso que llama.

: Es el mecanismo más habitual para incorporar a un punto de montaje los objetos de montaje separados que producen `fsmount(2)` y `open_tree(2)`.

`MOVE_MOUNT_T_EMPTY_PATH`

: Aplica la regla de `MOVE_MOUNT_F_EMPTY_PATH` al destino, indicado por `to_dirfd` y `to_path`.

`MOVE_MOUNT_F_SYMLINKS`

: Si `from_path` hace referencia a un enlace simbólico, lo sigue. De forma predeterminada, `move_mount()` no sigue el enlace simbólico final.

`MOVE_MOUNT_T_SYMLINKS`

: Aplica la regla de `MOVE_MOUNT_F_SYMLINKS` al destino, indicado por `to_dirfd` y `to_path`.

> **Nota de cotejo para Linux 6.18.66.** Las dos entradas siguientes conservan los nombres y el sentido del manual. La [cabecera de Linux 6.18.66](https://github.com/gregkh/linux/blob/v6.18.66/include/uapi/linux/mount.h) define `MOVE_MOUNT_F_AUTOMOUNTS` y `MOVE_MOUNT_T_AUTOMOUNTS`. En la [implementación](https://github.com/gregkh/linux/blob/v6.18.66/fs/namespace.c#L4529), esos indicadores activan `LOOKUP_AUTOMOUNT` para el origen y el destino, respectivamente. Los dos nombres con `NO_AUTOMOUNT` del manual no figuran en esa cabecera y no deben utilizarse como sinónimos de los anteriores.

`MOVE_MOUNT_F_NO_AUTOMOUNT`

: Según el manual, evita activar el montaje automático del último componente de `from_path` si ese componente es un directorio que sirve de punto de automontaje. Así se puede mover un objeto de montaje cuya raíz sea un punto de automontaje sin activarlo accidentalmente. El indicador carece de efecto si ya se ha montado algo sobre ese punto.

`MOVE_MOUNT_T_NO_AUTOMOUNT`

: Según el manual, aplica la regla de `MOVE_MOUNT_F_NO_AUTOMOUNT` al destino, indicado por `to_dirfd` y `to_path`. Permite montar manualmente sobre un punto de automontaje.

`MOVE_MOUNT_SET_GROUP` (desde Linux 5.15)

: Añade el montaje de destino, indicado por `to_dirfd` y `to_path` y de propagación privada, al grupo de pares de propagación del montaje de origen, indicado por `from_dirfd` y `from_path` y de propagación no privada. Ambos montajes deben estar ya incorporados a la jerarquía.

: Esta operación solo actualiza los metadatos de los montajes existentes. No mueve ni incorpora ningún objeto de montaje. Es importante respetar el orden de los argumentos porque **el montaje que se modifica es el de destino**, identificado por `to_dirfd` y `to_path`.

: De este modo se puede crear primero un árbol compuesto únicamente por montajes privados y configurar después la propagación deseada. Véase el apartado «SHARED SUBTREES» de `mount_namespaces(7)` para más información sobre propagación y grupos de pares.

`MOVE_MOUNT_BENEATH` (desde Linux 6.5)

: Si `to_dirfd` y `to_path` identifican un montaje existente, el objeto de origen indicado por `from_dirfd` y `from_path` se incorpora o se mueve justo debajo del montaje que ocupa la cima de la pila de destino. El montaje superior permanece visible.

: Después de utilizar `MOVE_MOUNT_BENEATH`, se puede desmontar el montaje superior con `umount(2)` para dejar visible el que se colocó debajo. Esto permite sustituir de forma atómica y sin interrupciones árboles de montajes complejos, por ejemplo, para actualizar un árbol a una versión más reciente.

La operación `MOVE_MOUNT_BENEATH` está sujeta a las siguientes restricciones y reglas de propagación.

1. No se puede incorporar un montaje por debajo de la raíz del sistema de archivos con esta operación, incluso si la raíz se estableció con `chroot(2)` o `pivot_root(2)`. Para montar por debajo de la raíz se debe utilizar `pivot_root(2)`.
2. El destino indicado por `to_dirfd` y `to_path` no puede ser un montaje separado, como los creados con `open_tree(2)` y `OPEN_TREE_CLONE` o con `fsmount(2)`.
3. Tanto el montaje superior de la pila de destino como su montaje padre deben pertenecer al espacio de nombres de montaje del proceso que llama.
4. El proceso debe tener privilegios suficientes para desmontar el montaje superior del destino. Así demuestra que está autorizado a dejar visible el montaje subyacente.
5. Los eventos de propagación que desencadena esta operación de `move_mount()`, descritos en `mount_namespaces(7)`, se calculan tomando como referencia al padre del montaje superior actual de la pila de destino.
6. El montaje de destino no puede ser un antecesor del montaje de origen en el árbol de montajes.
7. El montaje de origen no puede tener otros montajes superpuestos. De permitirse, se podrían crear dos montajes en el mismo punto de montaje del mismo padre, lo que el original denomina «shadow mounts».
8. El padre del montaje superior de destino no puede propagar al propio montaje superior. De hacerlo, `MOVE_MOUNT_BENEATH` propagaría el objeto desde el padre hasta el montaje superior y se frustraría el propósito de colocarlo debajo.
9. El padre del montaje superior de destino tampoco puede propagar al objeto que se pretende colocar debajo. Se produciría un problema de propagación análogo al del punto anterior, que también impediría conseguir el efecto de `MOVE_MOUNT_BENEATH`.

Si `from_dirfd` es un descriptor de un objeto de montaje y `move_mount()` opera directamente sobre él, el descriptor sigue asociado al objeto una vez que la llamada termina con éxito. Puede reutilizarse tantas veces como sea necesario con `move_mount(2)`, con llamadas de la familia `*at()` o con ambas.

## Valor de retorno

En caso de éxito, `move_mount()` devuelve 0. En caso de error, devuelve -1 y establece `errno` para indicar la causa.

## Errores

`EACCES`

: Se denegó el permiso de búsqueda en alguno de los directorios del prefijo de `from_path` o `to_path`. Véase también `path_resolution(7)`.

`EBADF`

: `from_dirfd` o `to_dirfd` no es un descriptor de archivo válido.

`EFAULT`

: `from_path` o `to_path` es `NULL` o apunta fuera del espacio de direcciones accesible para el proceso que llama.

`EINVAL`

: Se especificó un indicador inválido en `flags`.

`EINVAL`

: La ruta indicada por `from_dirfd` y `from_path` no identifica un objeto de montaje.

`EINVAL`

: El tipo del objeto de montaje de origen es incompatible con el del inodo de destino. El origen es un archivo y el destino un directorio, o viceversa.

`EINVAL`

: El objeto de montaje de origen o la ruta de destino se encuentra fuera tanto del espacio de nombres de montaje del proceso que llama como de los espacios de nombres de montaje anónimos de ese proceso.

`EINVAL`

: El montaje padre del objeto de origen tiene propagación compartida, lo que impide mover el objeto de origen. Véase `mount_namespaces(7)`.

`EINVAL`

: El montaje de origen tiene montajes hijos marcados con `MS_UNBINDABLE` y la ruta de destino pertenece a un árbol con propagación compartida. De permitirse la operación, se propagarían esos montajes no enlazables. Véase `mount_namespaces(7)`.

`EINVAL`

: Se intentó usar `MOVE_MOUNT_BENEATH` sin cumplir alguna de las restricciones enumeradas anteriormente.

`ELOOP`

: Se encontraron demasiados enlaces simbólicos al resolver `from_path` o `to_path`.

`ENAMETOOLONG`

: La longitud de `from_path` o `to_path` supera `PATH_MAX`.

`ENOENT`

: Algún componente de `from_path` o `to_path` no existe.

`ENOENT`

: `from_path` o `to_path` es una cadena vacía y falta en `flags` el indicador correspondiente, `MOVE_MOUNT_F_EMPTY_PATH` para el origen o `MOVE_MOUNT_T_EMPTY_PATH` para el destino.

`ENOTDIR`

: Algún componente del prefijo de `from_path` o `to_path` no es un directorio, o bien una de las rutas es relativa y el descriptor correspondiente (`from_dirfd` o `to_dirfd`) se refiere a un archivo que no es un directorio.

`ENOMEM`

: El núcleo no pudo reservar suficiente memoria para completar la operación.

`EPERM`

: El proceso que llama carece de la capacidad necesaria, `CAP_SYS_ADMIN`.

## Estándares

Linux.

## Historia

Linux 5.2, glibc 2.36.

## Ejemplos

Se puede usar `move_mount()` para mover un montaje ya incorporado a la jerarquía.

```
move_mount(AT_FDCWD, "/a", AT_FDCWD, "/b", 0);
```

Esta llamada trasladaría el montaje de `/a` a `/b`. La siguiente operación con `mount(2)` es funcionalmente equivalente.

```
mount("/a", "/b", NULL, MS_MOVE, NULL);
```

También se puede usar `move_mount()` con descriptores devueltos por `open_tree(2)` o `open(2)`.

```
int fd = open_tree(AT_FDCWD, "/mnt", 0); /* open("/mnt", O_PATH); */
move_mount(fd, "", AT_FDCWD, "/mnt2", MOVE_MOUNT_F_EMPTY_PATH);
move_mount(fd, "", AT_FDCWD, "/mnt3", MOVE_MOUNT_F_EMPTY_PATH);
move_mount(fd, "", AT_FDCWD, "/mnt4", MOVE_MOUNT_F_EMPTY_PATH);
```

El montaje situado inicialmente en `/mnt` se movería primero a `/mnt2`, después a `/mnt3` y finalmente a `/mnt4`.

Si `from_dirfd` y `from_path` identifican un montaje separado, `move_mount()` permite incorporarlo a un punto de montaje.

```
int fsfd, mntfd;
fsfd = fsopen("ext4", FSOPEN_CLOEXEC);
fsconfig(fsfd, FSCONFIG_SET_STRING, "source", "/dev/sda1", 0);
fsconfig(fsfd, FSCONFIG_SET_FLAG, "user_xattr", NULL, 0);
fsconfig(fsfd, FSCONFIG_CMD_CREATE, NULL, NULL, 0);
mntfd = fsmount(fsfd, FSMOUNT_CLOEXEC, MOUNT_ATTR_NODEV);
move_mount(mntfd, "", AT_FDCWD, "/home", MOVE_MOUNT_F_EMPTY_PATH);
```

En este ejemplo se crearía un contexto de configuración para un sistema de archivos ext4, se configuraría, se crearía un montaje separado y se incorporaría a `/home`. La siguiente operación con `mount(2)` es funcionalmente equivalente.

```
mount("/dev/sda1", "/home", "ext4", MS_NODEV, "user_xattr");
```

El mismo procedimiento sirve para incorporar montajes de enlace (bind mounts) separados creados con `open_tree(2)` y `OPEN_TREE_CLONE`.

```
int mntfd = open_tree(AT_FDCWD, "/home/cyphar", OPEN_TREE_CLONE);
move_mount(mntfd, "", AT_FDCWD, "/root", MOVE_MOUNT_F_EMPTY_PATH);
```

Se crearía un montaje de enlace de `/home/cyphar` como objeto de montaje separado y después se incorporaría a `/root`. La siguiente operación con `mount(2)` es funcionalmente equivalente.

```
mount("/home/cyphar", "/root", NULL, MS_BIND, NULL);
```

## Véase también

`fsconfig(2)`, `fsmount(2)`, `fsopen(2)`, `fspick(2)`, `mount(2)`, `mount_setattr(2)`, `open_tree(2)`, `mount_namespaces(7)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->

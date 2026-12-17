# move_mount(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/move_mount.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/move_mount.2`; SHA-256 `86be836d95697e9c4a130c1a8b3ddb8dafdf4e0d3342e24280181dde7a042647`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 10; segmentos con conservación literal por fragmentos: 0.

## Nombre

`move_mount` - mover o adjuntar objeto de montaje al sistema de archivos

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

La llamada al sistema `move_mount()` forma parte de la suite de instalaciones de montaje basadas en archivos descriptores en Linux.

`move_mount()` mueve el objeto de montaje indicado por `from_dirfd` y `from_path` al camino indicado por `to_dirfd` y `to_path`. El objeto de montaje que se mueve puede ser un punto de montaje existente en el espacio de nombre actual del montaje, o un objeto de montaje desprendido creado por `fsmount(2)` o `open_tree(2)` con `OPEN_TREE_CLONE`.

Para acceder al objeto de montaje fuente o al punto de montaje de destino, no se requieren permisos en el objeto mismo, pero si se suministra el nombre de ruta, se requiere el permiso de ejecución (búsqueda) en todos los directorios especificados en `from_path` o `to_path`.

El proceso invocante debe tener la capacidad `CAP_SYS_ADMIN` para mover o adjuntar un objeto de montaje.

Como con los argumentos "\a()" llamadas del sistema, `move_mount()` utiliza elfrom_dirfd y `to_dirfd` en conjunto con los argumentos `from_path` y `to_path`* para determinar la fuente y los objetos de destino en los que opera (respectivamente), de la siguiente manera:

•

: Si el nombre de ruta dado en **_path* es absoluto, entonces se ignora el correspondiente **_dirfd*.

•

: Si el nombre de ruta dado en **_path* es relativo y el correspondiente **_dirfd* es el valor especial `AT_FDCWD`, entonces **_path* se interpreta en relación con el directorio de trabajo actual del proceso invocante (como `open(2)`).

•

: Si el nombre de ruta dado en **_path* es relativo, entonces se interpreta en relación con el directorio a que se refiere el correspondiente descriptor de ficheros **_dirfd* (en vez de relativo al directorio de trabajo actual del proceso de convocatoria, como lo hace `open(2)` para un nombre de ruta relativo).En este caso, el correspondiente **_dirfd* debe ser un directorio que se abrió para la lectura (`O_RDONLY`) o utilizando el indicador `O_PATH`.

•

: Si **_path es una cadena vacía, y los indicadores* contiene la `MOVE_MOUNT_`*****_EMPTY_PATH` flag, then the corresponding file descriptor `_dirfd* correspondiente se opera directamente. En este caso, el **_dirfd* correspondiente puede referirse a cualquier tipo de archivo, no sólo a un directorio.

Vea `openat(2)` para una explicación de por qué los argumentos **_dirfd* son útiles.

`flags` se puede utilizar para controlar aspectos de la búsqueda de ruta tanto para los objetos fuente y destino, como otras propiedades de la operación de montaje. Un valor para `flags` se construye mediante bitwise ORing cero o más de las siguientes constantes:

`MOVE_MOUNT_F_EMPTY_PATH`

: Si `from_path` es una cadena vacía, opere en el archivo a que se refiere `from_dirfd` (que puede haber sido obtenido de `open(2)`, `fsmount(2)`, o `open_tree(2)`). En este caso, `from_dirfd` puede referirse a cualquier tipo de archivo, no sólo a un directorio. Si `from_dirfd` es `AT_FDCWD`, `move_mount()` operará en el directorio de trabajo actual del proceso invocante.

: Este es el mecanismo más común utilizado para adjuntar objetos de montaje desprendido producidos por `fsmount(2)` y `open_tree(2)` a un punto de montaje.

`MOVE_MOUNT_T_EMPTY_PATH`

: Como con `MOVE_MOUNT_F_EMPTY_PATH`, excepto operando en `to_dirfd` y `to_path`.

`MOVE_MOUNT_F_SYMLINKS`

: Si `from_path` hace referencia a un enlace simbólico, entonces desdénlo. El comportamiento predeterminado para `move_mount()` no es seguir enlaces simbólicos.

`MOVE_MOUNT_T_SYMLINKS`

: Como con `MOVE_MOUNT_F_SYMLINKS`, excepto operando en `to_dirfd` y `to_path`.

`MOVE_MOUNT_F_NO_AUTOMOUNT`

: No automonte el componente terminal ("basename") de `from_path` si es un directorio que es un punto de automount. Esto permite que un objeto de montaje que tiene un punto de automount en su raíz para ser movido y evita el desencadenamiento no deseado de un punto de automount. Esta indicador no tiene efecto si el punto de automount ya se ha montado encima.

`MOVE_MOUNT_T_NO_AUTOMOUNT`

: Como con `MOVE_MOUNT_F_NO_AUTOMOUNT`, excepto operar en `to_dirfd` y `to_path`. Esto permite montar manualmente un punto de automontaje.

`MOVE_MOUNT_SET_GROUP` (desde Linux 5.15)

: Agregue el objeto de montaje privado adjunto indicado por `to_dirfd` y `to_path` en el "grupo de par" de la distribución de montaje adjunta no-privada-proagación del objeto de montaje indicado por `from_dirfd` y `from_path`.

: A diferencia de otras operaciones `move_mount()`, esta operación no mueve ni adjunta ningún objeto de montaje. En lugar de ello, sólo actualiza los metadatos de objetos de montaje adjuntos. (También, toma nota cuidadosa del pedido de argumentos, el objeto de montaje que está siendo modificado por esta operación es el especificado por `to_dirfd` y `to_path`.)

: Esto hace posible crear primero un árbol de montaje que consiste sólo en monturas privadas y luego configurar el diseño de propagación deseado después. (Vea la sección "`SHARED` `SUBTREES`" de `mount_namespaces(7)` para más información sobre la propagación de montaje y grupos de pares.)

`MOVE_MOUNT_BENEATH` (desde Linux 6.5)

: Si el camino indicado por `to_dirfd` y `to_path` es un objeto de montaje existente, en lugar de adjuntar o mover el objeto de montaje indicado por `from_dirfd` y `from_path` en la parte superior de la pila de montaje, adjuntar o moverlo debajo del montaje superior actual en la pila de montaje.

: Después de utilizar `MOVE_MOUNT_BENEATH`, es posible a `umount(2)` el montaje superior para revelar el objeto de montaje que se adjuntaba debajo de él anteriormente. Esto permite el reemplazo sin costuras (y atómico) de los árboles de montaje intrincado, que pueden ser utilizados para "acelerar" un árbol de montaje con una versión más reciente.

: Esta operación tiene varias restricciones:

•

: Los objetos de montaje no pueden ser acoplados bajo la raíz del sistema de archivos, incluyendo casos en los que la raíz del sistema de archivos fue configurada por `chroot(2)` o `pivot_root(2)`. Para montar debajo de la raíz del sistema de archivos, `pivot_root(2)` debe ser utilizado.

•

: La ruta de destino indicada por `to_dirfd` y `to_path` no debe ser un objeto de montaje separado, como los producidos por `open_tree(2)` con `OPEN_TREE_CLONE` o `fsmount(2)`.

•

: El montaje superior actual de la pila de montaje del camino objetivo y su montaje de padre deben estar en el espacio de nombres del proceso invocante.

•

: El callador debe tener suficientes privilegios para desmontar el montaje superior de la pila de montaje del camino objetivo, para demostrar que tienen privilegios para revelar el montaje subyacente.

•

: Los eventos de propagación de montaje desencadenados por esta operación `move_mount()` (como se describe en `mount_namespaces(7)`) se calculan sobre la base del montaje de los padres del montaje superior actual de la pila de montaje de la ruta de destino.

•

: El montaje del camino objetivo no puede ser un antepasado en el árbol del monte del objeto de montaje fuente.

•

: El objeto de montaje fuente no debe tener sobremontes, de lo contrario sería posible crear "montes sombra" (es decir, dos monturas montadas en el mismo montura de padre en el mismo punto de montaje).

•

: No es posible mover un montaje debajo de un montaje superior si el montaje padre del montaje superior actual se propaga al montaje superior mismo. De lo contrario, `MOVE_MOUNT_BENEATH` haría que el objeto de montaje se propagara al montaje superior del montaje padre, derrotando el propósito de utilizar `MOVE_MOUNT_BENEATH`.

•

: No es posible mover un montaje debajo de un montaje superior si el montaje padre del montaje superior actual se propaga al objeto de montaje que se monta debajo. De lo contrario, esto causaría un problema de propagación similar al punto anterior, también derrotando el propósito de utilizar `MOVE_MOUNT_BENEATH`.

Si `from_dirfd` es un descriptor de fichero de objeto de montaje y `move_mount()` está operando directamente en él, `from_dirfd` permanecerá asociado con el objeto de montaje después de `move_mount()` éxitos, por lo que puede utilizar repetidamente `from_dirfd` con `move_mount(2)` y/o "*`at()`" sistema llama tantas veces como sea necesario.

## Valor de retorno

En caso de éxito, `move_mount()` devuelve 0. En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

## Errores

`EACCES`

: Se niega el permiso de búsqueda para uno de los directorios en el camino prefijo de uno de `from_path` o `to_path`. (Ver también `path_resolution(7)`.)

`EBADF`

: Uno de `from_dirfd` o `to_dirfd` no es un descriptor de archivos válido.

`EFAULT`

: Uno de `from_path` o `to_path` es `NULL` o un puntero a una ubicación fuera del espacio de dirección accesible del proceso invocante.

`EINVAL`

: Bandera inválida especificada en `flags`.

`EINVAL`

: El camino indicado por `from_dirfd` y `from_path` no es un objeto de montaje.

`EINVAL`

: El tipo de objeto de montaje del objeto de montaje fuente y el inodo de destino no son compatibles (es decir, la fuente es un archivo, pero el objetivo es un directorio, o viceversa).

`EINVAL`

: El objeto de montaje fuente o el camino de destino no están en el espacio de nombres del proceso invocante (o un espacio de nombres de montaje anónimo del proceso invocante).

`EINVAL`

: El montaje de origen del objeto matriz de montaje ha compartido la propagación de montaje, y por lo tanto no se puede mover (como se describe en `mount_namespaces(7)`).

`EINVAL`

: El montaje fuente tiene `MS_UNBINDABLE` monturas infantiles, pero el camino de destino reside en un árbol de montaje con propagación de montaje compartido, lo que de otra manera haría que los monturas inbinables se propagaran (como se describe en `mount_namespaces(7)`).

`EINVAL`

: `MOVE_MOUNT_BENEATH` fue intentado, pero una de las restricciones enumeradas fue violada.

`ELOOP`

: Demasiados enlaces simbólicos encontrados al resolver uno de `from_path` o `to_path`.

`ENAMETOOLONG`

: Uno de `from_path` o `to_path` es más largo que `PATH_MAX`.

`ENOENT`

: No existe un componente de uno de `from_path` o `to_path`.

`ENOENT`

: Uno de `from_path` o `to_path` es una cadena vacía, pero la correspondiente `MOVE_MOUNT_`*****`_EMPTY_PATH`** indicador no se especifica en `flags`.

`ENOTDIR`

: Un componente del prefijo de ruta de uno de `from_path` o `to_path` no es un directorio, o uno de `from_path` o `to_path` es relativo y el correspondiente `from_dirfd` o `to_dirfd` es un descriptor de archivos que se refiere a un archivo distinto de un directorio.

`ENOMEM`

: El núcleo no pudo asignar suficiente memoria para completar la operación.

`EPERM`

: El proceso invocante no tiene la capacidad necesaria `CAP_SYS_ADMIN`.

## Estándares

Linux.

## Historia

Linux 5.2, glibc 2.36.

## Ejemplos

`move_mount()` se puede utilizar para mover monturas adjuntas como las siguientes:

```
move_mount(AT_FDCWD, "/a", AT_FDCWD, "/b", 0);
```

Esto movería el objeto de montaje montado en `/a` a `/b`. El procedimiento anterior es funcionalmente equivalente a la siguiente operación de montaje utilizando `mount(2)`:

```
mount("/a", "/b", NULL, MS_MOVE, NULL);
```

`move_mount()` también se puede utilizar en conjunción con descriptores de archivos devueltos desde `open_tree(2)` o `open(2)`:

```
int fd = open_tree(AT_FDCWD, "/mnt", 0); /* open("/mnt", O_PATH); */
move_mount(fd, "", AT_FDCWD, "/mnt2", MOVE_MOUNT_F_EMPTY_PATH);
move_mount(fd, "", AT_FDCWD, "/mnt3", MOVE_MOUNT_F_EMPTY_PATH);
move_mount(fd, "", AT_FDCWD, "/mnt4", MOVE_MOUNT_F_EMPTY_PATH);
```

Esto movería el objeto de montaje montado en `/mnt` a `/mnt2`, luego `/mnt3`, y luego `/mnt4`.

Si el objeto de montaje de origen indicado por `from_dirfd` y `from_path` es un objeto de montaje separado, `move_mount()` se puede utilizar para adjuntarlo a un punto de montaje:

```
int fsfd, mntfd;
fsfd = fsopen("ext4", FSOPEN_CLOEXEC);
fsconfig(fsfd, FSCONFIG_SET_STRING, "source", "/dev/sda1", 0);
fsconfig(fsfd, FSCONFIG_SET_FLAG, "user_xattr", NULL, 0);
fsconfig(fsfd, FSCONFIG_CMD_CREATE, NULL, NULL, 0);
mntfd = fsmount(fsfd, FSMOUNT_CLOEXEC, MOUNT_ATTR_NODEV);
move_mount(mntfd, "", AT_FDCWD, "/home", MOVE_MOUNT_F_EMPTY_PATH);
```

Esto crearía un nuevo contexto de configuración de sistema de archivos para ext4, configurarlo, crear un objeto de montaje desprendido, y luego adjuntarlo a `/home`. El procedimiento anterior es funcionalmente equivalente a la siguiente operación de montaje utilizando `mount(2)`:

```
mount("/dev/sda1", "/home", "ext4", MS_NODEV, "user_xattr");
```

La misma operación también funciona con monturas desmontadas creadas con `open_tree(2)` con `OPEN_TREE_CLONE`:

```
int mntfd = open_tree(AT_FDCWD, "/home/cyphar", OPEN_TREE_CLONE);
move_mount(mntfd, "", AT_FDCWD, "/root", MOVE_MOUNT_F_EMPTY_PATH);
```

Esto crearía un nuevo bind-mount de `/home/cyphar` como objeto de montaje desmontado, y luego se adjunta a `/root`. El procedimiento anterior es funcionalmente equivalente a la siguiente operación de montaje utilizando `mount(2)`:

```
mount("/home/cyphar", "/root", NULL, MS_BIND, NULL);
```

## Véase también

`fsconfig(2)`, `fsmount(2)`, `fsopen(2)`, `fspick(2)`, `mount(2)`, `mount_setattr(2)`, `open_tree(2)`, `mount_namespaces(7)`

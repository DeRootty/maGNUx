# open_tree(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/open_tree.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/open_tree.2`; SHA-256 `7667e6d8939dab620ea684996fd3b7053189f03419ac12052648da95d3bc1006`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 11; segmentos con conservación literal por fragmentos: 2.

## Nombre

`open_tree` - abrir la ruta o crear el objeto de montaje desprendido y adjuntar a fd

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#define _GNU_SOURCE         /* See feature_test_macros(7) */
#include <fcntl.h>          /* Definition of AT_* constants */
#include <sys/mount.h>
```

```
int open_tree(int dirfd, const char *path, unsigned int flags);
```

```
#include <sys/syscall.h>    /* Definition of SYS_* constants */
```

```
int syscall(SYS_open_tree_attr,
            int dirfd, const char *path, unsigned int flags,
            struct mount_attr *_Nullable attr, size_t size);
```

`Note`: glibc no proporciona envoltura para `open_tree_attr()`, necesitando el uso de `syscall(2)`.

## Descripción

La llamada al sistema `open_tree()` forma parte de la suite de instalaciones de montaje basadas en archivos descriptores en Linux.

•

: Si `flags` contiene `OPEN_TREE_CLONE`, `open_tree()` crea un objeto de montaje desprendido que consiste en un bind-mount de la ruta especificada por `path`. Luego se devuelve un nuevo descriptor de archivos asociado con el objeto de montaje desprendido. El objeto de montaje es equivalente a un bind-mount que se crearía por `mount(2)` llamado con `MS_BIND`, excepto que está vinculado a un descriptor de archivo montado y no es montado.

: Como con los descriptores de archivos devueltos desde `fsmount(2)`, el descriptor de archivos resultante puede ser utilizado con `move_mount(2)`, `mount_setattr(2)`, u otras llamadas de sistema para hacer operaciones de montaje adicionales.

: Este objeto de montaje no se montará y se destruirá cuando el descriptor de archivo esté cerrado si no se adjunta de otra manera a un punto de montaje llamando a `move_mount(2)`. Esta operación implícita no montada es perezosa —como llamar a `umount2(2)` con `MNT_DETACH`; por lo tanto, cualquier referencia abierta existente a los archivos del objeto de montaje continuará funcionando, y el objeto de montaje sólo será completamente destruido una vez que deje de estar ocupado.

•

: Si `flags` no contiene `OPEN_TREE_CLONE`, `open_tree()` devuelve un descriptor de archivos que es exactamente equivalente a uno producido por `openat(2)` cuando se llama con el mismo `dirfd` y `path`.

En cualquier caso, el descriptor de archivo resultante actúa igual que el producido por `open(2)` con `O_PATH`, lo que significa que también puede ser utilizado como un argumento `dirfd` a llamadas al sistema "*`at()`". Sin embargo, a diferencia de `open(2)` llamada con `O_PATH`, los automontes se activarán por defecto por `open_tree()` a menos que `AT_NO_AUTOMOUNT` esté incluido en `flags`.

Como con "\a()" llamadas del sistema, `open_tree()` utiliza eldirfd argumenten junto con el argumento path* para determinar el camino a seguir, de la siguiente manera:

•

: Si el nombre de ruta dado en `path` es absoluto, entonces `dirfd` es ignorado.

•

: Si el nombre de ruta dado en `path` es relativo y `dirfd` es el valor especial `AT_FDCWD`, entonces `path` se interpreta en relación al directorio de trabajo actual del proceso invocante (como `open(2)`).

•

: Si el nombre de ruta dado en `path` es relativo, entonces se interpreta en relación con el directorio a que se refiere el descriptor de ficheros `dirfd` (en vez de relativo al directorio de trabajo actual del proceso de convocatoria, como lo hace `open(2)` para un nombre de ruta relativo).En este caso, `dirfd` debe ser un directorio que fue abierto para la lectura (`O_RDONLY`) o utilizando el indicador `O_PATH`.

•

: Si `path` es una cadena vacía, y `flags` contiene `AT_EMPTY_PATH`, entonces el descriptor de archivos `dirfd` se opera directamente. En este caso, `dirfd` puede referirse a cualquier tipo de archivo, no sólo un directorio.

Vea `openat(2)` para una explicación de por qué el argumento `dirfd` es útil.

`flags` se puede utilizar para controlar aspectos de la búsqueda de la ruta y propiedades del descriptor de archivos devuelto. Un valor para `flags` se construye por bitwise ORing cero o más de las siguientes constantes:

`AT_EMPTY_PATH`

: Si `path` es una cadena vacía, opera en el archivo a que se refiere `dirfd` (que puede haber sido obtenido de `open(2)`, `fsmount(2)`, o de otro `open_tree()` En este caso, `dirfd` puede referirse a cualquier tipo de archivo, no sólo un directorio. Si `dirfd` es `AT_FDCWD`, `open_tree()` funcionará en el directorio de trabajo actual del proceso invocante. Esta indicador es Linux-specific; definir `_GNU_SOURCE` para obtener su definición.

`AT_NO_AUTOMOUNT`

: No automonte el componente terminal ("basename") de `path` si es un directorio que es un punto de automount. Esto le permite crear un mango al punto de automount en sí, en lugar de la ubicación que montaría. Esta indicador no tiene efecto si el punto de montaje ya se ha montado. Esta indicador es específica para Linux; definir `_GNU_SOURCE` para obtener su definición.

`AT_SYMLINK_NOFOLLOW`

: Si `path` es un enlace simbólico, no lo desreferencie; en lugar de ello, cree un mango al enlace en sí mismo o un bind-mount de él. El descriptor de archivos resultante es indistinguible de uno producido por `openat(2)` con `O_PATH` perpetua`O_NOFOLLLOW`.

`OPEN_TREE_CLOEXEC`

: Establece el indicador de acceso cercano a la página web (`FD_CLOEXEC`) en el nuevo descriptor de archivos. Vea la descripción de el indicador `O_CLOEXEC` en `open(2)` por razones de por qué puede ser útil.

`OPEN_TREE_CLONE`

: En lugar de crear un `openat(2)`- estilo `O_PATH` descriptor de archivos, crear un bind-mount de `path` (akin to mount --bind) como objeto de montaje separado. Para hacer esta operación, el proceso invocante debe tener el `CAP_SYS_ADMIN` capacidad.

`AT_RECURSIVE`

: Cree un montaje de unión recurrente del camino (akin to mount --rbind) como un objeto de montaje separado. Esta indicador solo se permite en combinación con `OPEN_TREE_CLONE`.

### `open_tree_attr`()

La llamada al sistema `open_tree_attr()` funciona exactamente de la misma manera que `open_tree()`, excepto por las diferencias descritas aquí.

Después de realizar la misma operación que con `open_tree()`, `open_tree_attr()` aplicará los cambios de atributo de montaje descritos en `attr` al descriptor de archivos antes de que sea devuelto. (Ver `mount_attr(2type)` para una descripción de la estructura `mount_attr`. Como se describe en `mount_setattr(2)`, `size` debe ser configurado a `sizeof(struct mount_attr)` para apoyar futuras extensiones.) Si `attr` es `NULL`, o tiene `attr.attr_clr`, `attr.attr_set`, y `attr.propagation` todos listos a cero, entonces `open_tree_attr()` tiene un comportamiento idéntico a `open_tree()`.

La aplicación de `attr` al descriptor de fichero resultante tiene semántica idéntica a `mount_setattr(2)`, excepto las siguientes extensiones y cavernas generales:

•

: A diferencia de `mount_setattr(2)` llamado con un objeto de montaje desprendido `OPEN_TREE_CLONE` de `open_tree()`, `open_tree_attr()` puede especificar un ajuste diferente para `MOUNT_ATTR_IDMAP` al objeto original de montaje clonado con `OPEN_TREE_CLONE`.

: Añadiendo `MOUNT_ATTR_IDMAP` a `attr.attr_clr` desactivará el ID-mapping para el nuevo objeto de montaje; añadiendo `MOUNT_ATTR_IDMAP` a `attr.attr_set` configurará el objeto de montaje para que el ID-mapping definado por el espacio de nombres de usuario referenciado por el descriptor de ficheros `attr.userns_fd`. (Los semánticos de los cuales son idénticos a cuando `mount_setattr(2)` se utiliza para configurar `MOUNT_ATTR_IDMAP`.)

: Sólo se permite cambiar o eliminar el mapeo de un montaje con ID si se crea un nuevo objeto de montaje desprendido con `flags` incluyendo `OPEN_TREE_CLONE`.

•

: Si `flags` contiene `AT_RECURSIVE`, entonces los atributos descritos en `attr` se aplican recursivamente (como cuando `mount_setattr(2)` se llama con `AT_RECURSIVE`). Sin embargo, esto se aplica además al comportamiento `open_tree()` específico con respecto a `AT_RECURSIVE`, y por lo tanto `flags` también debe contener `OPEN_TREE_CLONE`.

Tenga en cuenta que si `flags` no contiene `OPEN_TREE_CLONE`, `open_tree_attr()` intentará modificar los atributos de montaje del objeto de montaje adjunto en el camino descrito por `dirfd` y `path`. Como con `mount_setattr(2)`, si dicho camino no es un punto de montaje, `open_tree_attr()` devolverá un error.

## Valor de retorno

En caso de éxito, se devuelve un nuevo descriptor de archivos. En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

## Errores

`EACCES`

: Se niega el permiso de búsqueda para uno de los directorios en el camino prefijo de `path`. (Ver también `path_resolution(7)`.)

`EBADF`

: `path` es relativa pero `dirfd` no es `AT_FDCWD` ni un descriptor de archivos válido.

`EFAULT`

: `path` es `NULL` o un puntero a una ubicación fuera del espacio de dirección accesible del proceso invocante.

`EINVAL`

: Bandera inválida especificada en `flags`.

`ELOOP`

: Demasiados enlaces simbólicos encontrados al resolver `path`.

`EMFILE`

: El proceso invocante tiene demasiados archivos abiertos para crear más.

`ENAMETOOLONG`

: `path` es más largo que `PATH_MAX`.

`ENFILE`

: El sistema tiene demasiados archivos abiertos para crear más.

`ENOENT`

: Un componente de `path` no existe, o es un enlace simbólico colgando.

`ENOENT`

: `path` es una cadena vacía, pero `AT_EMPTY_PATH` no se especifica en `flags`.

`ENOTDIR`

: Un componente del prefijo de ruta de `path` no es un directorio, o `path` es relativo y `dirfd` es un descriptor de archivos que se refiere a un archivo que no sea un directorio.

`ENOSPC`

: No se puede asignar el espacio de nombre "anónimo" necesario para contener el objeto de montaje de montaje de bind-mount desprendido `OPEN_TREE_CLONE`, ya que ello superaría el límite de usuario configurado en el número de espacios de montaje en el espacio de nombres de usuario actual. (Ver también `namespaces(7)`.)

`ENOMEM`

: El núcleo no pudo asignar suficiente memoria para completar la operación.

`EPERM`

: `flags` contiene `OPEN_TREE_CLONE` pero el proceso invocante no tiene la capacidad necesaria `CAP_SYS_ADMIN`.

## Estándares

Linux.

## Historia

`open_tree()`

: Linux 5.2, glibc 2.36.

`open_tree_attr()`

: Linux 6.15.

## Notas

### Propagación de montaje

Los objetos de montaje de montaje de montaje de bind creados por `open_tree()` con `OPEN_TREE_CLONE` no están asociados con el espacio de nombres de montaje del proceso invocante. En lugar de ello, cada objeto de montaje se coloca en un espacio de nombres de montaje "anónimo" recientemente asignado asociado al proceso invocante.

Uno de los efectos secundarios de esto es que (a diferencia de los montos de bind creados con `mount(2)`), la propagación de montaje (como se describe en `mount_namespaces(7)`) no se aplicará a los montantes de bind creados por `open_tree()` hasta que el bind-mount se adjunte con `move_mount(2)`, en cuyo punto el objeto de montaje se asociará con el espacio de nombres de montaje donde se adjunta y la propagación de montaje se reanudará. Tenga en cuenta que cualquier evento de propagación de montaje que ocurriera antes de que el objeto de montaje fuera acoplado no será propagado al objeto de montaje, incluso después de que se adjunta.

## Ejemplos

Los siguientes ejemplos muestran cómo `open_tree()` se puede utilizar en lugar de llamadas `mount(2)` más tradicionales con `MS_BIND`.

```
int srcfd = open_tree(AT_FDCWD, "/var", OPEN_TREE_CLONE);
move_mount(srcfd, "", AT_FDCWD, "/mnt", MOVE_MOUNT_F_EMPTY_PATH);
```

Primero, se crea un objeto de montaje desmontado de bind-mount de `/var` y se asocia con el descriptor de archivos `srcfd`. Luego, el objeto de montaje se adjunta a `/mnt` utilizando `move_mount(2)` con `MOVE_MOUNT_F_EMPTY_PATH` para solicitar que el objeto de montaje desprendido asociado con el descriptor de archivo `srcfd` se mueva (y así se adjunta) a `/mnt`.

El procedimiento anterior es funcionalmente equivalente a la siguiente operación de montaje utilizando `mount(2)`:

```
mount("/var", "/mnt", NULL, MS_BIND, NULL);
```

`OPEN_TREE_CLONE` se puede combinar con `AT_RECURSIVE` para crear objetos de montaje de montaje de montaje desprendidos recurrentes, que a su vez se pueden adjuntar a puntos de montaje para crear montajes de unión recursiva.

```
int srcfd = open_tree(AT_FDCWD, "/var",

                      OPEN_TREE_CLONE | AT_RECURSIVE);
move_mount(srcfd, "", AT_FDCWD, "/mnt", MOVE_MOUNT_F_EMPTY_PATH);
```

El procedimiento anterior es funcionalmente equivalente a la siguiente operación de montaje utilizando `mount(2)`:

```
mount("/var", "/mnt", NULL, MS_BIND | MS_REC, NULL);
```

Uno de los principales beneficios de usar `open_tree()` y `move_mount(2)` sobre el tradicional `mount(2)` es que operar con descriptores de archivos de estilo `dirfd` es mucho más fácil e intuitivo.

```
int srcfd = open_tree(100, "", AT_EMPTY_PATH | OPEN_TREE_CLONE);
move_mount(srcfd, "", 200, "foo", MOVE_MOUNT_F_EMPTY_PATH);
```

El procedimiento anterior es aproximadamente equivalente a la siguiente operación de montaje utilizando `mount(2)`:

```
mount("/proc/self/fd/100",

      "/proc/self/fd/200/foo",

      NULL, MS_BIND, NULL);
```

Además, puede utilizar el descriptor de archivos devuelto por `open_tree()` como argumento `dirfd` a cualquier llamada al sistema "*`at()`":

```
int dirfd, fd;
dirfd = open_tree(AT_FDCWD, "/etc", OPEN_TREE_CLONE);
fd = openat(dirfd, "passwd", O_RDONLY);
fchmodat(dirfd, "shadow", 0000, 0);
close(dirfd);
close(fd);
/* The bind-mount is now destroyed */
```

### `open_tree_attr`()

A continuación se muestra cómo `open_tree_attr()` se puede utilizar para tomar un montaje id-mapped existente y construir un nuevo objeto de montaje bind-mount con un atributo `MOUNT_ATTR_IDMAP` diferente. El objeto de montaje desmontado resultante se puede utilizar como cualquier otro objeto de montaje devuelto por `open_tree()`.

```
int nsfd1, nsfd2;
int mntfd1, mntfd2, mntfd3;
struct mount_attr attr;
mntfd1 = open_tree(AT_FDCWD, "/foo", OPEN_TREE_CLONE);
/* Configure the id-mapping of mntfd1 */
nsfd1 = open("/proc/1234/ns/user", O_RDONLY);
memset(&attr, 0, sizeof(attr));
attr.attr_set = MOUNT_ATTR_IDMAP;
attr.userns_fd = nsfd1;
mount_setattr(mntfd1, "", AT_EMPTY_PATH, &attr, sizeof(attr));
/* Create a new copy with a different id-mapping */
nsfd2 = open("/proc/5678/ns/user", O_RDONLY);
memset(&attr, 0, sizeof(attr));
attr.attr_clr = MOUNT_ATTR_IDMAP;
attr.attr_set = MOUNT_ATTR_IDMAP;
attr.userns_fd = nsfd2;
mntfd2 = open_tree_attr(mntfd1, "", OPEN_TREE_CLONE,

                        &attr, sizeof(attr));
/* Create a new copy with the id-mapping cleared */
memset(&attr, 0, sizeof(attr));
attr.attr_clr = MOUNT_ATTR_IDMAP;
mntfd3 = open_tree_attr(mntfd1, "", OPEN_TREE_CLONE,

                        &attr, sizeof(attr));
```

`open_tree_attr()` también se puede utilizar con objetos de montaje adjuntos; el ejemplo anterior sólo está destinado a ser ilustrativo.

## Véase también

`fsconfig(2)`, `fsmount(2)`, `fsopen(2)`, `fspick(2)`, `mount(2)`, `mount_setattr(2)`, `move_mount(2)`, `mount_namespaces(7)`

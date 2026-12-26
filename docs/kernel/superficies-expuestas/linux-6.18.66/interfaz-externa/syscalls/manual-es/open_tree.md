# open_tree(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/open_tree.2) · [Fuentes](../fuentes-man-pages.md)

**Cotejo directo por el asistente el 21-12-2026.** Traducción automática inicial del 17-12-2026. [Informe del lote](auditoria-semantica/cotejo-directo-076.md). Quedan pendientes la revisión humana y la validación en Linux 6.18.66. Para decisiones de autorización o ABI deben consultarse el original y la interfaz del núcleo.

Autoría: Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/open_tree.2`; SHA-256 `7667e6d8939dab620ea684996fd3b7053189f03419ac12052648da95d3bc1006`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 11; segmentos con conservación literal por fragmentos: 2.

## Nombre

`open_tree` - abrir una ruta o crear un objeto de montaje separado y asociarlo a un descriptor de archivo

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

Según el manual, glibc no proporciona una función envoltorio para `open_tree_attr()`, por lo que es necesario utilizar `syscall(2)`.

## Descripción

`open_tree()` forma parte del conjunto de llamadas al sistema de Linux que permiten gestionar montajes mediante descriptores de archivo.

**Con `OPEN_TREE_CLONE` en `flags`**, `open_tree()` crea un objeto de montaje separado del árbol de montajes. Consiste en un montaje por vínculo (*bind mount*) de la ruta indicada en `path`. La llamada devuelve un nuevo descriptor de archivo asociado a ese objeto. El montaje equivale al que se crearía con `mount(2)` y `MS_BIND`, con la particularidad de que queda asociado a un descriptor sin incorporarse al árbol del sistema de archivos.

Al igual que los descriptores devueltos por `fsmount(2)`, este descriptor se puede utilizar con `move_mount(2)`, `mount_setattr(2)` u otras llamadas similares para efectuar más operaciones de montaje.

Si el objeto no se ha asociado a un punto de montaje mediante `move_mount(2)`, al cerrar el descriptor se desmonta y se destruye. Este desmontaje implícito es diferido, como al llamar a `umount2(2)` con `MNT_DETACH`. Las referencias abiertas a los archivos del montaje siguen funcionando y el objeto solo se destruye por completo cuando deja de estar en uso.

**Sin `OPEN_TREE_CLONE` en `flags`**, `open_tree()` devuelve un descriptor de archivo exactamente equivalente al que produciría `openat(2)` con los mismos valores de `dirfd` y `path`.

En ambos casos, el descriptor resultante se comporta como uno obtenido con `open(2)` y `O_PATH`. También puede pasarse como argumento `dirfd` a las llamadas al sistema de la familia `*at()`. A diferencia de `open(2)` con `O_PATH`, `open_tree()` activa por omisión los automontajes, salvo que `flags` incluya `AT_NO_AUTOMOUNT`.

Como las llamadas `*at()`, `open_tree()` combina `dirfd` y `path` para determinar la ruta sobre la que se opera.

- Si `path` es una ruta absoluta, se ignora `dirfd`.
- Si `path` es relativa y `dirfd` tiene el valor especial `AT_FDCWD`, se interpreta respecto del directorio de trabajo actual del proceso llamante, igual que con `open(2)`.
- Para una ruta relativa con un descriptor de directorio en `dirfd` se toma como base ese directorio en lugar del directorio de trabajo actual que utilizaría `open(2)`. El directorio debe haberse abierto para lectura (`O_RDONLY`) o con `O_PATH`.
- Si `path` es una cadena vacía y `flags` incluye `AT_EMPTY_PATH`, se opera directamente sobre `dirfd`. En este caso, el descriptor puede referirse a cualquier tipo de archivo, incluidos los directorios.

Véase en `openat(2)` la explicación de la utilidad de `dirfd`.

`flags` controla aspectos de la resolución de la ruta y propiedades del descriptor devuelto. Se construye combinando mediante OR bit a bit cero o más de las siguientes constantes.

**`AT_EMPTY_PATH`**

Con una cadena vacía en `path`, opera sobre el archivo al que se refiere `dirfd`. El descriptor puede proceder de `open(2)`, de `fsmount(2)` o de otra llamada a `open_tree()` y puede referirse a cualquier tipo de archivo. Si `dirfd` vale `AT_FDCWD`, `open_tree()` opera sobre el directorio de trabajo actual del proceso llamante. Este indicador es específico de Linux. Para obtener su definición hay que definir `_GNU_SOURCE`.

**`AT_NO_AUTOMOUNT`**

Si el último componente de `path` (nombre base) es un directorio que constituye un punto de automontaje, no se activa el automontaje. Esto permite obtener una referencia al propio punto de automontaje en lugar de a la ubicación que se montaría en él. Si ya hay otro montaje sobre ese punto, el indicador carece de efecto. Es específico de Linux. Para obtener su definición hay que definir `_GNU_SOURCE`.

**`AT_SYMLINK_NOFOLLOW`**

Si `path` es un enlace simbólico, no se sigue el enlace. Se crea una referencia al propio enlace o un montaje por vínculo de este. El descriptor resultante es indistinguible del que se obtiene con `openat(2)` y `O_PATH | O_NOFOLLOW`.

> **Nota de cotejo.** El original escribe `O_NOFOLLLOW`. La constante que figura en la cabecera de Linux es `O_NOFOLLOW`.

**`OPEN_TREE_CLOEXEC`**

Activa en el nuevo descriptor el indicador de cierre al ejecutar otro programa (`FD_CLOEXEC`). Véase en `open(2)` la explicación de la utilidad de `O_CLOEXEC`.

**`OPEN_TREE_CLONE`**

En vez de crear un descriptor `O_PATH` al estilo de `openat(2)`, crea un montaje por vínculo de `path`, similar al de `mount --bind`, como objeto de montaje separado. El proceso llamante debe tener la capacidad `CAP_SYS_ADMIN` para realizar esta operación.

**`AT_RECURSIVE`**

Crea un montaje por vínculo recursivo de la ruta, similar al de `mount --rbind`, como objeto de montaje separado. Solo se permite junto con `OPEN_TREE_CLONE`.

### `open_tree_attr()`

`open_tree_attr()` funciona exactamente igual que `open_tree()`, con las diferencias descritas a continuación.

Tras realizar la misma operación que `open_tree()` y antes de devolver el descriptor, `open_tree_attr()` aplica al montaje correspondiente los cambios de atributos indicados por `attr`. Véase en `mount_attr(2type)` la descripción de la estructura `mount_attr`. Como se indica en `mount_setattr(2)`, para admitir futuras ampliaciones hay que asignar a `size` el valor `sizeof(struct mount_attr)`.

Si `attr` es `NULL` o si `attr.attr_clr`, `attr.attr_set` y `attr.propagation` valen los tres cero, el comportamiento de `open_tree_attr()` es idéntico al de `open_tree()`.

> **Nota de cotejo.** En Linux 6.18.66, si `attr` es `NULL`, `size` debe valer cero. Con una estructura no nula hay comprobaciones previas incluso si sus tres campos son cero. Véase el [contraste con el código](auditoria-semantica/cotejo-directo-076.md#atributos-y-rutas-vacías).

La aplicación de `attr` al descriptor resultante tiene la misma semántica que `mount_setattr(2)`, con las siguientes ampliaciones y salvedades.

- Al clonar un montaje con `OPEN_TREE_CLONE`, `open_tree_attr()` permite configurar `MOUNT_ATTR_IDMAP` de forma diferente a la del montaje original. Esta posibilidad la distingue de una llamada a `mount_setattr(2)` sobre un montaje separado obtenido de la forma habitual con `open_tree()` y `OPEN_TREE_CLONE`.
- Incluir `MOUNT_ATTR_IDMAP` en `attr.attr_clr` desactiva la correspondencia de identificadores en el nuevo montaje. Incluirlo en `attr.attr_set` configura la correspondencia que define el espacio de nombres de usuario al que se refiere el descriptor `attr.userns_fd`, con la misma semántica que al configurar `MOUNT_ATTR_IDMAP` mediante `mount_setattr(2)`.
- Solo se puede cambiar o eliminar la correspondencia de identificadores de un montaje que ya la tenga si se crea un nuevo objeto de montaje separado con `OPEN_TREE_CLONE` en `flags`.
- Si `flags` contiene `AT_RECURSIVE`, se aplican recursivamente los atributos de `attr`, igual que al llamar a `mount_setattr(2)` con `AT_RECURSIVE`. Este efecto se suma al que tiene `AT_RECURSIVE` en `open_tree()`, por lo que `flags` también debe incluir `OPEN_TREE_CLONE`.

Si `flags` no contiene `OPEN_TREE_CLONE`, `open_tree_attr()` intenta modificar los atributos del montaje asociado a la ruta especificada por `dirfd` y `path`. Como sucede con `mount_setattr(2)`, si esa ruta no es un punto de montaje, `open_tree_attr()` devuelve un error.

## Valor de retorno

En caso de éxito se devuelve un nuevo descriptor de archivo. En caso de error se devuelve `-1` y se establece `errno` para indicar la causa.

## Errores

| Error | Causa |
|---|---|
| `EACCES` | Se deniega el permiso de búsqueda en alguno de los directorios del prefijo de `path`. Véase también `path_resolution(7)`. |
| `EBADF` | `path` es relativa y `dirfd` no es `AT_FDCWD` ni un descriptor válido. |
| `EFAULT` | `path` es `NULL` o apunta fuera del espacio de direcciones accesible para el proceso llamante. |
| `EINVAL` | Se especificó un indicador no válido en `flags`. |
| `ELOOP` | Se encontraron demasiados enlaces simbólicos al resolver `path`. |
| `EMFILE` | El proceso llamante ya tiene demasiados archivos abiertos para abrir más. |
| `ENAMETOOLONG` | La longitud de `path` supera `PATH_MAX`. |
| `ENFILE` | El sistema ya tiene demasiados archivos abiertos para abrir más. |
| `ENOENT` | Algún componente de `path` no existe o es un enlace simbólico cuyo destino no existe. |
| `ENOENT` | `path` es una cadena vacía y `flags` no incluye `AT_EMPTY_PATH`. |
| `ENOTDIR` | Algún componente del prefijo de `path` no es un directorio, o bien `path` es relativa y `dirfd` es un descriptor de un archivo que no es un directorio. |
| `ENOSPC` | No se pudo asignar el espacio de nombres de montaje «anónimo» necesario para albergar el montaje por vínculo separado de `OPEN_TREE_CLONE`. Se superaría el límite por usuario configurado para el número de espacios de nombres de montaje en el espacio de nombres de usuario actual. Véase también `namespaces(7)`. |
| `ENOMEM` | El núcleo no pudo reservar suficiente memoria para completar la operación. |
| `EPERM` | `flags` incluye `OPEN_TREE_CLONE` y el proceso llamante carece de la capacidad necesaria, `CAP_SYS_ADMIN`. |

## Estándares

Linux.

## Historia

- `open_tree()` se incorporó en Linux 5.2 y glibc 2.36.
- `open_tree_attr()` se incorporó en Linux 6.15.

## Notas

### Propagación de montajes

Los montajes por vínculo que crea `open_tree()` con `OPEN_TREE_CLONE` no se asocian al espacio de nombres de montaje del proceso llamante. Para cada objeto se asigna un nuevo espacio de nombres de montaje «anónimo» asociado al proceso llamante y se coloca en él el objeto.

A diferencia de lo que sucede con los montajes por vínculo creados con `mount(2)`, la propagación de montajes descrita en `mount_namespaces(7)` no se aplica a los creados con `open_tree()` hasta que se incorporan mediante `move_mount(2)`. En ese momento, el objeto queda asociado al espacio de nombres de montaje al que se incorporó y se reanuda la propagación.

Los eventos de propagación anteriores a la incorporación del objeto no se le transmiten, ni siquiera después de incorporarlo.

## Ejemplos

Estos ejemplos muestran cómo utilizar `open_tree()` en lugar de las llamadas tradicionales a `mount(2)` con `MS_BIND`.

```
int srcfd = open_tree(AT_FDCWD, "/var", OPEN_TREE_CLONE);
move_mount(srcfd, "", AT_FDCWD, "/mnt", MOVE_MOUNT_F_EMPTY_PATH);
```

Primero se crea un montaje por vínculo separado de `/var` y se asocia al descriptor `srcfd`. Después se llama a `move_mount(2)` con `MOVE_MOUNT_F_EMPTY_PATH` para indicar que se traslade el objeto de montaje asociado a `srcfd` y se incorpore a `/mnt`.

El procedimiento equivale funcionalmente a esta operación con `mount(2)`.

```
mount("/var", "/mnt", NULL, MS_BIND, NULL);
```

Se pueden combinar `OPEN_TREE_CLONE` y `AT_RECURSIVE` para crear montajes por vínculo recursivos separados y después incorporarlos a puntos de montaje para obtener montajes por vínculo recursivos.

```
int srcfd = open_tree(AT_FDCWD, "/var",

                      OPEN_TREE_CLONE | AT_RECURSIVE);
move_mount(srcfd, "", AT_FDCWD, "/mnt", MOVE_MOUNT_F_EMPTY_PATH);
```

El procedimiento equivale funcionalmente a esta operación con `mount(2)`.

```
mount("/var", "/mnt", NULL, MS_BIND | MS_REC, NULL);
```

Una de las principales ventajas de utilizar `open_tree()` y `move_mount(2)` frente a la llamada tradicional `mount(2)` es la mayor facilidad para trabajar con descriptores de tipo `dirfd`.

```
int srcfd = open_tree(100, "", AT_EMPTY_PATH | OPEN_TREE_CLONE);
move_mount(srcfd, "", 200, "foo", MOVE_MOUNT_F_EMPTY_PATH);
```

El procedimiento equivale aproximadamente a esta operación con `mount(2)`.

```
mount("/proc/self/fd/100",

      "/proc/self/fd/200/foo",

      NULL, MS_BIND, NULL);
```

Además, el descriptor que devuelve `open_tree()` puede pasarse como argumento `dirfd` a cualquiera de las llamadas al sistema de la familia `*at()`.

> **Nota de cotejo.** El siguiente fragmento del original cambia los permisos de `shadow` mediante `fchmodat()`. El montaje por vínculo hace referencia a los mismos archivos. Cerrar los descriptores no deshace ese cambio.

```
int dirfd, fd;
dirfd = open_tree(AT_FDCWD, "/etc", OPEN_TREE_CLONE);
fd = openat(dirfd, "passwd", O_RDONLY);
fchmodat(dirfd, "shadow", 0000, 0);
close(dirfd);
close(fd);
/* The bind-mount is now destroyed */
```

### `open_tree_attr()`

El siguiente ejemplo muestra cómo utilizar `open_tree_attr()` para crear, a partir de un montaje existente con correspondencia de identificadores, un nuevo montaje por vínculo con un atributo `MOUNT_ATTR_IDMAP` distinto. El objeto de montaje separado resultante se puede utilizar como cualquier otro que devuelva `open_tree()`.

> **Nota de cotejo.** Se conserva el ejemplo original. Las dos llamadas a `open_tree_attr()` pasan una cadena vacía sin incluir `AT_EMPTY_PATH`. Además, la sinopsis indica que glibc no proporciona esa función envoltorio. Véase el [análisis del ejemplo](auditoria-semantica/cotejo-directo-076.md#atributos-y-rutas-vacías).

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

`open_tree_attr()` también puede utilizarse con montajes ya incorporados al árbol. El ejemplo anterior es meramente ilustrativo.

## Véase también

`fsconfig(2)`, `fsmount(2)`, `fsopen(2)`, `fspick(2)`, `mount(2)`, `mount_setattr(2)`, `move_mount(2)`, `mount_namespaces(7)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->

# fsmount(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/fsmount.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/fsmount.2`; SHA-256 `9e66231e7afb20da9a388e716e9baf2ec7bc2c74e9ad6f5f65e00e84ef38730e`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 10; segmentos con conservación literal por fragmentos: 1.

## Nombre

`fsmount` - instantiate mount object from filesystem context

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <sys/mount.h>
```

```
int fsmount(int fsfd, unsigned int flags, unsigned int attr_flags);
```

## Descripción

La llamada al sistema `fsmount()` forma parte de la suite de instalaciones de montaje basadas en archivos descriptores en Linux.

`fsmount()` crea un nuevo objeto de montaje desprendido para la raíz de la nueva instancia del sistema de archivos referenciado por el descriptor de archivo contextual del sistema de archivos `fsfd`. Luego se devuelve un nuevo descriptor de archivos asociado al objeto de montaje desprendido. Para crear un objeto de montaje con `fsmount()`, el proceso invocante debe tener la capacidad `CAP_SYS_ADMIN`.

El contexto del sistema de archivos debe haber sido creado con una llamada a `fsopen(2)` y luego tuvo una instancia de sistema de archivos instantáneamente con una llamada a `fsconfig(2)` con `FSCONFIG_CMD_CREATE` o `FSCONFIG_CMD_CREATE_EXCL` para estar en el estado correcto para esta operación (el modo "aguardar-mont" en la parlanza del kernel-desarrollo). A diferencia de `open_tree(2)` con `OPEN_TREE_CLONE`, `fsmount()` sólo se puede llamar un contexto para la vida de un objeto.

Como con los descriptores de archivo devueltos `open_tree(2)` con `OPEN_TREE_CLONE`, el descriptor de archivo devuelto se puede utilizar con `move_mount(2)`, `mount_setattr(2)`, u otro sistema de llamadas a hacer operaciones de montaje más. Este objeto de montaje será insuperable y destruido cuando el descriptor de archivo esté cerrado si no se adhieró de otra manera a un punto de montaje llamando `move_mount(2)`(Nota que la operación inestable en `close(2)` es perezoso, es como llamar `umount2(2)` con `MNT_DETACH`; cualquier referencia abierta existente a los archivos del objeto de montaje seguirá funcionando, y el objeto de montaje sólo será completamente destruido una vez que deje de estar ocupado.) El descriptor de archivos devuelto también actúa igual que el producido por `open(2)` con `O_PATH`, lo que significa que también puede ser utilizado como un argumento `dirfd` a llamadas al sistema "*`at()`".

`flags` controla la creación del descriptor de archivos devueltos. Un valor para `flags` se construye mediante bitwise ORing cero o más de las siguientes constantes:

`FSMOUNT_CLOEXEC`

: Establece el indicador de acceso cercano a la página web (`FD_CLOEXEC`) en el nuevo descriptor de archivos. Vea la descripción de el indicador `O_CLOEXEC` en `open(2)` por razones de por qué puede ser útil.

`attr_flags` especifica los atributos de montaje que se aplicarán al objeto de montaje creado, en forma de indicadores `MOUNT_ATTR_`***. Las indicadores se interpretan como si `mount_setattr(2)` se llamara con `attr.attr_set` con el mismo valor que `attr_flags`. `MOUNT_ATTR_`*\banderas que requerirían especificar campos adicionales en `mount_attr(2type)` (comoMOUNT`_ATTR_IDMAP`**) no son valores válidos de el indicador para `attr_flags`.

Si la operación `fsmount()` tiene éxito, el contexto del sistema de archivos asociado con el descriptor de archivos `fsfd` se restablece y se coloca en modo de reconfiguración, como si se hubiera devuelto por `fspick(2)`. Es posible que siga utilizando `fsconfig(2)` con el contexto del sistema de archivos de ahora en adelante, incluyendo la emisión del comando `FSCONFIG_CMD_RECONFIGURE` para reconfigurar la instancia del sistema de archivos.

## Valor de retorno

En caso de éxito, se devuelve un nuevo descriptor de archivos. En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

## Errores

`EBUSY`

: El contexto del sistema de archivos asociado con `fsfd` no está en el estado correcto para ser utilizado por `fsmount()`.

`EINVAL`

: `flags` tenía un conjunto de indicador inválida.

`EINVAL`

: `attr_flags` tenía un set de indicador inválido `MOUNT_ATTR_`***.

`EMFILE`

: El proceso invocante tiene demasiados archivos abiertos para crear más.

`ENFILE`

: El sistema tiene demasiados archivos abiertos para crear más.

`ENOSPC`

: No se puede asignar el espacio de nombres "anónimo" necesario para contener el nuevo objeto de montaje, ya que ello superaría el límite de usuario configurado en el número de espacios de montaje en el espacio de nombres de usuario actual. (Ver también `namespaces(7)`.)

`ENOMEM`

: El núcleo no pudo asignar suficiente memoria para completar la operación.

`EPERM`

: El proceso invocante no tiene la capacidad necesaria `CAP_SYS_ADMIN`.

## Estándares

Linux.

## Historia

Linux 5.2. glibc 2.36.

## Ejemplos

```
int fsfd, mntfd, tmpfd;
fsfd = fsopen("tmpfs", FSOPEN_CLOEXEC);
fsconfig(fsfd, FSCONFIG_CMD_CREATE, NULL, NULL, 0);
mntfd = fsmount(fsfd, FSMOUNT_CLOEXEC,

                MOUNT_ATTR_NODEV | MOUNT_ATTR_NOEXEC);
/* Create a new file without attaching the mount object */
tmpfd = openat(mntfd, "tmpfile", O_CREAT | O_EXCL | O_RDWR, 0600);
unlinkat(mntfd, "tmpfile", 0);
/* Attach the mount object to "/tmp" */
move_mount(mntfd, "", AT_FDCWD, "/tmp", MOVE_MOUNT_F_EMPTY_PATH);
```

## Véase también

`fsconfig(2)`, `fsopen(2)`, `fspick(2)`, `mount(2)`, `mount_setattr(2)`, `move_mount(2)`, `open_tree(2)`, `mount_namespaces(7)`

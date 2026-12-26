# fsmount(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/fsmount.2) · [Fuentes](../fuentes-man-pages.md)

**Cotejo directo por el asistente el 18-12-2026.** Traducción automática inicial del 17-12-2026. [Informe del lote](auditoria-semantica/cotejo-directo-023.md). Quedan pendientes la revisión humana y la validación en Linux 6.18.66. Pueden persistir errores. Para decisiones de autorización o ABI debe consultarse el original.

Autoría: Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/fsmount.2`; SHA-256 `9e66231e7afb20da9a388e716e9baf2ec7bc2c74e9ad6f5f65e00e84ef38730e`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 10; segmentos con conservación literal por fragmentos: 1.

## Nombre

`fsmount` — crear un objeto de montaje a partir de un contexto de sistema de archivos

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

La llamada al sistema `fsmount()` forma parte de las operaciones de montaje de Linux basadas en descriptores de archivo.

`fsmount()` crea un objeto de montaje nuevo, aún sin asociar a un punto de montaje, para la raíz de la nueva instancia del sistema de archivos a la que hace referencia el descriptor de contexto `fsfd`. Devuelve un nuevo descriptor de archivo asociado a ese objeto. El proceso invocante debe tener la capacidad `CAP_SYS_ADMIN` para crear un objeto de montaje con `fsmount()`.

El contexto debe haberse creado con `fsopen(2)`. Después debe haberse creado en él una instancia del sistema de archivos mediante `fsconfig(2)` con `FSCONFIG_CMD_CREATE` o `FSCONFIG_CMD_CREATE_EXCL`. Así se alcanza el estado requerido para esta operación, denominado «awaiting-mount» (en espera de montaje) por los desarrolladores del núcleo. A diferencia de `open_tree(2)` con `OPEN_TREE_CLONE`, solo se puede llamar una vez a `fsmount()` durante la vida de un contexto de sistema de archivos para producir un objeto de montaje.

Como ocurre con los descriptores que devuelve `open_tree(2)` con `OPEN_TREE_CLONE`, el descriptor devuelto permite realizar otras operaciones de montaje mediante `move_mount(2)`, `mount_setattr(2)` o llamadas similares. Si el objeto no se ha asociado a un punto de montaje mediante `move_mount(2)`, al cerrar el descriptor se desmontará y destruirá. El desmontaje al llamar a `close(2)` es diferido, como al llamar a `umount2(2)` con `MNT_DETACH`. Las referencias abiertas a archivos de ese montaje seguirán funcionando y el objeto solo se destruirá por completo cuando deje de estar en uso. El descriptor devuelto también se comporta como uno obtenido con `open(2)` y `O_PATH`, por lo que puede usarse como argumento `dirfd` en las llamadas al sistema `*at()`.

`flags` controla la creación del descriptor devuelto. Su valor se construye combinando mediante OR bit a bit cero o más de las constantes siguientes.

- `FSMOUNT_CLOEXEC`. Activa el indicador de cierre al ejecutar (`FD_CLOEXEC`) en el nuevo descriptor. Véase la descripción de `O_CLOEXEC` en `open(2)` para conocer su utilidad.

`attr_flags` especifica los atributos que se aplicarán al objeto de montaje mediante indicadores `MOUNT_ATTR_*`. Se interpretan como si se llamara a `mount_setattr(2)` con `attr.attr_set` igual a `attr_flags`. Los indicadores `MOUNT_ATTR_*` que exigirían especificar campos adicionales de `mount_attr(2type)`, como `MOUNT_ATTR_IDMAP`, no son válidos en `attr_flags`.

Si `fsmount()` tiene éxito, el contexto asociado a `fsfd` se restablece y pasa al modo de reconfiguración, como si acabara de devolverlo `fspick(2)`. Se puede seguir usando `fsconfig(2)` con el contexto restablecido, incluso para emitir la orden `FSCONFIG_CMD_RECONFIGURE` y reconfigurar la instancia del sistema de archivos.

## Valor de retorno

En caso de éxito se devuelve un nuevo descriptor de archivo. En caso de error se devuelve -1 y se establece `errno` para indicar el error.

## Errores

- `EBUSY`. El contexto asociado a `fsfd` no está en el estado que requiere `fsmount()`.
- `EINVAL`. Se activó un indicador inválido en `flags`.
- `EINVAL`. Se activó un indicador `MOUNT_ATTR_*` inválido en `attr_flags`.
- `EMFILE`. El proceso invocante tiene demasiados archivos abiertos para crear más.
- `ENFILE`. El sistema tiene demasiados archivos abiertos para crear más.
- `ENOSPC`. No se pudo asignar el espacio de nombres de montaje «anónimo» necesario para contener el nuevo objeto. Hacerlo superaría el límite por usuario configurado para el número de espacios de nombres de montaje en el espacio de nombres de usuario actual. Véase también `namespaces(7)`.
- `ENOMEM`. El núcleo no pudo asignar memoria suficiente para completar la operación.
- `EPERM`. El proceso invocante carece de la capacidad requerida `CAP_SYS_ADMIN`.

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

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->

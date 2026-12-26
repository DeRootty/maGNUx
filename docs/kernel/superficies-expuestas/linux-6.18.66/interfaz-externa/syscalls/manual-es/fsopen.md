# fsopen(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/fsopen.2) · [Fuentes](../fuentes-man-pages.md)

**Cotejo directo por el asistente el 19-12-2026.** Traducción automática inicial del 17-12-2026. [Informe del lote](auditoria-semantica/cotejo-directo-044.md). Quedan pendientes la revisión humana y la validación en Linux 6.18.66. Pueden persistir errores. Para decisiones de autorización o ABI debe consultarse el original.

Autoría: Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/fsopen.2`; SHA-256 `d6a498ff7597cdc4e8b1dac3162364014a20bc474feceac45824c6ddd3c8bf26`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 11; segmentos con conservación literal por fragmentos: 1.

## Nombre

`fsopen` - crear un nuevo contexto de sistema de archivos

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <sys/mount.h>
```

```
int fsopen(const char *fsname, unsigned int flags);
```

## Descripción

`fsopen()` forma parte de las llamadas al sistema de Linux que permiten gestionar montajes mediante descriptores de archivo.

`fsopen()` crea en el núcleo un contexto de configuración vacío para el sistema de archivos identificado por `fsname`, lo pone en modo de creación y devuelve un nuevo descriptor de archivo asociado al contexto. Para crear el contexto, el proceso invocante debe tener la capacidad `CAP_SYS_ADMIN`.

El contexto representa en el núcleo una transacción pendiente. Contiene los parámetros que se aplicarán al crear una instancia del sistema de archivos o al modificar la configuración de una instancia existente, como ocurre al utilizar `fspick(2)`.

Una vez obtenido el contexto con `fsopen()`, el procedimiento habitual es el siguiente.

1. Pase el descriptor del contexto a `fsconfig(2)` para especificar los parámetros del sistema de archivos. Repita la operación cuantas veces sea necesario.
2. Pase el mismo descriptor a `fsconfig(2)` con `FSCONFIG_CMD_CREATE` para crear una instancia del sistema de archivos con la configuración indicada.
3. Pase el descriptor del contexto a `fsmount(2)`. Esta llamada crea para la raíz de la instancia un objeto de montaje todavía sin asociar a ningún punto de montaje y lo vincula a un nuevo descriptor. El contexto pasa al modo de reconfiguración, similar al que se obtiene con `fspick(2)`. Una vez creado el objeto de montaje, se puede cerrar con seguridad el descriptor del contexto.
4. Puede usar el descriptor del objeto de montaje como argumento `dirfd` en llamadas al sistema de la familia `*at()`. También puede pasarlo a `move_mount(2)` para asociar el objeto a un punto de montaje. Esta asociación evita que el objeto se desmonte y se destruya al cerrar su descriptor. Es posible combinar ambos usos.

El descriptor del objeto de montaje sigue vinculado al objeto después de estas operaciones. Puede reutilizarse con `move_mount(2)` y con las llamadas `*at()` tantas veces como sea necesario.

El modo del contexto determina qué operaciones se permiten en cada fase. `fsopen()` inicia la fase de creación. Entre `FSCONFIG_CMD_CREATE` y `fsmount(2)` el contexto permanece a la espera del montaje. Al seleccionar una instancia existente con `fspick(2)`, el contexto se encuentra en la fase de reconfiguración.

El descriptor que devuelve `fsopen()` también permite que los controladores de sistemas de archivos proporcionen información de diagnóstico más detallada que la habitual de `errno(3)`. Si se produce un error en cualquier fase, `read(2)` sobre el descriptor del contexto permite recuperar la información adicional disponible. El apartado «Interfaz de recuperación de mensajes» describe el formato.

El argumento `flags` controla la creación del descriptor del contexto. Puede valer cero o formarse mediante una operación OR bit a bit con los indicadores admitidos.

`FSOPEN_CLOEXEC`

: Activa en el nuevo descriptor el indicador `FD_CLOEXEC`, que hace que se cierre al ejecutar con éxito un nuevo programa. Véase la explicación de `O_CLOEXEC` en `open(2)` para conocer su utilidad.

En `/proc/filesystems` se pueden consultar los sistemas de archivos admitidos por el núcleo en ejecución y, por tanto, los valores válidos de `fsname`. Véase también `proc_filesystems(5)`.

### Interfaz de recuperación de mensajes

Al operar sobre un contexto de configuración, el controlador del sistema de archivos puede enviar información adicional al espacio de usuario mediante mensajes de texto.

En cualquier momento se puede llamar a `read(2)` sobre un descriptor de contexto obtenido con `fsopen()` o `fspick(2)`. Cada lectura satisfactoria devuelve un solo mensaje con un prefijo que indica su clase.

- `e mensaje` indica un error. Normalmente, la llamada al sistema que originó el mensaje también devuelve un error.
- `w mensaje` indica una advertencia.
- `i mensaje` indica un mensaje informativo.

Los mensajes se retiran de la cola al leerlos. La capacidad de la cola es limitada, por lo que pueden perderse mensajes. Si la cola está vacía, `read(2)` devuelve `-1` y establece `errno` en `ENODATA`. Si el búfer `buf` de `read(2)` no puede contener el mensaje completo, la llamada devuelve `-1` y establece `errno` en `EMSGSIZE` (véase Fallos).

Cada contexto tiene su propia cola, incluso si varios contextos hacen referencia a la misma instancia del sistema de archivos, como sucede al invocar varias veces `fspick(2)` sobre el mismo montaje. Los descriptores que comparten una misma descripción de archivo abierto, como los obtenidos con `dup(2)`, comparten también la cola.

El texto del mensaje suele comenzar con el nombre del sistema de archivos o del subsistema del núcleo que lo registró, aunque hay excepciones. Para más detalles, consúltese el código fuente del núcleo de Linux.

## Valor de retorno

En caso de éxito, `fsopen()` devuelve un nuevo descriptor de archivo. En caso de error, devuelve `-1` y establece `errno` para indicar la causa.

## Errores

`EFAULT`

: `fsname` es `NULL` o apunta fuera del espacio de direcciones accesible para el proceso invocante.

`EINVAL`

: `flags` contiene un indicador no válido.

`EMFILE`

: El proceso invocante ha alcanzado su límite de archivos abiertos.

`ENFILE`

: El sistema ha alcanzado su límite de archivos abiertos.

`ENODEV`

: El núcleo no admite el sistema de archivos indicado por `fsname`.

`ENOMEM`

: El núcleo no pudo reservar suficiente memoria para completar la operación.

`EPERM`

: El proceso invocante carece de la capacidad requerida `CAP_SYS_ADMIN`.

## Estándares

Linux.

## Historia

Linux 5.2. glibc 2.36.

## Fallos

### Interfaz de recuperación de mensajes y `EMSGSIZE`

Si el búfer es demasiado pequeño para el siguiente mensaje de la cola del contexto, `read(2)` devuelve `-1` y establece `errno(3)` en `EMSGSIZE`.

Aunque la lectura falle, el mensaje se retira de la cola sin copiar ningún dato al búfer. El mensaje se pierde sin que se avise de su eliminación.

Para evitar la pérdida de información de diagnóstico, los programas deben reservar búferes capaces de contener cualquier mensaje de longitud razonable.

## Ejemplos

El ejemplo siguiente muestra cómo montar en `/mnt` el sistema de archivos `ext4(5)` almacenado en `/dev/sdb1`.

> **Nota de la revisión.** En el original falta un punto y coma al final de la llamada a `fsconfig()` que establece `"iversion"`. El bloque se reproduce tal como figura en la fuente. Para compilar el fragmento hay que añadir ese signo.

```
int fsfd, mntfd;
fsfd = fsopen("ext4", FSOPEN_CLOEXEC);
fsconfig(fsfd, FSCONFIG_SET_FLAG, "ro", NULL, 0);
fsconfig(fsfd, FSCONFIG_SET_PATH, "source", "/dev/sdb1", AT_FDCWD);
fsconfig(fsfd, FSCONFIG_SET_FLAG, "noatime", NULL, 0);
fsconfig(fsfd, FSCONFIG_SET_FLAG, "acl", NULL, 0);
fsconfig(fsfd, FSCONFIG_SET_FLAG, "user_xattr", NULL, 0);
fsconfig(fsfd, FSCONFIG_SET_FLAG, "iversion", NULL, 0)
fsconfig(fsfd, FSCONFIG_CMD_CREATE, NULL, NULL, 0);
mntfd = fsmount(fsfd, FSMOUNT_CLOEXEC, MOUNT_ATTR_RELATIME);
move_mount(mntfd, "", AT_FDCWD, "/mnt", MOVE_MOUNT_F_EMPTY_PATH);
```

Primero se crea el contexto de configuración de ext4 asociado al descriptor `fsfd`. Con `fsconfig(2)` se especifican parámetros como el origen del sistema de archivos y después se crea la instancia mediante `FSCONFIG_CMD_CREATE`. A continuación, `fsmount(2)` crea un objeto de montaje asociado al descriptor `mntfd`. Por último, `move_mount(2)` vincula ese objeto al punto de montaje elegido.

El procedimiento equivale funcionalmente a la siguiente llamada a `mount(2)`.

```
mount("/dev/sdb1", "/mnt", "ext4", MS_RELATIME,

      "ro,noatime,acl,user_xattr,iversion");
```

El siguiente ejemplo crea un objeto de montaje para un recurso compartido de un servidor NFS y establece una etiqueta del módulo de seguridad Smack. El programa utiliza el objeto directamente para abrir un archivo del recurso NFS sin asociarlo a un punto de montaje.

```
int fsfd, mntfd, fd;
fsfd = fsopen("nfs", 0);
fsconfig(fsfd, FSCONFIG_SET_STRING, "source", "example.com/pub", 0);
fsconfig(fsfd, FSCONFIG_SET_STRING, "nfsvers", "3", 0);
fsconfig(fsfd, FSCONFIG_SET_STRING, "rsize", "65536", 0);
fsconfig(fsfd, FSCONFIG_SET_STRING, "wsize", "65536", 0);
fsconfig(fsfd, FSCONFIG_SET_STRING, "smackfsdef", "foolabel", 0);
fsconfig(fsfd, FSCONFIG_SET_FLAG, "rdma", NULL, 0);
fsconfig(fsfd, FSCONFIG_CMD_CREATE, NULL, NULL, 0);
mntfd = fsmount(fsfd, 0, MOUNT_ATTR_NODEV);
fd = openat(mntfd, "src/linux-5.2.tar.xz", O_RDONLY);
```

Esta operación carece de un equivalente sencillo con `mount(2)`, ya que antes no era posible crear un objeto de montaje sin asociarlo a un punto de montaje.

## Véase también

`fsconfig(2)`, `fsmount(2)`, `fspick(2)`, `mount(2)`, `mount_setattr(2)`, `move_mount(2)`, `open_tree(2)`, `mount_namespaces(7)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->

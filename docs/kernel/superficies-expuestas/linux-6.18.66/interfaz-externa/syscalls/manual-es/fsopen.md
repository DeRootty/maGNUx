# fsopen(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/fsopen.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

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

La llamada al sistema `fsopen()` forma parte de la suite de instalaciones de montaje basadas en archivos descriptores en Linux.

`fsopen()` crea un contexto de configuración de sistema de archivos en blanco dentro del núcleo para el sistema de archivos llamado por `fsname` y lo coloca en modo de creación. Luego se devuelve un nuevo descriptor de archivos asociado al contexto de configuración del sistema de archivos. El proceso invocante debe tener la capacidad `CAP_SYS_ADMIN` para crear un nuevo contexto de configuración del sistema de archivos.

Un contexto de configuración de sistema de archivos es una representación en el canal de una transacción pendiente, que contiene un conjunto de parámetros de configuración que se deben aplicar al crear una nueva instancia de un sistema de archivos (o modificar la configuración de una instancia de sistema de archivos existente, como cuando se utiliza `fspick(2)`).

Después de obtener un contexto de configuración del sistema de archivos con `fsopen()`, el flujo de trabajo general para operar en el contexto parece lo siguiente:

(1)

: Pase el descriptor de archivo contextual del sistema de archivos a `fsconfig(2)` para especificar cualquier parámetro deseado del sistema de archivos. Esto puede hacerse tantas veces como sea necesario.

(2)

: Pase el mismo descriptor de archivos contextual del sistema de archivos a `fsconfig(2)` con `FSCONFIG_CMD_CREATE` para crear una instancia del sistema de archivos configurado.

(3)

: Pase el mismo descriptor de archivo contextual del sistema de archivos a `fsmount(2)` para crear un nuevo objeto de montaje desprendido para la raíz de la instancia del sistema de archivos, que se adjunta a un nuevo descriptor de archivos. (Esto también coloca el descriptor de archivo context de filesystem en modo de reconfiguración, similar al modo producido por `fspick(2)`.) Una vez que se haya creado un objeto de montaje con `fsmount(2)`, el descriptor de archivo contextual del sistema de archivo de archivo puede cerrarseguramente.

(4)

: Ahora que se ha creado un objeto de montaje, puede

•

: utilizar el descriptor de fichero de objeto de montaje desprendido como argumento `dirfd` a llamadas al sistema "*`at()`"; y/o

•

: adjuntar el objeto de montaje a un punto de montaje pasando el descriptor de archivo de objeto de montaje a `move_mount(2)`. Esto también evitará que el objeto de montaje sea inmontable y destruido cuando el descriptor de archivo de objeto de montaje esté cerrado.

: El descriptor de fichero de objeto de montaje seguirá asociado con el objeto de montaje incluso después de realizar las operaciones anteriores, por lo que puede utilizar repetidamente el descriptor de fichero de objeto de montaje con `move_mount(2)` y/o "*`at()`" sistema llama tantas veces como sea necesario.

Un contexto de sistema de archivos se moverá entre diferentes modos a lo largo de su ciclo de vida (como la fase de creación cuando se crea con `fsopen()`, la fase de reconfiguración cuando se selecciona una instancia de sistema de archivos existente con `fspick(2)`, y la fase intermedia "aguardando-mont" entre `FSCONFIG_CMD_CREATE` y `fsmount(2)`), que tiene un impacto en lo que las operaciones se permiten en el contexto de sistema de archivos.

El descriptor de archivos devuelto por `fsopen()` también actúa como un canal para los controladores de sistema de archivos para proporcionar información de diagnóstico más completa que normalmente se proporciona a través de la interfaz estándar `errno(3)` para llamadas al sistema. Si un error ocurre en cualquier momento durante el flujo de trabajo mencionado anteriormente, llamando a `read(2)` en el descriptor de archivo contextual del sistema de archivos recuperará cualquier información auxiliar sobre los errores encontrados. (Ver la sección "Interfasevalo de recuperación de formato" para más detalles.

`flags` se puede utilizar para controlar aspectos de la creación del descriptor de contexto de configuración del sistema de archivos. Un valor para `flags` se construye mediante bitwise ORing cero o más de las siguientes constantes:

`FSOPEN_CLOEXEC`

: Establece el indicador de acceso cercano a la página web (`FD_CLOEXEC`) en el nuevo descriptor de archivos. Vea la descripción de el indicador `O_CLOEXEC` en `open(2)` por razones de por qué puede ser útil.

Una lista de sistemas de archivos apoyados por el núcleo en ejecución (y por lo tanto una lista de valores válidos para `fsname`) se puede obtener de `/proc/filesystems`. (Ver también `proc_filesystems(5)`.)

### Interfaz de recuperación de mensajes

Al realizar operaciones en un contexto de configuración del sistema de archivos, el controlador del sistema de archivos puede optar por proporcionar información auxiliar al espacio de usuario en forma de cadenas de mensajes.

Los descriptores de archivos contextuales de filesystem devueltos por `fsopen()` y `fspick(2)` pueden ser consultados para cadenas de mensajes en cualquier momento llamando a `read(2)` en el descriptor de archivos. Cada llamada a `read(2)` devolverá un solo mensaje, prefijado para indicar su clase:

`e`*message*

: Se ha registrado un mensaje de error. Esto se asocia generalmente con un error que se devuelve de la llamada correspondiente del sistema que provocó este mensaje.

`w`*message*

: Se ha registrado un mensaje de advertencia.

`i`*message*

: Se ha registrado un mensaje informativo.

Los mensajes se eliminan de la cola como se leen. Tenga en cuenta que la cola del mensaje tiene una profundidad limitada, por lo que es posible que los mensajes se pierdan. Si no hay mensajes en la cola del mensaje, `read(2)` Volverá. -1 y `errno` se establecerá `ENODATA`Si el `buf` argumentación `read(2)` no es lo suficientemente grande para contener todo el mensaje, `read(2)` Volverá. -1 y `errno` se establecerá `EMSGSIZE`(Véase `BUGS`.)

Si hay múltiples contextos de sistema de archivos que se refieren a la misma instancia del sistema de archivos (como si se llama `fspick(2)` varias veces para el mismo montaje), cada uno obtiene su propia cola de mensaje independiente. Esto no se aplica a los descriptores de archivos múltiples que están vinculados a la misma descripción de archivos abiertos subyacentes (como los creados con `dup(2)`).

Las cadenas de mensajes se prefijan generalmente por el nombre del sistema de archivos o subsistema del núcleo que ha registrado el mensaje, aunque esto no siempre puede ser el caso. Consulte el código fuente del kernel de Linux para obtener detalles.

## Valor de retorno

En caso de éxito, se devuelve un nuevo descriptor de archivos. En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

## Errores

`EFAULT`

: `fsname` es `NULL` o un puntero a una ubicación fuera del espacio de dirección accesible del proceso invocante.

`EINVAL`

: `flags` tenía un conjunto de indicador inválida.

`EMFILE`

: El proceso invocante tiene demasiados archivos abiertos para crear más.

`ENFILE`

: El sistema tiene demasiados archivos abiertos para crear más.

`ENODEV`

: El sistema de archivos llamado `fsname` no es compatible con el núcleo.

`ENOMEM`

: El núcleo no pudo asignar suficiente memoria para completar la operación.

`EPERM`

: El proceso invocante no tiene la capacidad necesaria `CAP_SYS_ADMIN`.

## Estándares

Linux.

## Historia

Linux 5.2. glibc 2.36.

## Fallos

### Interfaz de recuperación de mensajes y `EMSGSIZE`

Como se describe en la subsección de "Message retrieval interface" arriba, llamando a `read(2)` con un búfer demasiado pequeño para contener el siguiente mensaje pendiente en la cola de mensajes para el contexto de configuración del sistema de archivos causará `read(2)` para volver -1 y establecer `errno(3)` a `EMSGSIZE`.

Sin embargo, esta operación fallida aún consume el mensaje de la cola del mensaje. Esto descarta efectivamente el mensaje en silencio, ya que no se copian datos en el buffer `read(2)`.

Los programas deben cuidarse para asegurar que sus búferes sean suficientemente grandes para contener cualquier cadena de mensajes razonable, a fin de evitar perder silenciosamente valiosa información de diagnóstico.

## Ejemplos

Para ilustrar el flujo de trabajo para crear un nuevo montaje, lo siguiente es un ejemplo de cómo montar un sistema de archivos `ext4(5)` almacenado en `/dev/sdb1` a `/mnt`.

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

Primero, se crea un contexto de configuración ext4 y se adjunta al descriptor de archivos `fsfd`. Luego, se proporcionan una serie de parámetros (como la fuente del sistema de archivos) utilizando `fsconfig(2)`, seguido por la instancia de sistema de archivos que se crea con `FSCONFIG_CMD_CREATE`. `fsmount(2)` se utiliza para crear un nuevo objeto de montaje adjunto al descriptor de archivos `mntfd`, que se adjunta al punto de montaje deseado utilizando `move_mount(2)`.

El procedimiento anterior es funcionalmente equivalente a la siguiente operación de montaje utilizando `mount(2)`:

```
mount("/dev/sdb1", "/mnt", "ext4", MS_RELATIME,

      "ro,noatime,acl,user_xattr,iversion");
```

Y aquí hay un ejemplo de crear un objeto de montaje de una cuota de servidor `NFS` y establecer una etiqueta de módulo de seguridad Smack. Sin embargo, en lugar de adjuntarlo a un punto de montaje, el programa utiliza el objeto de montaje directamente para abrir un archivo desde la acción `NFS`.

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

A diferencia del ejemplo anterior, esta operación no tiene equivalente trivial con `mount(2)`, ya que no fue posible crear un objeto de montaje que no se adjunta a ningún punto de montaje.

## Véase también

`fsconfig(2)`, `fsmount(2)`, `fspick(2)`, `mount(2)`, `mount_setattr(2)`, `move_mount(2)`, `open_tree(2)`, `mount_namespaces(7)`

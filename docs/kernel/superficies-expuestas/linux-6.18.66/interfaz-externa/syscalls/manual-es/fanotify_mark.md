# fanotify_mark(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/fanotify_mark.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/fanotify_mark.2`; SHA-256 `1fbea139be790310f5ce0d9e32d434f1087fb44c42576f4839e5fbd44419deb5`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 11; segmentos con conservación literal por fragmentos: 9.

## Nombre

fanotify_mark - añadir, eliminar o modificar una marca fanotify en un objeto del sistema de archivos

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <sys/fanotify.h>
```

```
int fanotify_mark(int fanotify_fd, unsigned int flags,
                  uint64_t mask, int dirfd,
                  const char *_Nullable path);
```

## Descripción

Para una visión general de la fanotify `API`, vea `fanotify(7)`.

`fanotify_mark()` añade, elimina o modifica una marca fanotify en un objeto de sistema de archivos. El callador debe tener permiso de lectura en el objeto del sistema de archivos que se va a marcar.

El argumento `fanotify_fd` es un descriptor de archivos devuelto por `fanotify_init(2)`.

`flags` es una máscara de bits que describe la modificación para realizar. Debe incluir exactamente uno de los siguientes valores:

`FAN_MARK_ADD`

: Los eventos en `mask` se añadirán a la máscara de marca (o a la máscara de ignorante). `mask` debe ser inevitable o el error `EINVAL` ocurrirá.

`FAN_MARK_REMOVE`

: Los eventos en el argumento `mask` serán eliminados de la máscara de marca (o de la máscara de ignorante). `mask` debe ser inevitable o el error `EINVAL` ocurrirá.

`FAN_MARK_FLUSH`

: Eliminar todas las marcas para sistemas de archivos, todas las marcas para montajes, o todas las marcas para directorios y archivos del grupo fanotify. Si `flags` contiene `FAN_MARK_MOUNT`, todas las marcas para montajes se eliminan del grupo. Si `flags` contiene `FAN_MARK_FILESYSTEM`, todas las marcas para sistemas de archivos se eliminan del grupo. De lo contrario, todas las marcas para directorios y archivos son eliminados. No hay indicador que no sea, y en la mayoría de los indicadores `FAN_MARK_MNTNS`, `FAN_MARK_MOUNT`, o `FAN_MARK_FILESYSTEM` se puede utilizar en conjunto con `FAN_MARK_FLUSH`. `mask` es ignorado.

Si no se especifica ninguno de los valores anteriores, o más de uno se especifica, la llamada falla con el error `EINVAL`.

Además, cero o más de los siguientes valores pueden ser ORed en `flags`:

`FAN_MARK_DONT_FOLLOW`

: Si `path` es un enlace simbólico, marca el enlace en sí mismo, en lugar del archivo al que se refiere. (Por defecto, `fanotify_mark()` dereferencias `path` si es un enlace simbólico.)

`FAN_MARK_ONLYDIR`

: Si el objeto del sistema de archivos a ser marcado no es un directorio, el error `ENOTDIR` será levantado.

`FAN_MARK_MNTNS` (desde Linux 6.14)

: Marca el espacio de nombres de montaje especificado por `path`. Si `path` no representa un espacio de nombres de montaje (por ejemplo `/proc/`pid`/ns/mnt`), la llamada falla con el error `EINVAL`. Se requiere un grupo fanotify que fue inicializado con el indicador `FAN_REPORT_MNT`.

`FAN_MARK_MOUNT`

: Marcar el montaje especificado por `path`Si `path` no es en sí mismo un punto de montaje, el soporte que contiene `path` Todos los directorios, subdirectorios y los archivos contenidos del montaje serán monitorizados. Los eventos que requieren que los objetos del sistema de archivos sean identificados por mangos de archivos, como `FAN_CREATE`, `FAN_ATTRIB`, `FAN_MOVE`, y `FAN_DELETE_SELF`, no se puede proporcionar como `mask` cuando `flags` contiene `FAN_MARK_MOUNT`. Intentar hacerlo resultará en el error `EINVAL` que se está devolviendo. El uso de esta indicador requiere la capacidad `CAP_SYS_ADMIN`.

`FAN_MARK_FILESYSTEM` (desde Linux 4.20)

: Marcar el sistema de archivos especificado por `path`. El sistema de archivos que contiene `path` será marcado. Todos los archivos y directorios contenidos del sistema de archivos desde cualquier punto de montaje serán monitorizados. El uso de esta indicador requiere la capacidad `CAP_SYS_ADMIN`.

`FAN_MARK_IGNORED_MASK`

: Los eventos en `mask` se añadirán o se eliminarán de la máscara de ignorar. Tenga en cuenta que los indicadores `FAN_ONDIR`, y `FAN_EVENT_ON_CHILD` no tienen efecto cuando se proporciona con esta indicador. El efecto de establecer los indicadores `FAN_ONDIR`, y `FAN_EVENT_ON_CHILD` en la máscara de marca de los eventos que se establecen en la máscara de ignorado es indefinido y depende de la versión del kernel de Linux. Específicamente, antes de Linux 5.9, establecer una máscara de marca en un archivo y una marca con máscara de ignorar en su directorio padre no resultaría en ignorar eventos en el archivo, independientemente de el indicador `FAN_EVENT_ON_CHILD` en la máscara de marca del directorio principal. Cuando la máscara de ignorar se actualiza con el indicador `FAN_MARK_IGNORED_MASK` en una marca que se actualizó previamente con el indicador `FAN_MARK_IGNORE`, la actualización falla con error `EEXIST`.

`FAN_MARK_IGNORE` (desde Linux 6.0, 5.15.154, y 5.10.220)

: Esta indicador tiene un efecto similar al establecer `FAN_MARK_IGNORED_MASK` indicador. `mask` se añadirá o se eliminará de la máscara ignorante. `FAN_MARK_IGNORED_MASK` indicador, esta indicador también tiene el efecto de que `FAN_ONDIR`, y `FAN_EVENT_ON_CHILD` los indicadores tienen efecto en la máscara de ignorar. Específicamente, a menos que la `FAN_ONDIR` indicador se establece con `FAN_MARK_IGNORE`, los eventos en directorios no serán ignorados. Si el indicador `FAN_EVENT_ON_CHILD` se establece con `FAN_MARK_IGNORE`, los eventos sobre niños serán ignorados. Por ejemplo, una marca en un directorio con combinación de una máscara con `FAN_CREATE` evento y `FAN_ONDIR` indicador y una máscara de ignorante con `FAN_CREATE` evento y sin `FAN_ONDIR` indicador, resultará en conseguir sólo los eventos para la creación de subdirectorios. `FAN_MARK_IGNORE` indicador para añadir a una máscara ignorante de un montaje, sistema de archivos o marca de inodo de directorio, la `FAN_MARK_IGNORED_SURV_MODIFY` La indicador debe ser especificada. `EINVAL` o `EISDIR` error.

`FAN_MARK_IGNORED_SURV_MODIFY`

: La máscara de ignorar sobrevivirá a eventos de modificación. Si esta indicador no está fijada, la máscara de ignorar se aclara cuando se produce un evento de modificación en el objeto marcado. Omitir esta indicador se utiliza normalmente para suprimir eventos (por ejemplo, `FAN_OPEN`) para un archivo específico, hasta que el contenido de ese archivo específico haya sido modificado. Es mucho menos útil suprimir eventos en un sistema de archivos completo, o montar, o en todos los archivos dentro de un directorio, hasta que el contenido de algún archivo modificado. Por esta razón, el indicador `FAN_MARK_IGNORE` requiere el indicador `FAN_MARK_IGNORED_SURV_MODIFY` en una marca de montaje, sistema de archivos o inode directorio. Esta indicador no puede ser eliminada de una marca una vez establecida. Cuando la máscara de ignorante se actualiza sin esta indicador en una marca que se actualizó previamente con los indicadores `FAN_MARK_IGNORE` y `FAN_MARK_IGNORED_SURV_MODIFY`, la actualización falla con error `EEXIST`.

`FAN_MARK_IGNORE_SURV`

: Se trata de un sinónimo para (`FAN_MARK_IGNORE`tención`FAN_MARK_IGNORED_SURV_MODIFY`).

`FAN_MARK_EVICTABLE` (desde Linux 5.19, 5.15.154, y 5.10.220)

: Cuando se crea una marca de inodo con esta indicador, el objeto inode no se colocará en el caché de inodo, por lo tanto, permitiendo que el objeto inode sea desalojado del caché de inodo cuando la presión de memoria en el sistema es alta. El desalojo del objeto inodo resulta en la marca de desalojo también se pierde. Cuando se actualiza la máscara de una marca de inodo desechable sin usar el indicador `FAN_MARK_EVICATBLE`, el inodo marcado se fija en caché de inodo y la marca ya no es desviable. Cuando la máscara de una marca de inodo no desalojable se actualiza con el indicador `FAN_MARK_EVICTABLE`, la marca de inodo sigue siendo no desalojable y la actualización falla con error `EEXIST`. Los montajes y sistemas de archivos no son objetos desalojables, por lo tanto, un intento de crear una marca de montaje o una marca de sistema de archivos con el indicador `FAN_MARK_EVICTABLE`, resultará en el error `EINVAL`. Por ejemplo, las marcas de inodo se pueden utilizar en combinación con marcas de montaje para reducir la cantidad de eventos de caminos no interesantes. El oyente del evento lee eventos, revisa si la ruta reportada en el evento es de interés, y si no es un directorio Las marcas de inodo desalojable permiten utilizar este método para un gran número de directorios sin la preocupación de fijar todas las inodes y agotar la memoria del sistema.

`mask` define qué eventos se escucharán (o que se ignorarán). Es una máscara de bits compuesta de los siguientes valores:

`FAN_ACCESS`

: Cree un evento cuando se accede a un archivo o directorio (pero véase `BUGS`) (read).

`FAN_MODIFY`

: Cree un evento cuando un archivo sea modificado (escribir).

`FAN_CLOSE_WRITE`

: Cree un evento cuando se cierre un archivo de escritura.

`FAN_CLOSE_NOWRITE`

: Cree un evento cuando se cierre un archivo o directorio solo lectura.

`FAN_OPEN`

: Cree un evento cuando se abra un archivo o directorio.

`FAN_OPEN_EXEC` (desde Linux 5.0)

: Cree un evento cuando se abra un archivo con la intención de ejecutarse. Consulte `NOTES` para más detalles.

`FAN_ATTRIB` (desde Linux 5.1)

: Crear un evento cuando los metadatos para un archivo o directorio han cambiado. Se requiere un grupo fanotify que identifique objetos del sistema de archivos por mangos de archivos.

`FAN_CREATE` (desde Linux 5.1)

: Crear un evento cuando se ha creado un archivo o directorio en un directorio marcado de padres. Se requiere un grupo fanotify que identifique objetos del sistema de archivos por mangos de archivos.

`FAN_DELETE` (desde Linux 5.1)

: Cree un evento cuando se haya eliminado un archivo o directorio en un directorio marcado de padres. Se requiere un grupo fanotify que identifique objetos del sistema de archivos por mangos de archivos.

`FAN_DELETE_SELF` (desde Linux 5.1)

: Crear un evento cuando se elimina un archivo marcado o directorio en sí mismo. Se requiere un grupo fanotify que identifique objetos del sistema de archivos por mangos de archivos.

`FAN_MOVED_FROM` (desde Linux 5.1)

: Cree un evento cuando se haya movido un archivo o directorio desde un directorio marcado de padres. Se requiere un grupo fanotify que identifique objetos del sistema de archivos por mangos de archivos.

`FAN_MOVED_TO` (desde Linux 5.1)

: Crear un evento cuando un archivo o directorio se ha trasladado a un directorio marcado de padres. Se requiere un grupo fanotify que identifique objetos del sistema de archivos por mangos de archivos.

`FAN_RENAME` (desde Linux 5.17, 5.15.154, y 5.10.220)

: Este evento contiene la misma información proporcionada por los eventos `FAN_MOVED_FROM` y `FAN_MOVED_TO`, sin embargo está representado por un solo evento con hasta dos registros de información. Se requiere un grupo fanotify que identifique objetos del sistema de archivos por mangos de archivos. Si el objeto del sistema de archivos a ser marcado no es un directorio, se planteará el error `ENOTDIR`.

`FAN_MOVE_SELF` (desde Linux 5.1)

: Crear un evento cuando se ha movido un archivo marcado o un directorio en sí mismo. Se requiere un grupo fanotify que identifique objetos del sistema de archivos por mangos de archivos.

`FAN_MNT_ATTACH`

`FAN_MNT_DETACH` (ambos desde Linux 6.14)

: Crear un evento cuando un montaje fue conectado o separado de un marcado espacio de nombres de montaje, respectivamente. Un intento de establecer esta indicador en una marca de inodo, montaje o sistema de archivos resultará en el error `EINVAL`. An fanotify grupo que fue inicializado con indicador `FAN_REPORT_MNT` y el indicador de marca `FAN_MARK_MNTNS` se requiere un registro de información adicional de tipo `FAN_EVENT_INFO_TYPE_MNT` es devuelto con el evento. Ver `fanotify(7)` para más detalles.

`FAN_FS_ERROR` (desde Linux 5.16, 5.15.154, y 5.10.220)

: Cree un evento cuando se detecta un error de sistema de archivos que conduce a metadatos inconsistentes de sistema de archivos. `FAN_EVENT_INFO_TYPE_ERROR` se devuelve para cada evento en el buffer de lectura. fanotify grupo que identifica objetos del sistema de archivos por mangos de archivos es necesario. Los eventos de este tipo dependen del soporte del sistema de archivos subyacente. En el momento de escribir, sólo el `ext4` informes de los sistemas de archivos `FAN_FS_ERROR` eventos. `fanotify(7)` para más detalles.

`FAN_OPEN_PERM`

: Crear un evento cuando se solicite un permiso para abrir un archivo o directorio. Se requiere un descriptor de archivo fanotify creado con `FAN_CLASS_PRE_CONTENT` o `FAN_CLASS_CONTENT`.

`FAN_OPEN_EXEC_PERM` (desde Linux 5.0)

: Crear un evento cuando se solicite un permiso para abrir un archivo para su ejecución. fanotify archivo descriptor creado con `FAN_CLASS_PRE_CONTENT` o `FAN_CLASS_CONTENT` es necesario. `NOTES` para más detalles.

`FAN_ACCESS_PERM`

: Crear un evento cuando se solicite un permiso para leer un archivo o directorio. Se requiere un descriptor de archivo fanotify creado con `FAN_CLASS_PRE_CONTENT` o `FAN_CLASS_CONTENT`.

`FAN_PRE_ACCESS` (desde Linux 6.14)

: Crear un evento antes de leer o escribir acceso a un rango de archivos, que proporciona una oportunidad para que el oyente del evento modifique el contenido del archivo antes de acceder al contenido en el rango especificado. Se requiere un registro adicional de información de tipo `FAN_EVENT_INFO_TYPE_RANGE` para cada evento en el buffer de lectura. Se requiere un descriptor de archivo fanotify creado con `FAN_CLASS_PRE_CONTENT`.

`FAN_ONDIR`

: Crear eventos para directorios, por ejemplo, cuando `opendir(3)`, `readdir(3)` (pero veamos) `BUGS`), y `closedir(3)` sin esta indicador, los eventos se crean sólo para archivos. En el contexto de eventos de entrada de directorios, como `FAN_CREATE`, `FAN_DELETE`, `FAN_MOVED_FROM`, y `FAN_MOVED_TO`, especificando el indicador `FAN_ONDIR` es necesario para crear eventos cuando las entradas de subdirectorio se modifican (es decir, `mkdir(2)`/ `rmdir(2)`).

`FAN_EVENT_ON_CHILD`

: Los eventos para los niños inmediatos de los directorios marcados serán creados. La indicador no tiene efecto al marcar monturas y sistemas de archivos. Tenga en cuenta que los eventos no se generan para los niños de los subdirectorios de directorios marcados. Más específicamente, la entrada del directorio modificaciones eventos `FAN_CREATE`, `FAN_DELETE`, `FAN_MOVED_FROM`, y `FAN_MOVED_TO` no se generan para ninguna modificación de entrada realizada dentro de subdirectorios de directorios marcados. Tenga en cuenta que los eventos `FAN_DELETE_SELF` y `FAN_MOVE_SELF` no se generan para niños de directorios marcados. Para monitorear los árboles de directorio completo es necesario marcar el montaje o sistema de archivos correspondiente.

Se definen los siguientes valores compuestos:

`FAN_CLOSE`

: Se cierra un archivo (`FAN_CLOSE_WRITE`tención`FAN_CLOSE_NOWRITE`).

`FAN_MOVE`

: Se ha movido un archivo o directorio (`FAN_MOVED_FROM`tención`FAN_MOVED_TO`).

El objeto del sistema de ficheros a marcar está determinado por el descriptor de fichero `dirfd` y el nombre de ruta especificado en `path`:

•

: Si `path` es `NULL`, `dirfd` define el objeto del sistema de archivos a ser marcado.

•

: Si `path` es absoluto, define el objeto del sistema de archivos a ser marcado, y `dirfd` es ignorado.

•

: Si `path` es relativo, y `dirfd` no tiene el valor `AT_FDCWD`, entonces el objeto del sistema de archivos a ser marcado se determina interpretando `path` relativo el directorio a que se refiere `dirfd`.

•

: Si `path` es relativa, y `dirfd` tiene el valor `AT_FDCWD`, entonces el objeto del sistema de archivos a ser marcado se determina interpretando `path` en relación con el directorio de trabajo actual. (Ver `openat(2)` para una explicación de por qué el argumento `dirfd` es útil.)

## Valor de retorno

En caso de éxito, `fanotify_mark()` devuelve 0. En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

## Errores

`EBADF`

: Un descriptor de archivos inválido fue aprobado en `fanotify_fd`.

`EBADF`

: `path` es relativa pero `dirfd` no es `AT_FDCWD` ni un descriptor de archivos válido.

`EEXIST`

: El objeto del sistema de archivos indicado por `dirfd` y `path` tiene una marca que se actualizó sin el indicador `FAN_MARK_EVICTABLE`, y el usuario intentó actualizar la marca con `FAN_MARK_EVICTABLE` flag.

`EEXIST`

: El objeto del sistema de archivos indicado por `dirfd` y `path` tiene una marca que se actualizó con el indicador `FAN_MARK_IGNORE`, y el usuario intentó actualizar la marca con `FAN_MARK_IGNORED_MASK` flag.

`EEXIST`

: El objeto del sistema de archivos indicado por `dirfd` y `path` tiene una marca que se actualizó con los indicadores `FAN_MARK_IGNORE` y `FAN_MARK_IGNORED_SURV_MODIFY`, y el usuario intentó actualizar la marca sólo con el indicador `FAN_MARK_IGNORE`.

`EINVAL`

: Se aprobó un valor inválido en `flags` o `mask`, o `fanotify_fd` no fue un descriptor de archivos fanotify.

`EINVAL`

: El descriptor de archivos fanotify fue abierto con `FAN_CLASS_NOTIF` o el grupo fanotify identifica objetos de sistema de archivos por mangos de archivos y máscara contiene un indicador para eventos de permiso (`FAN_OPEN_PERM` o `FAN_ACCESS_PERM`).

`EINVAL`

: El grupo fue inicializado sin `FAN_REPORT_FID` pero uno o más tipos de eventos especificados en el `mask` lo requieren.

`EINVAL`

: `flags` contiene `FAN_MARK_IGNORE`, y ya sea `FAN_MARK_MOUNT` o `FAN_MARK_FILESYSTEM`, pero no contiene `FAN_MARK_IGNORED_SURV_MODIFY`.

`EISDIR`

: `flags` contiene `FAN_MARK_IGNORE`, pero no contiene `FAN_MARK_IGNORED_SURV_MODIFY`, y `dirfd` y `path` especificar un directorio.

`ENODEV`

: El objeto del sistema de archivos indicado por `dirfd` y `path` está asociado con un sistema de archivos que informa cero `fsid` (p. ej., `fuse(4)`). Este error se puede devolver sólo con un grupo fanotify que identifica objetos del sistema de archivos por mangos de archivos. Desde Linux 6.8, este error se puede devolver al intentar añadir una marca de montaje o sistema de archivos.

`ENOENT`

: El objeto del sistema de archivos indicado por `dirfd` y `path` no existe. Este error también ocurre cuando se trata de eliminar una marca de un objeto que no está marcado.

`ENOMEM`

: No se puede asignar la memoria necesaria.

`ENOSPC`

: El número de marcas para este usuario supera el límite y el indicador `FAN_UNLIMITED_MARKS` no se especificó cuando el descriptor de archivo fanotify fue creado con `fanotify_init(2)`. Ver `fanotify(7)` para más detalles sobre este límite.

`ENOSYS`

: Este kernel no implementa `fanotify_mark()`. El fanotify `API` está disponible solamente si el kernel fue configurado con `CONFIG_FANOTIFY`.

`ENOTDIR`

: `flags` contiene `FAN_MARK_ONLYDIR`, y `dirfd` y `path` no especifican un directorio.

`ENOTDIR`

: `mask` contiene `FAN_RENAME`, y `dirfd` y `path` no especifican un directorio.

`ENOTDIR`

: `flags` contiene `FAN_MARK_IGNORE`, o el grupo fanotify fue inicializado con el indicador `FAN_REPORT_TARGET_FID`, y `mask` contiene eventos de modificación de directorios (por ejemplo, `FAN_CREATE`, `FAN_DELETE`), o indicadores de eventos de directorio (por ejemplo, `FAN_ONDIR`, `FAN_EVENT_ON_CHILD`), y `dirfd` y `path` no especifican un directorio.

`EOPNOTSUPP`

: El objeto indicado por `path` está asociado con un sistema de archivos que no admite la codificación de mangos de archivos. Este error se puede devolver sólo con un grupo fanotify que identifica objetos de sistema de archivos por mangos de archivos. Llamar a `name_to_handle_at(2)` con el indicador `AT_HANDLE_FID` (since Linux 6.5) se puede utilizar como prueba para comprobar si un sistema de archivos soporta la presentación de eventos con mangos de archivos.

`EPERM`

: La operación no está permitida porque el callador carece de la capacidad necesaria.

`EXDEV`

: El objeto del sistema de archivos indicado por `path` reside dentro de un subvolumen del sistema de archivos (por ejemplo, `btrfs(5)`) que utiliza un `fsid` diferente a su superbloque raíz. Este error se puede devolver sólo con un grupo fanotify que identifica objetos del sistema de archivos por mangos de archivos. Desde Linux 6.8, este error será devuelto cuando trate de añadir una marca de montaje o sistema de archivos en un subvolumen, cuando trate de añadir marcas de inodo en diferentes subvolúmenes, o cuando trate de añadir marcas de inodo en un `btrfs(5)` subvolumen y en otro sistema de archivos. Desde Linux 6.8, este error también será devuelto cuando trate de añadir marcas en diferentes sistemas de archivos, donde uno de los sistemas de archivos reporta cero `fsid` (por ejemplo, `fuse(4)`).

## Estándares

Linux.

## Historia

Linux 2.6.37.

## Notas

### `FAN_OPEN_EXEC` y `FAN_OPEN_EXEC_PERM`

Al utilizar `FAN_OPEN_EXEC` o `FAN_OPEN_EXEC_PERM` dentro de la `mask`, los eventos de estos tipos serán devueltos sólo cuando se produzca la ejecución directa de un programa. Más concretamente, esto significa que los eventos de estos tipos serán generados para archivos que se abren utilizando `execve(2)`, `execveat(2)`, o `uselib(2)`. Los eventos de estos tipos no serán planteados en la situación en que un intérprete se transmite (o lee) un archivo para interpretación.

Además, si se ha colocado una marca en el enlace dinámico de Linux, un usuario también debe esperar recibir un evento para él cuando se ha abierto un objeto `ELF` con éxito utilizando `execve(2)` o `execveat(2)`.

Por ejemplo, si se invocan los siguientes `ELF` binarios y se ha colocado una marca `FAN_OPEN_EXEC` en /:

```
$ /bin/echo foo
```

La solicitud de escucha en este caso recibiría `FAN_OPEN_EXEC`s eventos tanto para el binario `ELF` como para el intérprete, respectivamente:

```
/bin/echo
/lib64/ld-linux-x86-64.so.2
```

## Fallos

Los siguientes errores estaban presentes en Linux 3.16:

•

: Si `flags` contiene `FAN_MARK_FLUSH`, `dirfd`, y `path` debe especificar un objeto de sistema de archivos válido, aunque este objeto no se utilice.

•

: `readdir(2)` no genera un evento `FAN_ACCESS`.

•

: Si `fanotify_mark()` es llamado con `FAN_MARK_FLUSH`, `flags` no es revisado para valores inválidos.

## Véase también

`fanotify_init(2)`, `fanotify(7)`

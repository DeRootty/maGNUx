# fanotify_init(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/fanotify_init.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/fanotify_init.2`; SHA-256 `97ca3f18eccb20c314bdc05724e2a68d30f05692d50524439318e1fe167f7131`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 11; segmentos con conservación literal por fragmentos: 6.

## Nombre

fanotify_init - crear e iniciar fanotify grupo

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <fcntl.h>            /* Definition of O_* constants */
#include <sys/fanotify.h>
```

```
int fanotify_init(unsigned int flags, unsigned int event_f_flags);
```

## Descripción

Para una visión general de la fanotify `API`, vea `fanotify(7)`.

`fanotify_init()` inicializa un nuevo grupo fanotify y devuelve un descriptor de archivos para la cola de evento asociada con el grupo.

El descriptor se utiliza en llamadas a `fanotify_mark(2)` para especificar los archivos, directorios, montajes o sistemas de archivos sobre los que se generarán eventos fanotify. Estos se reciben leyendo el descriptor. Algunos solo son informativos e indican que se ha accedido a un archivo. Otros permiten determinar si otra aplicación puede acceder a un archivo o directorio. El permiso de acceso a objetos del sistema de archivos se concede escribiendo en el descriptor.

Múltiples programas pueden estar utilizando la interfaz fanotify al mismo tiempo para monitorear los mismos archivos.

El número de grupos fanotify por usuario es limitado. Ver `fanotify(7)` para más detalles sobre este límite.

El argumento `flags` contiene un campo multi-bit que define la clase de notificación de la aplicación de escucha y otros campos de bits únicos que especifican el comportamiento del descriptor de archivos.

Si existen múltiples oyentes para eventos de permiso, la clase de notificación se utiliza para establecer la secuencia en la que los oyentes reciben los eventos.

Sólo una de las siguientes clases de notificación puede ser especificada en `flags`:

`FAN_CLASS_PRE_CONTENT`

: Este valor permite la recepción de eventos notificando que se ha accedido a un archivo y eventos para decisiones de permisos si se puede acceder a un archivo. Se pretende que los oyentes de eventos que puedan necesitar escribir datos a los archivos antes de que se puedan acceder a sus datos finales. Esta clase de notificación puede ser utilizada por gestores de almacenamiento jerárquicos, por ejemplo. El uso de esta indicador requiere la capacidad `CAP_SYS_ADMIN`.

`FAN_CLASS_CONTENT`

: Este valor permite la recepción de eventos notificando que se ha accedido a un archivo y eventos para decisiones de permisos si se puede acceder a un archivo. Se pretende para los oyentes de eventos que necesitan acceder a archivos cuando ya contienen su contenido final. Esta clase de notificación puede ser utilizada por programas de detección de malware, por ejemplo. El uso de esta indicador requiere la capacidad `CAP_SYS_ADMIN`.

`FAN_CLASS_NOTIF`

: Este es el valor predeterminado. No necesita ser especificado. Este valor sólo permite la recepción de eventos notificando que se ha accedido a un archivo. Las decisiones de permiso antes de que se acceda al archivo no son posibles.

Los oyentes con diferentes clases de notificación recibirán eventos en el orden `FAN_CLASS_PRE_CONTENT`, `FAN_CLASS_CONTENT`, `FAN_CLASS_NOTIF`. El orden de notificación para los oyentes en la misma clase de notificación no está definido.

Los siguientes bits se pueden configurar también en `flags`:

`FAN_CLOEXEC`

: Establece el indicador de acceso cercano (`FD_CLOEXEC`) en el nuevo descriptor de archivos. Ver la descripción de el indicador `O_CLOEXEC` en `open(2)`.

`FAN_NONBLOCK`

: Permite el indicador de bloqueo (`O_NONBLOCK`) para el descriptor de archivos. La lectura del descriptor de archivos no bloqueará. En lugar, si no hay datos disponibles, `read(2)` falla con el error `EAGAIN`.

`FAN_UNLIMITED_QUEUE`

: Retire el límite en el número de eventos en la cola de eventos. Vea `fanotify(7)` para obtener más información sobre este límite. El uso de esta indicador requiere la capacidad `CAP_SYS_ADMIN`.

`FAN_UNLIMITED_MARKS`

: Eliminar el límite en el número de fanotifys por usuario. Ver `fanotify(7)` para más detalles sobre este límite. El uso de esta indicador requiere la capacidad `CAP_SYS_ADMIN`.

`FAN_REPORT_TID` (desde Linux 4.20)

: Informe de identificación de hilo (`TID`) en lugar de ID de proceso (`PID`) en el campo `pid` del `struct fanotify_event_metadata` suministrado a `read(2)` (ver `fanotify(7)`). El uso de esta indicador requiere la capacidad `CAP_SYS_ADMIN`.

`FAN_ENABLE_AUDIT` (desde Linux 4.15)

: Habilita la generación de registros de auditoría sobre la mediación de accesos realizada por eventos de permiso. Para que se genere un registro de auditoría, la respuesta al evento de permiso debe marcarse con el indicador `FAN_AUDIT`. Utilizar este indicador requiere la capacidad `CAP_AUDIT_WRITE`.

`FAN_REPORT_FID` (desde Linux 5.1)

: Este valor permite la recepción de eventos que contienen información adicional sobre el objeto del sistema de archivos subyacente correlacionado a un evento. Un registro adicional del tipo `FAN_EVENT_INFO_TYPE_FID` encapsula la información sobre el objeto y se incluye junto con la estructura de metadatos de eventos genéricos. El descriptor de archivos que se utiliza para representar el objeto correlacionado a un evento se sustituye con una manija de archivo. Además, puede utilizarse para aplicaciones que monitoricen un directorio o un sistema de archivos que estén interesados en los eventos de modificación de entrada del directorio `FAN_CREATE`, `FAN_DELETE`, `FAN_MOVE`, y `FAN_RENAME`, o en eventos como `FAN_ATTRIB`, `FAN_DELETE_SELF`, y `FAN_MOVE_SELF`. Todos los eventos anteriores requieren un grupo fanotify que identifique objetos de sistema de archivos por mangos de archivos. Tenga en cuenta que sin el indicador `FAN_REPORT_TARGET_FID`, para los eventos de modificación de entrada del directorio, hay un registro de información que identifica el directorio modificado y no el objeto niño creado/deletado/movido. El uso de `FAN_CLASS_CONTENT` o `FAN_CLASS_PRE_CONTENT` no está permitido con esta indicador y resultará en el error `EINVAL`. Ver `fanotify(7)` para más detalles.

`FAN_REPORT_DIR_FID` (desde Linux 5.9)

: Los eventos para fanotify grupos inicializados con esta indicador contendrán (ver excepciones abajo) información adicional sobre un objeto de directorio correlacionado con un evento. Un registro adicional de tipo `FAN_EVENT_INFO_TYPE_DFID` encapsula la información sobre el objeto de directorio y se incluye junto con la estructura de metadatos de eventos genéricos. Para eventos que ocurren en un objeto no-directorio, la estructura adicional incluye una manija de archivos que identifica el objeto de directorio matriz. Tenga en cuenta que no hay garantía de que el objeto del sistema de directorios se encuentre en la ubicación descrita por el fichero mango de información en el momento en que se recibe el evento. Cuando se combina con el indicador `FAN_REPORT_FID`, se pueden reportar dos registros con eventos que ocurren en un objeto no directorio, uno para identificar el objeto no-directorio y otro para identificar el objeto del directorio padre. Tenga en cuenta que en algunos casos, un objeto de sistema de archivo padre, por ejemplo, cuando un evento se produce un En ese caso, con el `FAN_REPORT_FID` indicador, el evento se reportará con un solo registro para identificar el objeto no-directorio en sí mismo, porque no hay directorio asociado con el evento. `FAN_REPORT_FID` indicador, no se informará de ningún evento. `fanotify(7)` para más detalles.

`FAN_REPORT_NAME` (desde Linux 5.9)

: Los eventos para fanotify grupos inicializados con esta indicador contienen información adicional sobre el nombre de la entrada del directorio correlacionado con un evento. Esta indicador debe ser proporcionada en conjunción con el indicador `FAN_REPORT_DIR_FID`. Proporcionar este valor de el indicador sin `FAN_REPORT_DIR_FID` resultará en el error `EINVAL`. Esta indicador puede combinarse con el indicador `FAN_REPORT_FID`. Un registro adicional de tipo `FAN_EVENT_INFO_TYPE_DFID_NAME`, que encapsula la información sobre la entrada del directorio, se incluye junto con la estructura genérica de metadatos de eventos y sustituye el registro de información adicional de tipo `FAN_EVENT_INFO_TYPE_DFID`. El registro adicional incluye una manija de archivos que identifica un objeto de sistema de archivos del directorio seguido de un nombre que identifica una entrada en ese directorio. `FAN_CREATE`, `FAN_DELETE`, y `FAN_MOVE`, el nombre reportado es el de la entrada de directorio creado/deletado/movido. El evento `FAN_RENAME` puede contener dos registros de información. Uno de tipo `FAN_EVENT_INFO_TYPE_OLD_DFID_NAME` identificando la entrada del directorio antiguo, y otro de tipo `FAN_EVENT_INFO_TYPE_NEW_DFID_NAME` identificando la nueva entrada del directorio. Para otros eventos que ocurren en un objeto del directorio, el mango del fichero reportado es el del objeto del directorio en sí y el nombre reportado es '.'. Para otros eventos que ocurren en un objeto no-directorio, el mango del directorio del nombre del directorio es el nombre del evento La lógica detrás de esta lógica es que el mango de archivo del directorio reportado puede ser pasado a `open_by_handle_at(2)` para obtener un descriptor de archivos de directorio abierto y que descriptor de archivos junto con el nombre reportado se puede utilizar para llamar `fstatat(2)`. La misma regla que se aplica a tipo de registro `FAN_EVENT_INFO_TYPE_DFID` también se aplica a tipo de registro `FAN_EVENT_INFO_TYPE_DFID_NAME`: si un objeto no directorio no tiene padre, ya sea el evento no será reportado o se informará sin la información de entrada del directorio. Tenga en cuenta que no hay garantía de que el objeto del sistema de archivos se encuentre en la ubicación descrita por la información de entrada del directorio en el momento en que se recibe el evento. `fanotify(7)` para más detalles.

`FAN_REPORT_DFID_NAME`

: Se trata de un sinónimo para (`FAN_REPORT_DIR_FID`tención`FAN_REPORT_NAME`).

`FAN_REPORT_TARGET_FID` (desde Linux 5.17, 5.15.154, y 5.10.220)

: Los eventos para fanotify grupos inicializados con esta indicador contienen información adicional sobre el niño correlacionado con eventos de modificación de entrada del directorio. Esta indicador debe ser proporcionada en conjunción con los indicadores `FAN_REPORT_FID`, `FAN_REPORT_DIR_FID` y `FAN_REPORT_NAME`. o el error `EINVAL` será devuelto. Para los eventos de modificación de entrada del directorio `FAN_CREATE`, `FAN_DELETE`, `FAN_MOVE`, y `FAN_RENAME`, se reporta un registro adicional de tipo `FAN_EVENT_INFO_TYPE_FID`, además de los registros de información de tipo `FAN_EVENT_INFO_TYPE_DFID`, `FAN_EVENT_INFO_TYPE_DFID_NAME`, `FAN_EVENT_INFO_TYPE_OLD_DFID_NAME`, y `FAN_EVENT_INFO_TYPE_NEW_DFID_NAME`. El registro adicional incluye un mango de archivos que identifica el objeto del sistema de ficheros que se refiere a la entrada del directorio.

`FAN_REPORT_DFID_NAME_TARGET`

: Se trata de un sinónimo para (`FAN_REPORT_DFID_NAME`fort`FAN_REPORT_FID`tención`FAN_REPORT_TARGET_FID`).

`FAN_REPORT_MNT` (desde Linux 6.14)

: Este valor permite la recepción de eventos que contienen información adicional sobre el montaje subyacente correlacionado a un evento. Un registro adicional de tipo `FAN_EVENT_INFO_TYPE_MNT` encapsula la información sobre el montaje y se incluye junto con la estructura genérica de metadatos de eventos. `FAN_CLASS_CONTENT`, `FAN_CLASS_PRE_CONTENT`, o cualquiera de los `FAN_REPORT_DFID_NAME_TARGET` indicadores junto con esta indicador no está permitido y resultará en el error `EINVAL`. Véase `fanotify(7)` para más detalles.

`FAN_REPORT_PIDFD` (desde Linux 5.15 y 5.10.220)

: Eventos de fanotify grupos inicializados con esta indicador contendrán un registro de información adicional junto a la estructura genérica `fanotify_event_metadata`. Este registro de información será de tipo `FAN_EVENT_INFO_TYPE_PIDFD` y contendrá un pidfd para el proceso que fue responsable de generar un evento. Un pidfd devuelto en este objeto de registro de información no es diferente al pidfd que se devuelve al llamar `pidfd_open(2)`. El uso de este registro de información es para aplicaciones que pueden interesarse en determinar con fiabilidad si el proceso responsable de generar un evento ha sido reciclado o terminado. El uso de el indicador `FAN_REPORT_TID` junto con `FAN_REPORT_PIDFD` no está actualmente soportado y el intento de hacerlo resultará en el error `EINVAL` siendo devuelto. Esta limitación es impuesta actualmente por el pidfd `API` ya que actualmente sólo es compatible con la creación de los líderes pidfdgroup. Crear pidfds para líderes no pertenecientes al grupo puede ser apoyado en algún momento del futuro, por lo que esta restricción puede eventualmente ser levantada. Para más detalles sobre los registros de información, consulte `fanotify(7)`.

`FAN_REPORT_FD_ERROR` (desde Linux 6.13 y 6.12.4 y 6.6.66)

: Eventos en fanotify grupos inicializados con esta indicador pueden contener un código de error que explica la razón de no abrir un descriptor de archivos. `.fd` miembro del `fanotify_event_metadata` estructura normalmente contiene un descriptor de archivo abierto asociado con el objeto del evento o `FAN_NOFD` en caso de que un descriptor de archivo no se pudiera abrir. Para un grupo inicializado con esta indicador, en lugar de `FAN_NOFD`, el `.fd` miembro del `fanotify_event_metadata` estructura contendrá un valor de error negativo. Cuando el grupo también se inicializa con el indicador `FAN_REPORT_PIDFD`, en caso de que no se pueda abrir un descriptor de archivo de proceso, el `.pidfd` miembro de la estructura `fanotify_event_info_pidfd` también tendrá un valor de error negativo. Para más detalles, consulte `fanotify(7)`.

El argumento `event_f_flags` define los indicadores de estado de archivo que se establecerán en las descripciones de archivos abiertas que se crean para eventos fanotify. Para más detalles de estas indicadores, consulte la descripción de los valores `flags` en `open(2)`. `event_f_flags` incluye un campo de múltiples bits para el modo de acceso. Este campo puede tomar los siguientes valores:

`O_RDONLY`

: Este valor solo permite el acceso de lectura.

`O_WRONLY`

: Este valor solo permite escribir acceso.

`O_RDWR`

: Este valor permite el acceso de lectura y escritura.

Se pueden establecer bits adicionales en `event_f_flags`. Los valores más útiles son:

`O_LARGEFILE`

: Permitir soporte para archivos superiores a 2 GB. Si no se fija esta indicador, se producirá un error `EOVERFLOW` al intentar abrir un archivo grande que es monitoreado por un grupo fanotify en un sistema 32-bit.

`O_CLOEXEC` (desde Linux 3.18)

: Habilitar el indicador de cerca en el archivo descriptor. Vea la descripción de el indicador `O_CLOEXEC` en `open(2)` por razones por las que esto puede ser útil.

También se permiten las siguientes: `O_APPEND`, `O_DSYNC`, `O_NOATIME`, `O_NONBLOCK`, y `O_SYNC`. Especificar cualquier otra indicador en `event_f_flags` produce el error `EINVAL` (pero véase `BUGS`).

## Valor de retorno

En caso de éxito, `fanotify_init()` devuelve un nuevo descriptor de archivos. En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

## Errores

`EINVAL`

: Se aprobó un valor inválido en `flags` o `event_f_flags`. `FAN_ALL_INIT_FLAGS` (deprecido desde Linux 4.20) define todos los bits permitidos para `flags`.

`EMFILE`

: El número de grupos fanotify para este usuario supera el límite. Ver `fanotify(7)` para más detalles sobre este límite.

`EMFILE`

: Se ha alcanzado el límite de procesamiento por número de descriptores de archivos abiertos.

`ENOMEM`

: La asignación de memoria para el grupo de notificación no se logró.

`ENOSYS`

: Este kernel no implementa `fanotify_init()`. El fanotify `API` está disponible solamente si el kernel fue configurado con `CONFIG_FANOTIFY`.

`EPERM`

: La operación no está permitida porque el callador carece de la capacidad necesaria.

## Versiones

Antes de Linux 5.13 (y 5.10.220), llamando a `fanotify_init()` requiere la capacidad `CAP_SYS_ADMIN`. Desde Linux 5.13 (y 5.10.220), los usuarios pueden llamar `fanotify_init()` sin la capacidad `CAP_SYS_ADMIN` para crear e inicializar un grupo fanotify con funcionalidad limitada.

Las limitaciones impuestas a un oyente de eventos creado por un usuario sin

: `CAP_SYS_ADMIN` la capacidad es la siguiente:

•

: El usuario no puede solicitar una cola de evento ilimitada utilizando `FAN_UNLIMITED_QUEUE`.

•

: El usuario no puede solicitar un número ilimitado de marcas utilizando `FAN_UNLIMITED_MARKS`.

•

: El usuario no puede solicitar utilizar clases de notificación `FAN_CLASS_CONTENT` o `FAN_CLASS_PRE_CONTENT`. Esto significa que el usuario no puede solicitar permisos.

•

: El usuario debe crear un grupo que identifique objetos del sistema de archivos por mangos de archivos, por ejemplo, proporcionando el indicador `FAN_REPORT_FID`.

•

: El usuario se limita a sólo marcar inodes. No se permite la capacidad de marcar un montaje o sistema de archivos a través de `fanotify_mark()` a través del uso de `FAN_MARK_MOUNT` o `FAN_MARK_FILESYSTEM`.

•

: El objeto de evento en la cola de evento está limitado en términos de la información que se pone a disposición del usuario no privilegiado. Un usuario tampoco recibirá el pid que generó el evento, a menos que el proceso de escucha en sí generó el evento.

## Estándares

Linux.

## Historia

Linux 2.6.37.

## Fallos

El siguiente error estaba presente antes de Linux 3.18:

•

: El `O_CLOEXEC` es ignorado cuando se pasa en `event_f_flags`.

El siguiente error estaba presente antes de Linux 3.14:

•

: El argumento `event_f_flags` no se revisa para indicadores inválidas. Las indicadores que están destinadas sólo para uso interno, como `FMODE_EXEC`, se pueden configurar, y por lo tanto se establecerán para los descriptores de archivos devueltos cuando se lea desde el descriptor de archivos fanotify.

## Véase también

`fanotify_mark(2)`, `fanotify(7)`

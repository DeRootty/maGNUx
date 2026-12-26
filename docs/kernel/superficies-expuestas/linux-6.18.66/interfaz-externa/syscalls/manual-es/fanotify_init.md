# fanotify_init(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/fanotify_init.2) · [Fuentes](../fuentes-man-pages.md)

**Cotejo directo por el asistente el 20-12-2026.** Traducción automática inicial del 17-12-2026. [Informe del lote](auditoria-semantica/cotejo-directo-053.md). Quedan pendientes la revisión humana y la validación en Linux 6.18.66. Pueden persistir errores. Para decisiones de autorización o ABI debe consultarse el original.

Autoría: Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/fanotify_init.2`; SHA-256 `97ca3f18eccb20c314bdc05724e2a68d30f05692d50524439318e1fe167f7131`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 11; segmentos con conservación literal por fragmentos: 6.

## Nombre

`fanotify_init` - crear e inicializar un grupo fanotify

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

Véase `fanotify(7)` para una visión general de la API de fanotify.

`fanotify_init()` inicializa un grupo fanotify nuevo y devuelve un descriptor de archivo para la cola de eventos asociada al grupo.

El descriptor se pasa a `fanotify_mark(2)` para especificar los archivos, directorios, montajes o sistemas de archivos sobre los que se generarán eventos. Los eventos se reciben leyendo del descriptor. Algunos solo informan de que se ha accedido a un archivo. Otros permiten decidir si se autoriza a otra aplicación a acceder a un archivo o directorio. Para conceder acceso a un objeto del sistema de archivos se escribe en el descriptor.

Varios programas pueden utilizar fanotify simultáneamente para vigilar los mismos archivos.

El número de grupos fanotify por usuario está limitado. Véanse los detalles en `fanotify(7)`.

**Clases de notificación**

El argumento `flags` contiene un campo de varios bits que define la clase de notificación de la aplicación que escucha los eventos y otros campos de un bit que determinan el comportamiento del descriptor.

Si varias aplicaciones escuchan eventos de permiso, la clase de notificación determina el orden de entrega. Solo se puede especificar una de las siguientes clases en `flags`.

| Clase | Eventos y finalidad |
|---|---|
| `FAN_CLASS_PRE_CONTENT` | Permite recibir notificaciones de acceso y eventos para decidir si se autoriza el acceso a un archivo. Está pensada para aplicaciones que podrían tener que escribir datos antes de que pueda accederse al contenido definitivo, como los gestores de almacenamiento jerárquico. Requiere `CAP_SYS_ADMIN`. |
| `FAN_CLASS_CONTENT` | Permite recibir notificaciones de acceso y eventos para decidir si se autoriza el acceso. Está pensada para aplicaciones que necesitan acceder a los archivos cuando ya contienen los datos definitivos, como los programas de detección de software malicioso. Requiere `CAP_SYS_ADMIN`. |
| `FAN_CLASS_NOTIF` | Clase predeterminada. Se puede omitir. Solo permite recibir notificaciones de que se ha accedido a un archivo. No permite decidir sobre el permiso antes del acceso. |

Los eventos se entregan primero a las aplicaciones de clase `FAN_CLASS_PRE_CONTENT`, después a las de clase `FAN_CLASS_CONTENT` y por último a las de clase `FAN_CLASS_NOTIF`. Dentro de una misma clase el orden de notificación está indefinido.

**Bits adicionales de `flags`**

| Indicador | Efecto |
|---|---|
| `FAN_CLOEXEC` | Activa en el nuevo descriptor el indicador de cierre al ejecutar otro programa (`FD_CLOEXEC`). Véase `O_CLOEXEC` en `open(2)`. |
| `FAN_NONBLOCK` | Activa el modo no bloqueante (`O_NONBLOCK`) en el descriptor. Si no hay datos, `read(2)` falla con `EAGAIN` sin bloquearse. |
| `FAN_UNLIMITED_QUEUE` | Elimina el límite de eventos en la cola descrito en `fanotify(7)`. Requiere `CAP_SYS_ADMIN`. |
| `FAN_UNLIMITED_MARKS` | Elimina el límite de marcas fanotify por usuario descrito en `fanotify(7)`. Requiere `CAP_SYS_ADMIN`. |
| `FAN_REPORT_TID` (desde Linux 4.20) | El campo `pid` de la estructura `struct fanotify_event_metadata` entregada mediante `read(2)` contiene el identificador de hilo (TID) en lugar del identificador de proceso (PID). Véase `fanotify(7)`. Requiere `CAP_SYS_ADMIN`. |
| `FAN_ENABLE_AUDIT` (desde Linux 4.15) | Permite generar registros de auditoría de las decisiones de acceso tomadas mediante eventos de permiso. Para generar un registro hay que marcar la respuesta al evento con `FAN_AUDIT`. Requiere `CAP_AUDIT_WRITE`. |

**`FAN_REPORT_FID`** (desde Linux 5.1)

Permite recibir información adicional sobre el objeto del sistema de archivos asociado al evento. Junto a la estructura genérica de metadatos del evento se incluye un registro de tipo `FAN_EVENT_INFO_TYPE_FID` con información sobre el objeto. Un identificador de archivo (*file handle*) sustituye al descriptor de archivo que representaría al objeto. Esta opción resulta útil para aplicaciones a las que les conviene identificar el objeto mediante ese identificador.

También sirve para aplicaciones que vigilan un directorio o un sistema de archivos y necesitan recibir eventos de modificación de entradas de directorio (`FAN_CREATE`, `FAN_DELETE`, `FAN_MOVE` y `FAN_RENAME`) u otros como `FAN_ATTRIB`, `FAN_DELETE_SELF` y `FAN_MOVE_SELF`. Todos estos eventos requieren un grupo fanotify que identifique los objetos mediante identificadores de archivo.

Sin `FAN_REPORT_TARGET_FID`, en las modificaciones de entradas de directorio el registro de información identifica el directorio modificado y no identifica el objeto hijo creado, eliminado o trasladado.

Combinar este indicador con `FAN_CLASS_CONTENT` o `FAN_CLASS_PRE_CONTENT` está prohibido y produce `EINVAL`. Véase `fanotify(7)`.

**`FAN_REPORT_DIR_FID`** (desde Linux 5.9)

Salvo las excepciones siguientes, los eventos del grupo incluyen información adicional sobre el directorio asociado al evento. Junto a la estructura genérica de metadatos se incluye un registro `FAN_EVENT_INFO_TYPE_DFID` con información sobre el directorio.

Si el evento afecta a un objeto que no es un directorio, el registro contiene un identificador de archivo que identifica al directorio padre. No se garantiza que, al recibir el evento, ese directorio se encuentre en la ubicación descrita por el identificador.

Al combinar este indicador con `FAN_REPORT_FID`, un evento sobre un objeto que no sea un directorio puede incluir dos registros, uno para el objeto y otro para el directorio padre.

En algunos casos el objeto carece de padre, por ejemplo, si el evento afecta a un archivo desvinculado que sigue abierto. Al no haber un directorio asociado al evento, con `FAN_REPORT_FID` se comunica el evento con un único registro que identifica al propio objeto. **Sin `FAN_REPORT_FID` no se comunica el evento.** Véase `fanotify(7)`.

**`FAN_REPORT_NAME`** (desde Linux 5.9)

Los eventos incluyen información adicional sobre el nombre de la entrada de directorio asociada. Este indicador exige `FAN_REPORT_DIR_FID`. Si falta, se devuelve `EINVAL`. También se puede combinar con `FAN_REPORT_FID`.

El registro adicional `FAN_EVENT_INFO_TYPE_DFID_NAME` acompaña a la estructura genérica de metadatos y sustituye al registro `FAN_EVENT_INFO_TYPE_DFID`. Contiene un identificador de archivo correspondiente a un directorio seguido de un nombre que identifica una entrada de ese directorio.

- Para `FAN_CREATE`, `FAN_DELETE` y `FAN_MOVE`, el nombre es el de la entrada creada, eliminada o trasladada, respectivamente.
- `FAN_RENAME` puede contener dos registros. `FAN_EVENT_INFO_TYPE_OLD_DFID_NAME` identifica la entrada anterior y `FAN_EVENT_INFO_TYPE_NEW_DFID_NAME` identifica la nueva.
- Para los demás eventos sobre un directorio se comunica el identificador del propio directorio y el nombre `.`.
- Para los demás eventos sobre un objeto que no sea un directorio se comunica el identificador del directorio padre y el nombre de una entrada en la que se encontraba el objeto cuando ocurrió el evento.

La finalidad es poder pasar el identificador del directorio a `open_by_handle_at(2)` para obtener un descriptor de directorio abierto y utilizar ese descriptor junto con el nombre recibido en una llamada a `fstatat(2)`.

La misma regla de `FAN_EVENT_INFO_TYPE_DFID` se aplica a `FAN_EVENT_INFO_TYPE_DFID_NAME`. Si un objeto que no es un directorio carece de padre, el evento se omite o se comunica sin información sobre la entrada de directorio. No se garantiza que el objeto siga en la ubicación descrita por esa entrada cuando se reciba el evento. Véase `fanotify(7)`.

**`FAN_REPORT_DFID_NAME`** equivale a `(FAN_REPORT_DIR_FID | FAN_REPORT_NAME)`.

**`FAN_REPORT_TARGET_FID`** (desde Linux 5.17, 5.15.154 y 5.10.220)

Los eventos que modifican una entrada de directorio incluyen información adicional sobre el objeto hijo asociado. Hay que combinar este indicador con `FAN_REPORT_FID`, `FAN_REPORT_DIR_FID` y `FAN_REPORT_NAME`. En caso contrario se devuelve `EINVAL`.

Para `FAN_CREATE`, `FAN_DELETE`, `FAN_MOVE` y `FAN_RENAME` se comunica un registro adicional `FAN_EVENT_INFO_TYPE_FID` junto a los registros de tipo `FAN_EVENT_INFO_TYPE_DFID`, `FAN_EVENT_INFO_TYPE_DFID_NAME`, `FAN_EVENT_INFO_TYPE_OLD_DFID_NAME` y `FAN_EVENT_INFO_TYPE_NEW_DFID_NAME` que correspondan. El registro adicional contiene un identificador de archivo que identifica al objeto hijo al que se refiere la entrada de directorio.

**`FAN_REPORT_DFID_NAME_TARGET`** equivale a `(FAN_REPORT_DFID_NAME | FAN_REPORT_FID | FAN_REPORT_TARGET_FID)`.

**`FAN_REPORT_MNT`** (desde Linux 6.14)

Permite recibir información adicional sobre el montaje asociado al evento. Un registro `FAN_EVENT_INFO_TYPE_MNT` con información sobre el montaje acompaña a la estructura genérica de metadatos. Combinar este indicador con `FAN_CLASS_CONTENT`, `FAN_CLASS_PRE_CONTENT` o cualquiera de los indicadores que componen `FAN_REPORT_DFID_NAME_TARGET` está prohibido y produce `EINVAL`. Véase `fanotify(7)`.

**`FAN_REPORT_PIDFD`** (desde Linux 5.15 y 5.10.220)

Junto a la estructura genérica `fanotify_event_metadata` se incluye un registro adicional `FAN_EVENT_INFO_TYPE_PIDFD` con un descriptor de PID (pidfd) del proceso que generó el evento. Es equivalente al que devuelve `pidfd_open(2)`. Permite a las aplicaciones determinar de forma fiable si el proceso que generó el evento ha terminado o si se ha reutilizado su identificador.

La combinación de `FAN_REPORT_TID` con `FAN_REPORT_PIDFD` no se admite y devuelve `EINVAL`. Esta página atribuye la limitación a que la API de pidfd solo permite crear descriptores para líderes de grupos de hilos. Plantea que la restricción podría desaparecer si se admite crear estos descriptores para los demás hilos. Véase `fanotify(7)` para más detalles sobre los registros de información.

**`FAN_REPORT_FD_ERROR`** (desde Linux 6.13, 6.12.4 y 6.6.66)

Los eventos pueden incluir un código de error que explique por qué no se pudo abrir un descriptor de archivo. Normalmente, el miembro `.fd` de `fanotify_event_metadata` contiene un descriptor abierto asociado al objeto del evento o `FAN_NOFD` si no se pudo abrir. Con este indicador, en caso de fallo, `.fd` contiene un valor de error negativo en lugar de `FAN_NOFD`.

Si el grupo se inicializó también con `FAN_REPORT_PIDFD` y no se pudo abrir el descriptor de proceso, el miembro `.pidfd` de `fanotify_event_info_pidfd` también contiene un valor de error negativo. Véase `fanotify(7)`.

**Argumento `event_f_flags`**

Especifica los indicadores de estado que se establecerán en las descripciones de archivo abierto creadas para los eventos fanotify. Véase la descripción de `flags` en `open(2)`.

El campo de varios bits que indica el modo de acceso admite `O_RDONLY` para solo lectura, `O_WRONLY` para solo escritura y `O_RDWR` para lectura y escritura.

Se pueden activar bits adicionales en `event_f_flags`. Los más útiles son los siguientes.

- `O_LARGEFILE` permite trabajar con archivos mayores de 2 GB. En un sistema de 32 bits, omitirlo produce `EOVERFLOW` al intentar abrir un archivo grande vigilado por un grupo fanotify.
- `O_CLOEXEC` (desde Linux 3.18) activa el cierre del descriptor al ejecutar otro programa. Véase la descripción de `O_CLOEXEC` en `open(2)` para conocer su utilidad.

También se permiten `O_APPEND`, `O_DSYNC`, `O_NOATIME`, `O_NONBLOCK` y `O_SYNC`. Cualquier otro indicador en `event_f_flags` produce `EINVAL` (véase **Fallos**).

## Valor de retorno

En caso de éxito, `fanotify_init()` devuelve un nuevo descriptor de archivo. En caso de error, devuelve `-1` y asigna a `errno` el valor que indica la causa.

## Errores

| Error | Causa |
|---|---|
| `EINVAL` | Se pasó un valor no válido en `flags` o `event_f_flags`. `FAN_ALL_INIT_FLAGS`, declarado obsoleto desde Linux 4.20, define todos los bits admitidos para `flags`. |
| `EMFILE` | El número de grupos fanotify de este usuario supera el límite. Véase `fanotify(7)`. |
| `EMFILE` | Se alcanzó el límite de descriptores de archivo abiertos por proceso. |
| `ENOMEM` | Falló la reserva de memoria para el grupo de notificación. |
| `ENOSYS` | Este núcleo no implementa `fanotify_init()`. La API de fanotify solo está disponible si el núcleo se configuró con `CONFIG_FANOTIFY`. |
| `EPERM` | La operación no está permitida porque quien llama carece de una capacidad necesaria. |

## Versiones

Antes de Linux 5.13 (y 5.10.220) se necesitaba `CAP_SYS_ADMIN` para llamar a `fanotify_init()`. Desde Linux 5.13 (y 5.10.220), los usuarios sin esa capacidad pueden llamar a `fanotify_init()` para crear e inicializar un grupo fanotify con funciones limitadas.

Las aplicaciones de escucha creadas por un usuario sin `CAP_SYS_ADMIN` están sujetas a las siguientes restricciones.

- No se puede solicitar una cola de eventos ilimitada mediante `FAN_UNLIMITED_QUEUE`.
- No se puede solicitar un número ilimitado de marcas mediante `FAN_UNLIMITED_MARKS`.
- No se pueden seleccionar `FAN_CLASS_CONTENT` ni `FAN_CLASS_PRE_CONTENT`. En consecuencia, no se pueden solicitar eventos de permiso.
- Es obligatorio crear un grupo que identifique los objetos mediante identificadores de archivo, por ejemplo, especificando `FAN_REPORT_FID`.
- Solo se pueden marcar inodos. `fanotify_mark()` no permite marcar un montaje ni un sistema de archivos con `FAN_MARK_MOUNT` o `FAN_MARK_FILESYSTEM` en este caso.
- Se limita la información del evento que la cola pone a disposición del usuario sin privilegios. Solo recibe el PID del proceso que generó el evento si fue el propio proceso que escucha quien lo generó.

## Estándares

Linux.

## Historia

Linux 2.6.37.

## Fallos

Antes de Linux 3.18 se ignoraba `O_CLOEXEC` si se pasaba en `event_f_flags`.

Antes de Linux 3.14 no se comprobaba si `event_f_flags` contenía indicadores no válidos. Era posible especificar indicadores de uso exclusivamente interno, como `FMODE_EXEC`, que quedaban entonces activados en los descriptores devueltos al leer del descriptor fanotify.

## Véase también

`fanotify_mark(2)`, `fanotify(7)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->

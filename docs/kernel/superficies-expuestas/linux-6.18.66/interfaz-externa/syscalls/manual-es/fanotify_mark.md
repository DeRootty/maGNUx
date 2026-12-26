# fanotify_mark(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/fanotify_mark.2) · [Fuentes](../fuentes-man-pages.md)

**Cotejo directo por el asistente el 20-12-2026.** Traducción automática inicial del 17-12-2026. [Informe del lote](auditoria-semantica/cotejo-directo-053.md). Quedan pendientes la revisión humana y la validación en Linux 6.18.66. Pueden persistir errores. Para decisiones de autorización o ABI debe consultarse el original.

Autoría: Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/fanotify_mark.2`; SHA-256 `1fbea139be790310f5ce0d9e32d434f1087fb44c42576f4839e5fbd44419deb5`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 11; segmentos con conservación literal por fragmentos: 9.

## Nombre

`fanotify_mark` - añadir, eliminar o modificar una marca fanotify en un objeto del sistema de archivos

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

Véase `fanotify(7)` para una visión general de la API de fanotify.

`fanotify_mark()` añade, elimina o modifica una marca fanotify sobre un objeto del sistema de archivos. Quien realiza la llamada debe tener permiso de lectura sobre el objeto que se va a marcar.

`fanotify_fd` es un descriptor de archivo devuelto por `fanotify_init(2)`.

**Operación solicitada en `flags`**

`flags` es una máscara de bits que describe la modificación. Debe incluir exactamente uno de los valores siguientes.

- `FAN_MARK_ADD` añade los eventos de `mask` a la máscara de la marca o a la máscara de exclusión. Si `mask` está vacía, se produce el error `EINVAL`.
- `FAN_MARK_REMOVE` retira los eventos de `mask` de la máscara de la marca o de la máscara de exclusión. Si `mask` está vacía, se produce el error `EINVAL`.
- `FAN_MARK_FLUSH` elimina del grupo fanotify todas las marcas de sistemas de archivos, todas las de montajes o todas las de directorios y archivos. Con `FAN_MARK_MOUNT` en `flags` elimina las de montajes. Con `FAN_MARK_FILESYSTEM` elimina las de sistemas de archivos. En otro caso, elimina las de directorios y archivos. Solo se puede combinar `FAN_MARK_FLUSH` con uno, como máximo, de los indicadores `FAN_MARK_MNTNS`, `FAN_MARK_MOUNT` o `FAN_MARK_FILESYSTEM`. Se ignora `mask`.

Si no se especifica ninguna de estas operaciones o se elige más de una, la llamada falla con `EINVAL`.

**Indicadores adicionales de `flags`**

Se pueden incorporar a `flags`, mediante el OR bit a bit, cero o más de los siguientes valores.

**`FAN_MARK_DONT_FOLLOW`**. Si `path` es un enlace simbólico, marca el propio enlace. Por omisión, `fanotify_mark()` sigue el enlace y marca el archivo de destino.

**`FAN_MARK_ONLYDIR`**. Si el objeto que se va a marcar no es un directorio, se produce el error `ENOTDIR`.

**`FAN_MARK_MNTNS`** (desde Linux 6.14). Marca el espacio de nombres de montaje indicado por `path`. Si la ruta no representa un espacio de nombres de montaje, como el identificado por `/proc/pid/ns/mnt`, la llamada falla con `EINVAL`. Se requiere un grupo fanotify inicializado con `FAN_REPORT_MNT`.

**`FAN_MARK_MOUNT`**. Marca el montaje indicado por `path`. Si la ruta no es en sí un punto de montaje, se marca el montaje que la contiene. Se vigilan todos los directorios, subdirectorios y archivos del montaje.

Cuando `flags` contiene `FAN_MARK_MOUNT`, la máscara `mask` no puede incluir eventos que exijan identificar los objetos del sistema de archivos mediante identificadores de archivo (*file handles*), como `FAN_CREATE`, `FAN_ATTRIB`, `FAN_MOVE` y `FAN_DELETE_SELF`. Intentarlo produce `EINVAL`. El uso de `FAN_MARK_MOUNT` requiere `CAP_SYS_ADMIN`.

**`FAN_MARK_FILESYSTEM`** (desde Linux 4.20). Marca el sistema de archivos que contiene `path`. Se vigilan todos sus archivos y directorios desde cualquier punto de montaje. Requiere `CAP_SYS_ADMIN`.

**`FAN_MARK_IGNORED_MASK`**. Añade los eventos de `mask` a la máscara de exclusión o los retira de ella. Los indicadores `FAN_ONDIR` y `FAN_EVENT_ON_CHILD` no tienen efecto cuando se pasan junto con este indicador.

Si `FAN_ONDIR` y `FAN_EVENT_ON_CHILD` se establecen en la máscara de la marca, su efecto sobre los eventos de la máscara de exclusión está indefinido y depende de la versión del núcleo Linux. En concreto, antes de Linux 5.9, establecer una máscara de marca en un archivo y una marca con máscara de exclusión en su directorio padre no hacía que se ignorasen los eventos del archivo, con independencia del estado de `FAN_EVENT_ON_CHILD` en la máscara de la marca del directorio padre.

Si se intenta actualizar la máscara de exclusión mediante `FAN_MARK_IGNORED_MASK` en una marca que ya se había actualizado con `FAN_MARK_IGNORE`, la actualización falla con `EEXIST`.

**`FAN_MARK_IGNORE`** (desde Linux 6.0, 5.15.154 y 5.10.220). Como `FAN_MARK_IGNORED_MASK`, añade los eventos de `mask` a la máscara de exclusión o los retira de ella. Con `FAN_MARK_IGNORE`, los indicadores `FAN_ONDIR` y `FAN_EVENT_ON_CHILD` sí tienen efecto en la máscara de exclusión.

En concreto, los eventos sobre directorios solo se ignoran si se especifica `FAN_ONDIR` junto con `FAN_MARK_IGNORE`. Si se combina `FAN_EVENT_ON_CHILD` con `FAN_MARK_IGNORE`, se ignoran los eventos sobre los hijos. Supóngase que la máscara de la marca de un directorio incluye `FAN_CREATE` y `FAN_ONDIR` y su máscara de exclusión incluye `FAN_CREATE` pero omite `FAN_ONDIR`. En ese caso solo se reciben eventos de creación de subdirectorios.

Al utilizar `FAN_MARK_IGNORE` para añadir eventos a la máscara de exclusión de una marca de montaje, de sistema de archivos o de inodo de directorio, hay que especificar también `FAN_MARK_IGNORED_SURV_MODIFY`. De lo contrario se obtiene `EINVAL` o `EISDIR`.

**`FAN_MARK_IGNORED_SURV_MODIFY`**. Mantiene la máscara de exclusión cuando se produce un evento de modificación. Sin este indicador, una modificación del objeto marcado borra la máscara de exclusión.

Se suele omitir el indicador para suprimir eventos como `FAN_OPEN` sobre un archivo concreto hasta que cambie su contenido. Resulta mucho menos útil suprimir los eventos de un sistema de archivos entero, de un montaje o de todos los archivos de un directorio hasta que cambie el contenido de algún archivo. Por eso, `FAN_MARK_IGNORE` exige `FAN_MARK_IGNORED_SURV_MODIFY` en las marcas de montaje, de sistema de archivos o de inodo de directorio.

Una vez activado, este indicador no puede retirarse de la marca. Si se actualiza sin él la máscara de exclusión de una marca que ya se había actualizado con `FAN_MARK_IGNORE` y `FAN_MARK_IGNORED_SURV_MODIFY`, la operación falla con `EEXIST`.

**`FAN_MARK_IGNORE_SURV`** equivale a `(FAN_MARK_IGNORE | FAN_MARK_IGNORED_SURV_MODIFY)`.

**`FAN_MARK_EVICTABLE`** (desde Linux 5.19, 5.15.154 y 5.10.220). Al crear una marca de inodo con este indicador, el inodo no queda fijado en la caché de inodos. El sistema puede expulsarlo de la caché cuando la presión de memoria es elevada. Si lo expulsa, también se pierde la marca.

Al actualizar la máscara de una marca expulsable sin especificar ese indicador, el inodo queda fijado en la caché y la marca deja de ser expulsable. Si se intenta actualizar una marca no expulsable con `FAN_MARK_EVICTABLE`, la marca sigue sin ser expulsable y la actualización falla con `EEXIST`.

Los montajes y los sistemas de archivos no son objetos expulsables. Intentar crear una marca de cualquiera de estos dos tipos con `FAN_MARK_EVICTABLE` produce `EINVAL`.

Por ejemplo, se pueden combinar marcas de inodo y de montaje para reducir los eventos de rutas que no interesan. La aplicación que escucha lee los eventos, examina la ruta comunicada y, si no le interesa, establece una marca con máscara de exclusión sobre el directorio. Las marcas de inodo expulsables permiten aplicar este método a muchos directorios sin fijar todos los inodos en la caché y arriesgarse a agotar la memoria del sistema.

**Eventos de `mask`**

`mask` es la máscara de bits que especifica qué eventos se desea recibir o ignorar.

| Evento | Cuándo se genera |
|---|---|
| `FAN_ACCESS` | Al acceder mediante lectura a un archivo o directorio (véase **Fallos**). |
| `FAN_MODIFY` | Al modificar un archivo mediante escritura. |
| `FAN_CLOSE_WRITE` | Al cerrar un archivo abierto para escritura. |
| `FAN_CLOSE_NOWRITE` | Al cerrar un archivo o directorio abierto en modo de solo lectura. |
| `FAN_OPEN` | Al abrir un archivo o directorio. |
| `FAN_OPEN_EXEC` (desde Linux 5.0) | Al abrir un archivo con intención de ejecutarlo. Véase **Notas**. |

Los eventos del cuadro siguiente requieren un grupo fanotify que identifique los objetos del sistema de archivos mediante identificadores de archivo.

| Evento | Cuándo se genera |
|---|---|
| `FAN_ATTRIB` (desde Linux 5.1) | Al cambiar los metadatos de un archivo o directorio. |
| `FAN_CREATE` (desde Linux 5.1) | Al crear un archivo o directorio dentro de un directorio padre marcado. |
| `FAN_DELETE` (desde Linux 5.1) | Al eliminar un archivo o directorio de un directorio padre marcado. |
| `FAN_DELETE_SELF` (desde Linux 5.1) | Al eliminar el propio archivo o directorio marcado. |
| `FAN_MOVED_FROM` (desde Linux 5.1) | Al trasladar un archivo o directorio desde un directorio padre marcado. |
| `FAN_MOVED_TO` (desde Linux 5.1) | Al trasladar un archivo o directorio a un directorio padre marcado. |
| `FAN_RENAME` (desde Linux 5.17, 5.15.154 y 5.10.220) | Reúne la información de `FAN_MOVED_FROM` y `FAN_MOVED_TO` en un solo evento con hasta dos registros de información. Si el objeto que se va a marcar no es un directorio, se produce `ENOTDIR`. |
| `FAN_MOVE_SELF` (desde Linux 5.1) | Al trasladar el propio archivo o directorio marcado. |

**`FAN_MNT_ATTACH` y `FAN_MNT_DETACH`** (ambos desde Linux 6.14). Generan un evento al incorporar un montaje a un espacio de nombres de montaje marcado o al separarlo de él, respectivamente. Usarlos sobre una marca de inodo, montaje o sistema de archivos produce `EINVAL`. Se requieren un grupo inicializado con `FAN_REPORT_MNT` y el indicador de marca `FAN_MARK_MNTNS`. El evento incluye un registro adicional `FAN_EVENT_INFO_TYPE_MNT`. Véase `fanotify(7)`.

**`FAN_FS_ERROR`** (desde Linux 5.16, 5.15.154 y 5.10.220). Genera un evento al detectarse un error del sistema de archivos que provoca incoherencias en sus metadatos. Cada evento del búfer de lectura incluye un registro adicional `FAN_EVENT_INFO_TYPE_ERROR`. Se requiere un grupo fanotify que identifique los objetos mediante identificadores de archivo. Estos eventos dependen del soporte del sistema de archivos subyacente. Cuando se redactó el original, solo ext4 comunicaba eventos `FAN_FS_ERROR`. Véase `fanotify(7)`.

Los tres eventos de permiso siguientes requieren un descriptor fanotify creado con `FAN_CLASS_PRE_CONTENT` o `FAN_CLASS_CONTENT`.

- `FAN_OPEN_PERM` se genera cuando se solicita permiso para abrir un archivo o directorio.
- `FAN_OPEN_EXEC_PERM` (desde Linux 5.0) se genera cuando se solicita permiso para abrir un archivo para ejecutarlo. Véase **Notas**.
- `FAN_ACCESS_PERM` se genera cuando se solicita permiso para leer un archivo o directorio.

**`FAN_PRE_ACCESS`** (desde Linux 6.14). Genera un evento antes de leer o escribir en un intervalo de un archivo para que la aplicación que escucha pueda modificar el contenido antes de que se acceda a ese intervalo. Cada evento del búfer de lectura incluye un registro adicional `FAN_EVENT_INFO_TYPE_RANGE`. Se requiere un descriptor fanotify creado con `FAN_CLASS_PRE_CONTENT`.

**`FAN_ONDIR`**. Genera eventos sobre directorios, por ejemplo, al llamar a `opendir(3)`, `readdir(3)` (véase **Fallos**) y `closedir(3)`. Sin este indicador solo se generan eventos para archivos. En eventos de entradas de directorio como `FAN_CREATE`, `FAN_DELETE`, `FAN_MOVED_FROM` y `FAN_MOVED_TO` se necesita `FAN_ONDIR` para generar eventos al modificar entradas de subdirectorios, por ejemplo, con `mkdir(2)` o `rmdir(2)`.

**`FAN_EVENT_ON_CHILD`**. Genera eventos para los hijos inmediatos de los directorios marcados. Carece de efecto al marcar montajes y sistemas de archivos.

No se generan eventos para los hijos de los subdirectorios de un directorio marcado. En particular, las modificaciones de entradas efectuadas dentro de esos subdirectorios no generan `FAN_CREATE`, `FAN_DELETE`, `FAN_MOVED_FROM` ni `FAN_MOVED_TO`. Tampoco se generan `FAN_DELETE_SELF` ni `FAN_MOVE_SELF` para los hijos de los directorios marcados. Para vigilar árboles de directorios completos hay que marcar el montaje o sistema de archivos correspondiente.

Se definen dos valores compuestos.

- `FAN_CLOSE` indica el cierre de un archivo y equivale a `(FAN_CLOSE_WRITE | FAN_CLOSE_NOWRITE)`.
- `FAN_MOVE` indica el traslado de un archivo o directorio y equivale a `(FAN_MOVED_FROM | FAN_MOVED_TO)`.

**Selección del objeto que se va a marcar**

El descriptor `dirfd` y la ruta `path` determinan el objeto del sistema de archivos.

| Condición | Objeto |
|---|---|
| `path` vale `NULL` | El objeto identificado por `dirfd`. |
| `path` es absoluta | El objeto indicado por `path`. Se ignora `dirfd`. |
| `path` es relativa y `dirfd` es distinto de `AT_FDCWD` | Se interpreta `path` a partir del directorio al que apunta `dirfd`. |
| `path` es relativa y `dirfd` vale `AT_FDCWD` | Se interpreta `path` a partir del directorio de trabajo actual. |

Véase `openat(2)` para una explicación de la utilidad de `dirfd`.

## Valor de retorno

En caso de éxito, `fanotify_mark()` devuelve 0. En caso de error, devuelve `-1` y asigna a `errno` el valor que indica la causa.

## Errores

| Error | Causa |
|---|---|
| `EBADF` | Se pasó un descriptor de archivo no válido en `fanotify_fd`. |
| `EBADF` | `path` es relativa y `dirfd` no es ni `AT_FDCWD` ni un descriptor de archivo válido. |
| `EEXIST` | La marca del objeto indicado por `dirfd` y `path` se había actualizado sin `FAN_MARK_EVICTABLE` y se intentó actualizarla con `FAN_MARK_EVICTABLE`. |
| `EEXIST` | La marca del objeto indicado por `dirfd` y `path` se había actualizado con `FAN_MARK_IGNORE` y se intentó actualizarla con `FAN_MARK_IGNORED_MASK`. |
| `EEXIST` | La marca del objeto indicado por `dirfd` y `path` se había actualizado con `FAN_MARK_IGNORE` y `FAN_MARK_IGNORED_SURV_MODIFY` y se intentó actualizarla solo con `FAN_MARK_IGNORE`. |
| `EINVAL` | Se pasó un valor no válido en `flags` o `mask`, o `fanotify_fd` no era un descriptor fanotify. |
| `EINVAL` | `mask` contiene un indicador de eventos de permiso (`FAN_OPEN_PERM` o `FAN_ACCESS_PERM`) y se cumple al menos una de estas condiciones. El descriptor fanotify se abrió con `FAN_CLASS_NOTIF` o el grupo identifica los objetos mediante identificadores de archivo. |
| `EINVAL` | El grupo se inicializó sin `FAN_REPORT_FID` y al menos uno de los tipos de evento de `mask` lo requiere. |
| `EINVAL` | `flags` combina `FAN_MARK_IGNORE` con `FAN_MARK_MOUNT` o `FAN_MARK_FILESYSTEM`, pero omite `FAN_MARK_IGNORED_SURV_MODIFY`. |
| `EISDIR` | `flags` incluye `FAN_MARK_IGNORE` sin `FAN_MARK_IGNORED_SURV_MODIFY` y `dirfd` y `path` identifican un directorio. |
| `ENODEV` | El objeto indicado por `dirfd` y `path` pertenece a un sistema de archivos que comunica un `fsid` igual a cero, por ejemplo, `fuse(4)`. Solo puede ocurrir en grupos que identifican los objetos mediante identificadores de archivo. Desde Linux 6.8 puede producirse al intentar añadir una marca de montaje o de sistema de archivos. |
| `ENOENT` | El objeto indicado por `dirfd` y `path` no existe o se intenta retirar una marca de un objeto sin marcar. |
| `ENOMEM` | No se pudo reservar la memoria necesaria. |
| `ENOSPC` | El número de marcas del usuario supera el límite y no se especificó `FAN_UNLIMITED_MARKS` al crear el descriptor con `fanotify_init(2)`. Véase `fanotify(7)`. |
| `ENOSYS` | Este núcleo no implementa `fanotify_mark()`. La API de fanotify solo está disponible si el núcleo se configuró con `CONFIG_FANOTIFY`. |
| `ENOTDIR` | `flags` contiene `FAN_MARK_ONLYDIR` y `dirfd` y `path` no identifican un directorio. |
| `ENOTDIR` | `mask` contiene `FAN_RENAME` y `dirfd` y `path` no identifican un directorio. |
| `ENOTDIR` | El objeto indicado por `dirfd` y `path` no es un directorio. Se utiliza `FAN_MARK_IGNORE` en `flags` o el grupo se inicializó con `FAN_REPORT_TARGET_FID`. Además, `mask` incluye eventos de modificación de entradas de directorio (como `FAN_CREATE` o `FAN_DELETE`) o indicadores de eventos de directorio (como `FAN_ONDIR` o `FAN_EVENT_ON_CHILD`). |
| `EOPNOTSUPP` | El objeto indicado por `path` pertenece a un sistema de archivos que no admite la codificación de identificadores de archivo. Solo puede ocurrir en grupos que identifican así los objetos. Una llamada a `name_to_handle_at(2)` con `AT_HANDLE_FID` (desde Linux 6.5) permite comprobar si el sistema de archivos admite notificaciones con estos identificadores. |
| `EPERM` | La operación no está permitida porque quien llama carece de una capacidad necesaria. |
| `EXDEV` | El objeto indicado por `path` reside en un subvolumen de un sistema de archivos, por ejemplo `btrfs(5)`, que utiliza un `fsid` distinto del que usa el superbloque raíz. Este error solo puede darse en grupos que identifican los objetos mediante identificadores de archivo. |

Desde Linux 6.8 se devuelve `EXDEV` al intentar añadir una marca de montaje o de sistema de archivos sobre un subvolumen, al añadir marcas de inodo en distintos subvolúmenes o al añadir marcas de inodo en un subvolumen de `btrfs(5)` y en otro sistema de archivos. Desde Linux 6.8 también se devuelve al intentar añadir marcas en sistemas de archivos distintos cuando uno de ellos comunica un `fsid` igual a cero, como sucede, por ejemplo, con `fuse(4)`.

## Estándares

Linux.

## Historia

Linux 2.6.37.

## Notas

### `FAN_OPEN_EXEC` y `FAN_OPEN_EXEC_PERM`

Si se incluye `FAN_OPEN_EXEC` o `FAN_OPEN_EXEC_PERM` en `mask`, solo se reciben estos eventos cuando se ejecuta directamente un programa. En concreto, se generan para los archivos que se abren mediante `execve(2)`, `execveat(2)` o `uselib(2)`. No se generan por el hecho de pasar un archivo a un intérprete para que lo interprete ni cuando este lo lee para interpretarlo.

Si también se ha marcado el enlazador dinámico de Linux, cabe esperar otro evento para él cuando se abra correctamente un objeto ELF mediante `execve(2)` o `execveat(2)`.

Supóngase que se ha colocado una marca `FAN_OPEN_EXEC` sobre `/` y se invoca el siguiente ejecutable ELF.

```
$ /bin/echo foo
```

La aplicación que escucha recibiría eventos `FAN_OPEN_EXEC` tanto para el ejecutable ELF como para su intérprete, respectivamente.

```
/bin/echo
/lib64/ld-linux-x86-64.so.2
```

## Fallos

Antes de Linux 3.16 se daban los siguientes fallos.

- Si `flags` contenía `FAN_MARK_FLUSH`, `dirfd` y `path` debían especificar un objeto válido del sistema de archivos aunque no se utilizara.
- `readdir(2)` no generaba un evento `FAN_ACCESS`.
- Si se llamaba a `fanotify_mark()` con `FAN_MARK_FLUSH`, no se comprobaba si `flags` contenía valores no válidos.

## Véase también

`fanotify_init(2)`, `fanotify(7)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->

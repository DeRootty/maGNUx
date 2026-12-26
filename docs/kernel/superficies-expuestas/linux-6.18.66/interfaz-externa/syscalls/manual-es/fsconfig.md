# fsconfig(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/fsconfig.2) · [Fuentes](../fuentes-man-pages.md)

**Cotejo directo por el asistente el 20-12-2026.** Traducción automática inicial del 17-12-2026. [Informe del lote](auditoria-semantica/cotejo-directo-054.md). Quedan pendientes la revisión humana y la validación en Linux 6.18.66. Pueden persistir errores. Para decisiones de autorización o ABI debe consultarse el original.

Autoría: Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/fsconfig.2`; SHA-256 `60d15d3ac2cc3a2266d146830853a619465fa40b15ec6a499bf0f7f5420f8b58`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 12; segmentos con conservación literal por fragmentos: 1.

## Nombre

`fsconfig` - configurar un contexto de sistema de archivos nuevo o existente

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <sys/mount.h>
```

```
int fsconfig(int fd, unsigned int cmd,
             const char *_Nullable key,
             const void *_Nullable value, int aux);
```

## Descripción

`fsconfig()` forma parte de las llamadas al sistema de Linux que permiten gestionar montajes mediante descriptores de archivo.

Con `fsconfig()` se proporcionan parámetros y se dan órdenes al contexto de configuración del sistema de archivos asociado al descriptor `fd`. Se puede crear un contexto con `fsopen(2)` u obtenerlo a partir de una instancia existente mediante `fspick(2)`.

El argumento `cmd` selecciona la orden. Algunas órdenes establecen parámetros equivalentes a las opciones de montaje de `mount(8)`. Otras actúan sobre el propio contexto. Los valores válidos de `cmd` se describen a continuación.

`FSCONFIG_SET_FLAG`

: Activa el indicador identificado por `key`. El argumento `value` debe ser `NULL` y `aux` debe valer `0`.

`FSCONFIG_SET_STRING`

: Asigna al parámetro identificado por `key` la cadena a la que apunta `value`. La cadena debe terminar en un byte nulo y `aux` debe valer `0`.

`FSCONFIG_SET_BINARY`

: Asigna al parámetro identificado por `key` el contenido de un bloque de datos binarios. El puntero `value` señala el comienzo de un búfer de `aux` bytes.

`FSCONFIG_SET_FD`

: Asigna al parámetro de archivo identificado por `key` la descripción de archivo abierto a la que hace referencia el descriptor `aux`. El argumento `value` debe ser `NULL`.

: Para parámetros de archivo también se puede usar `FSCONFIG_SET_STRING` si `value` apunta a una cadena terminada en un byte nulo que contiene el número del descriptor en base diez. Este mecanismo facilita la compatibilidad con programas antiguos basados en `mount(2)` y solo funciona con parámetros que admiten exclusivamente descriptores de archivo.

`FSCONFIG_SET_PATH`

: Asigna al parámetro de ruta identificado por `key` el objeto que se obtiene al resolver la ruta de forma similar a `openat(2)`. El puntero `value` señala una cadena de ruta terminada en un byte nulo. El argumento `aux` equivale a `dirfd` en `openat(2)`. Véase `openat(2)` para entender la utilidad de `FSCONFIG_SET_PATH`.

: Para parámetros de ruta también se puede utilizar `FSCONFIG_SET_STRING`. Su efecto equivale al de `FSCONFIG_SET_PATH` con `aux` igual a `AT_FDCWD`.

`FSCONFIG_SET_PATH_EMPTY`

: Funciona como `FSCONFIG_SET_PATH`, con una salvedad. Si `value` apunta a una cadena vacía, se opera directamente sobre el descriptor indicado por `aux`, que puede referirse a cualquier tipo de archivo, incluidos los directorios. Este comportamiento equivale al de `AT_EMPTY_PATH` en la mayoría de las llamadas `*at()`. Si la cadena está vacía y `aux` vale `AT_FDCWD`, se asigna al parámetro el directorio de trabajo actual del proceso invocante.

`FSCONFIG_CMD_CREATE`

: Ordena al controlador que cree en el núcleo una instancia del sistema de archivos con los parámetros del contexto. Los argumentos `key` y `value` deben ser `NULL` y `aux` debe valer `0`.

: Solo se puede dar esta orden una vez durante la vida del contexto. Si tiene éxito, el contexto asociado a `fd` pasa a hacer referencia a la instancia creada y queda a la espera del montaje. En ese estado, `fsmount(2)` permite crear un objeto de montaje a partir de la instancia. Si la operación falla, en la mayoría de los casos el contexto queda en estado de fallo y ya no admite más operaciones de `fsconfig()`. Aun así, se pueden recuperar mensajes de diagnóstico mediante la interfaz descrita en `fsopen(2)`.

: La orden solo se admite en contextos creados con `fsopen(2)`. Para crear una instancia, el proceso invocante necesita la capacidad `CAP_SYS_ADMIN`.

: Según el tipo de sistema de archivos y los parámetros configurados, el núcleo puede reutilizar una instancia existente sin avisar. Cada controlador aplica su propia política de reutilización. Por tanto, la instancia que se obtiene con `FSCONFIG_CMD_CREATE` puede ser una referencia a una instancia que ya existía en el núcleo. Esto también sucede con `mount(2)`.

: Si se reutiliza una instancia, el núcleo ignora sin avisar **todos los parámetros configurados en el contexto**, salvo los indicadores `ro` y `rw`. Si el estado de solo lectura de la instancia existente difiere del solicitado en el contexto, la operación falla con `EBUSY`. Además, las órdenes `FSCONFIG_CMD_RECONFIGURE` que se apliquen a la instancia obtenida afectarán a todos los objetos de montaje asociados a esa instancia.

: Los programas que deban garantizar la creación de una instancia nueva con parámetros concretos deben usar `FSCONFIG_CMD_CREATE_EXCL`. Esto es especialmente importante para parámetros de seguridad como `acl`, que activa las listas de control de acceso POSIX descritas en `acl(5)`.

`FSCONFIG_CMD_CREATE_EXCL` (desde Linux 6.6)

: Funciona como `FSCONFIG_CMD_CREATE`, pero prohíbe al núcleo reutilizar instancias existentes. Si la única posibilidad fuera reutilizar una instancia, la operación fallaría con `EBUSY`.

: Por tanto, si la orden tiene éxito, el proceso invocante tiene la garantía de que se aplicarán a la instancia creada todos los parámetros que haya configurado correctamente con `fsconfig()`.

`FSCONFIG_CMD_RECONFIGURE`

: Ordena al controlador que aplique los parámetros del contexto a la instancia existente a la que este hace referencia. Los argumentos `key` y `value` deben ser `NULL` y `aux` debe valer `0`.

: Se utiliza principalmente con `fspick(2)`. También puede modificar los parámetros de una instancia tras crearla con `FSCONFIG_CMD_CREATE` y crear un objeto de montaje con `fsmount(2)`. Para reconfigurar una instancia, el proceso invocante necesita la capacidad `CAP_SYS_ADMIN`.

: Si la operación tiene éxito, el contexto se reinicia y permanece en modo de reconfiguración. Se puede reutilizar para otras órdenes `FSCONFIG_CMD_RECONFIGURE`. Si la operación falla, en la mayoría de los casos el contexto queda en estado de fallo y ya no admite más operaciones de `fsconfig()`. Aun así, se pueden recuperar mensajes de diagnóstico mediante la interfaz descrita en `fsopen(2)`.

Los parámetros establecidos mediante `FSCONFIG_SET_*` solo surten efecto cuando se da la orden correspondiente de creación (`FSCONFIG_CMD_CREATE`) o reconfiguración (`FSCONFIG_CMD_RECONFIGURE`).

## Valor de retorno

En caso de éxito, `fsconfig()` devuelve `0`. En caso de error, devuelve `-1` y establece `errno` para indicar la causa.

## Errores

Si se produce un error, el controlador puede proporcionar información adicional mediante la interfaz de recuperación de mensajes del contexto. Se puede consultar en cualquier momento con `read(2)` sobre el descriptor `fd` que hace referencia a la instancia o al contexto de configuración. Véase «Interfaz de recuperación de mensajes» en `fsopen(2)` para conocer el formato de los mensajes.

Por regla general, un error no invalida el contexto de configuración y este sigue admitiendo otras órdenes de `fsconfig()`. Así se puede comprobar qué parámetros admite el sistema de archivos, uno por uno, y ajustar la selección. Ténganse en cuenta las excepciones descritas en las órdenes de creación y reconfiguración.

Los errores siguientes son independientes del tipo de sistema de archivos. Cada tipo puede tener errores y comportamientos propios. Para más detalles, consúltese el código fuente del núcleo de Linux.

`EACCES`

: Faltaba permiso de búsqueda en un componente de la ruta proporcionada como parámetro. Véase también `path_resolution(7)`.

`EACCES`

: Se intentó ejecutar `FSCONFIG_CMD_CREATE` para un sistema de archivos de solo lectura sin indicar `ro`.

`EACCES`

: El dispositivo de bloques indicado como parámetro se encuentra en un sistema de archivos montado con la opción `MS_NODEV`.

`EBADF`

: El descriptor indicado por `fd` o, según la orden, por `aux`, no es válido.

`EBUSY`

: El estado del contexto asociado a `fd` no permite ejecutar la orden indicada.

`EBUSY`

: `FSCONFIG_CMD_RECONFIGURE` no puede pasar la instancia a modo de solo lectura porque algunos programas aún mantienen archivos abiertos para escritura.

`EBUSY`

: Se solicitó una instancia nueva mediante `FSCONFIG_CMD_CREATE_EXCL`, pero ya existía un superbloque coincidente.

`EFAULT`

: Uno de los punteros apunta fuera del espacio de direcciones accesible para el proceso invocante.

`EINVAL`

: `fd` no hace referencia a un contexto de configuración ni a una instancia de un sistema de archivos.

`EINVAL`

: Uno o varios de los argumentos `key`, `value` y `aux` tenían un valor distinto de cero o de `NULL` cuando `cmd` exigía el valor nulo correspondiente.

`EINVAL`

: El parámetro identificado por `key` no admite el tipo especificado en `cmd`.

`EINVAL`

: Uno de los parámetros de origen hacía referencia a un superbloque no válido.

`ELOOP`

: Se encontraron demasiados enlaces al resolver una ruta.

`ENAMETOOLONG`

: La longitud de una ruta superaba `PATH_MAX`.

`ENOENT`

: Un componente de la ruta no existía.

`ENOENT`

: Se proporcionó una cadena vacía como ruta y `cmd` era distinto de `FSCONFIG_SET_PATH_EMPTY`.

`ENOMEM`

: El núcleo no pudo reservar suficiente memoria para completar la operación.

`ENOTBLK`

: El parámetro identificado por `key` requiere un dispositivo de bloques y el valor proporcionado no corresponde a uno.

`ENOTDIR`

: Un componente del prefijo de la ruta no era un directorio.

`EOPNOTSUPP`

: La orden indicada en `cmd` no es válida.

`ENXIO`

: El número mayor del dispositivo de bloques indicado como parámetro está fuera del intervalo permitido.

`EPERM`

: El proceso invocante carece de la capacidad `CAP_SYS_ADMIN` necesaria para ejecutar la orden solicitada, ya sea `FSCONFIG_CMD_CREATE`, `FSCONFIG_CMD_CREATE_EXCL` o `FSCONFIG_CMD_RECONFIGURE`.

## Estándares

Linux.

## Historia

Linux 5.2. glibc 2.36.

## Notas

### Parámetros genéricos del sistema de archivos

Cada controlador interpreta la mayoría de los parámetros que recibe mediante `fsconfig()`. Un mismo nombre de parámetro puede dar lugar a comportamientos muy distintos según el tipo de sistema de archivos. En general, no debe suponerse que su efecto sea el mismo en dos tipos diferentes.

Los siguientes parámetros genéricos se comportan igual en todos los sistemas de archivos. Para cada uno se indica la orden `FSCONFIG_SET_*` que permite establecerlo.

`ro` y `rw` (`FSCONFIG_SET_FLAG`)

: Determinan si la instancia funciona en modo de solo lectura o de lectura y escritura.

`dirsync` (`FSCONFIG_SET_FLAG`)

: Hace que las modificaciones de los directorios de esta instancia se realicen de forma síncrona.

`sync` y `async` (`FSCONFIG_SET_FLAG`)

: Determinan si las escrituras en la instancia son síncronas. El modo síncrono equivale a especificar `O_SYNC` en `open(2)` cada vez que se abre un archivo en esa instancia.

`lazytime` y `nolazytime` (`FSCONFIG_SET_FLAG`)

: Determinan si se reduce la frecuencia con que se actualizan en disco las marcas de tiempo de los inodos de esta instancia. Véase `MS_LAZYTIME` en `mount(2)`.

`mand` y `nomand` (`FSCONFIG_SET_FLAG`)

: Determinan si la instancia permite el bloqueo obligatorio. Desde Linux 5.15, el bloqueo obligatorio se considera obsoleto y establecer este indicador no tiene efecto.

`source` (`FSCONFIG_SET_STRING`)

: Equivale al argumento `source` de `mount(2)` para el mismo tipo de sistema de archivos. Suele ser la ruta del dispositivo de bloques que contiene el sistema de archivos. Solo se puede establecer una vez por transacción del contexto de configuración.

Los parámetros asociados a los módulos de seguridad de Linux (LSM) también son genéricos respecto al sistema de archivos subyacente. Consúltese la documentación del módulo que se desee configurar.

### Atributos de montaje y parámetros del sistema de archivos

Algunos parámetros del sistema de archivos, tradicionalmente asociados a opciones de `mount(8)`, tienen un atributo de montaje análogo cuyo efecto puede parecer similar al usuario.

El apartado «Atributos de montaje y parámetros del sistema de archivos» de `mount_setattr(2)` explica la distinción.

## Advertencias

### Tipos de parámetros del sistema de archivos

Como cada controlador interpreta la mayoría de los parámetros de `fsconfig()`, a veces resulta poco intuitivo determinar qué órdenes `FSCONFIG_SET_*` admite para un parámetro concreto.

Para mantener la compatibilidad con `mount(2)`, los parámetros deben poder interpretarse como cadenas. Por ello, casi siempre se pueden configurar con `FSCONFIG_SET_STRING`. El analizador de parámetros de cada controlador debe admitir expresamente las demás órdenes `FSCONFIG_SET_*`.

Muchos sistemas de archivos no permiten configurar parámetros de ruta mediante `FSCONFIG_SET_PATH`, pese al nombre de la orden. Esto puede provocar errores `EINVAL` difíciles de interpretar. Por ejemplo, el parámetro genérico `source` suele ser una ruta, pero solo se puede configurar con `FSCONFIG_SET_STRING`.

Si un programa utiliza órdenes distintas de `FSCONFIG_SET_STRING`, compruebe que el controlador correspondiente admite la orden `FSCONFIG_SET_*` elegida para cada parámetro.

## Ejemplos

Estos ejemplos de creación de sistemas de archivos muestran distintos tipos de indicadores y parámetros que se pueden configurar con `fsconfig()`.

```
int fsfd, mntfd;
fsfd = fsopen("tmpfs", FSOPEN_CLOEXEC);
fsconfig(fsfd, FSCONFIG_SET_FLAG, "inode64", NULL, 0);
fsconfig(fsfd, FSCONFIG_SET_STRING, "uid", "1234", 0);
fsconfig(fsfd, FSCONFIG_SET_STRING, "huge", "never", 0);
fsconfig(fsfd, FSCONFIG_SET_FLAG, "casefold", NULL, 0);
fsconfig(fsfd, FSCONFIG_CMD_CREATE, NULL, NULL, 0);
mntfd = fsmount(fsfd, FSMOUNT_CLOEXEC, MOUNT_ATTR_NOEXEC);
move_mount(mntfd, "", AT_FDCWD, "/tmp", MOVE_MOUNT_F_EMPTY_PATH);
fsfd = fsopen("erofs", FSOPEN_CLOEXEC);
fsconfig(fsfd, FSCONFIG_SET_STRING, "source", "/dev/loop0", 0);
fsconfig(fsfd, FSCONFIG_SET_FLAG, "acl", NULL, 0);
fsconfig(fsfd, FSCONFIG_SET_FLAG, "user_xattr", NULL, 0);
fsconfig(fsfd, FSCONFIG_CMD_CREATE_EXCL, NULL, NULL, 0);
mntfd = fsmount(fsfd, FSMOUNT_CLOEXEC, MOUNT_ATTR_NOSUID);
move_mount(mntfd, "", AT_FDCWD, "/mnt", MOVE_MOUNT_F_EMPTY_PATH);
```

Por lo general, si se especifica varias veces el mismo parámetro `key` mediante `fsconfig()`, el nuevo valor sustituye al anterior. Algunos sistemas de archivos se comportan de otra manera. En este ejemplo, cada uso de `lowerdir+` añade un directorio a la pila de capas inferiores.

```

int fsfd, mntfd;
int lowerdirfd = open("/o/ctr/lower1", O_DIRECTORY | O_CLOEXEC);
fsfd = fsopen("overlay", FSOPEN_CLOEXEC);
/* "lowerdir+" appends to the lower dir stack each time */
fsconfig(fsfd, FSCONFIG_SET_FD, "lowerdir+", NULL, lowerdirfd);
fsconfig(fsfd, FSCONFIG_SET_STRING, "lowerdir+", "/o/ctr/lower2", 0);
fsconfig(fsfd, FSCONFIG_SET_STRING, "lowerdir+", "/o/ctr/lower3", 0);
fsconfig(fsfd, FSCONFIG_SET_STRING, "lowerdir+", "/o/ctr/lower4", 0);
fsconfig(fsfd, FSCONFIG_SET_STRING, "xino", "auto", 0);
fsconfig(fsfd, FSCONFIG_SET_STRING, "nfs_export", "off", 0);
fsconfig(fsfd, FSCONFIG_CMD_CREATE, NULL, NULL, 0);
mntfd = fsmount(fsfd, FSMOUNT_CLOEXEC, 0);
move_mount(mntfd, "", AT_FDCWD, "/mnt", MOVE_MOUNT_F_EMPTY_PATH);
```

El siguiente ejemplo combina `fspick(2)` y `fsconfig()` para reconfigurar una instancia existente del sistema de archivos montado en `/proc`.

```
int fsfd = fspick(AT_FDCWD, "/proc", FSPICK_CLOEXEC);
fsconfig(fsfd, FSCONFIG_SET_STRING, "hidepid", "ptraceable", 0);
fsconfig(fsfd, FSCONFIG_SET_STRING, "subset", "pid", 0);
fsconfig(fsfd, FSCONFIG_CMD_RECONFIGURE, NULL, NULL, 0);
```

## Véase también

`fsmount(2)`, `fsopen(2)`, `fspick(2)`, `mount(2)`, `mount_setattr(2)`, `move_mount(2)`, `open_tree(2)`, `mount_namespaces(7)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->

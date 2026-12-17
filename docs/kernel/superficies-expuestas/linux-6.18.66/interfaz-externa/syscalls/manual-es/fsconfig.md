# fsconfig(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/fsconfig.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/fsconfig.2`; SHA-256 `60d15d3ac2cc3a2266d146830853a619465fa40b15ec6a499bf0f7f5420f8b58`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 12; segmentos con conservación literal por fragmentos: 1.

## Nombre

`fsconfig` - configurar el contexto del sistema de archivos nuevo o existente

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

La llamada al sistema `fsconfig()` forma parte de la suite de instalaciones de montaje basadas en archivos descriptores en Linux.

`fsconfig()` se utiliza para suministrar parámetros a y emitir comandos contra el contexto de configuración del sistema de archivos asociado con el descriptor de archivos `fd`. Los contextos de configuración del sistema de archivos se pueden crear con `fsopen(2)` o ser instantáneas desde una instancia extant filesystem con `fspick(2)`.

El argumento `cmd` indica el comando a ser emitido. Algunos comandos suministran parámetros al contexto (equivalente a opciones de montaje especificadas con `mount(8)`), mientras que otros son meta-operaciones en el contexto del sistema de archivos. La lista de valores válidos `cmd` son:

`FSCONFIG_SET_FLAG`

: Establecer el parámetro indicador llamado por `key`. `value` debe ser `NULL`, y `aux` debe ser 0.

`FSCONFIG_SET_STRING`

: Establecer el parámetro de cadena llamado por `key` al valor especificado por `value`. `value` puntos a una cadena delimitada null, y `aux` debe ser 0.

`FSCONFIG_SET_BINARY`

: Establecer el parámetro blob llamado por `key` al contenido del bloque binario especificado por `value`. `value` puntos al inicio de un blob que es `aux` bytes de longitud.

`FSCONFIG_SET_FD`

: Establecer el parámetro de archivo llamado por `key` a la descripción de archivo abierta a la que se hace referencia por el descriptor de archivo `aux`. `value` debe ser `NULL`.

: También puede utilizar `FSCONFIG_SET_STRING` para parámetros de archivo, con `value` configurado a una cadena delimitada null que contiene una representación base-10 del número descriptor de archivos. Este mecanismo está destinado principalmente a compatibilidad con programas antiguos `mount(2)`, y sólo funciona para parámetros que solo aceptan argumentos descriptores de archivos.

`FSCONFIG_SET_PATH`

: Establecer el parámetro ruta llamado por `key` al objeto en una ruta proporcionada, resuelto de una manera similar a `openat(2)`. `value` puntos a una cadena de nombre null-terminated pathname, y `aux` es equivalente al argumento `dirfd` a `openat(2)`. Ver `openat(2)` para una explicación de la necesidad de `FSCONFIG_SET_PATH`.

: También puede utilizar `FSCONFIG_SET_STRING` para parámetros de ruta, cuyo comportamiento es equivalente a `FSCONFIG_SET_PATH` con `aux` configurado a `AT_FDCWD`.

`FSCONFIG_SET_PATH_EMPTY`

: Como con `FSCONFIG_SET_PATH`, excepto que si `value` es una cadena vacía, el descriptor de archivos especificado por `aux` se opera directamente y puede ser cualquier tipo de archivo (no sólo un directorio). Esto es equivalente al comportamiento de `AT_EMPTY_PATH` con la mayoría "`at()" system calls. If `aux* es `AT_FDCWD`, el parámetro se establecerá en el directorio de trabajo actual del proceso invocante.

`FSCONFIG_CMD_CREATE`

: Este comando instruye al controlador del sistema de archivos para instantáneaizar una instancia del sistema de archivos en el núcleo con los parámetros especificados en el contexto de configuración del sistema de archivos. `key` y `value` deben ser `NULL`, y `aux` debe ser 0.

: Este comando sólo se puede emitir una vez en la vida de un contexto del sistema de archivos. Si la operación tiene éxito, el contexto del sistema de archivos asociado con descriptor de archivos `fd` ahora hace referencia a la instancia del sistema de archivos creado, y se coloca en un modo especial "aguardante-montaje" que permite utilizar `fsmount(2)` para crear un objeto de montaje de la instancia del sistema de archivos. Si la operación falla, en la mayoría de los casos el contexto del sistema de archivos se coloca en un modo fallido y no puede utilizarse para otras operaciones `fsconfig()` (aunque todavía puede recuperar mensajes de diagnóstico a través de la interfaz de recuperación de mensajes, como se describe en la subsección correspondiente de `fsopen(2)`).

: Este comando sólo puede ser emitido contra contextos de configuración de sistemas de archivos creados con `fsopen(2)`. Para crear una instancia de sistema de archivos, el proceso invocante debe tener la capacidad `CAP_SYS_ADMIN`.

: Una cosa importante de la que tener conciencia es que el núcleo Linux `silently` reutilizar las instancias extant filesystem dependiendo del tipo de sistema de archivos y los parámetros configurados (cada controlador de sistema de archivos tiene su propia política para cómo se reutilizan las instancias del sistema de archivos). `FSCONFIG_CMD_CREATE` puede, de hecho, ser una referencia a una instancia extant filesystem en el kernel. (Para referencia, este comportamiento también se aplica a `mount(2)`.)

: Un efecto secundario de este comportamiento es que si se reutiliza una instancia extant filesystem, todos los parámetros configurados para este contexto de configuración del sistema de archivos son ignorados silenciosamente (con la excepción de los parámetros `ro` y `rw` flag; si el estado de el indicador sólo lectura en la instancia extant del sistema de archivos y el contexto de configuración del sistema de archivos no coinciden, esta operación devolverá `EBUSY`). Esto también significa que los comandos `FSCONFIG_CMD_RECONFIGURE` emitidos contra la instancia "creada" del sistema de archivos también afectarán a cualquier objeto de montaje asociado con la instancia extant filesystem.

: Los programas que necesitan para asegurar que creen una nueva instancia del sistema de archivos con parámetros específicos (en particular, los parámetros relacionados con la seguridad como `acl` para habilitar `POSIX` ACLs—como se describe en `acl(5)`) deben utilizar `FSCONFIG_CMD_CREATE_EXCL` en lugar.

`FSCONFIG_CMD_CREATE_EXCL` (desde Linux 6.6)

: Como con `FSCONFIG_CMD_CREATE`, excepto que el núcleo está instruido para no reutilizar las instancias extant filesystem. Si la operación se vería obligada a reutilizar una instancia extant filesystem, esta operación devolverá `EBUSY` en lugar.

: Como resultado (a diferencia de `FSCONFIG_CMD_CREATE`), si esta operación tiene éxito entonces el proceso invocante puede estar seguro de que todos los parámetros configurados con éxito con `fsconfig()` se aplicarán en realidad a la instancia creadora del sistema de archivos.

`FSCONFIG_CMD_RECONFIGURE`

: Este comando instruye al controlador del sistema de archivos para aplicar los parámetros especificados en el contexto de configuración del sistema de archivos al ejemplo extant filesystem referenciado por el contexto de configuración del sistema de archivos. `key` y `value` debe ser `NULL`, y `aux` debe ser 0.

: Esto se pretende principalmente para usar con `fspick(2)`, pero también puede ser utilizado para modificar los parámetros de una instancia del sistema de archivos después de `FSCONFIG_CMD_CREATE` fue utilizado para crearlo y se creó un objeto de montaje usando `fsmount(2)`. Para reconfigurar una instancia extant del sistema de archivos, el proceso invocante debe tener la capacidad `CAP_SYS_ADMIN`.

: Si la operación tiene éxito, el contexto del sistema de archivos se reajusta pero permanece en modo de reconfiguración y por lo tanto puede ser reutilizado para comandos posteriores `FSCONFIG_CMD_RECONFIGURE`. Si la operación falla, en la mayoría de los casos el contexto del sistema de archivos se coloca en un modo fallido y no puede ser utilizado para ninguna otra operación `fsconfig()` (aunque puede todavía recuperar mensajes de diagnóstico a través de la interfaz de recuperación de mensaje, como se describe en la subsección correspondiente de `fsopen(2)`).

Los parámetros especificados con `FSCONFIG_SET_`*\ no surtan efecto hasta que se emita un comando `FSCONFIG_CMD_CREATE` o `FSCONFIG_CMD_RECONFIGURE`** correspondiente.

## Valor de retorno

En caso de éxito, `fsconfig()` devuelve 0. En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

## Errores

Si se produce un error, el controlador del sistema de archivos puede proporcionar información adicional sobre el error a través de la interfaz de recuperación de mensajes para contextos de configuración de sistemas de archivos. Esta información adicional puede recuperarse en cualquier momento llamando a `read(2)` en el contexto de instancia del sistema de archivos referenciado por el descriptor de archivos `fd`. (Vea la subsección "Interfase de recuperación de mensajes" en `fsopen(2)` para más detalles en el formato de mensaje.)

Incluso después de que se produzca un error, el contexto de configuración del sistema de archivos no se invalida, por lo que todavía puede utilizarse con otros comandos `fsconfig()`. Esto significa que los usuarios pueden probar el soporte para parámetros del sistema de archivos en una base por parámetro, y ajustar los parámetros que desean establecer.

Los valores de error que se indican a continuación son el resultado de errores independientes tipo filesystem. Cada tipo de sistema de archivos puede tener sus propios errores especiales y su propio comportamiento especial.

`EACCES`

: No se puede buscar un componente de un camino proporcionado como parámetro de ruta. (Ver también `path_resolution(7)`.)

`EACCES`

: `FSCONFIG_CMD_CREATE` fue intentado para un sistema de archivos sólo lectura sin especificar el parámetro de indicador '`ro`'.

`EACCES`

: Un parámetro de dispositivo de bloque especificado se encuentra en un sistema de archivos montado con la opción `MS_NODEV`.

`EBADF`

: El descriptor de archivos dado por `fd` (o posiblemente por `aux`, dependiendo del comando) es inválido.

`EBUSY`

: El contexto del sistema de archivos asociado con `fd` está en el estado equivocado para el comando dado.

`EBUSY`

: La instancia del sistema de archivos no puede ser reconfigurada como sólo lectura con `FSCONFIG_CMD_RECONFIGURE` porque algunos programas todavía mantienen los archivos abiertos para la escritura.

`EBUSY`

: Se solicitó una nueva instancia de sistema de archivos con `FSCONFIG_CMD_CREATE_EXCL` pero ya existía una superbloque coincidente.

`EFAULT`

: Uno de los argumentos apunta a una ubicación fuera del espacio de dirección accesible del proceso invocante.

`EINVAL`

: `fd` no se refiere a un contexto de configuración de sistema de archivos o instancia de sistema de archivos.

`EINVAL`

: Uno de los valores de `key`, `value`, y/o `aux` fueron fijados a un valor no cero cuando `cmd` requirió que sean cero (o `NULL`).

`EINVAL`

: El parámetro llamado `key` no se puede configurar utilizando el tipo especificado con `cmd`.

`EINVAL`

: Uno de los parámetros de origen se refiere a una superbloque inválida.

`ELOOP`

: Demasiados enlaces encontrados durante la resolución de patítulo de un argumento de ruta.

`ENAMETOOLONG`

: Un argumento de ruta fue más largo que `PATH_MAX`.

`ENOENT`

: Un argumento de trayectoria tenía un componente inexistente.

`ENOENT`

: Un argumento de ruta es una cadena vacía, pero `cmd` no es `FSCONFIG_SET_PATH_EMPTY`.

`ENOMEM`

: El núcleo no pudo asignar suficiente memoria para completar la operación.

`ENOTBLK`

: El parámetro llamado por `key` debe ser un dispositivo de bloque, pero el valor del parámetro proporcionado no era un dispositivo de bloque.

`ENOTDIR`

: Un componente del prefijo de ruta de un argumento de ruta no era un directorio.

`EOPNOTSUPP`

: El comando dado por `cmd` no es válido.

`ENXIO`

: El mayor número de un parámetro de dispositivo de bloques está fuera de rango.

`EPERM`

: El comando dado por `cmd` fue `FSCONFIG_CMD_CREATE`, `FSCONFIG_CMD_CREATE_EXCL`, o `FSCONFIG_CMD_RECONFIGURE`, pero el proceso invocante no tiene la capacidad necesaria `CAP_SYS_ADMIN`.

## Estándares

Linux.

## Historia

Linux 5.2. glibc 2.36.

## Notas

### Parámetros genéricos del sistema de archivos

Cada controlador de sistema de archivos es responsable de analizar la mayoría de los parámetros especificados con `fsconfig()`, lo que significa que los sistemas de archivos individuales pueden tener comportamientos muy diferentes cuando se encuentran con los parámetros del mismo nombre. En general, no debe asumir que el comportamiento de `fsconfig()` al especificar un parámetro a un tipo de sistema de archivos se corresponda con el comportamiento del mismo parámetro con un tipo de sistema de archivos diferente.

Sin embargo, los siguientes parámetros genéricos se aplican a todos los sistemas de archivos y tienen un comportamiento unificado. Se establecen utilizando el comando `FSCONFIG_SET_`*** listado.

`ro` y `rw` (`FSCONFIG_SET_FLAG`)

: Configure si la instancia del sistema de archivos es sólo lectura.

`dirsync` (`FSCONFIG_SET_FLAG`)

: Haga cambios de directorio en este ejemplo de sistema de archivos sincronizados.

`sync` y `async` (`FSCONFIG_SET_FLAG`)

: Configure si escribe en este ejemplo del sistema de archivos se hará sincronizado (como si el indicador `O_SYNC` a `open(2)` se especificó para todos los archivos se abre en este caso del sistema de archivos).

`lazytime` y `nolazytime` (`FSCONFIG_SET_FLAG`)

: Configure si reducir las actualizaciones en disco de los tiempostamps inode en esta instancia del sistema de archivos (como se describe en la sección `MS_LAZYTIME` de `mount(2)`).

`mand` y `nomand` (`FSCONFIG_SET_FLAG`)

: Configure si la instancia del sistema de archivos debe permitir el bloqueo obligatorio. Desde Linux 5.15, el bloqueo obligatorio ha sido deprecado y establecer esta indicador es un no-op.

`source` (`FSCONFIG_SET_STRING`)

: Este parámetro es equivalente al parámetro `source` que se pasa a `mount(2)` para el mismo tipo de sistema de archivos, y es generalmente el nombre de ruta de un dispositivo de bloque que contiene el sistema de archivos. Este parámetro sólo puede ser fijado una vez por transacción contextual de configuración del sistema de archivos.

Además, cualquier parámetro de sistema de archivos asociado con Linux Security Modules (LSMs) también es genérico con respecto al sistema de archivos subyacente. Vea la documentación para el `LSM` que desea configurar para más detalles.

### Atributos de montaje y parámetros de sistema de archivos

Algunos parámetros del sistema de archivos (tradicionalmente asociados con opciones de estilo `mount(8)`) tienen un atributo de montaje de hermano con comportamiento superficialmente similar al de la cara de usuario.

Para una descripción de la distinción entre atributos de montaje y parámetros de sistema de archivos, vea la subsección "Atributos de montaje y parámetros de sistema de archivos" de `mount_setattr(2)`.

## Advertencias

### Tipos de parámetro del sistema de archivos

Como resultado de que cada controlador de sistema de archivos sea responsable de analizar la mayoría de los parámetros especificados con `fsconfig()`, algunos controladores de sistema de archivos pueden tener un comportamiento intuitivo con respecto a los comandos `FSCONFIG_SET_`*** se permite configurar un parámetro dado.

Para que los parámetros del sistema de archivos sean compatibles con `mount(2)`, deben ser parseables como cadenas; esto casi universalmente significa que `FSCONFIG_SET_STRING` también puede ser utilizado para configurarlos. Sin embargo, otros comandos `FSCONFIG_SET_`*** deben ser seleccionados por cada parser de parámetro del controlador de sistema de archivos.

Una de las instancias más visibles de esta inconsistencia es que muchos sistemas de archivos no admiten configurar parámetros de ruta con `FSCONFIG_SET_PATH` (a pesar del nombre), lo que puede llevar a errores un tanto confusos `EINVAL`. (Por ejemplo, el parámetro genérico `source`, que suele ser una ruta, sólo puede configurarse con `FSCONFIG_SET_STRING`.)

Al escribir programas que utilizan `fsconfig()` para configurar parámetros con comandos distintos de `FSCONFIG_SET_STRING`, los usuarios deben verificar que los comandos `FSCONFIG_SET_`*** utilizados para configurar cada parámetro son compatibles con el controlador correspondiente del sistema de archivos.

## Ejemplos

Para ilustrar los diferentes tipos de indicadores que se pueden configurar con `fsconfig()`, aquí se encuentran algunos ejemplos de algunos sistemas de archivos diferentes que se están creando:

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

Por lo general, especificar el mismo parámetro llamado por `key` varias veces con `fsconfig()` hace que el valor del parámetro sea reemplazado. Sin embargo, algunos sistemas de archivos pueden tener un comportamiento único:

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

Y aquí hay un ejemplo de cómo `fspick(2)` se puede utilizar con `fsconfig()` para reconfigurar los parámetros de una instancia extant filesystem apegado a `/proc`:

```
int fsfd = fspick(AT_FDCWD, "/proc", FSPICK_CLOEXEC);
fsconfig(fsfd, FSCONFIG_SET_STRING, "hidepid", "ptraceable", 0);
fsconfig(fsfd, FSCONFIG_SET_STRING, "subset", "pid", 0);
fsconfig(fsfd, FSCONFIG_CMD_RECONFIGURE, NULL, NULL, 0);
```

## Véase también

`fsmount(2)`, `fsopen(2)`, `fspick(2)`, `mount(2)`, `mount_setattr(2)`, `move_mount(2)`, `open_tree(2)`, `mount_namespaces(7)`

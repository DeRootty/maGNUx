# fspick(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/fspick.2) · [Fuentes](../fuentes-man-pages.md)

**Cotejo directo por el asistente el 19-12-2026.** Traducción automática inicial del 17-12-2026. [Informe del lote](auditoria-semantica/cotejo-directo-039.md). Quedan pendientes la revisión humana y la validación en Linux 6.18.66. Pueden persistir errores. Para decisiones de autorización o ABI debe consultarse el original.

Autoría: Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/fspick.2`; SHA-256 `47be8031d9c580b4e03020c6c38495c7259695390c0854142de4ee3bcaabfe35`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 10; segmentos con conservación literal por fragmentos: 1.

## Nombre

`fspick` - seleccionar un sistema de archivos para reconfigurarlo

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <fcntl.h>          /* Definition of AT_* constants */
#include <sys/mount.h>
```

```
int fspick(int dirfd, const char *path, unsigned int flags);
```

## Descripción

La llamada al sistema `fspick()` forma parte de las interfaces de montaje de Linux basadas en descriptores de fichero.

`fspick()` crea un contexto de configuración para la instancia existente del sistema de archivos asociada a la ruta que determinan `dirfd` y `path`. Pone el contexto en modo de reconfiguración, de forma similar a `mount(8)` con la opción `-o remount`, y devuelve un nuevo descriptor de fichero asociado al contexto. Para crear el contexto, el proceso invocante debe tener la capacidad `CAP_SYS_ADMIN`.

El descriptor obtenido permite especificar con `fsconfig(2)` los cambios deseados en los parámetros de esa instancia del sistema de archivos. Una vez configurados, pueden aplicarse llamando a `fsconfig(2)` con la orden `FSCONFIG_CMD_RECONFIGURE`. A diferencia de lo que sucede al usar `MS_REMOUNT` con `mount(2)`, `fspick()` inicializa el contexto con una copia de los parámetros vigentes del sistema de archivos. Por ello, las operaciones posteriores con `FSCONFIG_CMD_RECONFIGURE` solo actualizarán los parámetros modificados explícitamente mediante `fsconfig(2)`.

Al igual que las llamadas al sistema `*at()`, `fspick()` utiliza `dirfd` junto con `path` para determinar la ruta sobre la que opera.

- Si `path` es una ruta absoluta, se ignora `dirfd`.
- Si `path` es relativa y `dirfd` tiene el valor especial `AT_FDCWD`, la ruta se interpreta con respecto al directorio de trabajo actual del proceso invocante, como en `open(2)`.
- Si `path` es relativa y `dirfd` es un descriptor de fichero, la ruta se interpreta con respecto al directorio identificado por ese descriptor, en lugar de tomar como referencia el directorio de trabajo actual del invocante, como hace `open(2)` con las rutas relativas. En este caso, `dirfd` debe identificar un directorio abierto para lectura (`O_RDONLY`) o con el indicador `O_PATH`.
- Si `path` es una cadena vacía y `flags` contiene `FSPICK_EMPTY_PATH`, se opera directamente sobre el descriptor `dirfd`. En este caso puede identificar cualquier tipo de fichero, incluidos los directorios.

Véase en `openat(2)` por qué resulta útil el argumento `dirfd`.

`flags` permite controlar aspectos de la resolución de `path` y propiedades del descriptor devuelto. Su valor se obtiene combinando cero o más de las siguientes constantes mediante OR bit a bit.

- `FSPICK_CLOEXEC`. Activa en el nuevo descriptor el indicador de cierre al ejecutar un nuevo programa (`FD_CLOEXEC`). Véase la descripción de `O_CLOEXEC` en `open(2)` para conocer la utilidad de esta opción.
- `FSPICK_EMPTY_PATH`. Si `path` es una cadena vacía, se opera sobre el fichero identificado por `dirfd`, descriptor que puede haberse obtenido mediante `open(2)`, `fsmount(2)` u `open_tree(2)`. En este caso `dirfd` puede referirse a cualquier tipo de fichero, incluidos los directorios. Si `dirfd` es `AT_FDCWD`, `fspick()` opera sobre el directorio de trabajo actual del proceso invocante.
- `FSPICK_SYMLINK_NOFOLLOW`. Evita seguir enlaces simbólicos en el último componente de `path`. Si `path` designa un enlace simbólico, el contexto devuelto se referirá al sistema de archivos donde reside el propio enlace.
- `FSPICK_NO_AUTOMOUNT`. Evita montar automáticamente el último componente de `path` (*basename*) si es un directorio que actúa como punto de montaje automático. Así se puede reconfigurar el propio punto de montaje en lugar de la ubicación que se montaría. El indicador carece de efecto si ya se ha realizado un montaje sobre ese punto.

Como en los contextos creados con `fsopen(2)`, en cualquier momento se pueden obtener mensajes de texto llamando a `read(2)` sobre el descriptor que devuelve `fspick()`. Véase el apartado «Message retrieval interface» de `fsopen(2)` para conocer el formato de los mensajes.

## Valor de retorno

En caso de éxito se devuelve un nuevo descriptor de fichero. En caso de error se devuelve -1 y se establece `errno` para indicar el error.

## Errores

- `EACCES`. Se deniega el permiso de búsqueda en alguno de los directorios del prefijo de `path`. Véase también `path_resolution(7)`.
- `EBADF`. La ruta `path` es relativa y `dirfd` no es `AT_FDCWD` ni un descriptor de fichero válido.
- `EFAULT`. `path` es `NULL` o apunta fuera del espacio de direcciones accesible para el proceso invocante.
- `EINVAL`. Se especificó un indicador inválido en `flags`.
- `ELOOP`. Se encontraron demasiados enlaces simbólicos al resolver `path`.
- `EMFILE`. El proceso invocante tiene demasiados ficheros abiertos para crear más.
- `ENAMETOOLONG`. La longitud de `path` supera `PATH_MAX`.
- `ENFILE`. El sistema tiene demasiados ficheros abiertos para crear más.
- `ENOENT`. Algún componente de `path` no existe o es un enlace simbólico cuyo destino no existe.
- `ENOENT`. `path` es una cadena vacía y no se especificó `FSPICK_EMPTY_PATH` en `flags`.
- `ENOTDIR`. Algún componente del prefijo de `path` no es un directorio, o bien `path` es relativa y `dirfd` identifica un fichero que no es un directorio.
- `ENOMEM`. El núcleo no pudo asignar memoria suficiente para completar la operación.
- `EPERM`. El proceso invocante carece de la capacidad requerida `CAP_SYS_ADMIN`.

## Estándares

Linux.

## Historia

Linux 5.2. glibc 2.36.

## Ejemplos

El siguiente ejemplo activa el indicador de solo lectura en la instancia del sistema de archivos a la que hace referencia el objeto de montaje asociado a `/tmp`.

```
int fsfd = fspick(AT_FDCWD, "/tmp", FSPICK_CLOEXEC);
fsconfig(fsfd, FSCONFIG_SET_FLAG, "ro", NULL, 0);
fsconfig(fsfd, FSCONFIG_CMD_RECONFIGURE, NULL, NULL, 0);
```

El procedimiento anterior es aproximadamente equivalente a la siguiente operación de montaje utilizando `mount(2)`:

```
mount(NULL, "/tmp", NULL, MS_REMOUNT | MS_RDONLY, NULL);
```

En este ejemplo hay una diferencia importante. `mount(2)` desactivará todos los demás parámetros del sistema de archivos, como `MS_DIRSYNC` o `MS_SYNCHRONOUS`. `fsconfig(2)` solo modificará el parámetro `ro`.

## Véase también

`fsconfig(2)`, `fsmount(2)`, `fsopen(2)`, `mount(2)`, `mount_setattr(2)`, `move_mount(2)`, `open_tree(2)`, `mount_namespaces(7)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->

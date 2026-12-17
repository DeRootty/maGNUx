# fspick(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/fspick.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/fspick.2`; SHA-256 `47be8031d9c580b4e03020c6c38495c7259695390c0854142de4ee3bcaabfe35`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 10; segmentos con conservación literal por fragmentos: 1.

## Nombre

`fspick` - select filesystem for reconfiguration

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

La llamada al sistema `fspick()` forma parte de la suite de instalaciones de montaje basadas en archivos descriptores en Linux.

`fspick()` crea un nuevo contexto de configuración de sistema de archivos para la instancia extant filesystem asociada con la ruta descrita por `dirfd` y `path`, lo coloca en modo de reconfiguración (similar a `mount(8)` con el `-o remount` opción). Luego se devuelve un nuevo descriptor de archivos asociado al contexto de configuración del sistema de archivos. `CAP_SYS_ADMIN` capacidad para crear un nuevo contexto de configuración del sistema de archivos.

El descriptor de archivos resultante se puede utilizar con `fsconfig(2)` para especificar el conjunto deseado de cambios a los parámetros del sistema de archivos de la instancia del sistema de archivos. Una vez configurado el conjunto deseado de cambios, los cambios se pueden efectuar llamando a `fsconfig(2)` con el comando `FSCONFIG_CMD_RECONFIGURE`. En contraste con el comportamiento de `MS_REMOUNT` con `mount(2)`, `fspick()` instantiates el contexto de configuración del sistema de archivos con una copia de los parámetros extant por lo tanto, posteriores `FSCONFIG_CMD_RECONFIGURE` operaciones sólo actualizarán los parámetros del sistema de archivos explícitamente modificados con `fsconfig(2)`.

Como con "\a()" llamadas del sistema, `fspick()` utiliza eldirfd argumenten junto con el argumento path* para determinar el camino a seguir, de la siguiente manera:

•

: Si el nombre de ruta dado en `path` es absoluto, entonces `dirfd` es ignorado.

•

: Si el nombre de ruta dado en `path` es relativo y `dirfd` es el valor especial `AT_FDCWD`, entonces `path` se interpreta en relación al directorio de trabajo actual del proceso invocante (como `open(2)`).

•

: Si el nombre de ruta dado en `path` es relativo, entonces se interpreta en relación con el directorio a que se refiere el descriptor de ficheros `dirfd` (en vez de relativo al directorio de trabajo actual del proceso de convocatoria, como lo hace `open(2)` para un nombre de ruta relativo).En este caso, `dirfd` debe ser un directorio que fue abierto para la lectura (`O_RDONLY`) o utilizando el indicador `O_PATH`.

•

: Si `path` es una cadena vacía, y `flags` contiene `FSPICK_EMPTY_PATH`, entonces el descriptor de archivos `dirfd` se opera directamente. En este caso, `dirfd` puede referirse a cualquier tipo de archivo, no sólo un directorio.

Vea `openat(2)` para una explicación de por qué el argumento `dirfd` es útil.

`flags` se puede utilizar para controlar aspectos de cómo se resuelve `path` y propiedades del descriptor de archivos devueltos. Un valor para `flags` se construye mediante bitwise ORing cero o más de las siguientes constantes:

`FSPICK_CLOEXEC`

: Establece el indicador de acceso cercano a la página web (`FD_CLOEXEC`) en el nuevo descriptor de archivos. Vea la descripción de el indicador `O_CLOEXEC` en `open(2)` por razones de por qué puede ser útil.

`FSPICK_EMPTY_PATH`

: Si `path` es una cadena vacía, opere en el archivo a que se refiere `dirfd` (que puede haber sido obtenido de `open(2)`, `fsmount(2)`, o `open_tree(2)`). En este caso, `dirfd` puede referirse a cualquier tipo de archivo, no sólo a un directorio. Si `dirfd` es `AT_FDCWD`, `fspick()` operará en el directorio de trabajo actual del proceso invocante.

`FSPICK_SYMLINK_NOFOLLOW`

: No siga enlaces simbólicos en el componente terminal de `path`. Si `path` hace referencia a un enlace simbólico, el contexto de sistema de archivos devuelto hará referencia al sistema de archivos en el que reside el enlace simbólico.

`FSPICK_NO_AUTOMOUNT`

: No automonte el componente terminal ("basename") de `path` si es un directorio que es un punto de automount. Esto le permite reconfigurar un punto de automount, en lugar de la ubicación que se montaría. Esta indicador no tiene efecto si el punto de automount ya se ha montado encima.

Como con contextos de sistema de archivos creados con `fsopen(2)`, el descriptor de archivos devuelto por `fspick()` puede ser consultado para cadenas de mensajes en cualquier momento llamando a `read(2)` en el descriptor de archivos. (Vea la subsección "Message retrieval interface" en `fsopen(2)` para más detalles sobre el formato de mensaje.)

## Valor de retorno

En caso de éxito, se devuelve un nuevo descriptor de archivos. En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

## Errores

`EACCES`

: Se niega el permiso de búsqueda para uno de los directorios en el camino prefijo de `path`. (Ver también `path_resolution(7)`.)

`EBADF`

: `path` es relativa pero `dirfd` no es `AT_FDCWD` ni un descriptor de archivos válido.

`EFAULT`

: `path` es `NULL` o un puntero a una ubicación fuera del espacio de dirección accesible del proceso invocante.

`EINVAL`

: Bandera inválida especificada en `flags`.

`ELOOP`

: Demasiados enlaces simbólicos encontrados al resolver `path`.

`EMFILE`

: El proceso invocante tiene demasiados archivos abiertos para crear más.

`ENAMETOOLONG`

: `path` es más largo que `PATH_MAX`.

`ENFILE`

: El sistema tiene demasiados archivos abiertos para crear más.

`ENOENT`

: Un componente de `path` no existe, o es un enlace simbólico colgando.

`ENOENT`

: `path` es una cadena vacía, pero `FSPICK_EMPTY_PATH` no se especifica en `flags`.

`ENOTDIR`

: Un componente del prefijo de ruta de `path` no es un directorio; o `path` es relativo y `dirfd` es un descriptor de archivos que se refiere a un archivo que no sea un directorio.

`ENOMEM`

: El núcleo no pudo asignar suficiente memoria para completar la operación.

`EPERM`

: El proceso invocante no tiene la capacidad necesaria `CAP_SYS_ADMIN`.

## Estándares

Linux.

## Historia

Linux 5.2. glibc 2.36.

## Ejemplos

El siguiente ejemplo establece el indicador de sólo lectura en el caso del sistema de archivos referenciado por el objeto de montaje adjunto a `/tmp`.

```
int fsfd = fspick(AT_FDCWD, "/tmp", FSPICK_CLOEXEC);
fsconfig(fsfd, FSCONFIG_SET_FLAG, "ro", NULL, 0);
fsconfig(fsfd, FSCONFIG_CMD_RECONFIGURE, NULL, NULL, 0);
```

El procedimiento anterior es aproximadamente equivalente a la siguiente operación de montaje utilizando `mount(2)`:

```
mount(NULL, "/tmp", NULL, MS_REMOUNT | MS_RDONLY, NULL);
```

Con la notable caveat que en este ejemplo, `mount(2)` despejará todos los demás parámetros del sistema de archivos (como `MS_DIRSYNC` o `MS_SYNCHRONOUS`); `fsconfig(2)` sólo modificará el parámetro `ro`.

## Véase también

`fsconfig(2)`, `fsmount(2)`, `fsopen(2)`, `mount(2)`, `mount_setattr(2)`, `move_mount(2)`, `open_tree(2)`, `mount_namespaces(7)`

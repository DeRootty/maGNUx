# open(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/open.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 1992, Drew Eckhardt <drew@cs.colorado.edu>; Copyright 2006-2014, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/open.2`; SHA-256 `145a6f784af3c7dbeb92dd3905e8f2bd202a456d3d0207b8705e5d4a6c7d591e`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 12; segmentos con conservación literal por fragmentos: 15.

## Nombre

`open, openat, creat` - abrir y posiblemente crear un archivo

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <fcntl.h>
```

```
int open(const char *path, int flags, ...
           /* mode_t mode */ );
```

```
int creat(const char *path, mode_t mode);
```

```
int openat(int dirfd, const char *path, int flags, ...
           /* mode_t mode */ );
```

```
/* Documented separately, in 
openat2(2):
 */
int openat2(int dirfd, const char *path,
           const struct open_how *how, size_t size);
```

Requisitos para el análisis de imágenes para el macro (ver `feature_test_macros(7)`):

`openat()`:

```


    Since glibc 2.10:

        _POSIX_C_SOURCE >= 200809L

    Before glibc 2.10:

        _ATFILE_SOURCE
```

## Descripción

La llamada al sistema `open()` abre el archivo especificado por `path`. Si el archivo especificado no existe, puede opcionalmente (si `O_CREAT` se especifica en `flags`) ser creado por `open()`.

El valor de retorno de `open()` es un descriptor de archivos, un pequeño entero no negativo que es un índice a una entrada en la tabla de descriptores de archivos abiertos del proceso. El descriptor de archivos se utiliza en llamadas posteriores del sistema (`read(2)`, `write(2)`, `lseek(2)`, `fcntl(2)`, etc.) para referirse al archivo abierto. El descriptor de archivo devuelto por una llamada exitosa será el número más bajo

Por defecto, el nuevo descriptor de archivos se establece para permanecer abierto a través de `execve(2)` (es decir, el indicador descriptor de archivos `FD_CLOEXEC` descrita en `fcntl(2)` es inicialmente deshabilitada); el indicador `O_CLOEXEC`, descrita a continuación, se puede utilizar para cambiar este default. El desplazamiento del archivo se establece al comienzo del archivo (ver `lseek(2)`).

Una llamada a `open()` crea una nueva descripción de archivos abiertos, una entrada en la tabla de archivos abiertos a nivel de todo el sistema. La descripción de archivos abierta registra el desplazamiento del archivo y los indicadores de estado de archivo (ver abajo). Un descriptor de archivos es una referencia a una descripción de archivo abierta; esta referencia no se ve afectada si `path` es posteriormente eliminado o modificado para referirse a un archivo diferente. Para más detalles sobre descripciones de archivos abiertos, consulte `NOTES`.

El argumento `flags` debe incluir uno de los siguientes modos de acceso: `O_RDONLY`, `O_WRONLY`, o `O_RDWR`. Estas solicitudes abren el archivo solo lectura, escritura, o lectura/escritura, respectivamente.

Además, los indicadores de creación de archivos y los indicadores de estado de archivo pueden ser combinado mediante OR bit a bit en `flags`. Las indicadores de creación de archivos son `O_CLOEXEC`, `O_CREAT`, `O_DIRECTORY`, `O_EXCL`, `O_NOCTTY`, `O_NOFOLLOW`, `O_TMPFILE`, y `O_TRUNC`. Las indicadores de estado de archivo son todas los indicadores restantes enumeradas a continuación. La distinción entre estos dos grupos de indicadores es que los indicadores de creación de archivos afectan la semántica de la operación abierta en sí, mientras que los indicadores de estado de archivo afectan la semántica de las operaciones posteriores de I/O. Las indicadores de estado de archivo pueden ser recuperadas y (en algunos casos) modificadas; véase `fcntl(2)` para detalles.

La lista completa de indicadores de creación de archivos y indicadores de estado de archivo es la siguiente:

`O_APPEND`

: El archivo se abre en modo de apéndice. Antes de cada `write(2)`, el desplazamiento del archivo se coloca al final del archivo, como si con `lseek(2)`. La modificación del desplazamiento del archivo y la operación de escritura se realizan como un solo paso atómico.

: `O_APPEND` puede llevar a archivos dañados en `NFS` sistemas de archivos si más de un proceso anexa datos a un archivo a la vez. Esto es porque `NFS` no admite depender de un archivo, por lo que el núcleo cliente tiene que simularlo, que no se puede hacer sin una condición de carrera.

`O_ASYNC`

: Activar I/O con transmisión de señal: generar una señal (`SIGIO` por defecto, pero esto puede cambiarse a través `fcntl(2)`) cuando la entrada o salida se hace posible en este descriptor de archivo. Esta función está disponible sólo para terminales, pseudoterminales, sockets, y (desde Linux 2.6Pipas y FIFOs. `fcntl(2)` para más detalles. Vea también `BUGS`- Abajo.

`O_CLOEXEC` (desde Linux 2.6.23)

: Permite el indicador de cerca en el archivo descriptor. Especificar esta indicador permite un programa para evitar operaciones adicionales `fcntl(2)` `F_SETFD` para establecer el indicador `FD_CLOEXEC`.

: Tenga en cuenta que el uso de esta indicador es esencial en algunos programas multiteleados, ya que el uso de una operación `fcntl(2)` `F_SETFD` para establecer el indicador `FD_CLOEXEC` no basta para evitar las condiciones de carrera donde un hilo abre un descriptor de archivos e intenta establecer su indicador de cerca en el sistema usando `fcntl(2)` al mismo tiempo que otro hilo hace un `fork(2)` más `execve(2)`. Dependiendo del orden de ejecución, la carrera puede llevar al descriptor de archivos devuelto por `open()` siendo filtrado sin querer al programa ejecutado por el proceso infantil creado por `fork(2)`. (Este tipo de carrera es en principio posible para cualquier llamada al sistema que crea un descriptor de archivos cuya indicador de cerca en el sistema debería establecerse, y varias otras llamadas al sistema Linux proporcionan un equivalente de el indicador `O_CLOEXEC` para tratar este problema.

`O_CREAT`

: Si `path` no existe, cree que es un archivo regular.

: El propietario (identificación de usuario) del nuevo archivo se establece en el ID de usuario eficaz del proceso.

: La propiedad del grupo (identidad del grupo) del nuevo archivo se establece ya sea en el ID del grupo efectivo del proceso (System V semantics) o en el ID del grupo del directorio padre (`BSD` semantics). En Linux, el comportamiento depende de si el bit del modo set-group-ID se establece en el directorio padre: si ese bit está establecido, entonces se aplican `BSD` semántica; de lo contrario, semántica del sistema V se aplican. Para algunos sistemas de archivos, el comportamiento también depende de las opciones de montaje `bsdgroups` y `sysvgroups` descritas en `mount(8)`.

: El argumento `mode` especifica los bits de modo de archivo que se aplicarán cuando se crea un nuevo archivo. Si no se especifica `O_CREAT` ni `O_TMPFILE` en `flags`, entonces `mode` es ignorado (y por lo tanto se puede especificar como 0, o simplemente omitido).El argumento `mode` debe ser suministrado si `O_CREAT` o `O_TMPFILE` se especifica en `flags`; si no se suministra el archivo arbitrario, algunos modos se aplicarán

: El modo efectivo es modificado por `umask` del proceso de la manera habitual: en ausencia de un `ACL` predeterminado, el modo del archivo creado es (mode & ~umask).

: Tenga en cuenta que `mode` se aplica sólo a los futuros accesos del archivo recién creado; la llamada `open()` que crea un archivo de sólo lectura puede devolver un descriptor de archivos de lectura/escritura.

: Se proporcionan las siguientes constantes simbólicas para `mode`:

`S_IRWXU`

: 00700 usuario (propietario del fichero) ha leído, escribe y ejecuta permiso

`S_IRUSR`

: 00400 usuario ha leído el permiso

`S_IWUSR`

: 00200 usuario tiene permiso de escritura

`S_IXUSR`

: 00100 usuario ha ejecutado permiso

`S_IRWXG`

: 00070 grupo ha leído, escribe y ejecuta permiso

`S_IRGRP`

: 00040 grupo ha leído el permiso

`S_IWGRP`

: 00020 grupo tiene permiso de escritura

`S_IXGRP`

: 00010 grupo ha ejecutado permiso

`S_IRWXO`

: 00007 otros han leído, escriben y ejecutan permiso

`S_IROTH`

: 00004 otros han leído permiso

`S_IWOTH`

: 00002 otros tienen permiso de escribir

`S_IXOTH`

: 00001 otros tienen permiso de ejecución

: Según `POSIX`, el efecto cuando se establecen otros bits en `mode` no es especificado. En Linux, los siguientes bits también se honran en `mode`:

`S_ISUID`

: 0004000 set-user-ID bit

`S_ISGID`

: 0002000 set-group-ID bit (ver `inode(7)`).

`S_ISVTX`

: 0001000 sticky bit (ver `inode(7)`).

`O_DIRECT` (desde Linux 2.4.10)

: Trate de minimizar los efectos de caché del I/O a y desde este archivo. En general esto degradará el rendimiento, pero es útil en situaciones especiales, como cuando las aplicaciones hacen su propio caché. El archivo I/O se hace directamente a/desde los buffers de espacio-usuario. La indicador `O_DIRECT` por sí sola hace un esfuerzo para transferir datos sincronicamente, pero no da las garantías de el indicador `O_SYNC` que los datos y metadatos necesarios son transferidos. Para garantizar la I/O sincronizada, `O_SYNC` debe ser utilizado además de `O_DIRECT`. Véase `NOTES` para más discusión.

: Una interfaz semánticamente similar (pero deprecatada) para dispositivos bloque se describe en `raw(8)`.

`O_DIRECTORY`

: Si `path` no es un directorio, haga que `open()` falle. Esta indicador fue agregada en Linux 2.1.126, para evitar problemas de denegación de servicio si `opendir(3)` es llamada a un `FIFO` o dispositivo de cinta.

`O_DSYNC`

: Las operaciones de escritura en el archivo se completarán de acuerdo con los requisitos de terminación de integridad I/O `data` sincronizada.

: Para cuando `write(2)` (y similar) retorno, los datos de salida se han transferido al hardware subyacente, junto con cualquier metadato de archivo que se requiera para recuperar esos datos (es decir, como cada uno de ellos `write(2)` fue seguido por una llamada a `fdatasync(2)`). Véase `VERSIONS`.

`O_EXCL`

: Asegúrese de que esta llamada crea el archivo: si esta indicador se especifica en conjunto con `O_CREAT`, y `path` ya existe, entonces `open()` falla con el error `EEXIST`.

: Cuando se especifican estas dos indicadores, no se siguen enlaces simbólicos: si `path` es un enlace simbólico, entonces `open()` falla independientemente de dónde puntos de enlace simbólicos.

: En general, el comportamiento de `O_EXCL` no está definido si se utiliza sin `O_CREAT`. Hay una excepción: en Linux 2.6 y más tarde, `O_EXCL` se puede utilizar sin `O_CREAT` si `path` se refiere a un dispositivo de bloque. Si el dispositivo de bloque está en uso por el sistema (por ejemplo, montado), `open()` falla con el error `EBUSY`.

: En `NFS`, `O_EXCL` solo se soporta cuando se utiliza NFSv3 o más tarde en kernel 2.6 o más tarde. En `NFS` entornos donde no se proporciona soporte `O_EXCL`, programas que dependen de él para realizar tareas de bloqueo contendrán una condición de carrera. Programas portátiles que quieren realizar bloqueo de archivos atómicos usando un fichero de bloqueo, y necesitan evitar la dependencia en `NFS` soporte para `O_EXCL`, pueden crear un archivo único en el mismo sistema de archivos (por ejemplo, incorporando el nombre de host y `PID`), y utilizar `link(2)` para hacer un enlace al fichero de bloqueo. Si `link(2)` devuelve 0, la bloqueo es exitosa. De lo contrario, utilice `stat(2)` en el archivo único para comprobar si su cuenta de enlace ha aumentado a 2, en cuyo caso la bloqueo también es exitosa.

`O_LARGEFILE`

: (`LFS`) Permitir archivos cuyos tamaños no pueden ser representados en un `off_t` (pero puede ser representado en un `off64_t`Para ser abierto. `_LARGEFILE64_SOURCE` macro debe definirse (antes de incluir cualquier fichero de cabecera) para obtener esta definición. `_FILE_OFFSET_BITS` macro de prueba de características a 64 (Más que usar `O_LARGEFILE`) es el método preferido de acceder a archivos grandes en 32- sistemas de bits (véase `feature_test_macros(7)`).

`O_NOATIME` (desde Linux 2.6.8)

: No actualice el archivo la última vez de acceso (`st_atime` en el inode) cuando el archivo es `read(2)`.

: Esta indicador sólo puede ser empleada si una de las siguientes condiciones es verdadera:

•

: El efectivo `UID` del proceso coincide con el propietario `UID` del archivo.

•

: El proceso invocante tiene la capacidad `CAP_FOWNER` en su espacio de nombres de usuario y el propietario `UID` del archivo tiene una asignación en el espacio de nombres.

: Esta indicador está destinada a usarse mediante programas de indexación o respaldo, donde su uso puede reducir significativamente la cantidad de actividad de disco. Esta indicador puede no ser eficaz en todos los sistemas de archivos. Un ejemplo es `NFS`, donde el servidor mantiene el tiempo de acceso.

`O_NOCTTY`

: Si `path` se refiere a un dispositivo terminal —ver `tty(4)`— no se convertirá en el terminal controlador del proceso, incluso si el proceso no tiene uno.

`O_NOFOLLOW`

: Si el componente de seguimiento (es decir, nombre de base) de `path` es un enlace simbólico, entonces el abierto falla, con el error `ELOOP`. Se seguirá el enlace simbólico en componentes anteriores del nombre de ruta. (Nota que el error `ELOOP` que puede ocurrir en este caso es indistinguible desde el caso en que falla una apertura porque hay demasiados enlaces simbólicos encontrados al resolver componentes en el camino prefix.)

: Esta indicador es una extensión FreeBSD, que se agregó en Linux 2.1.126, y posteriormente se ha estandarizado en `POSIX.1`-2008.

: Vea también `O_PATH` abajo.

`O_NONBLOCK` o `O_NDELAY`

: Cuando sea posible, el archivo se abre en modo de bloqueo. Ni la `open()` ni ninguna operación posterior de I/O en el descriptor de archivo que se devuelve hará que el proceso invocante espere.

: Tenga en cuenta que el ajuste de esta indicador no tiene efecto en la operación de `poll(2)`, `select(2)`, `epoll(7)`, y similar, ya que esas interfaces simplemente informan al callador sobre si un descriptor de archivos está "listo", lo que significa que una operación I/O realizada en el descriptor de archivos con el indicador `O_NONBLOCK` `clear` no bloquearía.

: Tenga en cuenta que esta indicador no tiene efecto para archivos regulares y dispositivos de bloqueo; es decir, las operaciones I/O bloquearán (de forma rápida) cuando se requiere actividad del dispositivo, independientemente de si `O_NONBLOCK` está establecido. Puesto que `O_NONBLOCK` semantics podría eventualmente ser implementado, las aplicaciones no deben depender de bloquear el comportamiento cuando se especifique esta indicador para archivos regulares y dispositivos de bloqueo.

: Para el manejo de FIFOs (nombre de tuberías), consulte también `fifo(7)`. Para una discusión del efecto de `O_NONBLOCK` en conjunto con bloqueos de archivos obligatorios y con arrendamientos de archivos, consulte `fcntl(2)`.

`O_PATH` (desde Linux 2.6.39)

: Obtenga un descriptor de archivos que puede utilizarse para dos fines: indicar una ubicación en el árbol del sistema de archivos y realizar operaciones que actúen puramente a nivel descriptor de archivos. El archivo en sí no se abre, y otras operaciones de archivos (por ejemplo, `read(2)`, `write(2)`, `fchmod(2)`, `fchown(2)`, `fgetxattr(2)`, `ioctl(2)`, `mmap(2)`) fallan con el error `EBADF`.

: Las siguientes operaciones se pueden realizar en el descriptor de archivos resultante:

•

: `close(2)`.

•

: `fchdir(2)`, si el descriptor de archivos se refiere a un directorio (desde Linux 3.5).

•

: `fstat(2)` (desde Linux 3.6).

•

: `fstatfs(2)` (desde Linux 3.12).

•

: Duplicando el descriptor de archivo (`dup(2)`, `fcntl(2)` `F_DUPFD`, etc.).

•

: Cómo llegar y establecer indicadores descriptoras de archivos (`fcntl(2)` `F_GETFD` y `F_SETFD`).

•

: Recuperar indicadores de estado de archivo abierto utilizando la operación `fcntl(2)` `F_GETFL`: los indicadores devueltas incluirán el bit `O_PATH`.

•

: Pasando el descriptor de archivos como el argumento `dirfd` de `openat()` y las otras llamadas al sistema "*`at()`". Esto incluye `linkat(2)` con `AT_EMPTY_PATH` (o via procfs utilizando `AT_SYMLINK_FOLLOW`) incluso si el archivo no es un directorio.

•

: Pasando el descriptor de archivos a otro proceso a través de un dominio `UNIX` socket (ver `SCM_RIGHTS` en `unix(7)`).

: Cuando `O_PATH` se especifica en `flags`, se ignoran bits de indicador distintos a `O_CLOEXEC`, `O_DIRECTORY` y `O_NOFOLLOW`.

: Abrir un archivo o directorio con el indicador `O_PATH` no requiere permisos en el objeto mismo (pero requiere el permiso de ejecución en los directorios en el prefijo de ruta).Dependiendo de la operación posterior, se puede realizar un cheque para permisos de archivo adecuados (por ejemplo, `fchdir(2)` requiere permiso de ejecución en el directorio referido por su argumento descriptor de archivo). Por el contrario, obtener una referencia a un objeto del sistema de archivos abriendo con el indicador `O_RDONLY` requiere que el destinatario tenga permiso de lectura sobre el objeto, incluso cuando la operación posterior (por ejemplo, `fchdir(2)`, `fstat(2)`) no requiere permiso de lectura sobre el objeto.

: Si `path` es un enlace simbólico y también se especifica el indicador `O_NOFOLLOW`, la llamada devuelve un descriptor de archivos refiriéndose al enlace simbólico. Este descriptor de archivos se puede utilizar como el argumento `dirfd` en llamadas a `fchownat(2)`, `fstatat(2)`, `linkat(2)`, y `readlinkat(2)` con un nombre de ruta vacío para que las llamadas funcionen en el enlace simbólico.

: Si `path` se refiere a un punto de automontaje que aún no se ha activado, por lo que ningún otro sistema de archivos se monta en él, entonces la llamada devuelve un descriptor de archivos refiriéndose al directorio de automount sin activar un montaje. `fstatfs(2)` entonces se puede utilizar para determinar si es, de hecho, un punto de automount sin procesar (`.f_type == AUTOFS_SUPER_MAGIC`).

: Un uso de `O_PATH` para archivos regulares es proporcionar el equivalente de `POSIX.1`'s `O_EXEC` funcionalidad. Esto nos permite abrir un archivo para el cual hemos ejecutado permiso pero no leemos permiso, y luego ejecutar ese archivo, con pasos como los siguientes:

```
char buf[PATH_MAX];
fd = open("some_prog", O_PATH);
snprintf(buf, PATH_MAX, "/proc/self/fd/%d", fd);
execl(buf, "some_prog", (char *) NULL);
    
```

: Un descriptor de archivos `O_PATH` también puede ser aprobado como el argumento de `fexecve(3)`.

`O_SYNC`

: Las operaciones de escritura en el archivo se completarán según los requisitos de terminación de integridad sincronizada I/O `file` (en contraste con la terminación de integridad sincronizada I/O `data` proporcionada por `O_DSYNC`.)

: Para cuando `write(2)` (o similar) los retornos, los datos de salida y los metadatos de archivos asociados se han transferido al hardware subyacente (es decir, como cada uno de ellos `write(2)` fue seguido por una llamada a `fsync(2)`). Véase `VERSIONS`.

`O_TMPFILE` (desde Linux 3.11)

: Crear un archivo regular sin nombre. El argumento `path` especifica un directorio; un inodo sin nombre será creado en el sistema de archivos de ese directorio. Cualquier cosa escrita al archivo resultante se perderá cuando el último descriptor de archivo esté cerrado, a menos que el archivo se le dé un nombre.

: `O_TMPFILE` debe especificarse con uno de `O_RDWR` o `O_WRONLY` y, opcionalmente, `O_EXCL`. Si `O_EXCL` no se especifica, entonces `linkat(2)` puede ser utilizado para vincular el archivo temporal al sistema de archivos, haciéndolo permanente, utilizando código como el siguiente:

```
char path[PATH_MAX];
fd = open("/path/to/dir", O_TMPFILE | O_RDWR,

                        S_IRUSR | S_IWUSR);
/* File I/O on 'fd'...  */
linkat(fd, "", AT_FDCWD, "/path/for/file", AT_EMPTY_PATH);
/* If the caller doesn't have the CAP_DAC_READ_SEARCH

   capability (needed to use AT_EMPTY_PATH with linkat(2)),

   and there is a proc(5) filesystem mounted, then the

   linkat(2) call above can be replaced with:
snprintf(path, PATH_MAX,  "/proc/self/fd/%d", fd);
linkat(AT_FDCWD, path, AT_FDCWD, "/path/for/file",

                        AT_SYMLINK_FOLLOW);
*/
    
```

: En este caso, el argumento `open()` `mode` determina el modo de permiso de archivo, como con `O_CREAT`.

: Especificar `O_EXCL` en conjunto con `O_TMPFILE` impide que un archivo temporal se vincule al sistema de archivos de la manera anterior. (Nota que el significado de `O_EXCL` en este caso es diferente del significado de `O_EXCL` de otro modo.)

: Hay dos casos de uso principal para `O_TMPFILE`:

•

: Mejora de la funcionalidad `tmpfile(3)`: creación sin carrera de archivos temporales que (1) se eliminan automáticamente cuando se cierran; (2) nunca se puede llegar a través de cualquier nombre de ruta; (3) no están sujetos a ataques de enlace; y (4) no requieren que el callador desvise nombres únicos.

•

: Crear un archivo que sea inicialmente invisible, que luego se pobla con datos y se ajusta para tener atributos apropiados del sistema de archivos (`fchown(2)`, `fchmod(2)`, `fsetxattr(2)`, etc.) antes de estar atómicomente conectado al sistema de archivos en un estado completamente formado (utilizando `linkat(2)` como se describe anteriormente).

: `O_TMPFILE` requiere el apoyo del sistema de archivos subyacente; sólo un subconjunto de sistemas de archivos Linux proporcionan ese soporte. En la implementación inicial, el soporte se proporcionó en el ext2, ext3, ext4, `UDF`, Minix y los sistemas de archivos tmpfs. Posteriormente se ha añadido el soporte para otros sistemas de archivos de la siguiente manera: `XFS` (Linux 3.15); Btrfs (Linux 3.16); `F2FS` (Linux 3.16); y ubifs (Linux 4.9)

`O_TRUNC`

: Si el archivo ya existe y es un archivo regular y el modo de acceso permite escribir (es decir, es `O_RDWR` o `O_WRONLY`) se truncará a la longitud 0. Si el archivo es un archivo `FIFO` o terminal del dispositivo, se ignora el indicador `O_TRUNC`. De lo contrario, el efecto de `O_TRUNC` no es especificado.

### `creat()`

Una llamada a `creat()` es equivalente a llamar a `open()` con `flags` igual a `O_CREAT|O_WRONLY|O_TRUNC`.

### `openat()`

La llamada al sistema `openat()` funciona exactamente de la misma manera que `open()`, excepto por las diferencias descritas aquí.

El argumento `dirfd` se utiliza en conjunto con el argumento `path` como sigue:

•

: Si el nombre de ruta dado en `path` es absoluto, entonces `dirfd` es ignorado.

•

: Si el nombre de ruta dado en `path` es relativo y `dirfd` es el valor especial `AT_FDCWD`, entonces `path` se interpreta en relación al directorio de trabajo actual del proceso invocante (como `open()`).

•

: Si el nombre de ruta dado en `path` es relativo, entonces se interpreta en relación con el directorio a que se refiere el descriptor de ficheros `dirfd` (en vez de relativo al directorio de trabajo actual del proceso de convocatoria, como lo hace `open()` para un nombre de ruta relativo).En este caso, `dirfd` debe ser un directorio que fue abierto para la lectura (`O_RDONLY`) o utilizando el indicador `O_PATH`.

Si el nombre de ruta dado en `path` es relativo, y `dirfd` no es un descriptor de archivos válido, un error (`EBADF`) resultados. (Especificar un número descriptor de archivos inválido en `dirfd` puede ser utilizado como un medio para asegurar que `path` es absoluto.)

### `openat2(2)`

La llamada al sistema `openat2(2)` es una extensión de `openat()`, y proporciona un superconjunto de las características de `openat()`. Se documenta por separado, en `openat2(2)`.

## Valor de retorno

En caso de éxito, `open()`, `openat()`, y `creat()` devuelve el nuevo descriptor de archivos (un entero no negativo). En caso de error, -1 es devuelto y `errno` se establece para indicar el error.

## Errores

`open()`, `openat()`, y `creat()` pueden fallar con los siguientes errores:

`EACCES`

: No se permite el acceso solicitado al archivo, o se deniega el permiso de búsqueda para uno de los directorios en el prefijo de ruta de `path`, o el archivo aún no existía y no se permite el acceso a la lista de padres. (Ver también `path_resolution(7)`.)

`EACCES`

: Donde se especifica `O_CREAT`, se habilita el `protected_fifos` o `protected_regular` sysctl, el archivo ya existe y es un `FIFO` o archivo regular, el propietario del fichero no es ni el usuario actual ni el propietario del directorio conteniendo, y el directorio contiene tanto mundial- o grupo-escrito como pegajoso. Para más detalles, consulte las descripciones de `/proc/sys/fs/protected_fifos` y `/proc/sys/fs/protected_regular` en `proc_sys_fs(5)`.

`EBADF`

: (`openat()`) `path` es relativa pero `dirfd` no es `AT_FDCWD` ni un descriptor de archivos válido.

`EBUSY`

: `O_EXCL` fue especificado en `flags` y `path` se refiere a un dispositivo de bloque que está en uso por el sistema (por ejemplo, se monta).

`EDQUOT`

: Cuando se especifica `O_CREAT`, el archivo no existe, y se ha agotado la cuota del usuario de bloques de disco o inodes en el sistema de archivos.

`EEXIST`

: `path` ya existe y `O_CREAT` y `O_EXCL` fueron utilizados.

`EFAULT`

: `path` puntos fuera de su espacio de dirección accesible.

`EFBIG`

: Vea `EOVERFLOW`.

`EINTR`

: Mientras que bloqueado esperando para completar una apertura de un dispositivo lento (por ejemplo, a `FIFO`; ver `fifo(7)`), la llamada fue interrumpida por un manipulador de señal; ver `signal(7)`.

`EINVAL`

: El sistema de archivos no admite el indicador `O_DIRECT`. Ver `NOTES` para más información.

`EINVAL`

: Valor inválido en `flags`.

`EINVAL`

: `O_TMPFILE` fue especificado en `flags`, pero no `O_WRONLY` ni `O_RDWR` fue especificado.

`EINVAL`

: `O_CREAT` y `O_DIRECTORY` fueron ambos especificados en los indicadores, y la versión del kernel de Linux es 6.4 o posterior. (Los núcleos de la alicadeza eran inconsistentes en esta área, y `POSIX` no especifica el comportamiento.)

`EINVAL`

: `O_CREAT` fue especificado en `flags` y el componente final ("basename") de la nueva ficha `path` es inválido (por ejemplo, contiene caracteres no permitidos por el sistema de archivos subyacente).

`EINVAL`

: El componente final ("basename") de `path` es inválido (por ejemplo, contiene caracteres no permitidos por el sistema de archivos subyacente).

`EISDIR`

: `path` se refiere a un directorio y el acceso solicitado a la escritura (es decir, `O_WRONLY` o `O_RDWR` está establecido).

`EISDIR`

: `path` se refiere a un directorio existente, `O_TMPFILE` y uno de `O_WRONLY` o `O_RDWR` fueron especificados en `flags`, pero esta versión del kernel no proporciona la funcionalidad `O_TMPFILE`.

`ELOOP`

: Se encontraron demasiados enlaces simbólicos para resolver `path`.

`ELOOP`

: `path` era un enlace simbólico, y `flags` especificado `O_NOFOLLOW` pero no `O_PATH`.

`EMFILE`

: Se ha alcanzado el límite de procesamiento por número de descriptores de archivos abiertos (véase la descripción de `RLIMIT_NOFILE` en `getrlimit(2)`).

`ENAMETOOLONG`

: `path` era demasiado largo.

`ENFILE`

: Se ha alcanzado el límite de todo el sistema en el número total de archivos abiertos.

`ENODEV`

: `path` se refiere a un archivo especial del dispositivo y no existe el dispositivo correspondiente. (Esto es un error del kernel de Linux; en esta situación `ENXIO` debe ser devuelto.)

`ENOENT`

: `O_CREAT` no está establecido y el archivo no existe.

`ENOENT`

: Un componente de directorio en `path` no existe o es un enlace simbólico colgando.

`ENOENT`

: `path` se refiere a un directorio inexistente, `O_TMPFILE` y uno de `O_WRONLY` o `O_RDWR` fueron especificados en `flags`, pero esta versión del kernel no proporciona la funcionalidad `O_TMPFILE`.

`ENOMEM`

: El archivo llamado es un `FIFO`, pero la memoria para el buffer `FIFO` no se puede asignar porque se ha alcanzado el límite duro de usuario en la asignación de memoria para tuberías y el callador no es privilegiado; véase `pipe(7)`.

`ENOMEM`

: La memoria del núcleo insuficiente estaba disponible.

`ENOSPC`

: `path` fue a ser creado pero el dispositivo que contiene `path` no tiene espacio para el nuevo archivo.

`ENOTDIR`

: Un componente utilizado como directorio en `path` no es, de hecho, un directorio, o `O_DIRECTORY` fue especificado y `path` no era un directorio.

`ENOTDIR`

: (`openat()`) `path` es un nombre relativo y `dirfd` es un descriptor de archivos que se refiere a un archivo distinto de un directorio.

`ENXIO`

: `O_NONBLOCK` Silencio `O_WRONLY` está establecido, el archivo llamado es a `FIFO`, y ningún proceso tiene la `FIFO` abierta para la lectura.

`ENXIO`

: El archivo es un archivo especial de dispositivo y no existe ningún dispositivo correspondiente.

`ENXIO`

: El archivo es un `UNIX` dominio socket.

`EOPNOTSUPP`

: El sistema de archivos que contiene `path` no admite `O_TMPFILE`.

`EOVERFLOW`

: `path` se refiere a un archivo regular que es demasiado grande para ser abierto.El escenario habitual aquí es que una aplicación compilada en una plataforma 32-bit sin `-D_FILE_OFFSET_BITS=64` trató de abrir un archivo cuyo tamaño supera `(1<<31)-1` bytes; vea también `O_LARGEFILE` arriba. Este es el error especificado por `POSIX.1`; antes Linux 2.6.24, Linux dio el error `EFBIG` para este caso.

`EPERM`

: Se especificó el indicador `O_NOATIME`, pero el ID de usuario eficaz del callador no coincidió con el propietario del archivo y el callador no fue privilegiado.

`EPERM`

: La operación fue prevenida por un sello de archivo; véase `fcntl(2)`.

`EROFS`

: `path` se refiere a un archivo en un sistema de archivos sólo lectura y se solicitó acceso a escritura.

`ETXTBSY`

: `path` se refiere a una imagen ejecutable que actualmente se está ejecutando y se solicitó acceso a la escritura.

`ETXTBSY`

: `path` se refiere a un archivo que actualmente se utiliza como archivo de intercambio, y se especificó el indicador `O_TRUNC`.

`ETXTBSY`

: `path` se refiere a un archivo que actualmente está siendo leído por el núcleo (por ejemplo, para la carga de módulos/firmware), y se solicitó acceso a escritura.

`EWOULDBLOCK`

: Se especificó el indicador `O_NONBLOCK` y se celebró un contrato de arrendamiento incompatible en el archivo (véase `fcntl(2)`).

## Versiones

El efecto (no definido) de `O_RDONLY | O_TRUNC` varía entre implementaciones. En muchos sistemas el archivo es realmente truncado.

### I/O sincronizado

La opción `POSIX.1`-2008 "synchronized I/O" especifica diferentes variantes de I/O sincronizado, y especifica los indicadores `open()` `O_SYNC`, `O_DSYNC` y `O_RSYNC` para controlar el comportamiento. Independientemente de si una implementación apoya esta opción, debe al menos apoyar el uso de `O_SYNC` para archivos regulares.

Linux implementa `O_SYNC` y `O_DSYNC`, pero no `O_RSYNC`. Algo incorrecto, glibc define `O_RSYNC` para tener el mismo valor que `O_SYNC`. (`O_RSYNC` se define en el fichero encabezado Linux `<asm/fcntl.h>` en HP PA-`RISC`, pero no se utiliza.)

`O_SYNC` proporciona una terminación sincronizada de integridad I/O `file`, lo que significa que las operaciones de escritura cambiarán los datos y todos los metadatos asociados al hardware subyacente. `O_DSYNC` proporciona una integridad sincronizada I/O `data`, es decir, las operaciones de escritura se desplazarán los datos al hardware subyacente, pero sólo se eliminarán las actualizaciones de metadatos que se requieren para permitir una operación posterior lectura para completar con éxito.

Para entender la diferencia entre los dos tipos de terminación, considere dos piezas de metadatos de archivo: el archivo última modificación timestamp (`st_mtime`) y la longitud del archivo. Todas las operaciones de escritura actualizarán el último tiempo de modificación del archivo, pero sólo escribe que añadir datos al final del archivo cambiará la longitud del archivo. El último tempo de modificación no es necesario para asegurar que una lectura completa con éxito, pero la longitud del archivo es. Así, `O_DSYNC` sólo garantizaría la descarga de actualizaciones a los metadatos de longitud de archivo (donde como `O_SYNC` también siempre se eliminarían los últimos metadatos de tempestad de modificación).

Antes de Linux 2.6.33, Linux implementó solamente el indicador `O_SYNC` para `open()`. Sin embargo, cuando se especificó esa indicador, la mayoría de los sistemas de archivos realmente proporcionaron el equivalente de terminación de integridad sincronizada I/O `data` (es decir, `O_SYNC` se implementó como el equivalente de `O_DSYNC`).

Desde Linux 2.6.33, se proporciona el soporte `O_SYNC` adecuado. Sin embargo, para asegurar la compatibilidad binaria atrasada, `O_DSYNC` se definió con el mismo valor que el histórico `O_SYNC`, y `O_SYNC` se definió como un nuevo valor de indicador (dos bits) que incluye el valor de el indicador `O_DSYNC`. Esto asegura que las aplicaciones compiladas contra nuevos encabezados obtengan al menos `O_DSYNC` semántica antes de Linux 2.6.33.

### Diferencias de biblioteca/canal C

Desde glibc 2.26, la función glibc wrapper para `open()` emplea la llamada al sistema `openat()`, en lugar de la llamada al sistema `open()` del kernel. Para ciertas arquitecturas, esto también es cierto antes de glibc 2.26.

### `POSIX`

`POSIX.1`-2024 especifica `O_CLOFORK`, pero Linux no lo soporta.

## Estándares

`open()`

`creat()`

`openat()`

: `POSIX.1`-2024.

`openat2(2)`

: Linux.

`O_DIRECT`

`O_NOATIME`

`O_PATH`

`O_TMPFILE`

: Linux.

## Historia

`open()`

`creat()`

: SVr4, 4.3BSD, `POSIX.1`-2001.

`openat()`

: `POSIX.1`-2008. Linux 2.6.16, glibc 2.4.

`O_CLOEXEC`

`O_DIRECTORY`

`O_NOFOLLOW`

: `POSIX.1`-2008.

## Notas

Bajo Linux, el indicador `O_NONBLOCK` se utiliza a veces en casos en los que se quiere abrir pero no necesariamente tiene la intención de leer o escribir. Por ejemplo, esto puede ser usado para abrir un dispositivo con el fin de conseguir un descriptor de archivos para uso con `ioctl(2)`.

Tenga en cuenta que `open()` puede abrir archivos especiales de dispositivo, pero `creat()` no puede crearlos; use `mknod(2)` en su lugar.

Si el archivo es creado recientemente, su `st_atime`, `st_ctime`, `st_mtime` campos (respectivamente, tiempo de último acceso, tiempo de cambio de estado y tiempo de última modificación; véase `stat(2)`) están fijados a la hora actual, y también son el `st_ctime` y `st_mtime` campos del directorio padre. De lo contrario, si el archivo es modificado debido a `O_TRUNC` indicador, su `st_ctime` y `st_mtime` los campos están fijados a la hora actual.

Los archivos en los `/proc/`pid`/fd` directorio mostrar los descriptores de archivo abierto del proceso con el `PID` `pid`. Los archivos en los `/proc/`pid`/fdinfo` directorio mostrar aún más información sobre estos descriptores de archivos. `proc(5)` para más detalles de ambos directorios.

El fichero encabezado Linux `<asm/fcntl.h>` no define `O_ASYNC`; el sinónimo (`BSD`-derived) `FASYNC` se define en su lugar.

### Descripción del archivo abierto

El término descripción de archivos abiertos es el utilizado por `POSIX` para referirse a las entradas en la tabla de archivos abiertos a todo el sistema. En otros contextos, este objeto también se llama "objeto de archivo abierto", una "manija de archivo", una "introducción de tabla de archivos abiertos", o —en la parlance del kernel-developer—un archivo struct.

Cuando un descriptor de archivos se duplica (utilizando `dup(2)` o similar), el duplicado se refiere a la misma descripción de archivos abiertos como el descriptor de archivo original, y los dos descriptores de archivos por consiguiente comparten los indicadores de compensación de archivos y estado de archivo. Tal compartir también puede ocurrir entre procesos: un proceso de niño creado a través de `fork(2)` hereda duplicados de los descriptores de archivos de su padre, y esos duplicados se refieren a las mismas descripciones de archivo abiertos.

Cada `open()` de un archivo crea una nueva descripción de archivo abierto; por lo tanto, puede haber múltiples descripciones de archivos abiertas correspondientes a un inodo de archivo.

En Linux, se puede utilizar la operación `kcmp(2)` `KCMP_FILE` para probar si dos descriptores de archivos (en el mismo proceso o en dos procesos diferentes) se refieren a la misma descripción de archivos abiertos.

### `NFS`

Hay muchas infelicidades en el protocolo subyacente `NFS`, afectando entre otros `O_SYNC` y `O_NDELAY`.

En `NFS` filesystems con `UID` mapping habilitado, `open()` puede devolver un descriptor de archivos pero, por ejemplo, `read(2)` solicitudes se niegan con `EACCES`. Esto es porque el cliente realiza `open()` comprobando los permisos, pero `UID` asignación es realizada por el servidor cuando lee y escribe solicitudes.

### FIFOs

Abrir el final de lectura o escritura de una `FIFO` bloques hasta que el otro extremo también se abra (por otro proceso o hilo). Ver `fifo(7)` para más detalles.

### Modo de acceso a archivos

A diferencia de los otros valores que pueden ser especificados en `flags`, los valores del modo de acceso `O_RDONLY`, `O_WRONLY`, y `O_RDWR` no especifican bits individuales. Más bien, definen el orden bajo dos bits de `flags`, y se definen respectivamente como 0, 1, y 2. En otras palabras, la combinación `O_RDONLY | O_WRONLY` es un error lógico, y ciertamente no tiene el mismo significado que `O_RDWR`.

Linux se reserva el modo de acceso especial y no estándar 3 (binario 11) en `flags` para significar: consultar para leer y escribir permiso en el archivo y devolver un descriptor de archivos que no se puede utilizar para leer o escribir. Este modo de acceso no estándar es utilizado por algunos controladores Linux para devolver un descriptor de archivos que se utilizará sólo para operaciones `ioctl(2)` específicas para dispositivos.

### Rationale para `openat()` y otros directorios descriptor APIs

`openat()` y las otras funciones de sistema de llamadas y biblioteca que toman un argumento descriptor de fichero directorio (es decir, `execveat(2)`, `faccessat(2)`, `fanotify_mark(2)`, `fchmodat(2)`, `fchownat(2)`, `fspick(2)`, `fstatat(2)`, `futimesat(2)`, `linkat(2)`, `mkdirat(2)`, `mknodat(2)`, `mount_setattr(2)`, `move_mount(2)`, `name_to_handle_at(2)`, `open_tree(2)`, `openat2(2)`, `readlinkat(2)`, `renameat(2)`, `renameat2(2)`, `statx(2)`, `symlinkat(2)`, `unlinkat(2)`, `utimensat(2)`, `mkfifoat(3)`, y `scandirat(3)`) dirijan dos problemas con las interfaces anteriores que los precedieron. Aquí, la explicación es en términos de la llamada `openat()`, pero la racionalidad es análoga para las otras interfaces.

Primero, `openat()` permite una aplicación para evitar condiciones de carrera que podrían ocurrir al utilizar `open()` para abrir archivos en directorios distintos al actual directorio de trabajo. Estas condiciones de carrera resultan del hecho de que algún componente del directorio prefijo dado a `open()` podría ser cambiado en paralelo con la llamada a `open()`. Supongamos, por ejemplo, que deseamos crear el archivo `dir1/dir2/xxx.dep` si el archivo `dir1/dir2/xxx` existe. El problema es que entre el control de existencias y el paso de creación de archivos, `dir1` o `dir2` (que puede ser enlaces simbólicos) se puede modificar para apuntar a una ubicación diferente. Tales razas pueden ser evitadas mediante la apertura de un descriptor de archivos para el directorio de destino, y luego especificar ese descriptor de archivos como el `dirfd` argumentación de (en inglés) `fstatat(2)` y `openat()`. El uso del `dirfd` archivo descriptor también tiene otros beneficios:

•

: el descriptor de archivos es una referencia estable al directorio, incluso si el directorio es renombrado; y

•

: el descriptor de archivos abierto impide que el sistema de archivos subyacente sea desmontado, al igual que cuando un proceso tiene un directorio de trabajo actual en un sistema de archivos.

En segundo lugar, `openat()` permite la implementación de un "director de trabajo actual", a través de descriptor de ficheros mantenido por la aplicación. (Esta funcionalidad también puede ser obtenida mediante trucos basados en el uso de `/proc/self/fd/`dirfd, pero menos eficiente.)

El argumento `dirfd` para estas APIs se puede obtener utilizando `open()` o `openat()` para abrir un directorio (con `O_RDONLY` o el indicador `O_PATH`). Alternativamente, un descriptor de archivos puede obtenerse aplicando `dirfd(3)` a un stream de directorio creado utilizando `opendir(3)`.

Cuando estas API reciben un argumento `dirfd` de `AT_FDCWD` o el nombre de ruta especificado es absoluto, entonces manejan su argumento de patname de la misma manera que las API convencionales correspondientes. Sin embargo, en este caso, varias de las API tienen un argumento `flags` que proporciona acceso a la funcionalidad que no está disponible con las API convencionales correspondientes.

### `O_DIRECT`

El `O_DIRECT` La indicador puede imponer restricciones de alineación a la longitud y dirección de los búferes de espacio de usuario y el desplazamiento del archivo de I/Os. En Linux las restricciones de alineación varían según el sistema de archivos y la versión del kernel y puede estar ausente por completo. `O_DIRECT` Los OI también varían; pueden fallar con `EINVAL` o volver a la O.I.

Desde Linux 6.1, `O_DIRECT` se pueden consultar restricciones de soporte y alineación para un archivo utilizando `statx(2)`, utilizando el indicador `STATX_DIOALIGN`. Soporte para `STATX_DIOALIGN` varía según sistema de ficheros; véase `statx(2)`.

Algunos sistemas de archivos proporcionan sus propias interfaces para buscar restricciones de alineación `O_DIRECT`, por ejemplo la operación `XFS_IOC_DIOINFO` en `xfsctl(3)`. `STATX_DIOALIGN` debe ser utilizado en lugar de cuando esté disponible.

Si no hay ninguna de las anteriores disponibles, entonces las restricciones directas de soporte y alineación de I/O sólo pueden ser asumidas de características conocidas del sistema de archivos, el archivo individual, el dispositivo de almacenamiento subyacente y la versión del kernel. 2.4, la mayoría de los sistemas de archivos basados en dispositivos de bloque requieren que el desplazamiento del archivo y la dirección de longitud y memoria de todos los segmentos I/O sean múltiples del tamaño del bloque del sistema de archivos (típicamente 4096 bytes). En Linux 2.6.0, esto se relajó al tamaño lógico del bloque del dispositivo de bloque (típicamente 512 bytes). El tamaño lógico del bloque del dispositivo de bloques se puede determinar utilizando la operación `ioctl(2)` `BLKSSZGET` o desde la concha utilizando el comando:

```
blockdev --getss
```

`O_DIRECT` I/Os nunca debe ejecutarse simultáneamente con la llamada al sistema `fork(2)`, si el amortiguador de memoria es un mapeo privado (es decir, cualquier asignación creada con el indicador `mmap(2)``MAP_PRIVATE`; esto incluye la memoria asignada en el montón y los buffers asignados estaticamente). Cualquier tal I/Os, ya sea enviado a través de una interfaz de I/O asincrónica o desde otro hilo en el proceso, debe ser completado antes `fork(2)` El incumplimiento puede dar lugar a la corrupción de datos y a un comportamiento indefinido en los procesos padres e hijos. Esta restricción no se aplica cuando el amortiguador de memoria para el proceso de los padres y los niños. `O_DIRECT` I/Os fue creado usando `shmat(2)` o `mmap(2)` con el `MAP_SHARED` indicador. Tampoco se aplica esta restricción cuando se ha aconsejado el búfer de memoria como `MADV_DONTFORK` con `madvise(2)`, asegurando que no esté disponible para el niño después de `fork(2)`.

La indicador `O_DIRECT` fue introducida en `SGI` `IRIX`, donde tiene restricciones de alineación similares a las de Linux 2.4. `IRIX` también tiene una llamada `fcntl(2)` para pedir alineaciones apropiadas, y tamaños. FreeBSD 4.x introdujo un indicador del mismo nombre, pero sin restricciones de alineación.

`O_DIRECT` soporte se agregó en Linux 2.4.10. Los kernels de Linux más antiguos simplemente ignoran esta indicador. Algunos sistemas de archivos pueden no implementar el indicador, en cuyo caso `open()` falla con el error `EINVAL` si se utiliza.

Las aplicaciones deben evitar mezclar `O_DIRECT` y normal I/O al mismo archivo, y especialmente para superar regiones byte en el mismo archivo. Incluso cuando el sistema de archivos maneja correctamente los problemas de coherencia en esta situación, la entrada I/O global es probable que sea más lenta que usar el modo solo. Asimismo, las aplicaciones deben evitar mezclar `mmap(2)` de archivos con I/O directo a los mismos archivos.

El comportamiento de `O_DIRECT` con `NFS` Los núcleos más antiguos o los núcleos configurados de ciertas maneras, pueden no soportar esta combinación. `NFS` protocolo no soporta pasar el indicador al servidor, por lo que `O_DIRECT` I/O pasara el caché de página sólo en el cliente; el servidor puede todavía cache el I/O. El cliente pide al servidor que haga el I/O sincrónico para preservar la semántica sincronizada de `O_DIRECT`. Algunos servidores se realizarán mal bajo estas circunstancias, especialmente si el tamaño I/O es pequeño. Algunos servidores también pueden configurarse para mentir a los clientes sobre el I/O habiendo alcanzado un almacenamiento estable; esto evitará la penalización de rendimiento en algún riesgo a la integridad de datos en caso de fallo de potencia del servidor. El cliente Linux `NFS` no coloca restricciones de alineación en `O_DIRECT` I/O.

En resumen, `O_DIRECT` es una herramienta potencialmente potente que debe ser utilizada con precaución. Se recomienda que las aplicaciones traten el uso de `O_DIRECT` como una opción de rendimiento que se deshabilita por defecto.

## Fallos

Actualmente, no es posible habilitar el I/O impulsado por señal especificando `O_ASYNC` al llamar a `open()`; utilizar `fcntl(2)` para habilitar esta indicador.

Se debe comprobar por dos códigos de error diferentes, `EISDIR` y `ENOENT`, cuando se trata de determinar si el núcleo admite la funcionalidad `O_TMPFILE`.

## Véase también

`chmod(2)`, `chown(2)`, `close(2)`, `dup(2)`, `fcntl(2)`, `link(2)`, `lseek(2)`, `mknod(2)`, `mmap(2)`, `mount(2)`, `open_by_handle_at(2)`, `openat2(2)`, `read(2)`, `socket(2)`, `stat(2)`, `umask(2)`, `unlink(2)`, `write(2)`, `fopen(3)`, `acl(5)`, `fifo(7)`, `inode(7)`, `path_resolution(7)`, `symlink(7)`

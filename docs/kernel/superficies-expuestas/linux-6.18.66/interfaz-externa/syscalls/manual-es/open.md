# open(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/open.2) · [Fuentes](../fuentes-man-pages.md)

**Cotejo directo por el asistente el 21-12-2026.** Traducción automática inicial del 17-12-2026. [Informe del lote](auditoria-semantica/cotejo-directo-074.md). Quedan pendientes la revisión humana y la validación en Linux 6.18.66. Para decisiones de autorización o ABI deben consultarse el original y la interfaz del núcleo.

Autoría: Copyright 1992, Drew Eckhardt <drew@cs.colorado.edu>; Copyright 2006-2014, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/open.2`; SHA-256 `145a6f784af3c7dbeb92dd3905e8f2bd202a456d3d0207b8705e5d4a6c7d591e`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 12; segmentos con conservación literal por fragmentos: 15.

## Nombre

`open`, `openat`, `creat` — abrir un archivo y, si procede, crearlo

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

Macros de selección de características que requiere glibc para `openat()` (véase `feature_test_macros(7)`).

```


    Since glibc 2.10:

        _POSIX_C_SOURCE >= 200809L

    Before glibc 2.10:

        _ATFILE_SOURCE
```

## Descripción

La llamada al sistema `open()` abre el archivo cuya ruta se indica en `path`. Si el archivo no existe, `open()` puede crearlo si se especifica `O_CREAT` en `flags`.

`open()` devuelve un *descriptor de archivo*, un entero pequeño y no negativo que sirve de índice en la tabla de descriptores de archivo abiertos del proceso. Las llamadas al sistema posteriores, como `read(2)`, `write(2)`, `lseek(2)` y `fcntl(2)`, utilizan el descriptor para referirse al archivo abierto. Si la llamada tiene éxito, devuelve el descriptor de menor número que el proceso no tenga abierto en ese momento.

Por omisión, el nuevo descriptor permanece abierto al ejecutar `execve(2)`. El indicador de descriptor `FD_CLOEXEC`, descrito en `fcntl(2)`, está inicialmente desactivado. El indicador `O_CLOEXEC` descrito más adelante permite cambiar este comportamiento. El desplazamiento inicial corresponde al comienzo del archivo (véase `lseek(2)`).

Cada llamada a `open()` crea una nueva *descripción de archivo abierto*, es decir, una entrada en la tabla de archivos abiertos del sistema. En ella se registran el desplazamiento y los indicadores de estado del archivo (véase más adelante). El descriptor de archivo es una referencia a esa descripción. La referencia se mantiene aunque después se elimine `path` o se modifique para que designe otro archivo. Véanse más detalles en **Notas**.

El argumento `flags` debe incluir un modo de acceso. `O_RDONLY` solicita abrir el archivo solo para lectura, `O_WRONLY` solo para escritura y `O_RDWR` para lectura y escritura.

Además, en `flags` pueden combinarse mediante una operación OR bit a bit cero o más indicadores de creación y de estado del archivo.

- Los indicadores de creación afectan a la propia apertura. Son `O_CLOEXEC`, `O_CREAT`, `O_DIRECTORY`, `O_EXCL`, `O_NOCTTY`, `O_NOFOLLOW`, `O_TMPFILE` y `O_TRUNC`.
- Los demás indicadores de la lista siguiente son indicadores de estado. Afectan a las operaciones de entrada y salida (E/S) posteriores. Pueden consultarse y, en algunos casos, modificarse. Véase `fcntl(2)`.

A continuación se detallan todos los indicadores de creación y de estado del archivo.

**`O_APPEND`**

Abre el archivo para añadir datos al final. Antes de cada `write(2)` se sitúa el desplazamiento al final del archivo, como si se llamara a `lseek(2)`. El ajuste del desplazamiento y la escritura constituyen una única operación atómica.

En sistemas de archivos NFS, si varios procesos añaden datos a la vez al mismo archivo, `O_APPEND` puede provocar la corrupción del archivo. Como NFS no admite la operación de añadir datos al final, el núcleo del cliente debe simularla y no puede hacerlo sin que exista una condición de carrera.

**`O_ASYNC`**

Activa la E/S dirigida por señales. Cuando se hace posible una operación de entrada o de salida en este descriptor, se genera una señal. Por omisión es `SIGIO`, aunque puede cambiarse mediante `fcntl(2)`. Esta función solo está disponible para terminales, pseudoterminales, sockets y, desde Linux 2.6, tuberías y FIFO. Véanse `fcntl(2)` y el apartado **Fallos**.

**`O_CLOEXEC` (desde Linux 2.6.23)**

Activa el cierre del nuevo descriptor al ejecutar otro programa. Evita tener que efectuar una operación adicional `F_SETFD` con `fcntl(2)` para activar `FD_CLOEXEC`.

En algunos programas multihilo es imprescindible usar este indicador. Si un hilo abre un descriptor e intenta activar después `FD_CLOEXEC` mediante una operación `F_SETFD` de `fcntl(2)` mientras otro hilo llama a `fork(2)` y luego a `execve(2)`, la operación separada no basta para evitar una condición de carrera. Según el orden de ejecución, el programa que ejecute el proceso hijo creado por `fork(2)` podría recibir involuntariamente el descriptor devuelto por `open()`. En principio, esta carrera puede producirse con cualquier llamada al sistema que cree un descriptor cuyo cierre al ejecutar otro programa deba activarse. Varias llamadas de Linux ofrecen un indicador equivalente a `O_CLOEXEC` para resolver el problema.

**`O_CREAT`**

Si `path` no existe, lo crea como archivo ordinario.

El identificador del usuario propietario del nuevo archivo se establece en el UID efectivo del proceso.

El grupo propietario del nuevo archivo puede ser el grupo efectivo del proceso (semántica de System V) o el grupo del directorio padre (semántica de BSD). En Linux, si el directorio padre tiene activado el bit de modo *set-group-ID*, se aplica la semántica de BSD. En caso contrario, se aplica la de System V. En algunos sistemas de archivos también influyen las opciones de montaje `bsdgroups` y `sysvgroups` descritas en `mount(8)`.

El argumento `mode` especifica los bits de modo que se aplican al crear un archivo. Si `flags` no contiene `O_CREAT` ni `O_TMPFILE`, se ignora `mode`, que puede valer 0 u omitirse. Si se especifica `O_CREAT` u `O_TMPFILE`, **es obligatorio proporcionar `mode`**. Si se omite, se utilizarán como modo del archivo unos bytes arbitrarios de la pila.

La máscara `umask` del proceso modifica el modo efectivo de la forma habitual. Si no hay una lista de control de acceso (ACL) predeterminada, el modo del archivo creado es `(mode & ~umask)`.

`mode` solo se aplica a los accesos futuros al archivo recién creado. La llamada a `open()` que crea un archivo de solo lectura puede devolver un descriptor que permita tanto leer como escribir.

Para `mode` se proporcionan las siguientes constantes simbólicas. Los valores son octales.

| Permisos | Usuario propietario | Grupo | Otros |
|---|---|---|---|
| Lectura, escritura y ejecución | `S_IRWXU` (`00700`) | `S_IRWXG` (`00070`) | `S_IRWXO` (`00007`) |
| Lectura | `S_IRUSR` (`00400`) | `S_IRGRP` (`00040`) | `S_IROTH` (`00004`) |
| Escritura | `S_IWUSR` (`00200`) | `S_IWGRP` (`00020`) | `S_IWOTH` (`00002`) |
| Ejecución | `S_IXUSR` (`00100`) | `S_IXGRP` (`00010`) | `S_IXOTH` (`00001`) |

POSIX no especifica qué efecto tiene activar otros bits en `mode`. Linux también tiene en cuenta los siguientes.

| Constante | Valor octal | Significado |
|---|---|---|
| `S_ISUID` | `0004000` | Bit *set-user-ID*. |
| `S_ISGID` | `0002000` | Bit *set-group-ID* (véase `inode(7)`). |
| `S_ISVTX` | `0001000` | Bit de permanencia (*sticky bit*, véase `inode(7)`). |

**`O_DIRECT` (desde Linux 2.4.10)**

Intenta minimizar los efectos de la caché en la E/S de este archivo. Por lo general empeora el rendimiento, pero resulta útil en casos concretos, como el de las aplicaciones que gestionan su propia caché. Los datos se transfieren directamente entre el archivo y los búferes del espacio de usuario. Por sí solo, `O_DIRECT` intenta realizar la transferencia de forma síncrona, pero no ofrece las garantías de `O_SYNC` sobre la transferencia de los datos y los metadatos necesarios. Para garantizar la E/S síncrona hay que combinar `O_SYNC` con `O_DIRECT`. Véase **Notas**.

En `raw(8)` se describe una interfaz de semántica similar para dispositivos de bloques, cuyo uso ya se desaconseja.

**`O_DIRECTORY`**

Hace que `open()` falle si `path` no designa un directorio. Se añadió en Linux 2.1.126 para evitar problemas de denegación de servicio al llamar a `opendir(3)` sobre una FIFO o un dispositivo de cinta.

**`O_DSYNC`**

Las escrituras en el archivo se completan según los requisitos de la E/S sincronizada para la integridad de los datos.

Cuando `write(2)` u otra operación similar devuelve el control, ya se han transferido al hardware los datos de salida y los metadatos del archivo necesarios para recuperarlos. Equivale a llamar a `fdatasync(2)` después de cada `write(2)`. Véase **Versiones**.

**`O_EXCL`**

Garantiza que sea esta llamada la que cree el archivo. Si se combina con `O_CREAT` y `path` ya existe, `open()` falla con `EEXIST`.

Con estos dos indicadores no se sigue el enlace simbólico final. Si `path` es un enlace simbólico, `open()` falla sea cual sea el destino del enlace.

Por lo general, el comportamiento de `O_EXCL` sin `O_CREAT` no está definido. Hay una excepción. Desde Linux 2.6 se puede utilizar `O_EXCL` sin `O_CREAT` si `path` designa un dispositivo de bloques. Si el sistema ya utiliza el dispositivo, por ejemplo, porque está montado, `open()` falla con `EBUSY`.

En NFS, `O_EXCL` solo se admite con NFSv3 o posterior y un núcleo 2.6 o posterior. En entornos NFS sin compatibilidad con `O_EXCL`, los programas que dependen de este indicador para establecer bloqueos presentan una condición de carrera.

Un programa portable que necesite establecer un bloqueo atómico mediante un archivo de bloqueo sin depender de que NFS admita `O_EXCL` puede crear en el mismo sistema de archivos un archivo de nombre único, por ejemplo, incorporando el nombre del equipo y el PID. Después puede utilizar `link(2)` para crear un enlace a ese archivo con el nombre del archivo de bloqueo. Si `link(2)` devuelve 0, se ha adquirido el bloqueo. En otro caso, se comprueba mediante `stat(2)` si el número de enlaces del archivo de nombre único ha aumentado a 2. De ser así, también se ha adquirido el bloqueo.

**`O_LARGEFILE`**

En el contexto de la compatibilidad con archivos grandes (LFS), permite abrir archivos cuyo tamaño no se puede representar con `off_t`, pero sí con `off64_t`. Para disponer de esta definición hay que definir la macro `_LARGEFILE64_SOURCE` antes de incluir cualquier cabecera. En sistemas de 32 bits, para acceder a archivos grandes se recomienda definir la macro de selección de características `_FILE_OFFSET_BITS` con el valor 64 en vez de utilizar `O_LARGEFILE` (véase `feature_test_macros(7)`).

**`O_NOATIME` (desde Linux 2.6.8)**

Evita que al leer el archivo mediante `read(2)` se actualice la hora del último acceso (`st_atime` en el inodo).

Solo se puede utilizar si se cumple al menos una de estas condiciones.

- El UID efectivo del proceso coincide con el UID del propietario del archivo.
- El proceso llamante tiene la capacidad `CAP_FOWNER` en su espacio de nombres de usuario y el UID del propietario del archivo tiene una correspondencia en ese espacio.

Está pensado para programas de indexación y copias de seguridad, en los que puede reducir considerablemente la actividad de disco. Puede carecer de efecto en algunos sistemas de archivos, como NFS, donde el servidor mantiene la hora de acceso.

**`O_NOCTTY`**

Si `path` designa un dispositivo terminal (véase `tty(4)`), este no se convertirá en el terminal de control del proceso, aunque el proceso carezca de uno.

**`O_NOFOLLOW`**

Si el último componente de `path` (el nombre base) es un enlace simbólico, la apertura falla con `ELOOP`. Se siguen los enlaces simbólicos de los componentes anteriores. El error `ELOOP` de este caso es indistinguible del que se produce al encontrar demasiados enlaces simbólicos durante la resolución de los componentes del prefijo de la ruta.

Es una extensión de FreeBSD que se incorporó a Linux 2.1.126 y después se normalizó en POSIX.1-2008. Véase también `O_PATH` más adelante.

**`O_NONBLOCK` u `O_NDELAY`**

Siempre que sea posible, abre el archivo en modo no bloqueante. Ni `open()` ni las operaciones de E/S posteriores sobre el descriptor devuelto harán esperar al proceso llamante.

Este indicador no afecta al funcionamiento de `poll(2)`, `select(2)`, `epoll(7)` ni de interfaces similares. Estas solo informan de si un descriptor está «listo», es decir, de si una operación de E/S sobre el descriptor con `O_NONBLOCK` **desactivado** se efectuaría sin bloquearse.

En archivos ordinarios y dispositivos de bloques, el indicador carece de efecto. Cuando se requiera actividad del dispositivo, las operaciones de E/S se bloquearán brevemente, esté o no activado `O_NONBLOCK`. Como en el futuro podría implementarse la semántica de `O_NONBLOCK` para estos archivos y dispositivos, las aplicaciones que lo especifiquen no deberían depender de que las operaciones se bloqueen.

Para las FIFO (tuberías con nombre), véase también `fifo(7)`. Sobre el efecto de `O_NONBLOCK` en combinación con bloqueos obligatorios y con arrendamientos de archivos, véase `fcntl(2)`.

**`O_PATH` (desde Linux 2.6.39)**

Obtiene un descriptor que permite señalar una ubicación en el árbol del sistema de archivos y realizar operaciones que actúan exclusivamente sobre el descriptor. El archivo en sí no se abre. Otras operaciones sobre el archivo, como `read(2)`, `write(2)`, `fchmod(2)`, `fchown(2)`, `fgetxattr(2)`, `ioctl(2)` y `mmap(2)`, fallan con `EBADF`.

El descriptor obtenido admite las siguientes operaciones.

- Cerrarlo con `close(2)`.
- Utilizar `fchdir(2)` si se refiere a un directorio (desde Linux 3.5).
- Utilizar `fstat(2)` (desde Linux 3.6).
- Utilizar `fstatfs(2)` (desde Linux 3.12).
- Duplicarlo con `dup(2)`, la operación `F_DUPFD` de `fcntl(2)` u otras equivalentes.
- Consultar y modificar sus indicadores de descriptor con `F_GETFD` y `F_SETFD` de `fcntl(2)`.
- Consultar los indicadores de estado del archivo abierto con `F_GETFL` de `fcntl(2)`. El resultado incluye el bit `O_PATH`.
- Pasarlo como argumento `dirfd` a `openat()` y a las demás llamadas al sistema de la familia `*at()`. Esto incluye `linkat(2)` con `AT_EMPTY_PATH` (o a través de procfs con `AT_SYMLINK_FOLLOW`), incluso si el archivo no es un directorio.
- Enviarlo a otro proceso mediante un socket de dominio UNIX (véase `SCM_RIGHTS` en `unix(7)`).

Cuando `flags` incluye `O_PATH`, de los demás indicadores solo se tienen en cuenta `O_CLOEXEC`, `O_DIRECTORY` y `O_NOFOLLOW`.

Abrir un archivo o directorio con `O_PATH` no requiere permisos sobre el propio objeto, aunque sí permiso de ejecución en los directorios del prefijo de la ruta. Según la operación posterior, se pueden comprobar los permisos pertinentes. Por ejemplo, `fchdir(2)` requiere permiso de ejecución sobre el directorio al que se refiere el descriptor recibido. En cambio, obtener una referencia a un objeto abriéndolo con `O_RDONLY` exige tener permiso de lectura sobre él, aun cuando la operación posterior, como `fchdir(2)` o `fstat(2)`, no lo requiera.

Si `path` es un enlace simbólico y se especifica también `O_NOFOLLOW`, la llamada devuelve un descriptor del propio enlace. Pasarlo como `dirfd` a `fchownat(2)`, `fstatat(2)`, `linkat(2)` o `readlinkat(2)` junto con una ruta vacía permite que estas llamadas actúen sobre el enlace simbólico.

Si `path` designa un punto de automontaje aún sin activar, sobre el que por tanto no hay montado otro sistema de archivos, la llamada devuelve un descriptor del directorio de automontaje sin provocar el montaje. Después puede utilizarse `fstatfs(2)` para determinar si se trata efectivamente de un punto de automontaje sin activar (`.f_type == AUTOFS_SUPER_MAGIC`).

Un uso de `O_PATH` en archivos ordinarios es proporcionar el equivalente de `O_EXEC` de POSIX.1. Permite abrir un archivo sobre el que se tiene permiso de ejecución pero no de lectura y ejecutarlo después con una secuencia como esta.

```
char buf[PATH_MAX];
fd = open("some_prog", O_PATH);
snprintf(buf, PATH_MAX, "/proc/self/fd/%d", fd);
execl(buf, "some_prog", (char *) NULL);
    
```

También puede pasarse un descriptor `O_PATH` como argumento a `fexecve(3)`.

**`O_SYNC`**

Las escrituras se completan según los requisitos de la E/S sincronizada para la integridad del *archivo*. `O_DSYNC` proporciona la garantía correspondiente a la integridad de los *datos*.

Cuando `write(2)` u otra operación similar devuelve el control, ya se han transferido al hardware los datos de salida y los metadatos asociados del archivo. Equivale a llamar a `fsync(2)` después de cada `write(2)`. Véase **Versiones**.

**`O_TMPFILE` (desde Linux 3.11)**

Crea un archivo ordinario temporal sin nombre. El argumento `path` especifica un directorio. En el sistema de archivos de ese directorio se crea un inodo sin nombre. Todo lo escrito en el archivo se pierde al cerrar el último descriptor, salvo que se le dé un nombre al archivo.

`O_TMPFILE` debe combinarse con `O_RDWR` u `O_WRONLY` y, opcionalmente, con `O_EXCL`. Si se omite `O_EXCL`, se puede hacer permanente el archivo temporal enlazándolo al sistema de archivos con `linkat(2)` mediante código como el siguiente.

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

En este caso, el argumento `mode` de `open()` determina los permisos del archivo, igual que con `O_CREAT`.

Combinar `O_EXCL` con `O_TMPFILE` impide enlazar el archivo temporal al sistema de archivos del modo indicado. En esta combinación, `O_EXCL` tiene un significado diferente del habitual.

Hay dos usos principales de `O_TMPFILE`.

1. Mejorar la funcionalidad de `tmpfile(3)`. Permite crear sin condiciones de carrera archivos temporales que se eliminan automáticamente al cerrarse, que nunca son accesibles por un nombre de ruta, que no están expuestos a ataques mediante enlaces simbólicos y que no obligan al llamante a idear nombres únicos.
2. Crear un archivo inicialmente invisible, escribir en él los datos y ajustar sus atributos mediante `fchown(2)`, `fchmod(2)`, `fsetxattr(2)` u otras operaciones. Una vez completo, se enlaza al sistema de archivos de forma atómica con `linkat(2)`, como se ha descrito antes.

`O_TMPFILE` requiere que el sistema de archivos subyacente lo admita. Solo algunos sistemas de archivos de Linux lo hacen. En la implementación inicial eran ext2, ext3, ext4, UDF, Minix y tmpfs. Después se añadieron XFS (Linux 3.15), Btrfs y F2FS (Linux 3.16) y ubifs (Linux 4.9).

**`O_TRUNC`**

Si el archivo ya existe, es ordinario y el modo de acceso permite escribir (`O_RDWR` u `O_WRONLY`), se trunca a una longitud de 0. Si es una FIFO o un archivo de dispositivo terminal, se ignora `O_TRUNC`. En los demás casos su efecto no está especificado.

### `creat()`

Llamar a `creat()` equivale a llamar a `open()` con `flags` igual a `O_CREAT|O_WRONLY|O_TRUNC`.

### `openat()`

La llamada al sistema `openat()` funciona exactamente igual que `open()`, salvo por las diferencias descritas aquí. El uso de `dirfd` depende de `path`.

- Si `path` es una ruta absoluta, se ignora `dirfd`.
- Si `path` es relativa y `dirfd` tiene el valor especial `AT_FDCWD`, se interpreta la ruta respecto del directorio de trabajo actual del proceso llamante, igual que en `open()`.
- En los demás casos de ruta relativa, se toma como base el directorio al que se refiere el descriptor `dirfd` en lugar del directorio de trabajo actual que utilizaría `open()`. El directorio debe haberse abierto para lectura (`O_RDONLY`) o con `O_PATH`.

Si `path` es relativa y `dirfd` es un descriptor no válido, se produce el error `EBADF`. Pasar en `dirfd` un número de descriptor no válido permite exigir que `path` sea absoluta.

### `openat2(2)`

La llamada al sistema `openat2(2)` amplía `openat()` y ofrece todas sus funciones y otras adicionales. Se documenta por separado en `openat2(2)`.

## Valor de retorno

En caso de éxito, `open()`, `openat()` y `creat()` devuelven el nuevo descriptor de archivo, un entero no negativo. En caso de error, devuelven `-1` y establecen `errno` para indicar la causa.

## Errores

`open()`, `openat()` y `creat()` pueden fallar con los siguientes errores.

| Error | Causa |
|---|---|
| `EACCES` | Se deniega el acceso solicitado al archivo o el permiso de búsqueda en alguno de los directorios del prefijo de `path`. También ocurre si el archivo aún no existe y se deniega el permiso de escritura en el directorio padre. Véase `path_resolution(7)`. |
| `EACCES` | Se especificó `O_CREAT` y está activado el parámetro sysctl `protected_fifos` o `protected_regular`. El archivo ya existe y es una FIFO o un archivo ordinario. Su propietario no es el usuario actual ni el propietario del directorio que lo contiene. Ese directorio permite escribir a todo el mundo o al grupo y tiene activado el bit de permanencia. Véanse `/proc/sys/fs/protected_fifos` y `/proc/sys/fs/protected_regular` en `proc_sys_fs(5)`. |
| `EBADF` | En `openat()`, `path` es relativa y `dirfd` no es `AT_FDCWD` ni un descriptor válido. |
| `EBUSY` | `flags` incluye `O_EXCL` y `path` designa un dispositivo de bloques que el sistema ya utiliza, por ejemplo, porque está montado. |
| `EDQUOT` | Se especificó `O_CREAT`, el archivo no existe y el usuario ha agotado su cuota de bloques de disco o de inodos en el sistema de archivos. |
| `EEXIST` | `path` ya existe y se usaron juntos `O_CREAT` y `O_EXCL`. |
| `EFAULT` | `path` apunta fuera del espacio de direcciones accesible para el llamante. |
| `EFBIG` | Véase `EOVERFLOW`. |
| `EINTR` | Un manejador de señales interrumpió la llamada mientras estaba bloqueada a la espera de que se completase la apertura de un dispositivo lento, como una FIFO. Véanse `fifo(7)` y `signal(7)`. |
| `EINVAL` | El sistema de archivos no admite `O_DIRECT`. Véase **Notas**. |
| `EINVAL` | Hay un valor no válido en `flags`. |
| `EINVAL` | `flags` contiene `O_TMPFILE` sin `O_WRONLY` ni `O_RDWR`. |
| `EINVAL` | `flags` contiene a la vez `O_CREAT` y `O_DIRECTORY` y el núcleo Linux es de la versión 6.4 o posterior. El comportamiento de los núcleos anteriores variaba y POSIX no lo especifica. |
| `EINVAL` | Se especificó `O_CREAT` en `flags` y el último componente de `path` (nombre base) del nuevo archivo no es válido. Por ejemplo, contiene caracteres que el sistema de archivos subyacente no admite. |
| `EINVAL` | El último componente de `path` (nombre base) no es válido. Por ejemplo, contiene caracteres que el sistema de archivos subyacente no admite. |
| `EISDIR` | `path` designa un directorio y se ha solicitado acceso de escritura (`O_WRONLY` u `O_RDWR`). |
| `EISDIR` | `path` designa un directorio existente. Se especificó `O_TMPFILE` junto con `O_WRONLY` u `O_RDWR` en `flags`, pero esta versión del núcleo no ofrece la funcionalidad de `O_TMPFILE`. |
| `ELOOP` | Se encontraron demasiados enlaces simbólicos al resolver `path`. |
| `ELOOP` | `path` era un enlace simbólico y se especificó `O_NOFOLLOW` sin `O_PATH` en `flags`. |
| `EMFILE` | Se alcanzó el límite de descriptores de archivo abiertos por proceso. Véase `RLIMIT_NOFILE` en `getrlimit(2)`. |
| `ENAMETOOLONG` | `path` era demasiado larga. |
| `ENFILE` | Se alcanzó el límite de archivos abiertos en todo el sistema. |
| `ENODEV` | `path` designa un archivo especial de dispositivo para el que no existe el dispositivo correspondiente. El manual identifica este resultado como un fallo del núcleo Linux, ya que en este caso se debe devolver `ENXIO`. |
| `ENOENT` | No se especificó `O_CREAT` y el archivo indicado no existe. |
| `ENOENT` | Un componente de directorio de `path` no existe o es un enlace simbólico cuyo destino no existe. |
| `ENOENT` | `path` designa un directorio inexistente. Se especificó `O_TMPFILE` junto con `O_WRONLY` u `O_RDWR` en `flags`, pero esta versión del núcleo no ofrece la funcionalidad de `O_TMPFILE`. |
| `ENOMEM` | El archivo indicado es una FIFO y no se puede asignar memoria a su búfer porque se ha alcanzado el límite estricto por usuario de memoria para tuberías y el llamante carece de privilegios. Véase `pipe(7)`. |
| `ENOMEM` | No había suficiente memoria del núcleo disponible. |
| `ENOSPC` | Se iba a crear `path`, pero el dispositivo que contiene esa ruta carece de espacio para el nuevo archivo. |
| `ENOTDIR` | Un componente de `path` utilizado como directorio no lo es, o bien se especificó `O_DIRECTORY` y `path` no designa un directorio. |
| `ENOTDIR` | En `openat()`, `path` es relativa y el descriptor `dirfd` hace referencia a un archivo que no es un directorio. |
| `ENXIO` | Se especificó `O_NONBLOCK \| O_WRONLY`, el archivo indicado es una FIFO y ningún proceso la tiene abierta para lectura. |
| `ENXIO` | El archivo es un archivo especial de dispositivo y el dispositivo correspondiente no existe. |
| `ENXIO` | El archivo es un socket de dominio UNIX. |
| `EOPNOTSUPP` | El sistema de archivos que contiene `path` no admite `O_TMPFILE`. |
| `EOVERFLOW` | `path` designa un archivo ordinario demasiado grande para abrirlo. El caso habitual es el de una aplicación compilada en una plataforma de 32 bits sin `-D_FILE_OFFSET_BITS=64` que intenta abrir un archivo de más de `(1<<31)-1` bytes. Véase también `O_LARGEFILE`. POSIX.1 especifica este error. Antes de Linux 2.6.24, Linux devolvía `EFBIG` en este caso. |
| `EPERM` | Se especificó `O_NOATIME`, el UID efectivo del llamante no coincidía con el del propietario del archivo y el llamante carecía de privilegios. |
| `EPERM` | Un sello del archivo impidió la operación. Véase `fcntl(2)`. |
| `EROFS` | Se solicitó acceso de escritura a un archivo designado por `path` en un sistema de archivos de solo lectura. |
| `ETXTBSY` | Se solicitó acceso de escritura y `path` designa una imagen ejecutable que está en ejecución. |
| `ETXTBSY` | Se especificó `O_TRUNC` y `path` designa un archivo que se está utilizando como archivo de intercambio. |
| `ETXTBSY` | Se solicitó acceso de escritura y `path` designa un archivo que el núcleo está leyendo, por ejemplo, para cargar un módulo o firmware. |
| `EWOULDBLOCK` | Se especificó `O_NONBLOCK` y sobre el archivo había un arrendamiento incompatible. Véase `fcntl(2)`. |

## Versiones

El efecto de `O_RDONLY | O_TRUNC` no está definido y varía según la implementación. En muchos sistemas el archivo se trunca efectivamente.

### E/S sincronizada

La opción de E/S sincronizada de POSIX.1-2008 especifica varias modalidades y los indicadores de `open()` que controlan su comportamiento, `O_SYNC`, `O_DSYNC` y `O_RSYNC`. Incluso las implementaciones que no admitan esta opción deben permitir al menos el uso de `O_SYNC` en archivos ordinarios.

Linux implementa `O_SYNC` y `O_DSYNC`, pero no `O_RSYNC`. Con cierta impropiedad, glibc define `O_RSYNC` con el mismo valor que `O_SYNC`. En HP PA-RISC, la cabecera de Linux `<asm/fcntl.h>` define `O_RSYNC`, aunque no se utiliza.

Con `O_SYNC` la E/S sincronizada se completa con garantía de integridad del archivo. Las escrituras transfieren al hardware tanto los datos como todos los metadatos asociados. Con `O_DSYNC` se garantiza la integridad de los datos. Las escrituras transfieren al hardware los datos y solo aquellas actualizaciones de metadatos que sean necesarias para que una lectura posterior pueda completarse correctamente. Esta segunda modalidad puede reducir el número de operaciones de disco de las aplicaciones que no precisan la garantía de integridad del archivo.

Para entender la diferencia, considérese la hora de la última modificación (`st_mtime`) y la longitud del archivo. Todas las escrituras actualizan la hora de modificación, pero solo las que añaden datos al final del archivo cambian su longitud. Para que una lectura se complete correctamente se necesita conocer la longitud del archivo, pero no la hora de modificación. Por tanto, de estos dos metadatos, `O_DSYNC` solo garantiza que se transfieran las actualizaciones de la longitud. `O_SYNC` garantiza que también se transfiera siempre la hora de la última modificación.

Antes de Linux 2.6.33, de estos indicadores Linux solo implementaba `O_SYNC` para `open()`. Sin embargo, al especificarlo, la mayoría de los sistemas de archivos ofrecían en la práctica la garantía de integridad de los datos, equivalente a `O_DSYNC`.

Desde Linux 2.6.33, `O_SYNC` se admite con su semántica completa. Para conservar la compatibilidad binaria con versiones anteriores, se asignó a `O_DSYNC` el valor histórico de `O_SYNC` y a `O_SYNC` un nuevo valor de dos bits que incluye el de `O_DSYNC`. Así, las aplicaciones compiladas con las nuevas cabeceras obtienen al menos la semántica de `O_DSYNC` en núcleos anteriores a Linux 2.6.33.

### Diferencias entre la biblioteca de C y el núcleo

Desde glibc 2.26, la función envoltorio de glibc para `open()` utiliza la llamada al sistema `openat()` en lugar de la llamada `open()` del núcleo. En algunas arquitecturas ya lo hacía antes de glibc 2.26.

### POSIX

POSIX.1-2024 especifica `O_CLOFORK`, pero Linux no lo admite.

## Estándares

| Interfaz o indicador | Estándar o sistema |
|---|---|
| `open()`, `creat()`, `openat()` | POSIX.1-2024 |
| `openat2(2)` | Linux |
| `O_DIRECT`, `O_NOATIME`, `O_PATH`, `O_TMPFILE` | Linux |

## Historia

| Interfaz o indicador | Antecedentes |
|---|---|
| `open()`, `creat()` | SVr4, 4.3BSD, POSIX.1-2001 |
| `openat()` | POSIX.1-2008. Linux 2.6.16, glibc 2.4 |
| `O_CLOEXEC`, `O_DIRECTORY`, `O_NOFOLLOW` | POSIX.1-2008 |

## Notas

En Linux, a veces se utiliza `O_NONBLOCK` para abrir un archivo sin que se tenga necesariamente la intención de leer o escribir en él. Por ejemplo, se puede abrir un dispositivo para obtener un descriptor que se utilizará con `ioctl(2)`.

`open()` puede abrir archivos especiales de dispositivo, pero `creat()` no puede crearlos. Para crearlos se utiliza `mknod(2)`.

Si se crea un archivo, sus campos `st_atime`, `st_ctime` y `st_mtime` se establecen en la hora actual, al igual que `st_ctime` y `st_mtime` del directorio padre. Esos tres campos corresponden, respectivamente, a la hora del último acceso, del último cambio de estado y de la última modificación (véase `stat(2)`). Si el archivo ya existía y se modifica por efecto de `O_TRUNC`, sus campos `st_ctime` y `st_mtime` se establecen en la hora actual.

Los archivos de `/proc/pid/fd` muestran los descriptores de archivo abiertos del proceso con PID `pid`. Los archivos de `/proc/pid/fdinfo` ofrecen más información sobre esos descriptores. Para más detalles sobre ambos directorios, véase `proc(5)`.

La cabecera de Linux `<asm/fcntl.h>` define `FASYNC`, sinónimo procedente de BSD, en lugar de `O_ASYNC`.

### Descripciones de archivo abierto

POSIX utiliza el término *descripción de archivo abierto* para referirse a cada entrada de la tabla de archivos abiertos del sistema. En otros contextos también se habla de «objeto de archivo abierto», «manejador de archivo» (*file handle*), «entrada de la tabla de archivos abiertos» o, en el lenguaje de los desarrolladores del núcleo, de una `struct file`.

Al duplicar un descriptor mediante `dup(2)` u otra operación similar, el duplicado hace referencia a la misma descripción de archivo abierto que el original. Por ello, ambos descriptores comparten el desplazamiento y los indicadores de estado del archivo. Esto también puede ocurrir entre procesos. Un hijo creado mediante `fork(2)` hereda duplicados de los descriptores de su padre que hacen referencia a las mismas descripciones de archivo abierto.

Cada apertura del archivo mediante `open()` crea una nueva descripción de archivo abierto. Por tanto, a un mismo inodo pueden corresponderle varias descripciones.

En Linux se puede utilizar la operación `KCMP_FILE` de `kcmp(2)` para comprobar si dos descriptores del mismo proceso o de procesos distintos se refieren a la misma descripción de archivo abierto.

### NFS

El protocolo subyacente a NFS presenta numerosas deficiencias que afectan, entre otros, a `O_SYNC` y `O_NDELAY`.

En sistemas de archivos NFS con traducción de UID activada, `open()` puede devolver un descriptor y, sin embargo, denegarse después, por ejemplo, las peticiones de `read(2)` con `EACCES`. El cliente comprueba los permisos al realizar `open()`, mientras que el servidor traduce los UID al recibir las peticiones de lectura y escritura.

### FIFO

La apertura de un extremo de una FIFO para lectura o escritura se bloquea hasta que otro proceso o hilo abre también el otro extremo. Véase `fifo(7)` para más detalles.

### Modo de acceso al archivo

A diferencia de los demás valores que admite `flags`, los modos de acceso `O_RDONLY`, `O_WRONLY` y `O_RDWR` no designan bits independientes. Codifican los dos bits menos significativos de `flags` y valen, respectivamente, 0, 1 y 2. Por tanto, combinar `O_RDONLY | O_WRONLY` es un error lógico. No equivale a `O_RDWR`.

Linux reserva en `flags` el modo de acceso especial no estándar 3 (11 en binario). Con este modo se comprueban los permisos de lectura y escritura del archivo y se devuelve un descriptor que no permite leer ni escribir. Algunos controladores de Linux lo utilizan para devolver un descriptor destinado exclusivamente a las operaciones `ioctl(2)` específicas del dispositivo.

### Por qué se introdujeron `openat()` y otras interfaces con descriptor de directorio

`openat()` y las demás llamadas al sistema y funciones de biblioteca que reciben un descriptor de directorio resuelven dos problemas de las interfaces anteriores. La explicación utiliza `openat()`, pero el razonamiento es análogo para `execveat(2)`, `faccessat(2)`, `fanotify_mark(2)`, `fchmodat(2)`, `fchownat(2)`, `fspick(2)`, `fstatat(2)`, `futimesat(2)`, `linkat(2)`, `mkdirat(2)`, `mknodat(2)`, `mount_setattr(2)`, `move_mount(2)`, `name_to_handle_at(2)`, `open_tree(2)`, `openat2(2)`, `readlinkat(2)`, `renameat(2)`, `renameat2(2)`, `statx(2)`, `symlinkat(2)`, `unlinkat(2)`, `utimensat(2)`, `mkfifoat(3)` y `scandirat(3)`.

En primer lugar, `openat()` permite evitar condiciones de carrera que podrían producirse al utilizar `open()` para abrir archivos en directorios distintos del directorio de trabajo actual. Algún componente del prefijo de directorios pasado a `open()` podría cambiar mientras se ejecuta la llamada.

Supongamos que deseamos crear `dir1/dir2/xxx.dep` si existe `dir1/dir2/xxx`. Entre la comprobación de existencia y la creación del archivo, `dir1` o `dir2`, que podrían ser enlaces simbólicos, podrían modificarse para apuntar a otro lugar. Para evitar esta carrera se puede abrir el directorio de destino y pasar después su descriptor como argumento `dirfd`, por ejemplo, a `fstatat(2)` y `openat()`. Utilizar `dirfd` tiene otras dos ventajas.

- El descriptor proporciona una referencia estable al directorio aunque se le cambie el nombre.
- Mantener abierto el descriptor impide desmontar el sistema de archivos subyacente, al igual que cuando un proceso tiene en él su directorio de trabajo actual.

En segundo lugar, `openat()` permite implementar un «directorio de trabajo actual» para cada hilo mediante uno o varios descriptores que mantiene la aplicación. También se puede conseguir mediante técnicas basadas en `/proc/self/fd/dirfd`, aunque con menor eficiencia.

El argumento `dirfd` de estas interfaces se puede obtener abriendo un directorio con `open()` u `openat()` y el indicador `O_RDONLY` u `O_PATH`. Otra posibilidad es aplicar `dirfd(3)` a un flujo de directorio creado con `opendir(3)`.

Si `dirfd` vale `AT_FDCWD` o la ruta indicada es absoluta, estas interfaces tratan la ruta igual que las interfaces convencionales correspondientes. Incluso en ese caso, varias ofrecen mediante el argumento `flags` funciones que las interfaces convencionales no proporcionan.

### `O_DIRECT`

`O_DIRECT` puede imponer requisitos de alineación a la longitud y la dirección de los búferes del espacio de usuario y al desplazamiento en el archivo de las operaciones de E/S. En Linux estos requisitos varían según el sistema de archivos y la versión del núcleo. Incluso pueden no existir. El tratamiento de las operaciones con `O_DIRECT` que no respetan la alineación también varía. Pueden fallar con `EINVAL` o pasar a efectuarse mediante E/S con búfer.

Desde Linux 6.1 se puede consultar mediante `statx(2)` con el indicador `STATX_DIOALIGN` si un archivo admite `O_DIRECT` y qué restricciones de alineación se aplican. La disponibilidad de `STATX_DIOALIGN` depende del sistema de archivos. Véase `statx(2)`.

Algunos sistemas de archivos ofrecen interfaces propias para consultar las restricciones de alineación de `O_DIRECT`, como la operación `XFS_IOC_DIOINFO` de `xfsctl(3)`. Siempre que esté disponible, se debería utilizar `STATX_DIOALIGN` con preferencia a estas interfaces.

Si no se dispone de ninguna de ellas, solo cabe deducir si se admite la E/S directa y qué alineación se exige a partir de las características conocidas del sistema de archivos, del archivo en particular, de los dispositivos de almacenamiento subyacentes y de la versión del núcleo.

En Linux 2.4, la mayoría de los sistemas de archivos sobre dispositivos de bloques exigen que el desplazamiento del archivo y la longitud y la dirección de memoria de todos los segmentos de E/S sean múltiplos del tamaño de bloque del sistema de archivos (normalmente 4096 bytes). En Linux 2.6.0 se redujo esta exigencia al tamaño de bloque lógico del dispositivo de bloques (normalmente 512 bytes). Se puede determinar dicho tamaño mediante la operación `BLKSSZGET` de `ioctl(2)` o desde el intérprete de órdenes con el comando siguiente.

```
blockdev --getss
```

Las operaciones de E/S con `O_DIRECT` nunca deben ejecutarse al mismo tiempo que la llamada al sistema `fork(2)` si el búfer es un mapeo privado. Esto comprende cualquier mapeo creado mediante `mmap(2)` con `MAP_PRIVATE`, incluida la memoria asignada en el montón y los búferes asignados estáticamente. Tanto si se solicitaron mediante una interfaz de E/S asíncrona como si se iniciaron desde otro hilo del proceso, esas operaciones deben finalizar antes de llamar a `fork(2)`. De lo contrario, los datos pueden corromperse y el comportamiento de los procesos padre e hijo puede quedar indefinido.

La restricción no se aplica si el búfer de la E/S con `O_DIRECT` se creó con `shmat(2)` o con `mmap(2)` y `MAP_SHARED`. Tampoco se aplica si se indicó `MADV_DONTFORK` para el búfer mediante `madvise(2)`, lo que garantiza que el hijo no dispondrá de él después de `fork(2)`.

El indicador `O_DIRECT` apareció en SGI IRIX, donde impone restricciones de alineación similares a las de Linux 2.4. IRIX también ofrece una llamada a `fcntl(2)` para consultar las alineaciones y tamaños adecuados. FreeBSD 4.x introdujo un indicador del mismo nombre sin restricciones de alineación.

Linux incorporó `O_DIRECT` en la versión 2.4.10. Los núcleos Linux anteriores simplemente lo ignoran. Algunos sistemas de archivos pueden no implementarlo, en cuyo caso `open()` falla con `EINVAL` si se utiliza.

Las aplicaciones deberían evitar mezclar `O_DIRECT` y E/S ordinaria sobre un mismo archivo, especialmente en intervalos de bytes que se solapen. Aunque el sistema de archivos resuelva correctamente los problemas de coherencia, es probable que el rendimiento global de la E/S sea inferior al que se obtendría con cualquiera de los modos por separado. También se debería evitar combinar `mmap(2)` y E/S directa sobre los mismos archivos.

El comportamiento de `O_DIRECT` en NFS difiere del de los sistemas de archivos locales. Los núcleos antiguos o con ciertas configuraciones pueden no admitir esta combinación. El protocolo NFS no permite pasar este indicador al servidor, por lo que la E/S con `O_DIRECT` solo evita la caché de páginas en el cliente. El servidor aún puede utilizar su propia caché. Para preservar la semántica síncrona de `O_DIRECT`, el cliente pide al servidor que realice la E/S de forma síncrona. En estas condiciones, algunos servidores ofrecen un rendimiento bajo, especialmente si las transferencias son pequeñas.

Algunos servidores también pueden configurarse para comunicar al cliente que los datos ya han llegado al almacenamiento estable aunque no sea así. Se evita la pérdida de rendimiento a costa de cierto riesgo para la integridad de los datos si el servidor pierde la alimentación eléctrica. El cliente NFS de Linux no impone restricciones de alineación a la E/S con `O_DIRECT`.

`O_DIRECT` puede ser una herramienta potente y debe utilizarse con cautela. Se recomienda que las aplicaciones lo traten como una opción de rendimiento desactivada por omisión.

## Fallos

Actualmente no se puede activar la E/S dirigida por señales especificando `O_ASYNC` al llamar a `open()`. Para activar este indicador se debe utilizar `fcntl(2)`.

Para determinar si el núcleo ofrece la funcionalidad de `O_TMPFILE` hay que comprobar dos códigos de error distintos, `EISDIR` y `ENOENT`.

## Véase también

`chmod(2)`, `chown(2)`, `close(2)`, `dup(2)`, `fcntl(2)`, `link(2)`, `lseek(2)`, `mknod(2)`, `mmap(2)`, `mount(2)`, `open_by_handle_at(2)`, `openat2(2)`, `read(2)`, `socket(2)`, `stat(2)`, `umask(2)`, `unlink(2)`, `write(2)`, `fopen(3)`, `acl(5)`, `fifo(7)`, `inode(7)`, `path_resolution(7)`, `symlink(7)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->

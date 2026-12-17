# statx(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/statx.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2017, David Howells <dhowells@redhat.com>; Copyright 1992, Drew Eckhardt <drew@cs.colorado.edu>; Copyright 1995, Nicolai Langfeldt <janl@ifi.uio.no>; Copyright 2006-2014, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/statx.2`; SHA-256 `dba127075902b48124c1007257046eaee61468b21b38c16db3008dd78d7a944c`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 9; segmentos con conservación literal por fragmentos: 4.

## Nombre

`statx` - obtener el estado de archivo (extended)

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#define _GNU_SOURCE          /* See feature_test_macros(7) */
#include <fcntl.h>           /* Definition of AT_* constants */
#include <sys/stat.h>
```

```
int statx(int dirfd, const char *_Nullable restrict path,
          int flags, unsigned int mask,
          struct statx *restrict statxbuf);
```

## Descripción

Esta función devuelve información sobre un archivo, almacenando en el búfer apuntado por `statxbuf`. El búfer devuelto es una estructura del siguiente tipo:

```
struct statx {

    __u32 stx_mask;        /* Mask of bits indicating

                              filled fields */

    __u32 stx_blksize;     /* Block size for filesystem I/O */

    __u64 stx_attributes;  /* Extra file attribute indicators */

    __u32 stx_nlink;       /* Number of hard links */

    __u32 stx_uid;         /* User ID of owner */

    __u32 stx_gid;         /* Group ID of owner */

    __u16 stx_mode;        /* File type and mode */

    __u64 stx_ino;         /* Inode number */

    __u64 stx_size;        /* Total size in bytes */

    __u64 stx_blocks;      /* Number of 512B blocks allocated */

    __u64 stx_attributes_mask;

                           /* Mask to show what's supported

                              in stx_attributes */

    /* The following fields are file timestamps */

    struct statx_timestamp stx_atime;  /* Last access */

    struct statx_timestamp stx_btime;  /* Creation */

    struct statx_timestamp stx_ctime;  /* Last status change */

    struct statx_timestamp stx_mtime;  /* Last modification */

    /* If this file represents a device, then the next two

       fields contain the ID of the device */

    __u32 stx_rdev_major;  /* Major ID */

    __u32 stx_rdev_minor;  /* Minor ID */

    /* The next two fields contain the ID of the device

       containing the filesystem where the file resides */

    __u32 stx_dev_major;   /* Major ID */

    __u32 stx_dev_minor;   /* Minor ID */

    __u64 stx_mnt_id;      /* Mount ID */

    /* Direct I/O alignment restrictions */

    __u32 stx_dio_mem_align;

    __u32 stx_dio_offset_align;

    __u64 stx_subvol;      /* Subvolume identifier */

    /* Direct I/O atomic write limits */

    __u32 stx_atomic_write_unit_min;

    __u32 stx_atomic_write_unit_max;

    __u32 stx_atomic_write_segments_max;

    /* File offset alignment for direct I/O reads */

    __u32 stx_dio_read_offset_align;

    /* Direct I/O atomic write max opt limit */

    __u32 stx_atomic_write_unit_max_opt;
};
```

Los tiempos de archivo son estructuras del siguiente tipo:

```
struct statx_timestamp {

    __s64 tv_sec;    /* Seconds since the Epoch (UNIX time) */

    __u32 tv_nsec;   /* Nanoseconds since tv_sec */
};
```

(Nota que el espacio reservado y el relleno se omite.)

### Invocando `statx()`:

Para acceder al estado de un archivo, no se requieren permisos en el archivo en sí, pero en el caso de `statx()` con un nombre de ruta, se requiere el permiso de ejecución (búsqueda) en todos los directorios en `path` que conducen al archivo.

`statx()` utiliza `path`, `dirfd`, y `flags` para identificar el archivo de destino de una de las siguientes maneras:

Un nombre de ruta absoluto

: Si `path` comienza con un slash, entonces es un nombre de ruta absoluto que identifica el archivo de destino. En este caso, `dirfd` es ignorado.

Un nombre relativo

: Si `path` es una cadena que comienza con un personaje distinto a un slash y `dirfd` es `AT_FDCWD`, entonces `path` es un nombre de ruta relativo que se interpreta en relación con el directorio de trabajo actual del proceso.

Un nombre de ruta relativo a directorios

: Si `path` es una cadena que comienza con un personaje distinto a un slash y `dirfd` es un descriptor de archivos que se refiere a un directorio, entonces `path` es un nombre relativo que se interpreta en relación con el directorio a que se refiere `dirfd`. (Ver `openat(2)` para una explicación de por qué esto es útil.)

Por descriptor de archivo

: Si `path` es una cadena vacía (o `NULL` desde Linux 6.11) y el indicador `AT_EMPTY_PATH` se especifica en `flags` (ver abajo), entonces el archivo de destino es el referido por el descriptor de ficheros `dirfd`.

`flags` se puede utilizar para influir en una búsqueda basada en el nombre de ruta. Un valor para `flags` se construye mediante ORing juntos cero o más de las siguientes constantes:

`AT_EMPTY_PATH`

: Si `path` es una cadena vacía (o `NULL` desde Linux 6.11), operen en el archivo a que se refiere `dirfd` (que puede haber sido obtenido utilizando el indicador `open(2)` `O_PATH`). En este caso, `dirfd` puede referirse a cualquier tipo de archivo, no sólo un directorio.

: Si `dirfd` es `AT_FDCWD`, la llamada opera en el directorio de trabajo actual.

`AT_NO_AUTOMOUNT`

: No automonte el componente terminal ("basename") de `path` si es un directorio que es un punto de automontaje. Esto permite al callador reunir atributos de un punto de automontaje (en vez de la ubicación que montaría). Esta indicador no tiene efecto si el punto de montaje ya se ha montado encima.

: La indicador `AT_NO_AUTOMOUNT` se puede utilizar en herramientas que escanean directorios para evitar la automonstruación masiva de un directorio de puntos de automontaje.

: Todos `stat(2)`, `lstat(2)`, y `fstatat(2)` actúan como si se hubiera fijado `AT_NO_AUTOMOUNT`.

`AT_SYMLINK_NOFOLLOW`

: Si `path` es un enlace simbólico, no lo desreferencie: en lugar de devolver información sobre el enlace en sí, como `lstat(2)`.

`flags` también se puede utilizar para controlar qué tipo de sincronización hará el kernel al consultar un archivo en un sistema de archivos remoto. Esto se hace mediante ORing en uno de los siguientes valores:

`AT_STATX_SYNC_AS_STAT`

: Haga lo que haga `stat(2)`. Este es el predeterminado y es muy específico para el sistema de archivos.

`AT_STATX_FORCE_SYNC`

: Forzar los atributos a sincronizarse con el servidor. Esto puede requerir que un sistema de archivos de red realice un anotación de datos para obtener los tiempos correctos.

`AT_STATX_DONT_SYNC`

: No sincronizar nada, pero más bien simplemente tomar lo que el sistema ha caché si es posible. Esto puede significar que la información devuelta es aproximada, pero, en un sistema de archivos de red, puede no implicar un viaje de ida al servidor - incluso si no se mantiene ningún contrato de arrendamiento.

El argumento `mask` a `statx()` se utiliza para indicar al núcleo qué campos está interesado el callador. `mask` es una combinación ORed de las siguientes constantes:

|  |  |
| --- | --- |
| `STATX_TYPE` | # `stx_mode` & `S_IFMT` |
| `STATX_MODE` | ¿Quieres `stx_mode`? ~`S_IFMT` |
| `STATX_NLINK` | ¿Quieres `stx_nlink` |
| `STATX_UID` | ¿Quieres `stx_uid` |
| `STATX_GID` | ¿Quieres `stx_gid` |
| `STATX_ATIME` | ¿Quieres `stx_atime` |
| `STATX_MTIME` | ¿Quieres `stx_mtime` |
| `STATX_CTIME` | ¿Quieres `stx_ctime` |
| `STATX_INO` | ¿Quieres `stx_ino` |
| `STATX_SIZE` | ¿Quieres `stx_size` |
| `STATX_BLOCKS` | ¿Quieres `stx_blocks` |
| `STATX_BASIC_STATS` | [Todo lo anterior] |
| `STATX_BTIME` | ¿Quieres `stx_btime` |
| `STATX_ALL` | Lo mismo que `STATX_BASIC_STATS` | `STATX_BTIME`. |
|  | Es deprecatado y no debe ser utilizado. |
| `STATX_MNT_ID` | Quiere `stx_mnt_id` (desde Linux 5.8) |
| `STATX_DIOALIGN` | Quiere `stx_dio_mem_align` y `stx_dio_offset_align`. |
|  | (desde Linux 6.1; el soporte varía según el sistema de archivos) |
| `STATX_MNT_ID_UNIQUE` | ¿Quieres un `stx_mnt_id` único (desde Linux 6.8) |
| `STATX_SUBVOL` | ¿Quieres `stx_subvol` |
|  | (desde Linux 6.10; el soporte varía según el sistema de archivos) |
| `STATX_WRITE_ATOMIC` | ¿Quieres `stx_atomic_write_unit_min`? |
|  | `stx_atomic_write_unit_max`, |
|  | `stx_atomic_write_segments_max`, |
|  | y `stx_atomic_write_unit_max_opt`. |
|  | (desde Linux 6.11; el soporte varía según el sistema de archivos) |
| `STATX_DIO_READ_ALIGN` | Quieres `stx_dio_read_offset_align`. |
|  | (desde Linux 6.14; el soporte varía según el sistema de archivos) |

Tenga en cuenta que, en general, el núcleo no rechaza valores en `mask` aparte de los anteriores. (Para una excepción, consulte `EINVAL` en errores.) En lugar de ello, simplemente informa al callador qué valores son soportados por este kernel y sistema de archivos a través del campo `statx.stx_mask`. Por lo tanto, no simplemente establecer `mask` a `UINT_MAX` (todos conjuntos), como uno o más bits pueden, en el futuro, ser utilizados para especificar el buffer.

### La información devuelta

La información de estado para el archivo de destino se devuelve en la estructura `statx` señalada por `statxbuf`. Incluido en esto es `stx_mask` que indica qué otra información ha sido devuelta. `stx_mask` tiene el mismo formato que el argumento `mask` y bits se establecen en él para indicar qué campos se han llenado.

Cabe señalar que el núcleo puede devolver campos que no se solicitaron y que no pueden devolver campos que se solicitaron, dependiendo de lo que el sistema de archivos de respaldo soporta. (Los valores que se dan a pesar de ser no solicitados pueden ser ignorados.) En cualquier caso, `stx_mask` no será igual a `mask`.

Si un sistema de archivos no admite un campo o si tiene un valor no representativo (por ejemplo, un archivo con un tipo exótico), entonces el bit de máscara correspondiente a ese campo se limpiará en `stx_mask` incluso si el usuario lo pidió y se llenará un valor tonto para fines de compatibilidad si se dispone de uno (por ejemplo, un dúmmy `UID` y `GID` puede ser especificado para montar bajo algunas circunstancias).

Un sistema de archivos también puede llenar campos que el callador no pidió si tiene valores disponibles y la información está disponible sin costo adicional. Si esto sucede, los bits correspondientes se establecerán en `stx_mask`.

`Note`: por razones de rendimiento y simplicidad, diferentes campos en la estructura `statx` pueden contener información estatal desde diferentes momentos durante la ejecución de la llamada al sistema. Por ejemplo, si `stx_mode` o `stx_uid` se cambia por otro proceso llamando a `chmod(2)` o `chown(2)`, `stat()` puede devolver el viejo `stx_mode` junto con el nuevo `stx_uid`, o el viejo `stx_uid` junto con el nuevo `stx_mode`.

Aparte de `stx_mask` (que se describe anteriormente), los campos en la estructura `statx` son:

`stx_blksize`

: El tamaño de bloque "preferido" para un sistema de archivos eficiente I/O. (Escribir a un archivo en pedazos más pequeños puede causar un reescritura-modificado-reescritura- lectura ineficiente.)

`stx_attributes`

: Más información sobre el estado del archivo (ver más información más abajo).

`stx_nlink`

: El número de enlaces duros en un archivo.

`stx_uid`

: Este campo contiene la identificación del usuario del propietario del archivo.

`stx_gid`

: Este campo contiene la identificación del propietario del grupo del archivo.

`stx_mode`

: El tipo de archivo y el modo. Ver `inode(7)` para más detalles.

`stx_ino`

: El número de inodo del archivo.

`stx_size`

: El tamaño del archivo (si es un archivo regular o un enlace simbólico) en bytes. El tamaño de un enlace simbólico es la longitud del nombre de ruta que contiene, sin un byte null terminante.

`stx_blocks`

: El número de bloques asignados al archivo en el medio, en unidades 512-byte. (Esto puede ser más pequeño que `stx_size`/512 cuando el archivo tiene agujeros.)

`stx_attributes_mask`

: Una máscara que indica qué bits en `stx_attributes` son soportados por el `VFS` y el sistema de archivos.

`stx_atime`

: El último timetamp de acceso del archivo.

`stx_btime`

: El archivo es la creación de la timetamp.

`stx_ctime`

: El último momento de cambio de estado del archivo.

`stx_mtime`

: El archivo es el último tempo de modificación.

`stx_dev_major`

`stx_dev_minor`

: El dispositivo en el que reside este archivo (inode).

`stx_rdev_major`

`stx_rdev_minor`

: El dispositivo que este archivo (inodo) representa si el archivo es de tipo bloque o dispositivo de caracteres.

`stx_mnt_id`

: Si utiliza `STATX_MNT_ID`, este es el ID de montaje del montaje que contiene el archivo. Este es el mismo número reportado por `name_to_handle_at(2)` y corresponde al número en el primer campo en uno de los registros en `/proc/self/mountinfo`.

: Si usas `STATX_MNT_ID_UNIQUE`, este es el único ID de montaje del montaje que contiene el archivo. Este es el número reportado por `listmount(2)` y es la identificación utilizada para consultar el montaje con `statmount(2)``.` Está garantizado que no se reutiliza mientras el sistema se ejecuta.

`stx_dio_mem_align`

: La alineación (en bytes) requerida para los amortiguadores de memoria del usuario para I/O directo (`O_DIRECT`) en este archivo, o 0 si I/O directo no es compatible con este archivo.

: `STATX_DIOALIGN` (`stx_dio_mem_align` y `stx_dio_offset_align`) es compatible con dispositivos de bloque desde Linux 6.1. El soporte en archivos regulares varía según sistema de ficheros; es apoyado por ext4, f2fs y xfs desde Linux 6.1.

`stx_dio_offset_align`

: La alineación (en bytes) requerida para los offsets de archivos y longitudes de segmento I/O para I/O directa (`O_DIRECT`) en este archivo, o 0 si I/O directo no es compatible con este archivo. Esto sólo será nocero si `stx_dio_mem_align` es nocero, y viceversa.

`stx_dio_read_offset_align`

: La alineación (en bytes) requerida para los offsets de archivos y longitudes de segmento I/O para lecturas directas I/O (`O_DIRECT`) en este archivo. Si cero, el límite en `stx_dio_offset_align` también se aplica para lecturas. Si no cero, este valor debe ser menor o igual a `stx_dio_offset_align` que debe ser proporcionado por el sistema de archivos si se solicita por la aplicación. La alineación de memoria en `stx_dio_mem_align` no se ve afectada por este valor.

: `STATX_DIO_READ_ALIGN` (`stx_dio_offset_align`) es compatible con xfs en archivos regulares desde Linux 6.14.

`stx_subvol`

: Subvolumen número del archivo actual.

: Los subvolumen son directorios de lujo, es decir, forman una estructura de árboles que puede ser caminada recursivamente. El soporte varía según el sistema de archivos; es apoyado por bcachefs y btrfs desde Linux 6.10.

`stx_atomic_write_unit_min`

`stx_atomic_write_unit_max`

: Los tamaños mínimos y máximos (en bytes) soportados para la I/O directa (`O_DIRECT`) en el archivo para ser escrito con protección de escritura rotatoria. Estos valores están garantizados para ser una potencia de-2.

: `STATX_WRITE_ATOMIC` (`stx_atomic_write_unit_min`, `stx_atomic_write_unit_max`, y `stx_atomic_write_segments_max`) es compatible con dispositivos de bloque desde Linux 6.11. El soporte en archivos regulares varía según sistema de ficheros; es soportado por xfs y ext4 desde Linux 6.13.

`stx_atomic_write_unit_max_opt`

: El tamaño máximo (en bytes) que se optimiza para los escritos emitidos con protección de escritura rota. Si no cero, este valor no excederá el valor en `stx_atomic_write_unit_max` y no será menos que el valor en `stx_atomic_write_unit_min`. Un valor de cero indica que `stx_atomic_write_unit_max` es el límite optimizado. Las escrituras más lentas pueden experimentarse cuando el tamaño de la escritura supera `stx_atomic_write_unit_max_opt` (cuando no-cero).

`stx_atomic_write_segments_max`

: El número máximo de elementos en una serie de vectores para escribir con protección de escritura rota. Ver `RWF_ATOMIC` flag para `pwritev2(2)`.

Para más información sobre los campos mencionados, véase `inode(7)`.

### Atributos de archivo

El campo `stx_attributes` contiene un conjunto de indicadores ORed que indican atributos adicionales del archivo. Tenga en cuenta que cualquier atributo que no se indica como compatible con `stx_attributes_mask` no tiene un valor usable aquí. Los bits en `stx_attributes_mask` corresponden bit-by-bit a `stx_attributes`.

Las indicadores son las siguientes:

`STATX_ATTR_COMPRESSED`

: El archivo está comprimido por el sistema de archivos y puede tomar recursos adicionales para acceder.

`STATX_ATTR_IMMUTABLE`

: El archivo no puede ser modificado: no puede ser borrado o renombrado, no se pueden crear enlaces duros a este archivo y no se pueden escribir datos a él. `chattr(1)`.

`STATX_ATTR_APPEND`

: El archivo sólo puede abrirse en modo de apéndice para escribir. No se permite escritura de acceso aleatorio. Véase `chattr(1)`.

`STATX_ATTR_NODUMP`

: El archivo no es un candidato para la copia de seguridad cuando un programa de copia de seguridad como `dump(8)` - Está huyendo. `chattr(1)`.

`STATX_ATTR_ENCRYPTED`

: Se requiere una clave para que el archivo sea cifrado por el sistema de archivos.

`STATX_ATTR_VERITY` (desde Linux 5.5)

: El archivo tiene la frivolidad activada. No puede ser escrito a, y todas las lecturas de él serán verificadas contra un hash criptográfico que cubre todo el archivo (por ejemplo, a través de un árbol Merkle).

`STATX_ATTR_WRITE_ATOMIC` (desde Linux 6.11)

: El archivo soporta protección de escritura rota.

`STATX_ATTR_DAX` (desde Linux 5.8)

: El archivo está en el estado `DAX` (acceso directo de la cpu). `DAX` intenta minimizar los efectos de caché de software para tanto I/O como para las asignaciones de memoria de este archivo. Requiere un sistema de archivos que se ha configurado para apoyar `DAX`.

: `DAX` generalmente supone que todos los accesos son a través de `CPU` instrucciones de carga / tienda que pueden minimizar la sobrecarga para pequeños accesos, pero puede afectar negativamente a `CPU` utilización para grandes transferencias.

: El archivo I/O se realiza directamente a/desde los búferes de espacio-usuario y la memoria mapeada I/O se puede realizar con mapas de memoria directos que pasan por el caché de página del núcleo.

: Si bien la propiedad `DAX` tiende a dar lugar a que los datos sean transferidos sincronía, no da las mismas garantías que el indicador `O_SYNC` (véase `open(2)`), donde los datos y los metadatos necesarios se transfieren juntos.

: Un archivo `DAX` puede soportar ser mapeado con el indicador `MAP_SYNC`, que permite un programa para usar `CPU` cache instrucciones de flujo para persistir `CPU` operaciones de almacenamiento sin un `fsync(2)` explícito. Ver `mmap(2)` para más información.

`STATX_ATTR_MOUNT_ROOT` (desde Linux 5.8)

: El archivo es la raíz de un montaje.

## Valor de retorno

En caso de éxito, se devuelve cero. En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

## Errores

`EACCES`

: Se niega el permiso de búsqueda para uno de los directorios en el camino prefijo de `path`. (Ver también `path_resolution(7)`.)

`EBADF`

: `path` es relativa pero `dirfd` no es `AT_FDCWD` ni un descriptor de archivos válido.

`EFAULT`

: `path` o `statxbuf` apunta a una ubicación fuera del espacio de dirección accesible del proceso o es `NULL` (excepto desde Linux 6.11 si `AT_EMPTY_PATH` se especifica en `flags`, `path` se permite ser `NULL`).

`EINVAL`

: Bandera inválida especificada en `flags`.

`EINVAL`

: Bandera reservada especificada en `mask`. (Actualmente, hay un indicador de este tipo, designada por la constante `STATX__RESERVED`, con el valor 0x80000000U.)

`ELOOP`

: Demasiados enlaces simbólicos encontrados mientras atraviesan el nombre de ruta.

`ENAMETOOLONG`

: `path` es demasiado largo.

`ENOENT`

: Un componente de `path` no existe, o `path` es una cadena vacía y `AT_EMPTY_PATH` no se especificó en `flags`.

`ENOMEM`

: Fuera de memoria (es decir, memoria del núcleo).

`ENOTDIR`

: Un componente del prefijo de ruta de `path` no es un directorio o `path` es relativo y `dirfd` es un descriptor de archivos que se refiere a un archivo que no sea un directorio.

## Estándares

Linux.

## Historia

Linux 4.11, glibc 2.28.

## Véase también

`ls(1)`, `stat(1)`, `access(2)`, `chmod(2)`, `chown(2)`, `name_to_handle_at(2)`, `readlink(2)`, `stat(2)`, `utime(2)`, `proc(5)`, `capabilities(7)`, `inode(7)`, `symlink(7)`

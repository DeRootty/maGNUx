# statx(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/statx.2) · [Fuentes](../fuentes-man-pages.md)

**Cotejo directo completo por asistente, 21-12-2026 (CD-20261221-100). Revisión semántica humana pendiente.** Traducción inicial automática del 17-12-2026; cotejada y rectificada frente al original roff, conservando los bloques literales. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original. [Registro del cotejo](auditoria-semantica/cotejo-directo-100.md).

Autoría: Copyright 2017, David Howells <dhowells@redhat.com>; Copyright 1992, Drew Eckhardt <drew@cs.colorado.edu>; Copyright 1995, Nicolai Langfeldt <janl@ifi.uio.no>; Copyright 2006-2014, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/statx.2`; SHA-256 `dba127075902b48124c1007257046eaee61468b21b38c16db3008dd78d7a944c`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 9; segmentos con conservación literal por fragmentos: 4.

## Nombre

`statx` — obtener el estado de un archivo (interfaz ampliada)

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

Esta función devuelve información sobre un archivo y la almacena en el búfer al que apunta `statxbuf`. El búfer devuelto es una estructura del siguiente tipo:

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

Las marcas temporales de los archivos son estructuras del siguiente tipo:

```
struct statx_timestamp {

    __s64 tv_sec;    /* Seconds since the Epoch (UNIX time) */

    __u32 tv_nsec;   /* Nanoseconds since tv_sec */
};
```

(Téngase en cuenta que se omiten el espacio reservado y el relleno.)

### Invocación de `statx()`

Para acceder al estado de un archivo, no se requieren permisos sobre el propio archivo, pero en el caso de `statx()` con una ruta, se requiere permiso de ejecución (búsqueda) en todos los directorios de `path` que conducen al archivo.

`statx()` utiliza `path`, `dirfd` y `flags` para identificar el archivo de destino de una de las formas siguientes:

Ruta absoluta

: Si `path` empieza por una barra (/), es una ruta absoluta que identifica el archivo de destino. En este caso se ignora `dirfd`.

Ruta relativa

: Si `path` es una cadena que empieza por un carácter distinto de una barra (/) y `dirfd` es `AT_FDCWD`, entonces `path` es una ruta relativa que se interpreta respecto del directorio de trabajo actual del proceso.

Ruta relativa a un directorio

: Si `path` es una cadena que empieza por un carácter distinto de una barra (/) y `dirfd` es un descriptor de archivo que hace referencia a un directorio, entonces `path` es una ruta relativa que se interpreta respecto del directorio al que hace referencia `dirfd`. (Véase `openat(2)` para una explicación de por qué esto resulta útil.)

Por descriptor de archivo

: Si `path` es una cadena vacía (o `NULL` desde Linux 6.11) y se especifica el indicador `AT_EMPTY_PATH` en `flags` (véase más abajo), el archivo de destino es aquel al que hace referencia el descriptor de archivo `dirfd`.

`flags` puede utilizarse para influir en una búsqueda basada en una ruta. El valor de `flags` se construye combinando mediante OR bit a bit cero o más de las constantes siguientes:

`AT_EMPTY_PATH`

: Si `path` es una cadena vacía (o `NULL` desde Linux 6.11), opera sobre el archivo al que hace referencia `dirfd` (que puede haberse obtenido mediante el indicador `O_PATH` de `open(2)`). En este caso, `dirfd` puede hacer referencia a cualquier tipo de archivo, no solo a un directorio.

: Si `dirfd` es `AT_FDCWD`, la llamada opera sobre el directorio de trabajo actual.

`AT_NO_AUTOMOUNT`

: No montar automáticamente el componente terminal («basename») de `path` si es un directorio que constituye un punto de automontaje. Esto permite al llamante obtener los atributos de un punto de automontaje (en vez de los de la ubicación que montaría). El indicador no tiene efecto si ya se ha efectuado un montaje sobre ese punto de montaje.

: El indicador `AT_NO_AUTOMOUNT` puede utilizarse en herramientas que exploran directorios para evitar el montaje automático masivo de un directorio de puntos de automontaje.

: Tanto `stat(2)` como `lstat(2)` y `fstatat(2)` actúan como si estuviese establecido `AT_NO_AUTOMOUNT`.

`AT_SYMLINK_NOFOLLOW`

: Si `path` es un enlace simbólico, no seguirlo: en su lugar, devolver información acerca del propio enlace, como hace `lstat(2)`.

`flags` también puede utilizarse para controlar el tipo de sincronización que realizará el núcleo al consultar un archivo situado en un sistema de archivos remoto. Esto se hace incorporando mediante OR bit a bit uno de los valores siguientes:

`AT_STATX_SYNC_AS_STAT`

: Hacer lo mismo que `stat(2)`. Este es el comportamiento predeterminado y depende en gran medida del sistema de archivos.

`AT_STATX_FORCE_SYNC`

: Forzar la sincronización de los atributos con el servidor. Esto puede requerir que un sistema de archivos de red realice un volcado de los datos pendientes de escritura (writeback) para obtener las marcas temporales correctas.

`AT_STATX_DONT_SYNC`

: No sincronizar nada, sino utilizar, si es posible, lo que el sistema tenga en caché. Esto puede significar que la información devuelta sea aproximada; sin embargo, en un sistema de archivos de red, puede evitarse un intercambio de ida y vuelta con el servidor, incluso si no se mantiene una concesión (lease).

El argumento `mask` de `statx()` se utiliza para indicar al núcleo qué campos interesan al llamante. `mask` es una combinación mediante OR bit a bit de las siguientes constantes:

| Constante | Campos solicitados |
| --- | --- |
| `STATX_TYPE` | `stx_mode & S_IFMT` |
| `STATX_MODE` | `stx_mode & ~S_IFMT` |
| `STATX_NLINK` | `stx_nlink` |
| `STATX_UID` | `stx_uid` |
| `STATX_GID` | `stx_gid` |
| `STATX_ATIME` | `stx_atime` |
| `STATX_MTIME` | `stx_mtime` |
| `STATX_CTIME` | `stx_ctime` |
| `STATX_INO` | `stx_ino` |
| `STATX_SIZE` | `stx_size` |
| `STATX_BLOCKS` | `stx_blocks` |
| `STATX_BASIC_STATS` | Todos los anteriores |
| `STATX_BTIME` | `stx_btime` |
| `STATX_ALL` | Equivale a `STATX_BASIC_STATS \| STATX_BTIME`. Está obsoleto y no debería utilizarse. |
| `STATX_MNT_ID` | `stx_mnt_id` (desde Linux 5.8) |
| `STATX_DIOALIGN` | `stx_dio_mem_align` y `stx_dio_offset_align` (desde Linux 6.1; la disponibilidad varía según el sistema de archivos) |
| `STATX_MNT_ID_UNIQUE` | `stx_mnt_id` único (desde Linux 6.8) |
| `STATX_SUBVOL` | `stx_subvol` (desde Linux 6.10; la disponibilidad varía según el sistema de archivos) |
| `STATX_WRITE_ATOMIC` | `stx_atomic_write_unit_min`, `stx_atomic_write_unit_max`, `stx_atomic_write_segments_max` y `stx_atomic_write_unit_max_opt` (desde Linux 6.11; la disponibilidad varía según el sistema de archivos) |
| `STATX_DIO_READ_ALIGN` | `stx_dio_read_offset_align` (desde Linux 6.14; la disponibilidad varía según el sistema de archivos) |

Téngase en cuenta que, en general, el núcleo **no** rechaza valores de `mask` distintos de los anteriores. (Para una excepción, véase `EINVAL` en Errores.) En lugar de ello, simplemente informa al llamante, mediante el campo `statx.stx_mask`, de qué valores admiten este núcleo y sistema de archivos. Por tanto, **no** se debe establecer sin más `mask` a `UINT_MAX` (todos los bits a uno), ya que en el futuro podrían utilizarse uno o más bits para especificar una ampliación del búfer.

### La información devuelta

La información de estado del archivo de destino se devuelve en la estructura `statx` a la que apunta `statxbuf`. Esta incluye `stx_mask`, que indica qué otra información se ha devuelto. `stx_mask` tiene el mismo formato que el argumento `mask`, y sus bits se establecen para indicar qué campos se han rellenado.

El núcleo puede devolver campos que no se hayan solicitado y puede no devolver campos que sí se hayan solicitado, según lo que admita el sistema de archivos subyacente. (Simplemente se pueden ignorar los campos que reciben valores sin haberse solicitado.) En cualquiera de los dos casos, `stx_mask` no será igual a `mask`.

Si un sistema de archivos no admite un campo o si este tiene un valor que no puede representarse (por ejemplo, un archivo de un tipo poco habitual), se pondrá a cero el bit de máscara correspondiente a ese campo en `stx_mask`, incluso si el usuario lo solicitó, y, si se dispone de él, se introducirá un valor ficticio por motivos de compatibilidad (por ejemplo, en ciertas circunstancias pueden especificarse un UID y un GID ficticios al montar).

Un sistema de archivos también puede rellenar campos que el llamante no solicitó si dispone de valores para ellos y la información está disponible sin coste adicional. Si esto sucede, se establecerán los bits correspondientes en `stx_mask`.

**Nota:** por razones de rendimiento y simplicidad, distintos campos de la estructura `statx` pueden contener información de estado correspondiente a distintos instantes durante la ejecución de la llamada al sistema. Por ejemplo, si otro proceso modifica `stx_mode` o `stx_uid` mediante una llamada a `chmod(2)` o `chown(2)`, `stat()` podría devolver el valor anterior de `stx_mode` junto con el nuevo valor de `stx_uid`, o el valor anterior de `stx_uid` junto con el nuevo valor de `stx_mode`.

Aparte de `stx_mask` (descrito anteriormente), los campos de la estructura `statx` son:

`stx_blksize`

: El tamaño de bloque «preferido» para una E/S eficiente en el sistema de archivos. (Escribir en un archivo en fragmentos más pequeños puede provocar una operación ineficiente de lectura, modificación y reescritura.)

`stx_attributes`

: Información adicional sobre el estado del archivo (véase más abajo).

`stx_nlink`

: El número de enlaces duros del archivo.

`stx_uid`

: Este campo contiene el identificador de usuario del propietario del archivo.

`stx_gid`

: Este campo contiene el identificador del grupo propietario del archivo.

`stx_mode`

: El tipo y el modo del archivo. Véase `inode(7)` para más detalles.

`stx_ino`

: El número de inodo del archivo.

`stx_size`

: El tamaño del archivo (si es un archivo regular o un enlace simbólico) en bytes. El tamaño de un enlace simbólico es la longitud de la ruta que contiene, sin contar el byte nulo final.

`stx_blocks`

: El número de bloques asignados al archivo en el soporte de almacenamiento, en unidades de 512 bytes. (Puede ser menor que `stx_size/512` cuando el archivo tiene huecos.)

`stx_attributes_mask`

: Una máscara que indica qué bits de `stx_attributes` admiten el VFS y el sistema de archivos.

`stx_atime`

: La marca temporal del último acceso al archivo.

`stx_btime`

: La marca temporal de creación del archivo.

`stx_ctime`

: La marca temporal del último cambio de estado del archivo.

`stx_mtime`

: La marca temporal de la última modificación del archivo.

`stx_dev_major`, `stx_dev_minor`

: El dispositivo en el que reside este archivo (inodo).

`stx_rdev_major`, `stx_rdev_minor`

: El dispositivo que este archivo (inodo) representa si es un archivo de tipo dispositivo de bloques o de caracteres.

`stx_mnt_id`

: Si se utiliza `STATX_MNT_ID`, este es el identificador del montaje que contiene el archivo. Es el mismo número que devuelve `name_to_handle_at(2)` y corresponde al número del primer campo de uno de los registros de `/proc/self/mountinfo`.

: Si se utiliza `STATX_MNT_ID_UNIQUE`, este es el identificador único del montaje que contiene el archivo. Es el número que devuelve `listmount(2)` y el identificador utilizado para consultar el montaje mediante `statmount(2)`. Se garantiza que no se reutilizará mientras el sistema esté en funcionamiento.

`stx_dio_mem_align`

: La alineación (en bytes) requerida para los búferes de memoria del usuario en la E/S directa (`O_DIRECT`) sobre este archivo, o 0 si no se admite E/S directa en este archivo.

: `STATX_DIOALIGN` (`stx_dio_mem_align` y `stx_dio_offset_align`) está admitido en dispositivos de bloques desde Linux 6.1. La disponibilidad para archivos regulares varía según el sistema de archivos; ext4, f2fs y xfs lo admiten desde Linux 6.1.

`stx_dio_offset_align`

: La alineación (en bytes) requerida para los desplazamientos de archivo y las longitudes de los segmentos de E/S en la E/S directa (`O_DIRECT`) sobre este archivo, o 0 si no se admite E/S directa en él. Solo será distinto de cero si `stx_dio_mem_align` es distinto de cero, y viceversa.

`stx_dio_read_offset_align`

: La alineación (en bytes) requerida para los desplazamientos de archivo y las longitudes de los segmentos de E/S en las lecturas mediante E/S directa (`O_DIRECT`) sobre este archivo. Si es cero, el límite de `stx_dio_offset_align` se aplica también a las lecturas. Si es distinto de cero, este valor debe ser menor o igual que `stx_dio_offset_align`, que debe proporcionar el sistema de archivos si lo solicita la aplicación. Este valor no afecta a la alineación de memoria de `stx_dio_mem_align`.

: `STATX_DIO_READ_ALIGN` (`stx_dio_offset_align`) está admitido por xfs para archivos regulares desde Linux 6.14.

`stx_subvol`

: Número del subvolumen del archivo actual.

: Los subvolúmenes son directorios especiales, es decir, forman una estructura de árbol que puede recorrerse recursivamente. La disponibilidad varía según el sistema de archivos; bcachefs y btrfs lo admiten desde Linux 6.10.

`stx_atomic_write_unit_min`, `stx_atomic_write_unit_max`

: Los tamaños mínimo y máximo (en bytes) admitidos para la E/S directa (`O_DIRECT`) sobre el archivo cuando se va a escribir con protección frente a escrituras desgarradas (torn-write protection). Se garantiza que cada uno de estos valores es una potencia de 2.

: `STATX_WRITE_ATOMIC` (`stx_atomic_write_unit_min`, `stx_atomic_write_unit_max` y `stx_atomic_write_segments_max`) está admitido en dispositivos de bloques desde Linux 6.11. La disponibilidad para archivos regulares varía según el sistema de archivos; xfs y ext4 lo admiten desde Linux 6.13.

`stx_atomic_write_unit_max_opt`

: El tamaño máximo (en bytes) optimizado para las escrituras emitidas con protección frente a escrituras desgarradas. Si es distinto de cero, este valor no será mayor que `stx_atomic_write_unit_max` ni menor que `stx_atomic_write_unit_min`. Un valor de cero indica que `stx_atomic_write_unit_max` es el límite optimizado. Las escrituras pueden ser más lentas cuando su tamaño supera `stx_atomic_write_unit_max_opt` (si este es distinto de cero).

`stx_atomic_write_segments_max`

: El número máximo de elementos de un array de vectores para una escritura con protección frente a escrituras desgarradas habilitada. Véase el indicador `RWF_ATOMIC` de `pwritev2(2)`.

Para más información sobre los campos anteriores, véase `inode(7)`.

### Atributos de archivo

El campo `stx_attributes` contiene un conjunto de indicadores combinados mediante OR bit a bit que indican atributos adicionales del archivo. Téngase en cuenta que ningún atributo que no esté indicado como admitido por `stx_attributes_mask` tiene aquí un valor utilizable. Los bits de `stx_attributes_mask` se corresponden bit a bit con los de `stx_attributes`.

Los indicadores son los siguientes:

`STATX_ATTR_COMPRESSED`

: El archivo está comprimido por el sistema de archivos y acceder a él puede requerir recursos adicionales.

`STATX_ATTR_IMMUTABLE`

: El archivo no puede modificarse: no puede eliminarse ni renombrarse, no pueden crearse enlaces duros al archivo y no pueden escribirse datos en él. Véase `chattr(1)`.

`STATX_ATTR_APPEND`

: El archivo solo puede abrirse en modo de anexado para escribir. No se permite la escritura de acceso aleatorio. Véase `chattr(1)`.

`STATX_ATTR_NODUMP`

: El archivo no es candidato a una copia de seguridad cuando se ejecuta un programa de copias de seguridad como `dump(8)`. Véase `chattr(1)`.

`STATX_ATTR_ENCRYPTED`

: Se necesita una clave para que el sistema de archivos cifre el archivo.

`STATX_ATTR_VERITY` (desde Linux 5.5)

: El archivo tiene habilitado fs-verity. No puede escribirse en él y todas sus lecturas se verificarán utilizando un hash criptográfico que abarca el archivo completo (por ejemplo, mediante un árbol de Merkle).

`STATX_ATTR_WRITE_ATOMIC` (desde Linux 6.11)

: El archivo admite protección frente a escrituras desgarradas.

`STATX_ATTR_DAX` (desde Linux 5.8)

: El archivo se encuentra en estado DAX (acceso directo de la CPU). El estado DAX intenta minimizar los efectos de la caché de software tanto en la E/S como en los mapeos de memoria de este archivo. Requiere un sistema de archivos configurado para admitir DAX.

: DAX presupone generalmente que todos los accesos se realizan mediante instrucciones de carga y almacenamiento de la CPU, lo que puede minimizar la sobrecarga para los accesos pequeños, pero puede afectar negativamente a la utilización de la CPU en transferencias grandes.

: La E/S del archivo se realiza directamente desde y hacia búferes del espacio de usuario, y la E/S mediante memoria mapeada puede realizarse con mapeos de memoria directos que eluden la caché de páginas del núcleo.

: Aunque la propiedad DAX tiende a que los datos se transfieran de forma síncrona, no ofrece las mismas garantías que el indicador `O_SYNC` (véase `open(2)`), con el que los datos y los metadatos necesarios se transfieren conjuntamente.

: Un archivo DAX puede admitir el mapeo con el indicador `MAP_SYNC`, que permite a un programa utilizar instrucciones de vaciado de la caché de la CPU para hacer persistentes las operaciones de almacenamiento de la CPU sin un `fsync(2)` explícito. Véase `mmap(2)` para más información.

`STATX_ATTR_MOUNT_ROOT` (desde Linux 5.8)

: El archivo es la raíz de un montaje.

## Valor de retorno

En caso de éxito se devuelve cero. En caso de error se devuelve -1 y se establece `errno` para indicar el error.

## Errores

`EACCES`

: Se deniega el permiso de búsqueda en uno de los directorios que forman el prefijo de `path`. (Véase también `path_resolution(7)`.)

`EBADF`

: `path` es una ruta relativa, pero `dirfd` no es ni `AT_FDCWD` ni un descriptor de archivo válido.

`EFAULT`

: `path` o `statxbuf` apunta a una posición fuera del espacio de direcciones accesible del proceso o es `NULL` (salvo que, desde Linux 6.11, si se especifica `AT_EMPTY_PATH` en `flags`, se permite que `path` sea `NULL`).

`EINVAL`

: Indicador no válido especificado en `flags`.

`EINVAL`

: Indicador reservado especificado en `mask`. (Actualmente existe un indicador de este tipo, designado por la constante `STATX__RESERVED`, de valor `0x80000000U`.)

`ELOOP`

: Se encontraron demasiados enlaces simbólicos al recorrer la ruta.

`ENAMETOOLONG`

: `path` es demasiado larga.

`ENOENT`

: Un componente de `path` no existe, o bien `path` es una cadena vacía y no se especificó `AT_EMPTY_PATH` en `flags`.

`ENOMEM`

: Memoria agotada (es decir, memoria del núcleo).

`ENOTDIR`

: Un componente del prefijo de `path` no es un directorio, o `path` es una ruta relativa y `dirfd` es un descriptor de archivo que hace referencia a un archivo que no es un directorio.

## Estándares

Linux.

## Historia

Linux 4.11, glibc 2.28.

## Véase también

`ls(1)`, `stat(1)`, `access(2)`, `chmod(2)`, `chown(2)`, `name_to_handle_at(2)`, `readlink(2)`, `stat(2)`, `utime(2)`, `proc(5)`, `capabilities(7)`, `inode(7)`, `symlink(7)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->

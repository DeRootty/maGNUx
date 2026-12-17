# ioctl_fsmap(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/ioctl_fsmap.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2017, Oracle; Copyright, the authors of the Linux man-pages project. Licencia original: [GPL-2.0-or-later](licencias/GPL-2.0-or-later.txt)

Fuente exacta: `man/man2/ioctl_fsmap.2`; SHA-256 `19da39fdd40b366cc37775fec17cd80c923998d8ffa021f6a2e21d268da06b3f`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 10; segmentos con conservación literal por fragmentos: 2.

## Nombre

`ioctl_fsmap, FS_IOC_GETFSMAP` - recuperar el diseño físico del sistema de archivos

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <linux/fsmap.h>  /* Definition of FS_IOC_GETFSMAP,
                             FM?_OF_*, and *FMR_OWN_* constants */
#include <sys/ioctl.h>
```

```
int ioctl(int fd, FS_IOC_GETFSMAP, struct fsmap_head * arg);
```

## Descripción

Esta operación `ioctl(2)` recupera cartografías de extensión física para un sistema de archivos. Esta información se puede utilizar para descubrir qué archivos se mapean a un bloque físico, examinar el espacio libre, o encontrar bloques malos conocidos, entre otras cosas.

El único argumento a esta operación debe ser un puntero a un solo `struct fsmap_head`:

```
struct fsmap {

    __u32 fmr_device;      /* Device ID */

    __u32 fmr_flags;       /* Mapping flags */

    __u64 fmr_physical;    /* Device offset of segment */

    __u64 fmr_owner;       /* Owner ID */

    __u64 fmr_offset;      /* File offset of segment */

    __u64 fmr_length;      /* Length of segment */

    __u64 fmr_reserved[3]; /* Must be zero */
};
struct fsmap_head {

    __u32 fmh_iflags;       /* Control flags */

    __u32 fmh_oflags;       /* Output flags */

    __u32 fmh_count;        /* # of entries in array including input */

    __u32 fmh_entries;      /* # of entries filled in (output) */

    __u64 fmh_reserved[6];  /* Must be zero */

    struct fsmap fmh_keys[2];  /* Low and high keys for

                                  the mapping search */

    struct fsmap fmh_recs[];   /* Returned records */
};
```

Los dos elementos de matriz `fmh_keys` especifican la clave de mapeo inverso más baja y más alta para la que la aplicación quisiera información de asignación física. Una clave de cartografía inversa consiste en el tuple (dispositivo, bloque, propietario, offset). Los campos de propietario y offset son parte de la clave porque algunos sistemas de archivos soportan compartir bloques físicos entre múltiples archivos y por lo tanto pueden devolver múltiples cartografías para un bloque físico dado.

Los mapeos del sistema de archivos se copian en el array `fmh_recs`, que inmediatamente sigue los datos del encabezado.

### Campos de struct `fsmap_head`

El campo `fmh_iflags` es una máscara de bits que se pasa al núcleo para alterar la salida. No hay indicadores actualmente definidas, por lo que el callador debe establecer este valor a cero.

El campo `fmh_oflags` es una máscara de indicadores fijadas por el núcleo en relación con las asignaciones devueltas. Si `FMH_OF_DEV_T` está establecido, entonces el campo `fmr_device` representa una estructura `dev_t` que contiene los números principales y menores del dispositivo de bloque.

El campo `fmh_count` contiene el número de elementos en el array que se pasa al núcleo. Si este valor es 0, `fmh_entries` se establecerá al número de registros que habrían sido devueltos si el array hubiera sido suficientemente grande; no se devolverá información de asignación.

El campo `fmh_entries` contiene el número de elementos en el array `fmh_recs` que contienen información útil.

Los campos `fmh_reserved` deben ser fijados a cero.

### Llaves

Los dos registros clave en `fsmap_head.fmh_keys` especificar los registros de menor y mayor extensión en el espacio clave que el callador quiere devuelto. Un sistema de archivos que puede compartir bloques entre archivos que probablemente requiere el tuple (`device`, `physical`, `owner`, `offset`, `flags`) para indexar un registro de mapas de sistemas de archivos. Los sistemas de archivos clásicos no compartidos pueden identificar cualquier registro con sólo (`device`, `physical`, `flags`). Por ejemplo, si la tecla baja se establece a (8:0, 36864, 0, 0, 0), el sistema de archivos sólo devolverá los registros de las extensiones que comiencen o superior 36 KiB en disco. Si la tecla alta se establece a (8:0, 1048576, 0, 0, 0), sólo los registros abajo 1 MiB será devuelto. El formato de `fmr_device` en las teclas debe coincidir con el formato del mismo campo en los registros de salida, según se define a continuación. Por convención, el campo `fsmap_head.fmh_keys[0]` debe contener la tecla baja y `fsmap_head.fmh_keys[1]` debe contener la llave alta para la operación.

Para mayor comodidad, si `fmr_length` se establece en la tecla baja, se añadirá a `fmr_block` o `fmr_offset` según corresponda. El callador puede aprovechar esta sutileza para configurar llamadas posteriores mediante la copia `fsmap_head.fmh_recs[fsmap_head.fmh_entries - 1]` en la tecla baja. La función `fsmap_advance` (definida en `linux/fsmap.h`) proporciona esta funcionalidad.

### Campos de estructura fsmap

El campo `fmr_device` identifica de forma única el dispositivo de almacenamiento subyacente. Si el indicador `FMH_OF_DEV_T` se establece en el campo `fmh_oflags` del encabezado, este campo contiene un `dev_t` del que se pueden extraer números mayores y menores. Si el indicador no está fijada, este campo contiene un valor que debe ser único para cada dispositivo de almacenamiento único.

El campo `fmr_physical` contiene la dirección de disco de la extensión en bytes.

El campo `fmr_owner` contiene el propietario del alcance. Este es un número de inodo a menos que `FMR_OF_SPECIAL_OWNER` se establezca en el campo `fmr_flags`, en cuyo caso el valor es determinado por el sistema de archivos. Vea la sección abajo sobre los valores del propietario para más detalles.

El campo `fmr_offset` contiene la dirección lógica en el registro de asignación en bytes. Este campo no tiene sentido si los indicadores `FMR_OF_SPECIAL_OWNER` o `FMR_OF_EXTENT_MAP` se establecen en `fmr_flags`.

El campo `fmr_length` contiene la longitud de la extensión en bytes.

El campo `fmr_flags` es una máscara de medida de indicadores estatales. Los bits son:

`FMR_OF_PREALLOC`

: El alcance se asigna pero aún no está escrito.

`FMR_OF_ATTR_FORK`

: Esta extensión contiene datos de atributos extendidos.

`FMR_OF_EXTENT_MAP`

: Esta extensión contiene información de mapa de extensión para el propietario.

`FMR_OF_SHARED`

: Parte de este alcance puede ser compartido.

`FMR_OF_SPECIAL_OWNER`

: El campo `fmr_owner` contiene un valor especial en lugar de un número de inodo.

`FMR_OF_LAST`

: Este es el último registro en el conjunto de datos.

El campo `fmr_reserved` se establecerá a cero.

### Valores de propiedad

En general, el valor del campo `fmr_owner` para las extensiones no metadatas debe ser un número inodo. Sin embargo, los sistemas de archivos no tienen la obligación de informar números inode; pueden en cambio informar `FMR_OWN_UNKNOWN` si el número de inodo no puede recuperarse fácilmente, si el callador carece de privilegio suficiente, si el sistema de archivos no soporta números de inodo estables, o por cualquier otra razón. Si un sistema de archivos desea condicionar la notificación de números de inodo basados en capacidades de proceso, se insta enérgicamente a que la capacidad `CAP_SYS_ADMIN` se utilice para este propósito.

Los siguientes valores especiales de propietario son genéricos para todos los sistemas de archivos:

`FMR_OWN_FREE`

: Espacio libre.

`FMR_OWN_UNKNOWN`

: Esta medida está en uso pero su propietario no es conocido o no se recupera fácilmente.

`FMR_OWN_METADATA`

: Esta medida es metadatos de sistemas de archivos.

`XFS` puede devolver los siguientes valores especiales de propietario:

`XFS_FMR_OWN_FREE`

: Espacio libre.

`XFS_FMR_OWN_UNKNOWN`

: Esta medida está en uso pero su propietario no es conocido o no se recupera fácilmente.

`XFS_FMR_OWN_FS`

: Metadatos de sistema de archivos estáticos que existe en una dirección fija. Estos son el superblock AG, el `AGF`, el `AGFL`, y los encabezados `AGI`.

`XFS_FMR_OWN_LOG`

: La revista del sistema de archivos.

`XFS_FMR_OWN_AG`

: Metadatos de grupo de alojamiento, como los árboles libres del espacio y los bloques de cartografía inversa.

`XFS_FMR_OWN_INOBT`

: Los árboles de inodo y libre de inodo.

`XFS_FMR_OWN_INODES`

: No hay registros.

`XFS_FMR_OWN_REFC`

: Información de referencia.

`XFS_FMR_OWN_COW`

: Esta medida se utiliza para preparar una copia-en-escritura.

`XFS_FMR_OWN_DEFECTIVE:`

: Esta medida ha sido marcada defectuosa ya sea por el sistema de archivos o el dispositivo subyacente.

ext4 puede devolver los siguientes valores especiales del propietario:

`EXT4_FMR_OWN_FREE`

: Espacio libre.

`EXT4_FMR_OWN_UNKNOWN`

: Esta medida está en uso pero su propietario no es conocido o no se recupera fácilmente.

`EXT4_FMR_OWN_FS`

: Metadatos de sistema de archivos estaticos que existe en una dirección fija. Este es el superblock y los descriptores del grupo.

`EXT4_FMR_OWN_LOG`

: La revista del sistema de archivos.

`EXT4_FMR_OWN_INODES`

: No hay registros.

`EXT4_FMR_OWN_BLKBM`

: Mapa de bits bloque.

`EXT4_FMR_OWN_INOBM`

: Inode bit map.

## Valor de retorno

En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

## Errores

El error colocado en `errno` puede ser uno de, pero no se limita a, el siguiente:

`EBADF`

: `fd` no está abierto para la lectura.

`EBADMSG`

: El sistema de archivos ha detectado un error de suma de comprobación en los metadatos.

`EFAULT`

: El puntero pasó no fue mapeado a una dirección de memoria válida.

`EINVAL`

: El array no es lo suficientemente largo, las teclas no apuntan a una parte válida del sistema de archivos, los puntos clave bajos a un punto más alto en el espacio de dirección de almacenamiento físico del sistema de archivos que la clave alta, o un valor no cero fue pasado en uno de los campos que debe ser cero.

`ENOMEM`

: Memoria insuficiente para procesar la operación.

`EOPNOTSUPP`

: El sistema de archivos no admite esta operación.

`EUCLEAN`

: Los metadatos del sistema de archivos son corruptos y necesitan reparación.

## Estándares

Linux.

No todos los sistemas de archivos lo apoyan.

## Historia

Linux 4.12.

## Ejemplos

Vea `io/fsmap.c` en la distribución `xfsprogs` para un programa de muestra.

## Véase también

`ioctl(2)`

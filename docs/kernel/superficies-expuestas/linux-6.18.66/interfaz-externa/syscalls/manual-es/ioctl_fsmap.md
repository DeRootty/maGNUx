# ioctl_fsmap(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/ioctl_fsmap.2) · [Fuentes](../fuentes-man-pages.md)

**Cotejo directo completo por asistente, 22-12-2026 (CD-20261222-115). Revisión semántica humana pendiente.** Traducción inicial automática del 17-12-2026; cotejada y rectificada frente al original roff, conservando los bloques literales. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original. [Registro del cotejo](auditoria-semantica/cotejo-directo-115.md).

Autoría: Copyright 2017, Oracle; Copyright, the authors of the Linux man-pages project. Licencia original: [GPL-2.0-or-later](licencias/GPL-2.0-or-later.txt)

Fuente exacta: `man/man2/ioctl_fsmap.2`; SHA-256 `19da39fdd40b366cc37775fec17cd80c923998d8ffa021f6a2e21d268da06b3f`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 10; segmentos con conservación literal por fragmentos: 2.

## Nombre

`ioctl_fsmap, FS_IOC_GETFSMAP` — obtener la disposición física del sistema de archivos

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

Esta operación `ioctl(2)` obtiene las correspondencias de las extensiones físicas de un sistema de archivos. Esta información puede utilizarse, entre otras cosas, para descubrir qué archivos están mapeados a un bloque físico, examinar el espacio libre o encontrar bloques defectuosos conocidos.

El único argumento de esta operación debe ser un puntero a una única estructura `struct fsmap_head`:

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

Los dos elementos del array `fmh_keys` especifican la clave de mapeo inverso inferior y la superior para las que la aplicación desea obtener información del mapeo físico. Una clave de mapeo inverso consta de la tupla (dispositivo, bloque, propietario, desplazamiento). Los campos de propietario y desplazamiento forman parte de la clave porque algunos sistemas de archivos permiten compartir bloques físicos entre varios archivos y, por tanto, pueden devolver varios mapeos para un mismo bloque físico.

Los mapeos del sistema de archivos se copian al array `fmh_recs`, que sigue inmediatamente a los datos de cabecera.

### Campos de `struct fsmap_head`

El campo `fmh_iflags` es una máscara de bits que se pasa al núcleo para modificar la salida. Actualmente no hay ningún indicador definido, por lo que el llamante debe establecer este valor a cero.

El campo `fmh_oflags` es una máscara de bits de indicadores que establece el núcleo acerca de los mapeos devueltos. Si se establece `FMH_OF_DEV_T`, el campo `fmr_device` representa una estructura `dev_t` que contiene los números mayor y menor del dispositivo de bloques.

El campo `fmh_count` contiene el número de elementos del array que se pasa al núcleo. Si este valor es 0, se establecerá `fmh_entries` al número de registros que se habrían devuelto si el array hubiera sido suficientemente grande; no se devolverá información de mapeo.

El campo `fmh_entries` contiene el número de elementos del array `fmh_recs` que contienen información útil.

Los campos `fmh_reserved` deben establecerse a cero.

### Claves

Los dos registros de clave de `fsmap_head.fmh_keys` especifican los registros de extensión inferior y superior del espacio de claves que el llamante desea que se devuelvan. Un sistema de archivos capaz de compartir bloques entre archivos probablemente requiere la tupla (`device`, `physical`, `owner`, `offset`, `flags`) para indexar de forma unívoca cualquier registro de mapeo del sistema de archivos. Los sistemas de archivos clásicos que no comparten bloques podrían ser capaces de identificar cualquier registro únicamente con (`device`, `physical`, `flags`). Por ejemplo, si la clave inferior se establece a (8:0, 36864, 0, 0, 0), el sistema de archivos solo devolverá registros de extensiones que comiencen en 36 KiB o más adelante en el disco. Si la clave superior se establece a (8:0, 1048576, 0, 0, 0), solo se devolverán los registros situados por debajo de 1 MiB. El formato de `fmr_device` en las claves debe coincidir con el formato de ese mismo campo en los registros de salida, según se define más adelante. Por convención, el campo `fsmap_head.fmh_keys[0]` debe contener la clave inferior y `fsmap_head.fmh_keys[1]` debe contener la clave superior de la operación.

Por comodidad, si se establece `fmr_length` en la clave inferior, se añadirá a `fmr_block` o a `fmr_offset`, según corresponda. El llamante puede aprovechar este detalle para preparar llamadas posteriores copiando `fsmap_head.fmh_recs[fsmap_head.fmh_entries - 1]` a la clave inferior. La función `fsmap_advance` (definida en `linux/fsmap.h`) proporciona esta funcionalidad.

### Campos de `struct fsmap`

El campo `fmr_device` identifica de forma unívoca el dispositivo de almacenamiento subyacente. Si se establece el indicador `FMH_OF_DEV_T` en el campo `fmh_oflags` de la cabecera, este campo contiene un `dev_t` del que pueden extraerse los números mayor y menor. Si el indicador no está establecido, este campo contiene un valor que debe ser único para cada dispositivo de almacenamiento distinto.

El campo `fmr_physical` contiene la dirección de la extensión en el disco, en bytes.

El campo `fmr_owner` contiene el propietario de la extensión. Se trata de un número de inodo salvo si se establece `FMR_OF_SPECIAL_OWNER` en el campo `fmr_flags`, en cuyo caso el valor lo determina el sistema de archivos. Véase más adelante la sección sobre valores de propietario para más detalles.

El campo `fmr_offset` contiene la dirección lógica del registro de mapeo, en bytes. Este campo carece de significado si se establecen los indicadores `FMR_OF_SPECIAL_OWNER` o `FMR_OF_EXTENT_MAP` en `fmr_flags`.

El campo `fmr_length` contiene la longitud de la extensión, en bytes.

El campo `fmr_flags` es una máscara de bits de indicadores de estado de la extensión. Los bits son:

`FMR_OF_PREALLOC`

: La extensión está asignada, pero todavía no se ha escrito en ella.

`FMR_OF_ATTR_FORK`

: Esta extensión contiene datos de atributos extendidos.

`FMR_OF_EXTENT_MAP`

: Esta extensión contiene información del mapa de extensiones del propietario.

`FMR_OF_SHARED`

: Algunas partes de esta extensión pueden estar compartidas.

`FMR_OF_SPECIAL_OWNER`

: El campo `fmr_owner` contiene un valor especial en lugar de un número de inodo.

`FMR_OF_LAST`

: Es el último registro del conjunto de datos.

El campo `fmr_reserved` se establecerá a cero.

### Valores de propietario

En general, el valor del campo `fmr_owner` para extensiones que no sean de metadatos debería ser un número de inodo. Sin embargo, los sistemas de archivos no tienen la obligación de comunicar números de inodo; en su lugar pueden comunicar `FMR_OWN_UNKNOWN` si el número de inodo no puede recuperarse fácilmente, si el llamante carece de privilegios suficientes, si el sistema de archivos no admite números de inodo estables o por cualquier otro motivo. Si un sistema de archivos desea condicionar la comunicación de números de inodo a las capacidades del proceso, se recomienda encarecidamente utilizar la capacidad `CAP_SYS_ADMIN` para este fin.

Los siguientes valores especiales de propietario son genéricos para todos los sistemas de archivos:

`FMR_OWN_FREE`

: Espacio libre.

`FMR_OWN_UNKNOWN`

: Esta extensión está en uso, pero se desconoce su propietario o no puede recuperarse fácilmente.

`FMR_OWN_METADATA`

: Esta extensión contiene metadatos del sistema de archivos.

XFS puede devolver los siguientes valores especiales de propietario:

`XFS_FMR_OWN_FREE`

: Espacio libre.

`XFS_FMR_OWN_UNKNOWN`

: Esta extensión está en uso, pero se desconoce su propietario o no puede recuperarse fácilmente.

`XFS_FMR_OWN_FS`

: Metadatos estáticos del sistema de archivos que existen en una dirección fija. Se trata del superbloque del grupo de asignación (AG) y las cabeceras AGF, AGFL y AGI.

`XFS_FMR_OWN_LOG`

: El registro de transacciones (journal) del sistema de archivos.

`XFS_FMR_OWN_AG`

: Metadatos del grupo de asignación, como los árboles B de espacio libre y los árboles B de mapeo inverso.

`XFS_FMR_OWN_INOBT`

: Los árboles B de inodos y de inodos libres.

`XFS_FMR_OWN_INODES`

: Registros de inodos.

`XFS_FMR_OWN_REFC`

: Información de recuento de referencias.

`XFS_FMR_OWN_COW`

: Esta extensión se utiliza para preparar una copia en escritura.

`XFS_FMR_OWN_DEFECTIVE`:

: Esta extensión ha sido marcada como defectuosa por el sistema de archivos o por el dispositivo subyacente.

ext4 puede devolver los siguientes valores especiales de propietario:

`EXT4_FMR_OWN_FREE`

: Espacio libre.

`EXT4_FMR_OWN_UNKNOWN`

: Esta extensión está en uso, pero se desconoce su propietario o no puede recuperarse fácilmente.

`EXT4_FMR_OWN_FS`

: Metadatos estáticos del sistema de archivos que existen en una dirección fija. Se trata del superbloque y los descriptores de grupo.

`EXT4_FMR_OWN_LOG`

: El registro de transacciones (journal) del sistema de archivos.

`EXT4_FMR_OWN_INODES`

: Registros de inodos.

`EXT4_FMR_OWN_BLKBM`

: Mapa de bits de bloques.

`EXT4_FMR_OWN_INOBM`

: Mapa de bits de inodos.

## Valor de retorno

En caso de error se devuelve -1 y se establece `errno` para indicar el error.

## Errores

El error establecido en `errno` puede ser, entre otros, uno de los siguientes:

`EBADF`

: `fd` no está abierto para lectura.

`EBADMSG`

: El sistema de archivos ha detectado un error de suma de comprobación en los metadatos.

`EFAULT`

: El puntero pasado no estaba mapeado a una dirección de memoria válida.

`EINVAL`

: El array no tiene longitud suficiente, las claves no apuntan a una parte válida del sistema de archivos, la clave inferior apunta a un punto más alto en el espacio de direcciones de almacenamiento físico del sistema de archivos que la clave superior, o se ha pasado un valor distinto de cero en uno de los campos que deben ser cero.

`ENOMEM`

: Memoria insuficiente para procesar la operación.

`EOPNOTSUPP`

: El sistema de archivos no admite esta operación.

`EUCLEAN`

: Los metadatos del sistema de archivos están corruptos y necesitan reparación.

## Estándares

Linux.

No todos los sistemas de archivos admiten esta operación.

## Historia

Linux 4.12.

## Ejemplos

Véase `io/fsmap.c` en la distribución `xfsprogs` para un programa de ejemplo.

## Véase también

`ioctl(2)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->

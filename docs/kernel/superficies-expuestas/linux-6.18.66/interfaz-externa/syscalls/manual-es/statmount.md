# statmount(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/statmount.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/statmount.2`; SHA-256 `f63ae0ee07329fdec7f08eb496fb48cad7753d8942f7ba9c30819eca38070ad0`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 8; segmentos con conservación literal por fragmentos: 1.

## Nombre

`statmount` - obtener un estado de montaje

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <linux/mount.h>  /* Definition of STATMOUNT_* constants */
#include <unistd.h>
```

```
int syscall(SYS_statmount, struct mnt_id_req *req,
            struct statmount *smbuf, size_t bufsize,
            unsigned int flags);
```

```
#include <linux/mount.h>
```

```
struct mnt_id_req {
    __u32  size;        /* sizeof(struct mnt_id_req) */
    union {
        __u32  mnt_ns_fd;  /* fd of mnt_ns to query the mnt_id in */
        __u32  mnt_fd;     /* fd on the mount being queried */
    };
    __u64  mnt_id;      /* The mnt_id being queried */
    __u64  param;       /* ORed combination of the STATMOUNT_ constants */
    __u32  mnt_ns_id;   /* The id of mnt_ns to query the mnt_id in */
};
```

```
struct statmount {
    __u32  size;
    __u32  mnt_opts;
    __u64  mask;
    __u32  sb_dev_major;
    __u32  sb_dev_minor;
    __u64  sb_magic;
    __u32  sb_flags;
    __u32  fs_type;
    __u64  mnt_id;
    __u64  mnt_parent_id;
    __u32  mnt_id_old;
    __u32  mnt_parent_id_old;
    __u64  mnt_attr;
    __u64  mnt_propagation;
    __u64  mnt_peer_group;
    __u64  mnt_master;
    __u64  propagate_from;
    __u32  mnt_root;
    __u32  mnt_point;
    __u64  mnt_ns_id;
    __u32  fs_subtype;
    __u32  sb_source;
    __u32  opt_num;
    __u32  opt_array;
    __u32  opt_sec_num;
    __u32  opt_sec_array;
    __u32  mnt_uidmap_num;
    __u32  mnt_uidmap;
    __u32  mnt_gidmap_num;
    __u32  mnt_gidmap;
    __u64  supported_mask;
    char   str[];
};
```

`Note`: glibc no proporciona envoltura para `statmount()`, necesitando el uso de `syscall(2)`.

## Descripción

Para acceder a la categoría de montaje, el callador debe tener `CAP_SYS_ADMIN` en el espacio de nombres de usuario. En caso de acceder a un montaje en un espacio de nombres de montaje extranjero (espejado a través de `req.mnt_ns_id` o `req.mnt_ns_fd`), el espacio de nombres de montaje extranjero debe ser hijo del espacio de nombres actual.

Esta función devuelve información sobre un montaje, almacenando en el búfer apuntado por `smbuf`. El búfer devuelto es un estatmount de estructura que es de tamaño `bufsize` con los campos rellenados como se describe a continuación. `flags` debe ser 0 o `STATMOUNT_BY_FD`.

(Nota que el espacio reservado y el relleno se omite.)

### La estructura `mnt_id_req`

`req.size` es utilizado por el kernel para determinar en qué `struct mnt_id_req` se está pasando; siempre debe ser fijado a `sizeof(struct mnt_id_req)`.

`req.mnt_ns_fd` se puede obtener desde `PIDFD_GET_MNT_NAMESPACE` `ioctl(2)` operación o abriendo un descriptor de archivos a `/proc/`pid`/ns/mnt` y se utiliza para especificar un espacio de nombres de montaje extranjero en el que se puede consultar `req.mnt_id` (desde Linux 6.18).

`req.mnt_fd` es un descriptor de archivos en un montaje. Si se especifica el indicador `STATMOUNT_BY_FD`, `req.mnt_id` y `req.mnt_ns_id` son ceroed, la función devolverá información sobre el montaje del descriptor de archivos está en (ya que Linux 7.0).

El fd también puede estar en un montaje que ha sido lazimente sin montar (ver `umount2(2)` con `MNT_DETACH`). En este caso, `STATMOUNT_MNT_POINT` y `STATMOUNT_MNT_NS_ID` serán sin montar, ya que un montaje no montado ya no es parte del sistema de archivos.

`req.mnt_id` se puede obtener desde `statx(2)` utilizando `STATX_MNT_ID_UNIQUE` o desde `listmount(2)` y se utiliza como identificador para consultar el estado del punto de montaje deseado.

`req.param` se utiliza para decirle al núcleo que campos el callador está interesado en. Es una combinación ORed de las siguientes constantes

|  |  |
| --- | --- |
| `STATMOUNT_SB_BASIC` | /` Want/got sb_` */ |
| `STATMOUNT_MNT_BASIC` | /` Want/got mnt_` */ |
| `STATMOUNT_PROPAGATE_FROM` | /` Want/got propagate_from `/ |
| `STATMOUNT_MNT_ROOT` | /` Want/got mnt_root `/ |
| `STATMOUNT_MNT_POINT` | /` Want/got mnt_point `/ |
| `STATMOUNT_FS_TYPE` | /` Want/got fs_type `/ |
| `STATMOUNT_MNT_NS_ID` | /` Want/got mnt_ns_id `/ |
| `STATMOUNT_MNT_OPTS` | /` Want/got mnt_opts `/ |
| `STATMOUNT_FS_SUBTYPE` | /` Want/got fs_subtype `/ |
| `STATMOUNT_SB_SOURCE` | /` Want/got sb_source `/ |
| `STATMOUNT_OPT_ARRAY` | /` Want/got opt_{num,array} `/ |
| `STATMOUNT_OPT_SEC_ARRAY` | /` Want/got opt_sec_{num,array} `/ |
| `STATMOUNT_MNT_UIDMAP` | /` Want/got uidmap{_num,} `/ |
| `STATMOUNT_MNT_GIDMAP` | /` Want/got gidmap{_num,} `/ |
| `STATMOUNT_SUPPORTED_MASK` | /` Want/got supported mask flags `/ |

En general, el núcleo no rechaza valores en `req.param` aparte de los anteriores. (Para una excepción, consulte `EINVAL` en errores.) En cambio, simplemente informa al callador qué valores son soportados por este kernel y sistema de archivos a través del campo `statmount.mask`. Por lo tanto, no simplemente establecer `req.param` a `UINT_MAX` (todas las bits set), como uno o más bits pueden, en el futuro, ser utilizados para especificar una extensión para.

`req.mnt_ns_id` se puede obtener de `NS_GET_MNTNS_ID` `ioctl(2)` operación y se utiliza para especificar un espacio de nombres de montaje extranjero en el que se puede consultar `req.mnt_id` (desde Linux 6.11).

### La información devuelta

La información de estado para el montaje objetivo se devuelve en la estructura `statmount` señalada por `smbuf`.

Los campos en la estructura `statmount` son:

`smbuf.size`

: El tamaño de la estructura devuelta `smbuf`, incluyendo cualquiera de los campos de cuerdas que fueron rellenados.

`smbuf.mnt_opts` (desde Linux 6.11)

: El offset a la ubicación en el `smbuf.str` búfer que contiene una lista separada de coma de opciones de montaje, similiar a los que están en `proc_pid_mountinfo(5)``.` Es una cuerda de término nulo.

`smbuf.mask`

: La combinación ORed de `STATMOUNT_`*** indicadores indicando qué campos se llenaron y por lo tanto válidos. El kernel puede devolver campos que no se solicitaron, y puede no devolver campos que se solicitaron, dependiendo de lo que el sistema de archivos de respaldo y el kernel soporta. En cualquier caso, `req.param` no será igual a `mask`.

`smbuf.sb_dev_major`

`smbuf.sb_dev_minor`

: El dispositivo que se monta en este punto de montaje.

`smbuf.sb_magic`

: El sistema de archivos específico super bloque magia.

`smbuf.sb_flags`

: Las indicadores que se fijan en la super bloque, una combinación ORed de `SB_RDONLY`, `SB_SYNCHRONOUS`, `SB_DIRSYNC`, `SB_LAZYTIME`.

`smbuf.fs_type`

: El offset a la ubicación en el búfer `smbuf.str` que contiene la representación de cadena del sistema de archivos montado. Es una cadena delimitada nula.

`smbuf.mnt_id`

: El único ID de montaje del montaje.

`smbuf.mnt_parent_id`

: El único ID de montaje del punto de montaje de los padres de este montaje. Si este es el punto de montaje raíz entonces `smbuf.mnt_id == smbuf.parent_mount_id`.

`smbuf.mnt_id_old`

: Esto corresponde al ID de montaje que se exporta por `/proc/`pid`/mountinfo`.

`smbuf.mnt_parent_id_old`

: Esto corresponde al ID de montaje de los padres que se exporta por `/proc/`pid`/mountinfo`.

`smbuf.mnt_attr`

: Las indicadores `MOUNT_ATTR_`*** se fijan en este punto de montaje.

`smbuf.mnt_propagation`

: Las indicadores de propagación de montaje, que pueden ser una de `MS_SHARED`, `MS_SLAVE`, `MS_PRIVATE`, `MS_UNBINDABLE`.

`smbuf.mnt_peer_group`

: El ID del grupo de pares compartido.

`smbuf.mnt_master`

: El punto de montaje recibe su propagación de este ID de montaje.

`smbuf.propagate_from`

: La identificación del espacio de nombres que propagamos.

`smbuf.mnt_root`

: El offset a la ubicación en el búfer `smbuf.str` que contiene la representación de cadena del montaje relativo a la raíz del sistema de archivos. Es una cadena de duración nula.

`smbuf.mnt_point`

: El offset a la ubicación en el búfer `smbuf.str` que contiene la representación de cadena del montaje relativo a la raíz actual (es decir, si usted está en un `chroot`). Es una cadena de duración nula.

`smbuf.mnt_ns_id` (desde Linux 6.11)

: La identificación única del espacio de montaje que pertenece al montaje.

`smbuf.fs_subtype` (desde Linux 6.13)

: El offset a la ubicación en el buffer `smbuf.str` que contiene la representación de cadena del subtipo del sistema de archivos. Esto es particularmente útil para desambiguar `FUSE` monturas. Es una cadena delimitada nula.

`smbuf.sb_source` (desde Linux 6.13)

: El offset a la ubicación en la `smbuf.str` que contiene la fuente del montaje. Es una cadena delimitada nula.

`smbuf.opt_num` (desde Linux 6.13)

: El número de opciones de sistema de archivos se establece en el montaje.

`smbuf.opt_array` (desde Linux 6.13)

: El offset a la ubicación en el búfer `smbuf.str` que contiene opciones de sistema de archivos separados por bytes null. Se pueden iterar con la ayuda de `smbuf.opt_num`.

`smbuf.opt_sec_num` (desde Linux 6.13)

: El número de opciones de seguridad establecidas en el montaje.

`smbuf.opt_sec_array` (desde Linux 6.13)

: El offset a la ubicación en el búfer `smbuf.str` que contiene opciones de seguridad separadas por bytes null. Pueden ser iterados con la ayuda de `smbuf.opt_sec_num`.

`smbuf.mnt_uidmap_num` (desde Linux 6.15)

: El número de cartografías uid aplicadas en el montaje. Si `smbuf.mask` tiene `STATMOUNT_MNT_UIDMAP` set y este campo es 0, entonces los mapas uid aplicados en el montaje no pueden ser resueltos en el espacio de nombres de usuario del caller.

`smbuf.mnt_uidmap` (desde Linux 6.15)

: El offset a la ubicación en el buffer `smbuf.str` que contiene cartografías uid como cadenas consecutivas de duración nula. Se pueden iterar con la ayuda de `smbuf.mnt_uidmap_num`. Toda la gama de cartografías uid debe ser resolvable en el espacio de nombres de usuario del callador.

`smbuf.mnt_gidmap_num` (desde Linux 6.15)

: El número de mapas gid aplicados en el montaje. Si `smbuf.mask` tiene `STATMOUNT_MNT_GIDMAP` set y este campo es 0, entonces los mapas gid aplicados en el montaje no se pueden resolver en el espacio de nombres de usuario del caller.

`smbuf.mnt_gidmap` (desde Linux 6.15)

: El offset a la ubicación en el buffer `smbuf.str` que contiene mapas gid como cadenas consecutivas de duración nula. Se pueden iterar con la ayuda de `smbuf.mnt_gidmap_num`. Toda la gama de mapas gid debe ser resolvable en el espacio de nombres de usuario del callador.

`smbuf.supported_mask` (desde Linux 6.15)

: La combinación ORed de los indicadores `STATMOUNT_`*** apoyadas por el núcleo actual.

## Valor de retorno

En caso de éxito, se devuelve cero. En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

## Errores

`EPERM`

: Se niega la autorización para acceder a este montaje.

`EFAULT`

: `req` o `smbuf` apunta a una ubicación fuera del espacio de dirección accesible del proceso.

`EINVAL`

: Bandera inválida especificada en `flags`.

`EINVAL`

: `req` es de tamaño insuficiente para ser utilizado.

`EINVAL`

: Se establecieron `req.mnt_ns_id` y `req.mnt_ns_fd`.

`EINVAL`

: `req.mnt_id` o `req.mnt_ns_id` se especificó junto a `req.mnt_fd`.

`EBADF`

: `req.mnt_fd` es un descriptor de archivos inválido.

`E2BIG`

: `req` es demasiado grande.

`EOVERFLOW`

: El tamaño de `smbuf` es demasiado pequeño para contener ya sea `smbuf.fs_type`, `smbuf.mnt_root`, o `smbuf.mnt_point`. Asignar un búfer más grande y retratar la llamada.

`ENOENT`

: El `req.mnt_id` especificado no existe.

`ENOMEM`

: Fuera de memoria (es decir, memoria del núcleo).

## Estándares

Linux.

## Véase también

`listmount(2)`, `statx(2)`

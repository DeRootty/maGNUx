# statmount(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/statmount.2) · [Fuentes](../fuentes-man-pages.md)

**Cotejo directo completo por asistente, 21-12-2026 (CD-20261221-099). Revisión semántica humana pendiente.** Traducción inicial automática del 17-12-2026; cotejada y rectificada frente al original roff, conservando los bloques literales. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original. [Registro del cotejo](auditoria-semantica/cotejo-directo-099.md).

Autoría: Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/statmount.2`; SHA-256 `f63ae0ee07329fdec7f08eb496fb48cad7753d8942f7ba9c30819eca38070ad0`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 8; segmentos con conservación literal por fragmentos: 1.

## Nombre

`statmount` — obtener el estado de un montaje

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

**Nota:** glibc no proporciona una función envoltorio para `statmount()`, por lo que es necesario utilizar `syscall(2)`.

## Descripción

Para acceder al estado de un montaje, el llamante debe disponer de `CAP_SYS_ADMIN` en el espacio de nombres de usuario. En caso de acceder a un montaje en un espacio de nombres de montaje ajeno (especificado mediante `req.mnt_ns_id` o `req.mnt_ns_fd`), dicho espacio de nombres de montaje debería ser hijo del espacio de nombres actual.

Esta función devuelve información acerca de un montaje, almacenándola en el búfer al que apunta `smbuf`. El búfer devuelto es una `struct statmount` de tamaño `bufsize`, cuyos campos se rellenan como se describe a continuación. `flags` debe ser 0 o `STATMOUNT_BY_FD`.

(Téngase en cuenta que se omiten el espacio reservado y el relleno.)

### La estructura `mnt_id_req`

El núcleo utiliza `req.size` para determinar qué `struct mnt_id_req` se le está pasando; siempre debería establecerse a `sizeof(struct mnt_id_req)`.

`req.mnt_ns_fd` puede obtenerse mediante la operación `PIDFD_GET_MNT_NAMESPACE` de `ioctl(2)` o abriendo un descriptor de archivo de `/proc/pid/ns/mnt`; se utiliza para especificar un espacio de nombres de montaje ajeno en el que consultar `req.mnt_id` (desde Linux 6.18).

`req.mnt_fd` es un descriptor de archivo situado en un montaje. Si se especifica el indicador `STATMOUNT_BY_FD` y se ponen a cero `req.mnt_id` y `req.mnt_ns_id`, la función devolverá información sobre el montaje en el que se encuentra el descriptor de archivo (desde Linux 7.0).

El descriptor de archivo también puede estar en un montaje que haya sido desmontado de forma diferida (véase `umount2(2)` con `MNT_DETACH`). En este caso, los indicadores `STATMOUNT_MNT_POINT` y `STATMOUNT_MNT_NS_ID` no estarán establecidos, puesto que un montaje desmontado ya no forma parte del sistema de archivos.

`req.mnt_id` puede obtenerse mediante `statx(2)`, usando `STATX_MNT_ID_UNIQUE`, o mediante `listmount(2)`, y se utiliza como identificador para consultar el estado del punto de montaje deseado.

`req.param` se utiliza para indicar al núcleo qué campos interesan al llamante. Es una combinación mediante OR bit a bit de las siguientes constantes:

| Constante | Campos solicitados/obtenidos |
| --- | --- |
| `STATMOUNT_SB_BASIC` | `sb_*` |
| `STATMOUNT_MNT_BASIC` | `mnt_*` |
| `STATMOUNT_PROPAGATE_FROM` | `propagate_from` |
| `STATMOUNT_MNT_ROOT` | `mnt_root` |
| `STATMOUNT_MNT_POINT` | `mnt_point` |
| `STATMOUNT_FS_TYPE` | `fs_type` |
| `STATMOUNT_MNT_NS_ID` | `mnt_ns_id` |
| `STATMOUNT_MNT_OPTS` | `mnt_opts` |
| `STATMOUNT_FS_SUBTYPE` | `fs_subtype` |
| `STATMOUNT_SB_SOURCE` | `sb_source` |
| `STATMOUNT_OPT_ARRAY` | `opt_{num,array}` |
| `STATMOUNT_OPT_SEC_ARRAY` | `opt_sec_{num,array}` |
| `STATMOUNT_MNT_UIDMAP` | `uidmap{_num,}` |
| `STATMOUNT_MNT_GIDMAP` | `gidmap{_num,}` |
| `STATMOUNT_SUPPORTED_MASK` | Indicadores de la máscara admitida |

En general, el núcleo **no** rechaza valores de `req.param` distintos de los anteriores. (Para una excepción, véase `EINVAL` en Errores.) En lugar de ello, simplemente informa al llamante, mediante el campo `statmount.mask`, de qué valores admite este núcleo y sistema de archivos. Por tanto, **no** se debe establecer sin más `req.param` a `UINT_MAX` (todos los bits a uno), ya que en el futuro podrían utilizarse uno o más bits para especificar una ampliación del búfer.

`req.mnt_ns_id` puede obtenerse mediante la operación `NS_GET_MNTNS_ID` de `ioctl(2)` y se utiliza para especificar un espacio de nombres de montaje ajeno en el que consultar `req.mnt_id` (desde Linux 6.11).

### La información devuelta

La información de estado del montaje consultado se devuelve en la estructura `statmount` a la que apunta `smbuf`.

Los campos de la estructura `statmount` son:

`smbuf.size`

: El tamaño de la estructura `smbuf` devuelta, incluidos los campos de cadenas que se hayan rellenado.

`smbuf.mnt_opts` (desde Linux 6.11)

: El desplazamiento hasta la posición del búfer `smbuf.str` que contiene una lista de opciones de montaje separadas por comas, similar a las de `proc_pid_mountinfo(5)`. Es una cadena terminada en un byte nulo.

`smbuf.mask`

: Combinación mediante OR bit a bit de los indicadores `STATMOUNT_*` que indican qué campos se han rellenado y son, por tanto, válidos. El núcleo puede devolver campos que no se hayan solicitado y puede no devolver campos que sí se hayan solicitado, según lo que admitan el sistema de archivos subyacente y el núcleo. En cualquiera de estos dos casos, `req.param` no será igual a `mask`.

`smbuf.sb_dev_major`, `smbuf.sb_dev_minor`

: El dispositivo montado en este punto de montaje.

`smbuf.sb_magic`

: El valor mágico del superbloque, específico del sistema de archivos.

`smbuf.sb_flags`

: Los indicadores establecidos en el superbloque, en una combinación mediante OR bit a bit de `SB_RDONLY`, `SB_SYNCHRONOUS`, `SB_DIRSYNC`, `SB_LAZYTIME`.

`smbuf.fs_type`

: El desplazamiento hasta la posición del búfer `smbuf.str` que contiene la representación en forma de cadena del sistema de archivos montado. Es una cadena terminada en un byte nulo.

`smbuf.mnt_id`

: El identificador único de montaje del montaje.

`smbuf.mnt_parent_id`

: El identificador único de montaje del punto de montaje padre de este montaje. Si se trata del punto de montaje raíz, entonces `smbuf.mnt_id == smbuf.parent_mount_id`.

`smbuf.mnt_id_old`

: Corresponde al identificador de montaje publicado por `/proc/pid/mountinfo`.

`smbuf.mnt_parent_id_old`

: Corresponde al identificador del montaje padre publicado por `/proc/pid/mountinfo`.

`smbuf.mnt_attr`

: Los indicadores `MOUNT_ATTR_*` establecidos en este punto de montaje.

`smbuf.mnt_propagation`

: Los indicadores de propagación del montaje, que pueden ser uno de `MS_SHARED`, `MS_SLAVE`, `MS_PRIVATE`, `MS_UNBINDABLE`.

`smbuf.mnt_peer_group`

: El identificador del grupo de pares compartido.

`smbuf.mnt_master`

: El punto de montaje recibe la propagación de este identificador de montaje.

`smbuf.propagate_from`

: El identificador del espacio de nombres desde el que se recibió la propagación.

`smbuf.mnt_root`

: El desplazamiento hasta la posición del búfer `smbuf.str` que contiene la representación en forma de cadena del montaje con respecto a la raíz del sistema de archivos. Es una cadena terminada en un byte nulo.

`smbuf.mnt_point`

: El desplazamiento hasta la posición del búfer `smbuf.str` que contiene la representación en forma de cadena del montaje con respecto a la raíz actual (por ejemplo, si se está dentro de un `chroot`). Es una cadena terminada en un byte nulo.

`smbuf.mnt_ns_id` (desde Linux 6.11)

: El identificador único del espacio de nombres de montaje al que pertenece el montaje.

`smbuf.fs_subtype` (desde Linux 6.13)

: El desplazamiento hasta la posición del búfer `smbuf.str` que contiene la representación en forma de cadena del subtipo del sistema de archivos. Es especialmente útil para distinguir los montajes FUSE. Es una cadena terminada en un byte nulo.

`smbuf.sb_source` (desde Linux 6.13)

: El desplazamiento hasta la posición de `smbuf.str` que contiene el origen del montaje. Es una cadena terminada en un byte nulo.

`smbuf.opt_num` (desde Linux 6.13)

: El número de opciones del sistema de archivos establecidas en el montaje.

`smbuf.opt_array` (desde Linux 6.13)

: El desplazamiento hasta la posición del búfer `smbuf.str` que contiene las opciones del sistema de archivos separadas por bytes nulos. Se pueden recorrer con ayuda de `smbuf.opt_num`.

`smbuf.opt_sec_num` (desde Linux 6.13)

: El número de opciones de seguridad establecidas en el montaje.

`smbuf.opt_sec_array` (desde Linux 6.13)

: El desplazamiento hasta la posición del búfer `smbuf.str` que contiene las opciones de seguridad separadas por bytes nulos. Se pueden recorrer con ayuda de `smbuf.opt_sec_num`.

`smbuf.mnt_uidmap_num` (desde Linux 6.15)

: El número de correspondencias de UID aplicadas al montaje. Si el indicador `STATMOUNT_MNT_UIDMAP` está establecido en `smbuf.mask` y este campo vale 0, las correspondencias de UID aplicadas al montaje no pueden resolverse en el espacio de nombres de usuario del llamante.

`smbuf.mnt_uidmap` (desde Linux 6.15)

: El desplazamiento hasta la posición del búfer `smbuf.str` que contiene las correspondencias de UID como cadenas consecutivas terminadas en bytes nulos. Se pueden recorrer con ayuda de `smbuf.mnt_uidmap_num`. Todo el intervalo de correspondencias de UID debe poder resolverse en el espacio de nombres de usuario del llamante.

`smbuf.mnt_gidmap_num` (desde Linux 6.15)

: El número de correspondencias de GID aplicadas al montaje. Si el indicador `STATMOUNT_MNT_GIDMAP` está establecido en `smbuf.mask` y este campo vale 0, las correspondencias de GID aplicadas al montaje no pueden resolverse en el espacio de nombres de usuario del llamante.

`smbuf.mnt_gidmap` (desde Linux 6.15)

: El desplazamiento hasta la posición del búfer `smbuf.str` que contiene las correspondencias de GID como cadenas consecutivas terminadas en bytes nulos. Se pueden recorrer con ayuda de `smbuf.mnt_gidmap_num`. Todo el intervalo de correspondencias de GID debe poder resolverse en el espacio de nombres de usuario del llamante.

`smbuf.supported_mask` (desde Linux 6.15)

: Combinación mediante OR bit a bit de los indicadores `STATMOUNT_*` admitidos por el núcleo actual.

## Valor de retorno

En caso de éxito se devuelve cero. En caso de error se devuelve -1 y se establece `errno` para indicar el error.

## Errores

`EPERM`

: Se deniega el permiso de acceder al montaje.

`EFAULT`

: `req` o `smbuf` apunta a una posición fuera del espacio de direcciones accesible del proceso.

`EINVAL`

: Indicador no válido especificado en `flags`.

`EINVAL`

: El tamaño de `req` es insuficiente para utilizarlo.

`EINVAL`

: Se han establecido tanto `req.mnt_ns_id` como `req.mnt_ns_fd`.

`EINVAL`

: Se ha especificado `req.mnt_id` o `req.mnt_ns_id` junto con `req.mnt_fd`.

`EBADF`

: `req.mnt_fd` no es un descriptor de archivo válido.

`E2BIG`

: `req` es demasiado grande.

`EOVERFLOW`

: El tamaño de `smbuf` es insuficiente para contener alguno de `smbuf.fs_type`, `smbuf.mnt_root` o `smbuf.mnt_point`. Asigne un búfer mayor y vuelva a intentar la llamada.

`ENOENT`

: El `req.mnt_id` especificado no existe.

`ENOMEM`

: Memoria agotada (es decir, memoria del núcleo).

## Estándares

Linux.

## Véase también

`listmount(2)`, `statx(2)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->

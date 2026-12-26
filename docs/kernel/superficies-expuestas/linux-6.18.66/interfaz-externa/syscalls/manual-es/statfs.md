# statfs(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/statfs.2) · [Fuentes](../fuentes-man-pages.md)

**Cotejo directo completo por asistente, 21-12-2026 (CD-20261221-098). Revisión semántica humana pendiente.** Traducción inicial automática del 17-12-2026; cotejada y rectificada frente al original roff, conservando los bloques literales. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original. [Registro del cotejo](auditoria-semantica/cotejo-directo-098.md).

Autoría: Copyright 2003, Andries E. Brouwer <aeb@cwi.nl>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/statfs.2`; SHA-256 `174521dd80181470d752bde78d77dcc98f1bd5a478ef3f90ef1003e92ebbcaec`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 12; segmentos con conservación literal por fragmentos: 3.

## Nombre

`statfs`, `fstatfs` — obtener estadísticas de un sistema de archivos

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <sys/vfs.h>    /* or <sys/statfs.h> */
```

```
int statfs(const char *path, struct statfs *buf);
int fstatfs(int fd, struct statfs *buf);
```

Salvo que se necesite el campo `f_type`, se debería utilizar en su lugar la interfaz estándar `statvfs(3)`.

## Descripción

La llamada al sistema `statfs()` devuelve información acerca de un sistema de archivos montado. `path` es la ruta de cualquier archivo dentro de dicho sistema de archivos. `buf` es un puntero a una estructura `statfs` definida aproximadamente como sigue:

```
struct statfs {

    __fsword_t f_type;    /* Type of filesystem (see below) */

    __fsword_t f_bsize;   /* Optimal transfer block size */

    fsblkcnt_t f_blocks;  /* Total data blocks in filesystem */

    fsblkcnt_t f_bfree;   /* Free blocks in filesystem */

    fsblkcnt_t f_bavail;  /* Free blocks available to

                             unprivileged user */

    fsfilcnt_t f_files;   /* Total inodes in filesystem */

    fsfilcnt_t f_ffree;   /* Free inodes in filesystem */

    fsid_t     f_fsid;    /* Filesystem ID */

    __fsword_t f_namelen; /* Maximum length of filenames */

    __fsword_t f_frsize;  /* Fragment size (since Linux 2.6) */

    __fsword_t f_flags;   /* Mount flags of filesystem

                             (since Linux 2.6.36) */

    __fsword_t f_spare[xxx];

                    /* Padding bytes reserved for future use */
};
```

Los siguientes tipos de sistemas de archivos pueden aparecer en `f_type`:

```
ADFS_SUPER_MAGIC      0xadf5
AFFS_SUPER_MAGIC      0xadff
AFS_SUPER_MAGIC       0x5346414f
ANON_INODE_FS_MAGIC   0x09041934 /* Anonymous inode FS (for

                                    pseudofiles that have no name;

                                    e.g., epoll, signalfd, bpf) */
AUTOFS_SUPER_MAGIC    0x0187
BDEVFS_MAGIC          0x62646576
BEFS_SUPER_MAGIC      0x42465331
BFS_MAGIC             0x1badface
BINFMTFS_MAGIC        0x42494e4d
BPF_FS_MAGIC          0xcafe4a11
BTRFS_SUPER_MAGIC     0x9123683e
BTRFS_TEST_MAGIC      0x73727279
CGROUP_SUPER_MAGIC    0x27e0eb   /* Cgroup pseudo FS */
CGROUP2_SUPER_MAGIC   0x63677270 /* Cgroup v2 pseudo FS */
CIFS_MAGIC_NUMBER     0xff534d42
CODA_SUPER_MAGIC      0x73757245
COH_SUPER_MAGIC       0x012ff7b7
CRAMFS_MAGIC          0x28cd3d45
DEBUGFS_MAGIC         0x64626720
DEVFS_SUPER_MAGIC     0x1373     /* Linux 2.6.17 and earlier */
DEVPTS_SUPER_MAGIC    0x1cd1
ECRYPTFS_SUPER_MAGIC  0xf15f
EFIVARFS_MAGIC        0xde5e81e4
EFS_SUPER_MAGIC       0x00414a53
EXT_SUPER_MAGIC       0x137d     /* Linux 2.0 and earlier */
EXT2_OLD_SUPER_MAGIC  0xef51
EXT2_SUPER_MAGIC      0xef53
EXT3_SUPER_MAGIC      0xef53
EXT4_SUPER_MAGIC      0xef53
F2FS_SUPER_MAGIC      0xf2f52010
FUSE_SUPER_MAGIC      0x65735546
FUTEXFS_SUPER_MAGIC   0xbad1dea  /* Unused */
HFS_SUPER_MAGIC       0x4244
HOSTFS_SUPER_MAGIC    0x00c0ffee
HPFS_SUPER_MAGIC      0xf995e849
HUGETLBFS_MAGIC       0x958458f6
ISOFS_SUPER_MAGIC     0x9660
JFFS2_SUPER_MAGIC     0x72b6
JFS_SUPER_MAGIC       0x3153464a
MINIX_SUPER_MAGIC     0x137f     /* original minix FS */
MINIX_SUPER_MAGIC2    0x138f     /* 30 char minix FS */
MINIX2_SUPER_MAGIC    0x2468     /* minix V2 FS */
MINIX2_SUPER_MAGIC2   0x2478     /* minix V2 FS, 30 char names */
MINIX3_SUPER_MAGIC    0x4d5a     /* minix V3 FS, 60 char names */
MQUEUE_MAGIC          0x19800202 /* POSIX message queue FS */
MSDOS_SUPER_MAGIC     0x4d44
MTD_INODE_FS_MAGIC    0x11307854
NCP_SUPER_MAGIC       0x564c
NFS_SUPER_MAGIC       0x6969
NILFS_SUPER_MAGIC     0x3434
NSFS_MAGIC            0x6e736673
NTFS_SB_MAGIC         0x5346544e
OCFS2_SUPER_MAGIC     0x7461636f
OPENPROM_SUPER_MAGIC  0x9fa1
OVERLAYFS_SUPER_MAGIC 0x794c7630
PIPEFS_MAGIC          0x50495045
PROC_SUPER_MAGIC      0x9fa0     /* /proc FS */
PSTOREFS_MAGIC        0x6165676c
QNX4_SUPER_MAGIC      0x002f
QNX6_SUPER_MAGIC      0x68191122
RAMFS_MAGIC           0x858458f6
REISERFS_SUPER_MAGIC  0x52654973
ROMFS_MAGIC           0x7275
SECURITYFS_MAGIC      0x73636673
SELINUX_MAGIC         0xf97cff8c
SMACK_MAGIC           0x43415d53
SMB_SUPER_MAGIC       0x517b
SMB2_MAGIC_NUMBER     0xfe534d42
SOCKFS_MAGIC          0x534f434b
SQUASHFS_MAGIC        0x73717368
SYSFS_MAGIC           0x62656572
SYSV2_SUPER_MAGIC     0x012ff7b6
SYSV4_SUPER_MAGIC     0x012ff7b5
TMPFS_MAGIC           0x01021994
TRACEFS_MAGIC         0x74726163
UDF_SUPER_MAGIC       0x15013346
UFS_MAGIC             0x00011954
USBDEVICE_SUPER_MAGIC 0x9fa2
V9FS_MAGIC            0x01021997
VXFS_SUPER_MAGIC      0xa501fcf5
XENFS_SUPER_MAGIC     0xabba1974
XENIX_SUPER_MAGIC     0x012ff7b4
XFS_SUPER_MAGIC       0x58465342
_XIAFS_SUPER_MAGIC    0x012fd16d /* Linux 2.0 and earlier */
```

La mayoría de estas constantes MAGIC están definidas en `/usr/include/linux/magic.h` y algunas están incorporadas directamente en el código fuente del núcleo.

El campo `f_flags` es una máscara de bits que indica las opciones de montaje del sistema de archivos. Contiene cero o más de los siguientes bits:

`ST_MANDLOCK`

: Se permite el bloqueo obligatorio en el sistema de archivos (véase `fcntl(2)`).

`ST_NOATIME`

: No se actualizan las marcas temporales de acceso; véase `mount(2)`.

`ST_NODEV`

: No se permite el acceso a los archivos especiales de dispositivo de este sistema de archivos.

`ST_NODIRATIME`

: No se actualizan las marcas temporales de acceso a los directorios; véase `mount(2)`.

`ST_NOEXEC`

: No se permite la ejecución de programas en este sistema de archivos.

`ST_NOSUID`

: `exec(3)` ignora los bits set-user-ID y set-group-ID de los archivos ejecutables de este sistema de archivos.

`ST_RDONLY`

: Este sistema de archivos está montado en modo de solo lectura.

`ST_RELATIME`

: Se actualiza `atime` en relación con `mtime`/`ctime`; véase `mount(2)`.

`ST_SYNCHRONOUS`

: Las escrituras se sincronizan inmediatamente con el sistema de archivos (véase la descripción de `O_SYNC` en `open(2)`).

`ST_NOSYMFOLLOW` (desde Linux 5.10)

: No se siguen los enlaces simbólicos al resolver rutas; véase `mount(2)`.

No se sabe con certeza qué debe contener `f_fsid` (pero véase más abajo).

Los campos que no están definidos para un sistema de archivos concreto se establecen a 0.

`fstatfs()` devuelve la misma información acerca de un archivo abierto al que hace referencia el descriptor `fd`.

## Valor de retorno

En caso de éxito se devuelve cero. En caso de error se devuelve -1 y se establece `errno` para indicar el error.

## Errores

`EACCES`

: (`statfs()`) Se deniega el permiso de búsqueda para un componente del prefijo de `path`. (Véase también `path_resolution(7)`.)

`EBADF`

: (`fstatfs()`) `fd` no es un descriptor de archivo abierto válido.

`EFAULT`

: `buf` o `path` apunta a una dirección no válida.

`EINTR`

: La llamada fue interrumpida por una señal; véase `signal(7)`.

`EIO`

: Se produjo un error de E/S al leer del sistema de archivos.

`ELOOP`

: (`statfs()`) Se encontraron demasiados enlaces simbólicos al resolver `path`.

`ENAMETOOLONG`

: (`statfs()`) `path` es demasiado larga.

`ENOENT`

: (`statfs()`) El archivo al que hace referencia `path` no existe.

`ENOMEM`

: No había suficiente memoria del núcleo disponible.

`ENOSYS`

: El sistema de archivos no admite esta llamada.

`ENOTDIR`

: (`statfs()`) Un componente del prefijo de `path` no es un directorio.

`EOVERFLOW`

: Algunos valores eran demasiado grandes para poder representarse en la estructura devuelta.

## Versiones

### El campo `f_fsid`

Solaris, Irix y POSIX cuentan con una llamada al sistema `statvfs(2)` que devuelve una `struct statvfs` (definida en `<sys/statvfs.h>`), que contiene un campo `f_fsid` de tipo `unsigned long`. Linux, SunOS, HP-UX y 4.4BSD cuentan con una llamada al sistema `statfs()` que devuelve una `struct statfs` (definida en `<sys/vfs.h>`), que contiene un campo `f_fsid` de tipo `fsid_t`, donde `fsid_t` se define como `struct { int val[2]; }`. Lo mismo sucede en FreeBSD, excepto que utiliza el archivo de cabecera `<sys/mount.h>`.

La idea general es que `f_fsid` contiene ciertos datos aleatorios de modo que el par (`f_fsid`, `ino`) identifica unívocamente un archivo. Algunos sistemas operativos utilizan el número de dispositivo (o una variante del mismo), o el número de dispositivo combinado con el tipo de sistema de archivos. Varios sistemas operativos limitan la entrega del campo `f_fsid` únicamente al superusuario (y lo ponen a cero para los usuarios sin privilegios), porque se utiliza en el identificador de archivo (filehandle) del sistema de archivos cuando se exporta mediante NFS, y revelarlo plantea un problema de seguridad.

En algunos sistemas operativos, `fsid` puede utilizarse como segundo argumento de la llamada al sistema `sysfs(2)`.

## Estándares

Linux.

## Historia

La llamada `statfs()` de Linux se inspiró en la de 4.4BSD (aunque no utilizan la misma estructura).

Las llamadas al sistema originales `statfs()` y `fstatfs()` de Linux no se diseñaron teniendo en cuenta archivos de tamaño extremadamente grande. Posteriormente, Linux 2.6 añadió las nuevas llamadas al sistema `statfs64()` y `fstatfs64()`, que emplean una nueva estructura, `statfs64`. La nueva estructura contiene los mismos campos que la estructura `statfs` original, pero se ha aumentado el tamaño de varios campos para admitir archivos de gran tamaño. Las funciones envoltorio `statfs()` y `fstatfs()` de glibc gestionan de forma transparente las diferencias del núcleo.

LSB ha declarado obsoletas las llamadas de biblioteca `statfs()` y `fstatfs()` e indica que se utilicen en su lugar `statvfs(3)` y `fstatvfs(3)`.

## Notas

El tipo `__fsword_t`, utilizado para varios campos de la definición de la estructura `statfs`, es un tipo interno de glibc que no está destinado al uso público. Esto plantea un dilema al programador cuando intenta copiar estos campos a variables locales de un programa o compararlos con ellas. Utilizar `unsigned int` para tales variables es suficiente en la mayoría de los sistemas.

Algunos sistemas solo disponen de `<sys/vfs.h>`; otros disponen también de `<sys/statfs.h>`, y el primero incluye el segundo. Por ello, parece que incluir el primero es la mejor opción.

## Fallos

Desde Linux 2.6.38 hasta Linux 3.1 inclusive, `fstatfs()` fallaba con el error `ENOSYS` para los descriptores de archivo creados mediante `pipe(2)`.

## Véase también

`stat(2)`, `statvfs(3)`, `path_resolution(7)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->

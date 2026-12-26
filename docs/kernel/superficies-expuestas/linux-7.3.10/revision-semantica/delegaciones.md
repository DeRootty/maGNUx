# fcntl: delegaciones y alcance sobre operaciones VFS

> [Índice de revisión](README.md) · [Diferencial general](../README.md) · [Evidencias del lote 003](lote-003.json)

**Revisiones:** Linux vanilla v6.18.66 (`2c7bb1d0212c23234a9f85123eb7a36eecc76776`) → v7.3.10 (`ea5adf2e9e933a41805de530979d773340ee0cc0`). Cotejo estático de contratos seleccionados, no auditoría integral ni prueba ejecutada.

## 1. ABI de fcntl

La cabecera incorpora F_GETDELEG (F_LINUX_SPECIFIC_BASE + 15) y F_SETDELEG (+16). La estructura `delegation` ocupa 8 bytes: d_flags u32 offset 0, d_type u16 offset 4 y __pad u16 offset 6. d_flags y __pad deben ser cero. Los tipos son F_RDLCK, F_WRLCK y F_UNLCK; no son los bits de modo de apertura y no agregan una syscall.

F_GETDELEG copia la estructura desde usuario (incluyendo flags y pad) y, si son válidos, escribe d_type con el estado objetivo de la delegación sobre ese objeto de archivo; si no existe, F_UNLCK. Éxito retorna 0, no el tipo como valor de retorno de fcntl. F_SETDELEG copia la estructura y solicita establecer/cambiar/quitar una delegación. EINVAL para flags o pad no nulos, tipos no admitidos en creación; EFAULT por copia. El modo O_PATH no admite estos comandos (EBADF en la validación de fcntl). Se aplica security_file_fcntl. Los fallbacks sin soporte de CONFIG_FILE_LOCKING devuelven EINVAL.

Fuentes: ([base](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/fcntl.h) / [destino](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/fcntl.h)); [dispatcher](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/fcntl.c#L557-L568), [validación descriptor y LSM](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/fcntl.c#L592-L607), [fallbacks](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/filelock.h#L298-L306).

## 2. Delegación no equivale a lease clásico

- La vía F_SETDELEG usa la infraestructura de leases con flavor FL_DELEG. F_GETLEASE consulta FL_LEASE y F_GETDELEG FL_DELEG; en destino se filtra el tipo. El registro se asocia al objeto de archivo (flc_file/flc_owner), no meramente al número de fd ni a cualquier proceso que conozca el nombre. Si está pendiente de romperse, el tipo objetivo puede ser F_UNLCK o F_RDLCK, no necesariamente el original.
- La lógica de alta busca un registro existente por objeto y propietario, no por flavor; la vía F_UNLCK también borra por esos criterios, sin distinguir explícitamente el flavor. No suponer que un mismo objeto pueda mantener dos estados independientes o que se pueda convertir uno en otro con solo cambiar de comando.
- Condiciones de autorización: fsuid del invocante igual al propietario del inode traducido mediante idmap del montaje, o capable(CAP_LEASE); si no, EACCES; se aplica security_file_lock y la política del filesystem.
- La implementación genérica permite archivos regulares y directorios; en directorios solo delegación de lectura (F_RDLCK) y revocación, no F_WRLCK (EINVAL). F_SETLEASE sigue rechazando directorios. La concesión es opcional: conflictos de apertura, otras concesiones incompatibles o contención del inode al intentar obtener delegación pueden dar EAGAIN. Se comprueba de nuevo el conflicto tras instalar la concesión. Configuración de leases deshabilitada puede dar EINVAL; también hay ENOMEM y otros errores.
- Para contrato de notificación, la infraestructura usa configuración de notificación asíncrona (F_SETSIG según comentario de la implementación); no confundir concesión con autorización permanente a impedir cambios de otro actor. La ruptura puede esperar o producir error; puede ocurrir también cuando cambia ctime, o en eventos sobre directorio. Se distinguen permisos de acceso, coordinación de consistencia y tipo de lease.

Fuentes: [alta y comprobación de aperturas](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/locks.c#L609-L675), [consulta](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/locks.c#L1848-L1887), [alta genérica](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/locks.c#L1889-L1999), [borrado, tipos](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/locks.c#L2002-L2069), [autoridad y fcntl](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/locks.c#L2135-L2215).

## 3. Modificación de contrato existente: F_SETLEASE por filesystem

En base kernel_setlease recurría a generic_setlease si las operaciones del archivo no implementaban setlease. En destino retorna EINVAL si falta esa operación; el soporte depende de una habilitación explícita del filesystem. Los tipos de inode antes se restringían a regular en vfs_setlease; ahora la implementación genérica distingue directorio/regular y el comando clásico F_SETLEASE rechaza directorio. Esto puede modificar el resultado de código antiguo sobre un filesystem que no ha incorporado la operación. No se declara que hayan perdido soporte todos los filesystems ni se enumera exhaustivamente su compatibilidad.

Ejemplos comprobados: ext4 archivos y directorios, XFS archivos y directorios, incorporan explícitamente generic_setlease. Se verifica la ruta de implementación, no se afirma que todas las características del filesystem sean idénticas ni se ha probado su ejecución.

Fuentes: ([base](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/fs/locks.c#L1983-L2027) / [destino](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/locks.c#L2107-L2148)); ([base](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/fs/ext4/file.c) / [destino](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/ext4/file.c)); ([base](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/fs/ext4/dir.c) / [destino](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/ext4/dir.c)); ([base](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/fs/xfs/xfs_file.c) / [destino](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/xfs/xfs_file.c)).

## 4. Cambios indirectos en la superficie de operaciones de archivos

En destino se añaden comprobaciones de ruptura de delegaciones de directorio en VFS para creación de entrada (open con creación, mknod, mkdir, symlink, link), eliminación (rmdir, unlink) y rename (directorio de origen/destino según sean el mismo). Una operación que antes no tuviera ese conflicto puede iniciar notificación de ruptura, liberar bloqueos necesarios, esperar y reintentar o devolver un error. No es un nuevo permiso permanente para denegar el acto ni un bloqueo POSIX de regiones; se trata de coordinación de consistencia.

Las comprobaciones de delegación no se identifican indiscriminadamente con ruptura de leases clásicos: el código distingue los flavors, y las opciones internas de ignorar determinados eventos de directorio no son flags de usuario del nuevo F_SETDELEG (d_flags=0).

Evidencia: [clases de conflicto](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/locks.c#L1561-L1579), [rupturas](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/locks.c#L1617-L1730); código de archivos ([base](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/fs/namei.c) / [destino](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/namei.c#L4195-L4205)), [creación en open](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/namei.c#L4563-L4598), [mkdir](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/namei.c#L5407-L5416), [unlink](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/namei.c#L5643-L5656), [rename](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/namei.c#L6192-L6214), [espera/reintento](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/namei.c#L6331-L6339).

## 5. Pendientes

Probar F_GETDELEG/SETDELEG y F_SETLEASE en ambos kernels, archivos regulares/directorios, sistemas con y sin soporte explícito, propietario/idmap/CAP_LEASE, CONFIG_FILE_LOCKING, mezcla de flavors en el mismo objeto, notificación/ruptura y modificación concurrente de directorios. Se requiere matriz de errores, compatibilidad de userland y cobertura del resto de fcntl. No se han ejecutado pruebas.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->

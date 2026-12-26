# Montajes y namespaces de montaje — diferencial

> [Índice de revisión](README.md) · [Diferencial general](../README.md) · [Evidencias del lote 003](lote-003.json)

**Revisiones:** Linux vanilla v6.18.66 (`2c7bb1d0212c23234a9f85123eb7a36eecc76776`) → v7.3.10 (`ea5adf2e9e933a41805de530979d773340ee0cc0`). Cotejo estático de contratos seleccionados, no auditoría integral ni prueba ejecutada.

## 1. ABI/UAPI

| Símbolo nuevo | Valor | Operación |
|---|---:|---|
| OPEN_TREE_NAMESPACE | 2 | open_tree |
| FSMOUNT_NAMESPACE | 2 | fsmount |
| STATMOUNT_BY_FD | 1 | statmount |

OPEN_TREE_CLONE conserva valor 1 (reescritura declarativa). El campo `mnt_ns_fd` de `struct mnt_id_req` (offset 4, 32 bits) pasa a ser una unión con el alias `mnt_fd`. Los tamaños de versión 24 y 32 bytes se mantienen; no se añade campo físicamente. El significado de la unión depende del modo solicitado. No se identifican cambios del layout de `struct statmount` ni de sus máscaras en esta cabecera.

Fuente: ([base](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/mount.h) / [destino](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/mount.h)).

## 2. open_tree: descriptor de namespace, no de montaje separado

- Base: OPEN_TREE_CLONE crea copia separada y devuelve un descriptor O_PATH de montaje. Sin CLONE se devuelve O_PATH de la ruta. Destino conserva ambos modos y añade OPEN_TREE_NAMESPACE: clona el árbol de montaje seleccionado y lo introduce en un nuevo namespace de montaje real, no anónimo. Devuelve un descriptor nsfs O_RDONLY referido al namespace (OPEN_TREE_CLOEXEC para close-on-exec), no el O_PATH de las otras modalidades.
- OPEN_TREE_CLONE y OPEN_TREE_NAMESPACE son mutuamente excluyentes (EINVAL); AT_RECURSIVE requiere alguno de ellos. El destino admite AT_RECURSIVE en el modo nuevo. Flags desconocidos dan EINVAL. La ruta seleccionada ha de admitir búsqueda (directorio; ENOTDIR de lo contrario).
- La comprobación de OPEN_TREE_CLONE sigue siendo may_mount(), esto es CAP_SYS_ADMIN en el user namespace **propietario del mount namespace actual**. El nuevo modo exige CAP_SYS_ADMIN en el **user namespace actual del invocante**, que será propietario del namespace recién creado. No se omiten controles ordinarios de resolución, clonación de montajes ni restricciones del sistema.
- El nuevo namespace obtiene su raíz estructural nullfs y coloca la copia seleccionada sobre ella. Si el user namespace actual no coincide con el propietario del mount namespace de origen, se aplican copia con propagación slave y bloqueos pertinentes; una clonación no recursiva que omita submontajes en ese caso se rechaza con EINVAL. También se conserva el bloqueo de la raíz visible cuando la pila de origen estaba bloqueada. Esto evita que la nueva modalidad permita ver lo que cubrían montajes omitidos.
- En la modalidad normal se respetan las restricciones de bind y de propagación; no confundirla con un clon completo mediante unshare. Crear el namespace no cambia por sí mismo el namespace, raíz ni cwd del proceso invocante.
- El descriptor sirve para las operaciones nsfs que correspondan, incluida referencia para setns, bajo sus condiciones de autoridad. No se debe consumir indistintamente como el descriptor de montaje separado de OPEN_TREE_CLONE.

Evidencia: [creación y restricciones](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/namespace.c#L3233-L3336); [validación y retorno](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/namespace.c#L3338-L3392); may_mount ([base](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/fs/namespace.c#L2030-L2036) / [destino](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/namespace.c#L2060-L2066)); [apertura nsfs](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/nsfs.c#L102-L113).

## 3. fsmount: creación directa de namespace desde un contexto FS

- Base: flags únicamente FSMOUNT_CLOEXEC; devuelve O_PATH sobre un montaje separado. Destino: FSMOUNT_NAMESPACE permite crear el montaje en un nuevo namespace, retorna descriptor nsfs O_RDONLY, no O_PATH del montaje. FSMOUNT_CLOEXEC puede combinarse con el nuevo modo.
- Se distingue autoridad: sin NAMESPACE exige may_mount(), con NAMESPACE CAP_SYS_ADMIN en el user namespace actual, que pasa a ser dueño del namespace. La falta de la capacidad aplicable da EPERM.
- Persisten comprobaciones de flags/atributos, de descriptor de contexto (EBADF si inválido, EINVAL si tipo incorrecto), de superblock y estado del contexto (EINVAL sin raíz, EBUSY si no está en FS_CONTEXT_AWAITING_MOUNT), y de montajes demasiado reveladores (EPERM). No se afirma que cualquier filesystem pueda montarse bajo esta modalidad.
- El montaje recién creado se coloca sobre el nullfs estructural del nuevo namespace. El contexto se limpia tras crear el montaje y antes de abrir el descriptor final: no interpretar un error posterior como garantía de ausencia de transición en el contexto. Este orden también se debe contrastar en la base para distinguir las vías de error compartidas; no se declara rollback general.
- setns sobre un mount namespace no anónimo conserva comprobaciones de CAP_SYS_ADMIN en el user namespace propietario del destino y CAP_SYS_CHROOT y CAP_SYS_ADMIN en el user namespace de las credenciales aplicables; requiere que el estado FS actual no esté compartido. En caso de éxito se actualizan raíz y cwd. Crear un descriptor y entrar en el namespace son contratos distintos.

Evidencia: ([base](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/fs/namespace.c) / [destino](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/namespace.c#L4635-L4749)); [instalación del namespace](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/namespace.c#L6738-L6779).

## 4. statmount: información a través del objeto de archivo

- Base: flags cero, consulta por ID de montaje y, opcionalmente, ID o descriptor **del namespace**. Destino añade STATMOUNT_BY_FD; el campo mnt_fd se interpreta como descriptor **del objeto de archivo**, incluso O_PATH mediante fget_raw. Con la opción nueva, mnt_id y mnt_ns_id deben ser cero (EINVAL si no); descriptor inválido EBADF. En este modo el valor 0 es el descriptor 0, no la selección implícita de namespace actual de la antigua modalidad.
- El montaje se obtiene de f_path.mnt, no de una ruta reconstruida ni del inode nsfs. Mantener una referencia al objeto abre una vía para consultar su montaje incluso si el camino original dejó de ser alcanzable. La modalidad por ID conserva controles de alcance y de CAP_SYS_ADMIN; por FD se omiten esas comprobaciones específicas de alcance/selección de namespace, pero permanece security_sb_statfs. No se deduce acceso irrestricto a todos los datos de otros namespaces.
- Si el montaje referenciado dejó de tener namespace, por ejemplo tras MNT_DETACH, el destino omite STATMOUNT_MNT_POINT y STATMOUNT_MNT_NS_ID; debe inspeccionarse la máscara devuelta. Los demás campos se obtienen según disponibilidad. No se garantiza éxito para todo montaje desconectado: pueden fallar, entre otras, la obtención de raíz si aún hay namespace y otras operaciones.
- El tamaño de petición sigue validándose desde 24 bytes hasta PAGE_SIZE (EINVAL/E2BIG), con copia estructurada; el resultado sigue siendo extensible. Se mantiene la comprobación de errores de memoria, EFAULT/EOVERFLOW/ENOMEM según vía.
- listmount conserva su interpretación de mnt_ns_fd; STATMOUNT_BY_FD no pasa a ser flag equivalente de listmount (sus flags ocupan su propio espacio). Los campos disponibles no constituyen una instantánea atómica de todos los atributos: pueden cambiar mnt_flags e idmap concurrentemente.

Evidencia: [copia](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/namespace.c#L6109-L6140), [selección](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/namespace.c#L6147-L6177), [consulta](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/namespace.c#L5942-L6007), syscall ([base](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/fs/namespace.c#L5898-L5920) / [destino](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/namespace.c#L6179-L6232)).

## 5. Identidad de namespace y relación con listns

NS_GET_ID (ioctl número 13, salida u64) y NS_GET_MNTNS_ID (número 5, restringido a CLONE_NEWNS) ya están presentes en la base y conservan sus identificadores y la cláusula de consulta. En ambas revisiones usan el identificador de namespace ns_id; el primero se aplica también a otros tipos válidos de namespace. La novedad no es el ioctl, sino que ahora pueden obtenerse nuevos descriptores nsfs mediante open_tree y fsmount. El dispatcher valida el ioctl y los permisos aplicables, y copia el identificador a memoria de usuario (EFAULT si falla). No es un descriptor nuevo ni un permiso para entrar en el namespace. La estructura ns_id_req y los enumerados de ID/tipo se revisarán con la nueva syscall listns y el resto de nsfs: no se confunden con mnt_id_req ni con números inode.

Fuentes: ([base](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/nsfs.h) / [destino](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/nsfs.h)), [dispatcher](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/nsfs.c#L173-L210), [consulta ID](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/nsfs.c#L293-L304).

## 6. Verificación pendiente

Matriz de flags, descriptores nsfs frente a O_PATH, combinación y autoridad en namespaces de usuario distintos, protección de montajes cubiertos, fsmount desde contexto y error posterior, setns, statmount por descriptor ordinario/O_PATH/0, desmontaje y máscara de campos, compatibilidad de mnt_id_req de 24 y 32 bytes.
Pruebas upstream consultadas (sin ejecución): [open_tree_ns](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/tools/testing/selftests/filesystems/open_tree_ns/open_tree_ns_test.c), [coberturas](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/tools/testing/selftests/filesystems/open_tree_ns/open_tree_ns_covered_test.c), [fsmount_ns](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/tools/testing/selftests/filesystems/fsmount_ns/fsmount_ns_test.c), [statmount](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/tools/testing/selftests/filesystems/statmount/statmount_test.c).
Ver también [nullfs/failfs y pivot_root](raiz-vfs.md).

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->

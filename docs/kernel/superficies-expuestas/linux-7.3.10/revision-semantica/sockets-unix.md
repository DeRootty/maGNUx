# AF_UNIX: ruta, autoridad, opciones y ciclo de descriptores

> [Índice semántico](README.md) · [Evidencia lote 018](lote-018.json) · [Identidad y descriptores](pidfd.md)

## L018-E — bind de nombre en FS: permiso del directorio

Para bind con sun_path no abstracto, unix_bind_bsd usa start_creating_path, security_path_mknod y vfs_mknod en ambas revisiones. vfs_mknod llama a may_create en base y may_create_dentry en destino: ambas guardas terminan en inode_permission del directorio MAY_WRITE | MAY_EXEC y devuelven el error. La creación del nodo S_IFSOCK y el mapeo EEXIST a EADDRINUSE en unix_bind_bsd se conservan; el nuevo argumento de delegación de vfs_mknod se pasa NULL. No atribuir el permiso al simple fd ni extenderlo a nombres abstractos. La nueva precisión de bind.2 6.21 sobre EACCES cuando falta escritura en el directorio corresponde a una comprobación ya presente en 6.18.66; se verifica de forma localizada con los dos originales y sus hashes en el [cruce man-pages](man-pages-lote-018.md). No equivale al cotejo integral de la traducción, ni a constatar un nuevo requisito DAC en 7.3.10.

## L018-F — Conexiones a socket de ruta: nuevo hook unix_find

unix_find_bsd conserva para la ruta normal kern_path y path_permission(MAY_WRITE), búsqueda del inode socket y comprobación del tipo. En destino, después de comprobar el tipo y antes de touch_atime, llama a security_unix_find(path, sk, flags), liberando referencias si el hook falla. La implementación LSM depende de SECURITY_NETWORK y SECURITY_PATH y tiene stub cuando no concurren. El hook Landlock de destino aplica LANDLOCK_ACCESS_FS_RESOLVE_UNIX a sujetos con dominio aplicable, discrimina capas del mismo dominio o descendiente mediante unmask_scoped_access y la lista de rutas permitidas; registra denegación y devuelve EACCES cuando no se autoriza. En su rama SOCK_COREDUMP concede el hook; no supone que otros LSM o controles de coredump lo concedan. Si el peer ya está muerto/no tiene socket o archivo, el hook difiere la resolución al comportamiento de reintento del llamador. El caso especial de búsqueda para coredump también cambia de vfs_path_lookup con LOOKUP_BENEATH y credenciales preparadas a scopes de fs init y credenciales del kernel con kern_path sin symlinks/magiclinks; no se certifica equivalencia de confinamiento más allá de lo leído. Nombres abstractos y demás hooks de stream/datagrama no están sustituidos por unix_find. AppArmor y SELinux conservan hooks propios stream_connect/may_send en los archivos examinados, sin generalizar equivalencia de políticas. Complementa [Landlock](landlock.md), no asigna actor maGNUx.

## L018-G — SO_INQ y SO_RIGHTS_NOTRUNC: extensión de despacho

SO_INQ (84) y SO_RIGHTS_NOTRUNC (85) conservan números. Antes SOCK_CUSTOM_SOCKOPT se activaba al crear o aceptar AF_UNIX stream; destino lo activa para las variantes admitidas de AF_UNIX, añade unix_setsockopt a DGRAM y SEQPACKET y lo activa en accept. Otros optnames SOL_SOCKET delegan en sock_setsockopt. Las opciones custom requieren optlen exactamente sizeof(int), copia correcta y valor 0/1; SO_INQ solo stream, en otros tipos retorna ENOPROTOOPT después de validaciones de tamaño/copia. SO_RIGHTS_NOTRUNC no tiene la restricción de tipo y actualiza scm_rights_notrunc, que usa scm_detach_fds en ambas versiones. En base DGRAM/SEQPACKET no alcanzaban esa rama desde setsockopt SOL_SOCKET y no hay caso equivalente en el despacho genérico leído. Se constata ampliación de admisión para el flag, no se garantizan efectos de todos los modos de SCM_RIGHTS ni retorno exacto bajo políticas de BPF/LSM.

## L018-H — SCM_RIGHTS en vuelo: desconexión y GC

La desconexión datagrama vacía antes la cola con skb_queue_purge_reason; destino empalma la cola bajo lock a una temporal y para cada skb llama scm_stat_del antes de liberar, ajustando nr_fds y aristas del grafo. En garbage.c desaparece el contador global unix_tot_inflight y su umbral 16000; unix_schedule_gc se llama desde preparación de aristas y liberación de socket, omite grafo acíclico y para usuario por debajo de SCM_MAX_FD * 8; encola trabajo si no está en curso y flush si hay usuario y componentes cíclicos. Se retiran las llamadas wait_for_unix_gc del envío stream/datagrama. El contador por usuario de descriptores en vuelo permanece. No inferir plazo garantizado ni recolección instantánea; distinguir referencias transferidas, descartadas y ciclo de vida de sockets.

**Ensayos y límites:** En VM desechable y con credenciales no privilegiadas: directorio con permisos separados de búsqueda/escritura, nombre abstracto, reglas Landlock por dominio/ruta, combinaciones STREAM/DGRAM/SEQPACKET de SO_INQ/SO_RIGHTS_NOTRUNC y transferencia/cierre de descriptores, presión y ciclos de SCM; no confundir apertura del socket con concesión de acceso a un peer.

## Fuentes fijadas

| Ruta | Base | Destino |
|---|---|---|
| `fs/namei.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/fs/namei.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/namei.c) |
| `include/linux/lsm_hook_defs.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/lsm_hook_defs.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/lsm_hook_defs.h) |
| `include/linux/security.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/security.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/security.h) |
| `include/net/af_unix.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/net/af_unix.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/net/af_unix.h) |
| `include/uapi/asm-generic/socket.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/asm-generic/socket.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/asm-generic/socket.h) |
| `include/uapi/linux/landlock.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/landlock.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/landlock.h) |
| `include/uapi/linux/un.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/un.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/un.h) |
| `net/core/scm.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/core/scm.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/core/scm.c) |
| `net/core/sock.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/core/sock.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/core/sock.c) |
| `net/socket.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/socket.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/socket.c) |
| `net/unix/af_unix.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/unix/af_unix.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/unix/af_unix.c) |
| `net/unix/garbage.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/unix/garbage.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/unix/garbage.c) |
| `security/apparmor/lsm.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/security/apparmor/lsm.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/security/apparmor/lsm.c) |
| `security/landlock/fs.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/security/landlock/fs.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/security/landlock/fs.c) |
| `security/security.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/security/security.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/security/security.c) |
| `security/selinux/hooks.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/security/selinux/hooks.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/security/selinux/hooks.c) |

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->

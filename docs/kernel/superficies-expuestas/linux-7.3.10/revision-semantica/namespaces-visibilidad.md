# Namespaces: unión, enumeración, vida activa y handles

> [Índice de revisión](README.md) · [Diferencial general](../README.md) · [Manifiesto del lote 009](lote-009.json)

**6.18.66 → 7.3.10**, revisiones `2c7bb1d0212c23234a9f85123eb7a36eecc76776` y `ea5adf2e9e933a41805de530979d773340ee0cc0`. Cotejo estático de contratos seleccionados. Las estructuras internas se citan como evidencia de efectos en las interfaces públicas, no constituyen una API pública por sí mismas. No se ha compilado ni ejecutado el kernel.

## 1. setns: nueva condición de autorización

En userns_install de kernel/user_namespace.c, 7.3.10 incorpora una comprobación anterior a la de CAP_SYS_ADMIN en el namespace de destino: si current_chrooted() es verdadero y el invocante carece de CAP_SYS_CHROOT en current_user_ns(), se devuelve EPERM. La comprobación de raíz compara la raíz del proceso con el montaje superior del namespace: no equivale simplemente a haber llamado alguna vez a chroot. Permanecen las comprobaciones EINVAL para el mismo user namespace, grupo multihilo y fs compartido. Se aplica a la instalación de user namespace solicitada por setns mediante descriptor de namespace o pidfd; no es una prohibición nueva de todos los tipos de setns. En create_user_ns ya se rechazaba el contexto chroot en ambas revisiones. No confundir creación y unión.

## 2. listns y el identificador público

Complemento del [contrato inicial de listns](../syscalls.md#listns-470). El enum init_ns_id añade valores públicos de namespace inicial: IPC=1, UTS=2, USER=3, PID=4, CGROUP=5, TIME=6, NET=7, MNT=8. Son IDs, no números de inode init_ns_ino ni credenciales de autorización. Se utiliza un espacio común de IDs; no se acredita persistencia entre arranques.

ns_id_req ocupa 32 bytes en VER0. El kernel verifica spare==0, pero en copy_ns_id_req y prepare_klistns no valida expresamente ni utiliza spare2, declarado reservado. El cliente debe inicializar ambos a cero; la aceptación de spare2 no nulo no es compromiso de compatibilidad. La selección por user_ns_id recorre namespaces poseídos directamente por el user namespace seleccionado, no una enumeración recursiva de todos los descendientes. LISTNS_CURRENT_USER designa el actual. El filtro no sustituye la decisión de visibilidad: solo la condición global (PID namespace inicial y CAP_SYS_ADMIN en su user namespace, sin auditoría en ese helper) habilita la vista general; de otro modo se aplican las comprobaciones de namespace actual de la ruta.

La enumeración puede variar concurrentemente; no es un snapshot atómico. Distinguir retorno 0 por filtrado/agotamiento durante recorrido, ENOENT si no existe punto de partida posterior en las rutas que lo comprueban y EFAULT por copia (puede haber escrituras parciales). No convertir una enumeración vacía en prueba de inexistencia o falta de autoridad.

## 3. Referencia activa frente a referencia pasiva

7.3.10 contabiliza referencias activas además de las que mantienen vivo el objeto. Los namespaces iniciales permanecen activos; las transiciones activo/inactivo se propagan a los user namespaces propietarios por la cadena hasta el ancestro correspondiente. Entre las fuentes de actividad examinadas están nsproxy utilizado por tareas, credenciales de tareas, asignación de PID y publicación de inode nsfs (liberación al eliminarlo). El detalle de esta contabilidad no es API de usuario, pero ns_get_unless_inactive condiciona listns y la reapertura por handle: que el objeto sobreviva en memoria no implica que pueda enumerarse o reabrirse por esa vía. Un camino que posea otra referencia (la propia fuente cita el caso de socket) puede volver a publicar un inode de namespace, sujeto a sus propios controles. No se promete autorización universal ni se toma la ausencia de enumeración por destrucción irreversible.

## 4. Handles de nsfs y open_by_handle_at

El formato de nsfs_file_handle sigue teniendo u64 ns_id, u32 ns_type y u32 ns_inum (16 bytes). Antes se seleccionaba por tipo y se verificaba inode; en destino se exige ID no nulo y se permite que tipo e inode sean ambos cero (búsqueda unificada por ID). Si se suministran, tienen que estar ambos presentes y corresponder al objeto. Se conserva FILEID_NSFS y la validación del tamaño y cola. Se añade exigencia de actividad en la decodificación del handle; la comprobación no adquiere por sí sola una referencia activa, y el inode puede reactivar un objeto que pierda actividad tras pasarla.

La decisión de visibilidad de nsfs_fh_to_dentry conserva denegación interna EPERM para un namespace no actual sin el permiso global. Sin embargo, do_handle_to_path en fs/fhandle.c convierte el resultado erróneo/nulo del decodificador en ESTALE, salvo ENOMEM. No confundir el errno interno con el resultado de open_by_handle_at; esta syscall tiene otras comprobaciones previas de permisos y formato. Un ID no es capacidad ni descriptor válido de por sí.

## 5. NS_MNT_GET_NEXT y NS_MNT_GET_PREV: cambio semántico sin renumeración

En 6.18.66 el código solo copia mnt_ns_info si uinfo es distinto de NULL. Si hay vecino y las comprobaciones de autorización se cumplen, se puede obtener un descriptor sin solicitar metadatos. En 7.3.10 llama a copy_ns_info_to_user incondicionalmente antes de fd_publish. Con puntero NULL no escribible se obtiene EFAULT y no se publica el nuevo descriptor; debe suministrarse un buffer válido. Se conservan las comprobaciones de tipo mount namespace, tamaño extensible mínimo de 16 bytes, visibilidad global y capacidad pertinente en el namespace de destino, así como CLOEXEC del descriptor de éxito. NS_MNT_GET_INFO ya exigía buffer (EINVAL si NULL) y copia. La existencia de vecino es una precondición independiente.

**Discrepancia de documentación/código:** el comentario de la ruta secuencial sigue describiendo como opcional la entrega de información. En el destino, el código de copia ya no es condicional. Registrar como cambio observado, no como corrección aprobada, y comprobar en ejecución antes de migrar clientes históricos que envíen NULL.

## 6. Pruebas pendientes

Matriz de FD/pidfd, namespace de destino, chroot y capacidad pertinente; comprobar creación frente a unión. Enumeración por propietario directo, máscara, cursor, caller en distintos PID namespaces y objetos activos/inactivos; comprobar handles con par tipo/inode cero, completo y mixto, transición de vida, ESTALE/EPERM externos. Para NEXT/PREV usar vecino existente y mismo contexto autorizado al contrastar NULL, buffer válido y memoria inaccesible; verificar los descriptores existentes antes/después. Relacionar con [montajes](montajes.md) y [procfs](procfs.md).

## Fuentes primarias fijadas

- `kernel/user_namespace.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/kernel/user_namespace.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/kernel/user_namespace.c)
- `kernel/nsproxy.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/kernel/nsproxy.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/kernel/nsproxy.c)
- `include/uapi/linux/nsfs.h`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/nsfs.h) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/nsfs.h)
- `kernel/nstree.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/kernel/nstree.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/kernel/nstree.c)
- `kernel/nscommon.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/kernel/nscommon.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/kernel/nscommon.c)
- `include/linux/ns_common.h`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/ns_common.h) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/ns_common.h)
- `kernel/cred.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/kernel/cred.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/kernel/cred.c)
- `kernel/pid.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/kernel/pid.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/kernel/pid.c)
- `fs/nsfs.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/fs/nsfs.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/nsfs.c)
- `fs/fhandle.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/fs/fhandle.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/fhandle.c)
- `fs/exportfs/expfs.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/fs/exportfs/expfs.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/exportfs/expfs.c)
- `fs/namespace.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/fs/namespace.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/namespace.c)

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->

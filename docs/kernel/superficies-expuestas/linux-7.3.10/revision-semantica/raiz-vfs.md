# Raíz del VFS: nullfs, failfs y pivot_root

> [Índice de revisión](README.md) · [Diferencial general](../README.md) · [Evidencias del lote 003](lote-003.json)

**Revisiones:** Linux vanilla v6.18.66 (`2c7bb1d0212c23234a9f85123eb7a36eecc76776`) → v7.3.10 (`ea5adf2e9e933a41805de530979d773340ee0cc0`). Cotejo estático de contratos seleccionados, no auditoría integral ni prueba ejecutada.

## 1. Cambio de topología de arranque

La base inicializa el mount namespace inicial con rootfs (tmpfs/ramfs) como montaje raíz, con un montaje inicial. En destino, el montaje raíz estructural es **nullfs**, directorio permanentemente vacío e inmutable; el rootfs modificable de initramfs se monta sobre él. El código verifica los identificadores antiguos de montaje 1 (nullfs) y 2 (rootfs) durante inicialización; no confundir dichos IDs con identificadores de montaje únicos de statmount ni asumir que el espacio de usuario verá siempre esos dos números como topología final.

El destino además crea una instancia privada nullfs para los hilos del kernel y un montaje de archivo regular interno como sustituto de determinadas coberturas de montajes desmontados. El archivo interno no es una entrada de directorio localizable normalmente en nullfs: lecturas EOF, escrituras consumidas y descartadas, modificaciones de modo/propietario rechazadas (EPERM), locks ENOLCK. La raíz directorio permite enumerar . y .., sin otras entradas; evita cambios de atime y locks. Se usa internamente SB_NOUSER, no una invitación a montarlo directamente desde usuario.

Se añade NULL_FS_MAGIC = 0x4E554C4C en la cabecera UAPI; statfs de nullfs usa simple_statfs. El mecanismo de sustitución en __lookup_mnt puede presentar nullfs para directorios o su archivo interno para otras coberturas de un montaje desmontado, en vez de exponer automáticamente lo que había debajo. No se declara auditada toda la semántica de umount y propagación.

Fuentes: inicialización ([base](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/fs/namespace.c#L6114-L6138) / [destino](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/namespace.c#L6434-L6503)); [nullfs](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/nullfs.c); [coberturas](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/namespace.c#L822-L848); ([base](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/magic.h) / [destino](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/magic.h)).

## 2. Precisar CLONE_EMPTY_MNTNS / UNSHARE_EMPTY_MNTNS

El [lote 002](procesos.md) constató que se clona únicamente el montaje raíz estructural del namespace sin submontajes y se reajustan root y pwd. El cotejo de inicialización precisa qué raíz es esa en destino: el nullfs estructural, **no el rootfs visible completo del invocante**. El namespace resultante puede contener únicamente el montaje vacío; el test upstream comprueba una sola entrada listmount y raíz como su propio padre. No confundirlo con failfs, ni con OPEN_TREE_NAMESPACE, que monta además un árbol seleccionado encima de nullfs. No se revocan automáticamente los recursos que el proceso ya tenía abiertos.

Fuentes: [copy_mnt_ns](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/namespace.c#L4423-L4496), [empty_mntns tests](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/tools/testing/selftests/filesystems/empty_mntns/empty_mntns_test.c).

## 3. pivot_root: condición estructural y precedencia de error

- La base rechaza el montaje raíz absoluto: exige que el montaje raíz actual tenga padre. En el destino esa comprobación sigue existiendo, pero el rootfs mutable inicial pasa a tener como padre nullfs, de forma que pivot_root puede operar desde initramfs si satisface las condiciones restantes. Se trata de un cambio de contrato por estado del VFS, aunque se preserve la comprobación y firma de syscall.
- Se preservan may_mount(), el control LSM security_sb_pivotroot, requisitos de puntos de montaje y alcanzabilidad, prohibiciones sobre montajes compartidos/bloqueados y otras comprobaciones. No se dice que cualquier pivot_root desde initramfs tenga éxito.
- Diferencia independiente: en base la comprobación may_mount() se hace antes de resolver new_root y put_old. En destino se resuelven ambos nombres antes de entrar en path_pivot_root, que comprueba may_mount(). En una petición con falta de autoridad y ruta inválida, puede observarse el error de resolución anterior a EPERM. No aumenta por sí solo la autoridad de cambiar la raíz.

Fuentes: syscall ([base](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/fs/namespace.c#L4656-L4739) / [destino](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/namespace.c#L4968-L4986)), [path_pivot_root](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/namespace.c#L4871-L4941).

## 4. failfs: destino de resolución deliberadamente fallida

El destino añade un FS distinto, de instancia única interna (sin miembro de mount namespace), marcado SB_NOUSER y sin ejecución/dispositivos. Su raíz inmutable rechaza operaciones de permiso, búsqueda, getattr, statfs y revalidación débil con EOPNOTSUPP. Su dname es failfs:/; se añade FAIL_FS_MAGIC=0x4641494C pero statfs sobre él no devuelve normalmente ese magic porque la propia operación falla.

FD_FAILFS_ROOT = -10004 se incorpora a la cabecera fcntl. No es un descriptor ordinario que pueda consultarse en la tabla de archivos.

- **Cambio de una syscall preexistente:** fchdir incorpora un caso especial anterior a la búsqueda de fd ordinario. La opción fija el cwd a la raíz failfs y devuelve 0; la vía no requiere las comprobaciones ordinarias de descriptor, permiso de búsqueda y tipo de directorio de fchdir. En base el número no era un fd válido (EBADF). Se modifica cwd, no la raíz de búsqueda absoluta.
- La nueva fchroot admite la misma constante con flags cero. Sin CAP_SYS_CHROOT requiere no_new_privs previo, estado FS no compartido y no estar ya chrooted (EPERM/EINVAL según comprobación). Sigue aplicando security_path_chroot; actualiza raíz sin actualizar automáticamente cwd. El caso de descriptor real conserva las comprobaciones de tipo, permisos y CAP_SYS_CHROOT.
- Ni fchdir ni fchroot a failfs revocan por sí mismos todos los descriptores ya existentes o constituyen aislamiento íntegro. No trasladar la semántica de failfs a nullfs ni confundirla con un vacío de nombres en el namespace de montaje.

Fuentes: [failfs](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/failfs.c); código de fchdir/fchroot ([base](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/fs/open.c) / [destino](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/open.c#L571-L665)); ([base](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/fcntl.h) / [destino](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/fcntl.h)); [selftests failfs](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/tools/testing/selftests/filesystems/failfs/failfs_test.c). Ficha de fchroot en [syscalls](../syscalls.md).

## 5. Pendientes

Comprobar arranque desde initramfs sobre configuraciones equivalentes, inventario de montajes y statfs, pivot_root en rutas válidas e inválidas y sin autoridad, cwd/raíz failfs y estado compartido; ejecución de las pruebas upstream. No se ha compilado ni arrancado ninguno de los kernels.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->

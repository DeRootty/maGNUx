# Sistemas de archivos: compatibilidad, copia y efectos de ioctl

> [Índice semántico](README.md) · [Evidencia lote 017](lote-017.json) · [Atributos FS del lote 005](atributos-y-fs.md) · [XFS](xfs-salud.md) · [F2FS alias](f2fs-alias.md)

## L017-I — BTRFS_IOC_GET_SUBVOL_INFO: estructura compat

El ordinal 60, dirección _IOR y struct btrfs_ioctl_get_subvol_info_args de la UAPI se mantienen. En 7.3.10, bajo CONFIG_64BIT, fs/btrfs/ioctl.c incorpora el identificador alternativo BTRFS_IOC_GET_SUBVOL_INFO_32 y estructura empaquetada con los cuatro timespec_32 (u64 sec + u32 nsec). Esto distingue el código ioctl completo por tamaño, no por el ordinal. Por lectura de los tipos, en x86-64 se deducen 504 bytes del layout nativo frente a 488 del layout i386 (cuatro diferencias de 4 bytes); están pendientes comprobaciones sizeof y números codificados en perfiles compilados.

En la base, compat_ptr reenviaba ese código sin traducción al despacho, que no contenía la variante _32 y acababa en ENOTTY para él. En destino la ruta común reconoce esa variante y llama al helper 32; este reserva dos buffers cero, obtiene los datos por el helper común, copia campos individuales (UUID, nombre, tiempos, ids, flags) al formato empaquetado y lo entrega. Reservados quedan a cero. Hay ENOMEM y EFAULT de buffer/copia y se propagan errores del helper; no se garantiza éxito para cualquier inode. El layout x32 debe contrastarse por separado: no asumir que equivale al i386 solo por tener punteros de 32 bits. No confundir con una syscall Btrfs nueva ni con GET_CSUMS del lote 005.

## L017-J — EXT4_IOC_GROUP_ADD: longitud real de la entrada

linux/ext4.h es idéntico. En base, el case copia sizeof(struct ext4_new_group_data), estructura interna que contiene un campo adicional free_clusters_count y mdata_blocks donde el formato UAPI contiene unused. En destino inicializa a cero la estructura interna y copia sizeof(struct ext4_new_group_input) público. En x86-64 se deducen 40 bytes públicos frente a 48 internos; comprobar sizes/offsets en perfiles reales. Con argumentos públicos completamente accesibles pero sin acceso al siguiente tramo, la copia antigua podía retornar EFAULT y la nueva superar esa etapa (sin garantizar éxito de la ampliación). El case no sustituye los controles de ext4_ioctl_group_add, y no certifica el camino compat de otro layout. La validación no es un ensayo de ampliación de un FS real.

En ext4_ioctl_set_tune_sb, el callback que aplica EXT4_TUNE_FL_FORCE_FSCK marca ahora EXT4_ERROR_FS tanto en estado de montaje en memoria (s_mount_state) como en es->s_state, donde antes solo se escribía este último. No implica ejecutar fsck en la llamada. En ext4_force_shutdown se añade fserror_report_shutdown tras completar el camino de apagado y desactivar DISCARD; no se deduce que todos los observadores reciban siempre el evento ni que se altere el número de ioctl.

## L017-K — F2FS FITRIM y alias de dispositivos

F2FS conserva CAP_SYS_ADMIN, comprobación de soporte discard, copia, adquisición de escritura del montaje, llamada trim y copia de resultado. En el cálculo de minlen pasa de bdev_discard_granularity(sb->s_bdev) a f2fs_hw_discard_granularity, que toma máximo del dispositivo principal y los dispositivos adicionales iterados hasta el primer zonificado. Esto puede aumentar el mínimo solicitado en configuraciones multidevice; no afirma cobertura de todos los dispositivos zonificados ni cantidad garantizada de bloques descartados. La copia de salida puede fallar después de la operación. F2FS añade rechazo EPERM en cambio de tamaño de inode con device alias activo (tras la guarda de large folio) y en modificación de flags de alias; la base agrupaba alias y falta de backend de compresión bajo EOPNOTSUPP en cambio de tamaño. Los comandos de reserva/liberación/estado se mantienen como contratos anteriores, documentados específicamente en [F2FS alias](f2fs-alias.md), no se cuentan de nuevo.

## L017-L — XFS flags de caso y operaciones ya identificadas

XFS añade FS_CASEFOLD_FL al conjunto de flags admisible por fileattr_set si el superbloque tiene la característica ASCIICI. En un volumen sin ella, indicar ese bit sigue fuera del conjunto admitido (EOPNOTSUPP). El bit no se convierte en un diflag on-disk: refleja característica del volumen, no una opción de directorio activable por este ioctl. La documentación anterior de atributos comunes y casefold se complementa, no se reescribe. XFS_IOC_HEALTH_MONITOR, XFS_IOC_VERIFY_MEDIA y rg_writepointer del RT group ya tienen su análisis en [XFS salud](xfs-salud.md); no se computan como altas nuevas.

**Ensayos pendientes:** tamaños y valores ioctl x86-64/i386/x32, Btrfs nativo/compat sobre mismo subvolumen, fallos de copia y errores del helper; EXT4 GROUP_ADD y FORCE_FSCK en imagen descartable; F2FS FITRIM con granularidades de dispositivos simuladas y alias; XFS ASCIICI/no ASCIICI. Ensayos que modifiquen FS requieren imagen/snapshot de laboratorio; no se han ejecutado.

## Fuentes fijadas

| Ruta | Base | Destino |
|---|---|---|
| `fs/btrfs/ioctl.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/fs/btrfs/ioctl.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/btrfs/ioctl.c) |
| `fs/ext4/ext4.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/fs/ext4/ext4.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/ext4/ext4.h) |
| `fs/ext4/ioctl.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/fs/ext4/ioctl.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/ext4/ioctl.c) |
| `fs/f2fs/f2fs.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/fs/f2fs/f2fs.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/f2fs/f2fs.h) |
| `fs/f2fs/file.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/fs/f2fs/file.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/f2fs/file.c) |
| `fs/xfs/libxfs/xfs_fs.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/fs/xfs/libxfs/xfs_fs.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/xfs/libxfs/xfs_fs.h) |
| `fs/xfs/libxfs/xfs_rtgroup.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/fs/xfs/libxfs/xfs_rtgroup.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/xfs/libxfs/xfs_rtgroup.c) |
| `fs/xfs/xfs_ioctl.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/fs/xfs/xfs_ioctl.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/xfs/xfs_ioctl.c) |
| `include/uapi/linux/btrfs.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/btrfs.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/btrfs.h) |
| `include/uapi/linux/ext4.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/ext4.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/ext4.h) |

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->

# Sistemas de archivos: atributos, cierre forzado y consultas Btrfs

> [Índice de revisión](README.md) · [Diferencial general](../README.md) · [Manifiesto de evidencia 005](lote-005.json)

Corte: 23-12-2026. Linux vanilla v6.18.66 → v7.3.10, commits fijados en el índice. Revisión estática focalizada, sin pruebas compiladas ni ejecución. Los tamaños deducidos a partir de tipos UAPI se deben comprobar con sizeof/offsetof nativo y compat; errores no exhaustivos.

## 1. Atributos visibles y modificables

| Nueva constante | Valor | Contrato |
|---|---:|---|
| FS_XFLAG_VERITY | 0x00020000 | Indica fs-verity activo |
| FS_XFLAG_CASEFOLD | 0x00040000 | Consulta sin distinguir mayúsculas/minúsculas |
| FS_XFLAG_CASENONPRESERVING | 0x00080000 | No se conserva la escritura original del nombre |

En 7.3.10 la máscara común de atributos exportables incorpora estos campos, y FS_XFLAG_RDONLY_MASK los marca como de solo lectura. fileattr_fill_flags y fileattr_fill_xflags traducen VERITY y CASEFOLD entre los formatos de flags preexistentes y los nuevos xflags. En la vía FS_IOC_FSSETXATTR los bits fuera de FS_XFLAGS_MASK dan EOPNOTSUPP; los bits válidos de solo lectura se excluyen antes de construir el atributo de escritura. En la vía de file_attr la máscara desconocida da EINVAL y se enmascaran igualmente los bits de solo lectura. Por tanto un éxito al reenviar el atributo no significa que se haya activado verity ni modificado casefold mediante xflags.

La documentación de FS_CASEFOLD_FL, que conserva valor 0x40000000, deja de definirlo como atributo exclusivo de directorios: un filesystem puede informar el estado en otros inodos por propiedades del montaje o del volumen. Que exista el símbolo no acredita respaldo por todos los filesystems. Ausencia de ambos bits de manejo de caso describe en la UAPI comportamiento habitual sensible al caso y que conserva el nombre; no sustituye pruebas de resolución Unicode o reglas de cada FS.

En la ruta común se conserva security_inode_file_getattr; para modificación se conservan comprobaciones de titularidad/capacidades, atributos permitidos, security_inode_file_setattr y método propio del filesystem. ext4 y Btrfs obtienen sus flags mediante fileattr_fill_flags en las revisiones observadas. No se atribuye soporte de todos los nuevos indicadores a los cuatro FS examinados.

## 2. FS_IOC_SHUTDOWN: nombre común, no operación universal nueva

Nueva declaración en linux/fs.h: _IOR('X', 125, __u32). Los nombres XFS_IOC_GOINGDOWN y F2FS_IOC_SHUTDOWN ya codificaban el mismo ioctl en 6.18.66. A pesar de la dirección codificada _IOR, los handlers leen un entero de 32 bits desde usuario. Flags genéricos DEFAULT=0, LOGFLUSH=1, NOLOGFLUSH=2; no se combinan inequívocamente como máscara. Son modos de apagado forzado del filesystem, no reboot ni umount.

- XFS: despacho y comprobación de CAP_SYS_ADMIN y lectura de flags observados en ambos extremos. La declaración genérica no equivale a nueva implementación XFS.
- ext4: ya existía ext4_ioctl_shutdown con CAP_SYS_ADMIN, lectura de flags y ext4_force_shutdown. No equiparar de forma automática su número propio con la nueva macro común.
- F2FS: la vía con el mismo código pasa al case FS_IOC_SHUTDOWN en destino; su handler conserva CAP_SYS_ADMIN y reglas particulares para montaje de solo lectura, incluido fallback a NOSYNC. Sigue teniendo modos específicos METAFLUSH y NEED_FSCK.
- Btrfs: incorpora BTRFS_IOC_SHUTDOWN, mismo código genérico y autorización CAP_SYS_ADMIN. DEFAULT y LOGFLUSH congelan el filesystem, fuerzan apagado y descongelan; NOLOGFLUSH fuerza apagado sin esa secuencia. Flags fuera del rango dan EINVAL, copia EFAULT, permiso EPERM; si ya está apagado devuelve cero tras las validaciones iniciales. La ruta de congelar/descongelar puede fallar. No se promete que un retorno erróneo deje el filesystem inalterado.

El ioctl genérico se declara pero fs/ioctl.c es idéntico en ambas revisiones; el despacho observado es propio del filesystem. No extender esta operación a todos solo por igualdad del número. Evitar ensayos destructivos fuera de imágenes virtuales descartables.

## 3. BTRFS_IOC_GET_CSUMS

Nuevo ioctl Btrfs _IOWR(BTRFS_IOCTL_MAGIC, 66, struct btrfs_ioctl_get_csums_args). Cabecera de 32 bytes (offset, length, buf_size y flags de 64 bits) con buffer flexible de resultados. Cada entrada tiene 24 bytes de cabecera (offset, length, type y reserved) y, cuando corresponde, checksums después.

Requiere archivo regular con descriptor con FMODE_READ; se rechazan rango vacío, desalineación a sectorsize, overflow, flags no cero o buffer inferior a una cabecera. La implementación limita capacidad efectiva a 16 MiB, limpia el buffer de salida, espera escrituras ordenadas y obtiene bloqueo de lectura del inodo. No exige CAP_SYS_ADMIN en el handler mostrado; siguen aplicándose permisos del archivo y controles LSM por ioctl.

| Tipo de entrada | Datos obtenidos |
|---|---|
| HAS_CSUMS | Checksums almacenados por sector para extents ordinarios, sin compresión/cifrado |
| ZEROED | Hueco o preasignado sin datos |
| NODATASUM | Rango en archivo sin checksums |
| INLINE | Extent inline; no se aporta secuencia de checksums por sector |
| COMPRESSED / ENCRYPTED | Propiedades combinables; la vía correspondiente no incluye checksums del archivo descomprimido/descifrado |

En salida, offset se convierte en posición de continuación, length en resto pendiente y buf_size en bytes realmente escritos. Un buffer que no admite una primera entrada ordinaria completa puede dar EOVERFLOW; si ya se entregaron entradas se permite respuesta parcial. Copiar registros no equivale a volver a calcular/verificar criptográficamente su contenido: es una consulta de los datos de checksum existentes, no una garantía de integridad integral. El consumidor debe respetar el tipo de cada entrada, tamaño de checksum del FS y resultado de la syscall.

## 4. Diferencias pendientes de fichas propias

El inventario también muestra BTRFS_FEATURE_INCOMPAT_REMAP_TREE y nuevas declaraciones de formato de disco, otras operaciones XFS (monitor de salud, verificación de medios), F2FS (alias de dispositivos), y FUSE (negociación de pool de buffers de io_uring). Se han localizado en cabeceras, pero no se declaran revisados sus contratos. La retirada de un comentario de FSCRYPT_MODE_MAX en fscrypt.h no es por sí sola incorporación de un modo criptográfico. Análisis por implementación pendiente.

## 5. Pruebas

Probar consulta y escritura de xflags, flags anteriores y nuevos, fs-verity, Unicode/casefold, errores y permisos por FS; layout de GET_CSUMS, formatos, buffer insuficiente, huecos, preasignación, flags, concurrencia; equivalencia numérica de macros shutdown y disponibilidad por FS en imágenes desechables. No se han ejecutado.

## Fuentes primarias

- `include/uapi/linux/fs.h`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/fs.h) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/fs.h).
- `include/linux/fileattr.h`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/fileattr.h) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/fileattr.h).
- `fs/file_attr.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/fs/file_attr.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/file_attr.c).
- `fs/ioctl.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/fs/ioctl.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/ioctl.c).
- `include/uapi/linux/btrfs.h`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/btrfs.h) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/btrfs.h).
- `fs/btrfs/ioctl.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/fs/btrfs/ioctl.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/btrfs/ioctl.c).
- `include/uapi/linux/btrfs_tree.h`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/btrfs_tree.h) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/btrfs_tree.h).
- `fs/xfs/libxfs/xfs_fs.h`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/fs/xfs/libxfs/xfs_fs.h) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/xfs/libxfs/xfs_fs.h).
- `fs/xfs/xfs_ioctl.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/fs/xfs/xfs_ioctl.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/xfs/xfs_ioctl.c).
- `fs/ext4/ioctl.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/fs/ext4/ioctl.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/ext4/ioctl.c).
- `fs/f2fs/file.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/fs/f2fs/file.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/f2fs/file.c).
- `include/uapi/linux/f2fs.h`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/f2fs.h) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/f2fs.h).
- `include/uapi/linux/fuse.h`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/fuse.h) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/fuse.h).
- `include/uapi/linux/fscrypt.h`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/fscrypt.h) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/fscrypt.h).

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->

# Btrfs: REMAP_TREE y compatibilidad del formato persistente

> [Índice de revisión](README.md) · [Diferencial general](../README.md) · [Manifiesto de evidencia 006](lote-006.json)

Corte: 23-12-2026. Linux vanilla v6.18.66 → v7.3.10. Revisión estática focalizada de las dos revisiones exactas; errores no exhaustivos y tamaños UAPI deducidos del layout, pendientes de compilación y prueba nativa/compat. Ninguna operación ejecutada sobre un filesystem real.

## 1. Diferenciar ABI de syscall y formato de disco

La revisión de [atributos, cierre forzado y GET_CSUMS](atributos-y-fs.md) del lote 005 permanece vigente. Este complemento aborda el nuevo feature INCOMPAT y su exposición mediante consultas existentes. No es una nueva syscall ni una simple ampliación de un ioctl. Afecta a herramientas que interpretan metadatos de Btrfs y a la capacidad de abrir un volumen con kernels distintos.

| Declaración | Base | Destino |
|---|---|---|
| BTRFS_FEATURE_INCOMPAT_REMAP_TREE | Ausente | 1ULL << 17 |
| BTRFS_REMAP_TREE_OBJECTID | Ausente | 13 |
| BTRFS_IDENTITY_REMAP_KEY / REMAP_KEY / REMAP_BACKREF_KEY | Ausentes | 234 / 235 / 236 |
| BTRFS_BLOCK_GROUP_REMAPPED / METADATA_REMAP | Ausentes | bits 11 / 12 |
| btrfs_block_group_item | 24 bytes empaquetados | Conservado para FS sin feature |
| btrfs_block_group_item_v2 | Ausente | 36 bytes empaquetados; añade remap_bytes (64 bits) e identity_remap_count (32 bits) |
| btrfs_remap_item | Ausente | 8 bytes little-endian (address) |

El superblock conserva su tamaño previsto de 4096 bytes; los campos remap_root, remap_root_generation (64 bits little-endian) y remap_root_level (8 bits) consumen 17 bytes de los 216 anteriormente reservados, quedando 199. No cambia por ello el tamaño completo ni el principio de los campos siguientes. El nuevo árbol describe remapeos de direcciones después de relocalizaciones. En la implementación, btrfs_translate_remap localiza el item de rango (identidad o remapeado), acorta la longitud al intervalo aplicable y devuelve la dirección lógica traducida; puede fallar si no existe correspondencia. Se añade esta traducción al mapeo de grupos remapeados. Esto no es un cambio de dirección virtual del proceso ni una nueva opción de mmap.

## 2. Ruptura de compatibilidad de lectura en kernel anterior si se activa el bit

En destino BTRFS_FEATURE_INCOMPAT_SUPP incluye REMAP_TREE **solo bajo CONFIG_BTRFS_EXPERIMENTAL**; el conjunto SUPP_STABLE no contiene este feature. En base no figura en SUPP. La comprobación de montaje de disk-io.c compara los bits INCOMPAT del superblock con el conjunto soportado y rechaza los desconocidos con EINVAL, antes de tratar las restricciones de COMPAT_RO. Por tanto:

| Volumen | Linux 6.18.66 | Linux 7.3.10 |
|---|---|---|
| Sin REMAP_TREE | No hay incompatibilidad debida a este bit | No hay incompatibilidad debida a este bit |
| Con REMAP_TREE | Rechazo por feature desconocido, incluso en montaje de solo lectura | Rechazo si no se compiló soporte experimental; con soporte procede a las restantes comprobaciones |

La condición de aceptar el bit no garantiza montar un volumen dañado o con otros features no admitidos. Si existe el bit, destino carga remap_root del superblock; el tree-checker distingue los tamaños de item de grupo de bloques según el feature y rechaza un layout incoherente con EUCLEAN. No se puede inferir que el volumen del usuario activa este bit, ni que actualizar el kernel lo active automáticamente.

**Condición para rollback:** volver al kernel anterior no permite acceder al volumen con ese feature activado en el formato persistente. El catálogo debe separar posibilidad de arrancar Linux antiguo, posibilidad de leer el filesystem y posibilidad de ejecutar binarios antiguos. No se recomienda activar features experimentales ni modificar bits de un superblock para intentar deshacer la conversión.

## 3. Exposición observable a espacio de usuario

- BTRFS_IOC_GET_SUPPORTED_FEATURES (preexistente) copia tres estructuras de máscaras: soportadas, permitidas para activar y permitidas para desactivar en línea. El nuevo bit aparece solo en soportadas según compilación; no está en BTRFS_FEATURE_INCOMPAT_SAFE_SET ni SAFE_CLEAR.
- BTRFS_IOC_GET_FEATURES devuelve flags actuales del volumen, que es independiente del conjunto compilado.
- BTRFS_IOC_SET_FEATURES tiene CAP_SYS_ADMIN, escritura de montaje y validación de cambios permitidos. El nuevo bit no está habilitado para activación/desactivación en línea por ese contrato genérico.
- En sysfs, /sys/fs/btrfs/features/remap_tree y el grupo de features por UUID se definen bajo CONFIG_BTRFS_EXPERIMENTAL. Debe distinguirse soporte del kernel, estado por filesystem y permiso de cambio. La ausencia del atributo no es una medición de la capacidad de un volumen en otro kernel.
- TREE_SEARCH/TREE_SEARCH_V2 conservan el control CAP_SYS_ADMIN; las herramientas que consulten metadatos crudos deberán interpretar los nuevos tipos y tamaños. No se certifica en esta ficha que cada variante de búsqueda exponga todos los items del árbol nuevo. El parser de disco y la interfaz de ioctl de consulta son categorías distintas.

También cambia la forma declarativa de BTRFS_FREE_SPACE_USING_BITMAPS de 1ULL a 1UL sin alterar el valor bit 0; se define máscara BTRFS_FREE_SPACE_FLAGS_MASK. No se cuenta como retirada de capacidad ni como nuevo tipo de espacio libre por sí sola.

## 4. Pruebas pendientes

Con imágenes descartables y herramientas Btrfs de versión fijada, comparar consultas soportadas/activas con y sin configuración experimental, montaje RO/RW bajo ambas ramas, layout de estructuras persistentes, parser de árbol, balance y remapeo, retorno ante corrupción y recuperación. No se ha utilizado mkfs, balance o modificación de superblock; no se afirma que btrfs-progs de una versión concreta permita crear o migrar el formato.

## Fuentes primarias

- `include/uapi/linux/btrfs.h`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/btrfs.h) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/btrfs.h).
- `include/uapi/linux/btrfs_tree.h`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/btrfs_tree.h) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/btrfs_tree.h).
- `fs/btrfs/fs.h`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/fs/btrfs/fs.h) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/btrfs/fs.h).
- `fs/btrfs/disk-io.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/fs/btrfs/disk-io.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/btrfs/disk-io.c).
- `fs/btrfs/sysfs.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/fs/btrfs/sysfs.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/btrfs/sysfs.c).
- `fs/btrfs/ioctl.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/fs/btrfs/ioctl.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/btrfs/ioctl.c).
- `fs/btrfs/tree-checker.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/fs/btrfs/tree-checker.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/btrfs/tree-checker.c).
- `fs/btrfs/volumes.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/fs/btrfs/volumes.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/btrfs/volumes.c).
- `fs/btrfs/relocation.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/fs/btrfs/relocation.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/btrfs/relocation.c).
- `fs/btrfs/block-group.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/fs/btrfs/block-group.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/btrfs/block-group.c).
- `fs/btrfs/Kconfig`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/fs/btrfs/Kconfig) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/btrfs/Kconfig).

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->

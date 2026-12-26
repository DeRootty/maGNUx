# F2FS: reserva, liberación y estado de alias de dispositivos

> [Índice de revisión](README.md) · [Diferencial general](../README.md) · [Manifiesto de evidencia 006](lote-006.json)

Corte: 23-12-2026. Linux vanilla v6.18.66 → v7.3.10. Revisión estática focalizada de las dos revisiones exactas; errores no exhaustivos y tamaños UAPI deducidos del layout, pendientes de compilación y prueba nativa/compat. Ninguna operación ejecutada sobre un filesystem real.

## 1. Contratos y alcance preexistente

El concepto de archivo de alias de dispositivo no es nuevo: en base ya existían el feature F2FS_FEATURE_DEVICE_ALIAS, la marca de inodo y F2FS_IOC_GET_DEV_ALIAS_FILE (ordinal 26). El destino incorpora control del estado de reserva por el servidor del filesystem. Los números de ioctl son específicos del dominio F2FS, no números de syscall.

| Operación | Base | Destino |
|---|---|---|
| F2FS_IOC_GET_DEV_ALIAS_FILE | Sí | Conservada, identifica inodo alias (1/0) |
| F2FS_IOC_RESERVE_DEV_ALIAS | No | _IO(F2FS_IOCTL_MAGIC, 28) |
| F2FS_IOC_RELEASE_DEV_ALIAS | No | _IO(F2FS_IOCTL_MAGIC, 29) |
| F2FS_IOC_GET_DEV_ALIAS_STATUS | No | _IOR(F2FS_IOCTL_MAGIC, 30, __u32) |

GET_DEV_ALIAS_STATUS exige que el inodo sea alias (EINVAL de otro modo) y escribe RELEASED=0 o RESERVED=1 en el argumento de 32 bits según F2FS_HAS_BLOCKS, que excluye del cómputo un bloque de xattr cuando corresponda. No exige CAP_SYS_ADMIN en el handler consultado; permanece el control de acceso al descriptor, ioctl y los controles comunes de F2FS. En la ruta nativa f2fs_ioctl comprueba además CP error (EIO) y disponibilidad de checkpoint (ENOSPC) antes del despacho. La consulta de identidad de archivo y la de reserva no son intercambiables.

## 2. RESERVE_DEV_ALIAS y RELEASE_DEV_ALIAS

Ambas operaciones exigen capable(CAP_SYS_ADMIN), checkpoint no deshabilitado y montaje que permita escritura; toman bloqueo del inodo y verifican IS_DEVICE_ALIASING. Reserva ya existente y liberación de alias ya liberado retornan cero en las rutas observadas.

RESERVE busca el dispositivo secundario asociado por el nombre del archivo (basename del path del dispositivo registrado en superblock), excluyendo el índice primario. No admite convertir cualquier archivo en alias ni suministrar un nuevo dispositivo por parámetro. Si no encuentra correspondencia marca necesidad de fsck, invoca el manejo de error y devuelve EFSCORRUPTED. Comprueba capacidad libre (ENOSPC), coordina reserva de segmentos, recolocación de segmentos activos y garbage collection, cuenta bloques, establece extent y tamaño del inodo e impide discard de los bloques reservados en ese momento. Finalmente solicita checkpoint.

RELEASE drena escritura del mapeo, toma GC y bloqueo de operación, trunca tamaño y bloques del alias, actualiza el inodo y solicita checkpoint. Si el truncate falla intenta restaurar el tamaño anterior. Las operaciones pueden provocar efectos internos en almacenamiento, no equivalen a marcar un booleano de proceso. Los errores antes del checkpoint y los del checkpoint final tienen momentos distintos: un resultado negativo no certifica que no se haya producido ningún efecto (el checkpoint se invoca después de actualizar el inodo y soltar los bloqueos y escritura de montaje). No se promete atomicidad ni reversión completa.

## 3. Cambios asociados a contratos existentes de nombres

En base fs/f2fs/namei.c no contenía comprobaciones IS_DEVICE_ALIASING en los métodos cotejados. En destino añade denegación EPERM explícita para:

- crear enlace duro a un archivo alias;
- eliminar directamente su vínculo (unlink);
- renombrar un alias como origen o sustituir un alias como destino;
- intercambio mediante rename cuando alguno de los dos objetos es alias.

Las comprobaciones de permisos ordinarias y el estado del filesystem siguen aplicándose. La denegación añadida es específica del inodo marcado; no afirmar que toda operación fuera aceptada en base con independencia de otros controles. Es una modificación de contrato observable por syscalls de nombres preexistentes aunque no cambien sus números ni las opciones en sus cabeceras públicas.

En destino el montaje comprueba que el feature de alias corresponda a configuración multidispositivo y restaura has_alias buscando inodos de alias de los dispositivos secundarios en raíz. Las consultas y las operaciones de nombres se vinculan por ello al estado persistente, no solo al descriptor abierto. La presencia del bit de feature, preexistente, no demuestra que todos los dispositivos estén reservados.

## 4. Pruebas pendientes

Imágenes multidispositivo **descartables**, no dispositivos de usuario: estado inicial/tras reserva/liberación y checkpoint; llamadas repetidas, error de espacio y de checkpoint, montaje de solo lectura, credenciales, herramientas previas y nueva ruta compat; link/unlink/rename/exchange comparativos y conservación de árbol. No se ha ejecutado gestión de bloques ni alterado ningún medio. El formato on-disk completo de F2FS y las otras diferencias del subsistema no quedan certificados.

## Fuentes primarias

- `include/uapi/linux/f2fs.h`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/f2fs.h) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/f2fs.h).
- `fs/f2fs/file.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/fs/f2fs/file.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/f2fs/file.c).
- `fs/f2fs/f2fs.h`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/fs/f2fs/f2fs.h) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/f2fs/f2fs.h).
- `fs/f2fs/namei.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/fs/f2fs/namei.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/f2fs/namei.c).
- `fs/f2fs/super.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/fs/f2fs/super.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/f2fs/super.c).
- `fs/f2fs/segment.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/fs/f2fs/segment.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/f2fs/segment.c).
- `fs/f2fs/data.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/fs/f2fs/data.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/f2fs/data.c).
- `include/linux/f2fs_fs.h`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/f2fs_fs.h) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/f2fs_fs.h).

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->

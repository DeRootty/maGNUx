# ublk: negociación, control de dispositivo y ABI de descriptores

> [Índice semántico](README.md) · [Diferencial general](../README.md) · [Evidencia lote 014](lote-014.json)

**Corte: 2026-12-23.** Linux vanilla 6.18.66 → 7.3.10, commits fijados. Cotejo estático focalizado. Los retornos negativos de una operación URING_CMD se observan en cqe.res, no necesariamente en el retorno de io_uring_enter. No se han ejecutado pruebas ni se ha certificado compatibilidad, seguridad o rendimiento.

## L014-E — Ampliación de UAPI y negociación

ublk mantiene dos dominios: control por /dev/ublk-control (uring_cmd, estructura ublksrv_ctrl_cmd de 32 bytes, requiere SQE128) y E/S por el cdev de cada dispositivo (distinto del bloque /dev/ublkbN, operaciones del protocolo ublk). Los nuevos códigos de control son _IOWR('u', 0x17/0x18/0x19, struct ublksrv_ctrl_cmd) para TRY_STOP_DEV, REG_BUF y UNREG_BUF. Se añaden códigos de E/S 0x25 a 0x27 descritos en [batch](ublk-batch.md). Ninguno añade un número de syscall.

GET_FEATURES conserva una salida u64 (len igual a UBLK_FEATURES_LEN, puntero obligatorio; EINVAL si formato inválido, EFAULT si copia falla). UBLK_F_ALL amplía bits; la respuesta ADD_DEV devuelve flags negociados (enmascara los no soportados, incorpora capacidades del driver). En 7.3.10:

| Feature | Bit | Contrato |
|---|---:|---|
| UBLK_F_BATCH_IO | 15 | Protocolo alternativo por cola |
| UBLK_F_INTEGRITY | 16 | Integridad con USER_COPY; visibilidad en GET_FEATURES depende de CONFIG_BLK_DEV_INTEGRITY |
| UBLK_F_SAFE_STOP_DEV | 17 | TRY_STOP_DEV; añadido por el driver a flags de dispositivo |
| UBLK_F_NO_AUTO_PART_SCAN | 18 | Omitir escaneo automático al iniciar |
| UBLK_F_SHMEM_ZC | 19 | Registro de memoria compartida |
| UBLK_F_IO_DESC_SIZE | 20 | Tamaño/stride negociado de descriptor |

BATCH_IO desactiva PER_IO_DAEMON y NEED_GET_DATA en los flags devueltos; no se trata de dos modelos de entrega simultáneos. Compruébese el valor devuelto, no sólo el solicitado. Los controles de recuperación, zona y USER_COPY/zero-copy/auto_buf_reg subsisten. ADD_DEV no privilegiado exige UBLK_F_UNPRIVILEGED_DEV y excluye USER_COPY, SUPPORT_ZERO_COPY y AUTO_BUF_REG, entre otros controles; si se posee CAP_SYS_ADMIN se elimina el flag unprivileged. No extender sin evidencia dicha prohibición a SHMEM_ZC: véase [datos](ublk-datos.md).

## L014-F — El campo reservado que adquiere significado

ublksrv_ctrl_dev_info sustituye pad0 de 16 bits por io_desc_size en el mismo offset 6; el formato base (64 bytes deducidos) y el ordinal de control no cambian. Sin el flag IO_DESC_SIZE, el driver fija io_desc_size a sizeof(ublksrv_io_desc) (24 bytes). Con el flag, ADD_DEV exige como mínimo ese tamaño, alineación múltiplo de _Alignof(ublksrv_io_desc) y máximo 256; si falla, EINVAL. En x86-64 se deduce alineación 8; en compat no asumir sin comprobar la alineación del kernel que ejecuta.

El descriptor común de 24 bytes conserva op_flags (opcode bits 0–7, flags 8–31), nr_sectors/nr_zones, start_sector y addr. El nuevo tamaño controla el **stride**, no autoriza a interpretar bytes de extensión sin un contrato adicional. ublk_get_iod usa tag × io_desc_size; tamaño del mapa por cola = round_up(queue_depth × io_desc_size, PAGE_SIZE); separación de mapas por cola = round_up(UBLK_MAX_QUEUE_DEPTH × io_desc_size, PAGE_SIZE). Con tamaño por defecto conserva la fórmula de base. El cliente debe usar valor negociado y ajustar offsets de mmap, no tratar toda la zona como array de structs de 24 bytes. El rechazo de VM_WRITE y retirada de VM_MAYWRITE ya estaban en 6.18.66, y se mantienen (no es novedad de 7.3.10); permanece el requisito de mm del servidor.

## L014-G — Parada segura y alcance de garantía

TRY_STOP_DEV obtiene el disco (ENODEV si no existe), toma open_mutex y devuelve EBUSY si disk_openers > 0. Si no hay abridores fija block_open y libera el mutex antes de ublk_ctrl_stop_dev. A diferencia de STOP_DEV, permite evitar la parada por la presencia de abridores en ese control. En ublk_open ahora se devuelve ENXIO si block_open está activo, **pero** el retorno temprano cuando capable(CAP_SYS_ADMIN) es anterior a esa comprobación; los controles propietarios de un dispositivo no privilegiado también se aplican antes del check.

Se registra esta salvedad estática frente a una interpretación absoluta del nombre SAFE_STOP: no se acredita impedir toda apertura privilegiada durante la transición. Capacidad, permisos del nodo, estado del disco y bloque genérico siguen siendo relevantes. No se declara una carrera reproducida ni una vulnerabilidad. STOP_DEV preexistente sigue siendo distinto, y no se cambia el procedimiento seguro de desmontar/cerrar recursos por el uso de este selector.

## L014-H — Escaneo y estados de parámetros

Para servidores de confianza 6.18.66 programa escaneo de particiones asíncrono tras add_disk; en 7.3.10, si NO_AUTO_PART_SCAN, no programa ese trabajo y limpia GD_SUPPRESS_PART_SCAN para servidores no unprivileged. Los no privilegiados mantienen la supresión. No afirmar que deshabilita cualquier escaneo posterior solicitado por otras rutas; es una opción de arranque del dispositivo.

SET_PARAMS conserva validación de len/types y rechazo EACCES cuando el dispositivo ya se usó. En la base, si falla la copia parcial sobre params se devuelve EFAULT sin restablecer todo el bloque; si falla ublk_validate_params se pone types a cero. En 7.3.10, ambos fallos tras comenzar copia/validación ponen **toda la estructura** de parámetros a cero. No se preserva el estado válido anterior; si falla antes de esa fase, no se alcanza dicho borrado. GET_PARAMS puede observar diferencia en el contenido devuelto. Además, el nuevo tipo INTEGRITY amplía la estructura (véase [datos](ublk-datos.md)); len se acota al tamaño conocido en ambos cortes.

Para los nuevos comandos de control, el modo privilegiado pasa por CAP_SYS_ADMIN. Para dispositivo no privilegiado, TRY_STOP_DEV/REG_BUF/UNREG_BUF requieren verificar permiso de lectura + escritura mediante path del cdev; el prefijo dev_path_len se retira de addr/len. El fd y las comprobaciones LSM siguen siendo independientes. La nueva separación de comandos de control que pueden dormir permite retornar EAGAIN bajo intento no bloqueante para reemisión; no es una promesa de operación instantánea.

## Pruebas pendientes

Probar GET_FEATURES con configuraciones distintas, flags solicitados y retornados; ADD_DEV sin flag y con tamaños válidos/inválidos, mmap de dos colas con stride negociado; STOP/TRY_STOP con disco inexistente, abierto y sin abridores, y aperturas concurrentes con/sin CAP_SYS_ADMIN. Verificar supresión de particiones por flag y estado GET_PARAMS tras fallar SET_PARAMS (copia parcial o parámetros inválidos). Dispositivos virtuales descartables.


## Fuentes primarias

- `include/uapi/linux/ublk_cmd.h`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/ublk_cmd.h) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/ublk_cmd.h).
- `drivers/block/ublk_drv.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/block/ublk_drv.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/block/ublk_drv.c).
- `drivers/block/Kconfig`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/block/Kconfig) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/block/Kconfig).
- `Documentation/block/ublk.rst`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/Documentation/block/ublk.rst) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/Documentation/block/ublk.rst).
- `include/uapi/linux/io_uring.h`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/io_uring.h) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/io_uring.h).
- `io_uring/uring_cmd.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/io_uring/uring_cmd.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/io_uring/uring_cmd.c).
- `include/linux/io_uring/cmd.h`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/io_uring/cmd.h) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/io_uring/cmd.h).

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->

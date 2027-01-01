# BSG y reservas persistentes: UAPI e ioctl

> [Índice semántico](README.md) · [Inicio de maGNUx](../../../../../README.md) · [Manifiesto 073](lote-073.json) · [Cruce man-pages](man-pages-lote-073.md)

**01-01-2027 · Linux 6.18.66 → 7.3.10.** Contraste estático focalizado y microensayo C de layout, sin ejecutar kernel, ioctl, sysfs, I/O físico ni comandos de dispositivo. Acreditaciones previas sólo contextuales.

## L073-I — BSG asíncrono y layout de finalización

**Clasificación:** ampliación UAPI y compatibilidad muestreada.

Se añade bsg_uring_cmd, medido 80/8 bytes, offsets request 0, response 24, timeout_ms 64. sg_io_v4 permanece 160/8 y offsets muestreados iguales. Helpers res2 empaquetan device, driver, host, sense_len (8 bits cada uno) y resid_len (32 bits): 256 roundtrips correctos sin dispositivo. Dispatcher BSG exige SQE128/CQE32 y proveedor uring_cmd o EOPNOTSUPP; SG_IO no se elimina.

**Evidencia:** [bsg.h · 6.18.66 · L1-L67](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/bsg.h#L1-L67) · [bsg.h · 7.3.10 · L1-L142](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/bsg.h#L1-L142) · [bsg.c · 7.3.10 · L166-L200](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/block/bsg.c#L166-L200).

**Verificación pendiente:** Contrastar UAPI instalada, compat, capacidades de ring, proveedores, cancelación, vida de buffers y errores bajo carga.

## L073-J — Contrato proveedor SCSI BSG

**Clasificación:** restricciones semánticas y estados diferenciados.

SCSI BSG acepta protocolo/subprotocolo focal, CDB no vacía y acotada; rechaza transferencias bidireccionales e iovec_count no cero aunque el tipo UAPI declare vectores. Mapeo fijo o plano, modo no bloqueante, scsi_cmd_allowed según modo de apertura y timeout; devuelve EIOCBQUEUED al despachar. CQE errno distinto de estados device/driver/host/resid. Cancelación no copia sense; sense_len_wr puede estar calculado antes de copy_to_user fallido: no deducir entrega exitosa sólo de ese campo.

**Evidencia:** [scsi_bsg.c · 7.3.10 · L31-L83](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/scsi/scsi_bsg.c#L31-L83) · [scsi_bsg.c · 7.3.10 · L110-L202](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/scsi/scsi_bsg.c#L110-L202).

**Verificación pendiente:** Comprobar disposición SQE/CQE, autorización, límites, cancelación, errores de copia, estados de dispositivo y proveedores que no implementan la vía; sin transportar comandos reales.

## L073-K — Lectura de reservas persistentes

**Clasificación:** nuevas operaciones genéricas ioctl.

READ_KEYS y READ_RESERVATION números 206 y 207, estructuras 16/8, direcciones medidas IOWR/IOR. Linux limita PR_KEYS_MAX a 65536; num_keys entrada capacidad y salida total, devuelve generación y copia mínimo; copia tardía puede devolver EFAULT. Se rechazan particiones aun con privilegio; CAP_SYS_ADMIN o modo de apertura pertinente, lectura para consultas, escritura para modificación. Requiere proveedor pr_ops. No confundir claves de reserva con contraseñas o autoridad general.

**Evidencia:** [pr.h · 6.18.66 · L1-L68](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/pr.h#L1-L68) · [pr.h · 7.3.10 · L1-L84](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/pr.h#L1-L84) · [ioctl.c · 7.3.10 · L317-L337](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/block/ioctl.c#L317-L337) · [ioctl.c · 7.3.10 · L429-L508](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/block/ioctl.c#L429-L508).

**Verificación pendiente:** Contrastar proveedores, particiones, modos, capacidad/overflow, usercopy, compat y herramienta; no reservar ni modificar discos.

## L073-L — Semántica PR de NVMe y SCSI

**Clasificación:** diferencia focal de proveedores.

NVMe consulta reporte extendido con fallback; conversión little endian; reintenta si varía número de registros, hasta tres y EAGAIN: no lectura transaccional universal. SCSI big endian, longitud de asignación 16-bit limita la consulta a 8190 claves (8 de cabecera y 8 por clave). Para reserva ausente SCSI retorna antes de asignar generation (estructura genérica inicializada a cero), mientras NVMe devuelve generation del reporte aunque no haya registros. No generalizar a otros proveedores ni confundir capacidad de buffer con total registrado.

**Evidencia:** [pr.c · 7.3.10 · L209-L275](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/nvme/host/pr.c#L209-L275) · [pr.c · 7.3.10 · L278-L339](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/nvme/host/pr.c#L278-L339) · [sd.c · 7.3.10 · L2069-L2138](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/scsi/sd.c#L2069-L2138) · [ioctl.c · 7.3.10 · L480-L508](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/block/ioctl.c#L480-L508).

**Verificación pendiente:** Probar semántica de generación, truncamiento, reporte, cambios concurrentes, multipath y errores por transporte en hardware de ensayo.

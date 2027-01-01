# Almacenamiento: CCISS, UFS y OPAL

> [Índice semántico](README.md) · [Inicio de maGNUx](../../../../../README.md) · [Manifiesto 073](lote-073.json) · [Cruce man-pages](man-pages-lote-073.md)

**01-01-2027 · Linux 6.18.66 → 7.3.10.** Contraste estático focalizado y microensayo C de layout, sin ejecutar kernel, ioctl, sysfs, I/O físico ni comandos de dispositivo. Acreditaciones previas sólo contextuales.

## L073-M — Descubrimiento CCISS BIG_PASSTHRU

**Clasificación:** nueva consulta de soporte, proveedor específico.

CCISS_BIG_PASSTHRU_SUPPORTED número 19, _IO sin payload. smartpqi devuelve cero al reconocerlo; hpsa mantiene BIG_PASSTHRU pero nueva consulta cae en ENOTTY. Layout común BIG_IOCTL_Command_struct medido 96/8 bytes. No confundir ausencia de probe con ausencia de passthrough, ni resultado de probe con autorización de cualquier comando.

**Evidencia:** [cciss_ioctl.h · 6.18.66 · L1-L89](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/cciss_ioctl.h#L1-L89) · [cciss_ioctl.h · 7.3.10 · L1-L90](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/cciss_ioctl.h#L1-L90) · [smartpqi_init.c · 7.3.10 · L7076-L7111](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/scsi/smartpqi/smartpqi_init.c#L7076-L7111) · [hpsa.c · 7.3.10 · L6616-L6664](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/scsi/hpsa.c#L6616-L6664).

**Verificación pendiente:** Revisar proveedores, compat32, modo y autorización, herramientas, límites y error; sin emitir passthrough.

## L073-N — UFS UPIU: comentario y recorrido BSG

**Clasificación:** cambio documental y funcional separado.

La cabecera UFS sólo modifica comentarios; en destino value aparece como B-6,7 igual que length, pero microensayo de utp_upiu_query da tamaño 20/4, length offset 6, value offset 8 en ambos. Conservar discrepancia sin convertir offset C en verificación completa del protocolo. El proveedor UFS BSG incorpora lectura agregada y comprobación de tamaño, de solicitud y transferencia, sin introducir campo público nuevo en esta cabecera. No declarar identidad runtime.

**Evidencia:** [scsi_bsg_ufs.h · 6.18.66 · L1-L222](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/scsi/scsi_bsg_ufs.h#L1-L222) · [scsi_bsg_ufs.h · 7.3.10 · L1-L221](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/scsi/scsi_bsg_ufs.h#L1-L221) · [ufs_bsg.c · 7.3.10 · L16-L59](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/ufs/core/ufs_bsg.c#L16-L59) · [ufs_bsg.c · 7.3.10 · L148-L181](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/ufs/core/ufs_bsg.c#L148-L181).

**Verificación pendiente:** Reconciliar documentación de bytes con protocolo, endianness y variantes; contrastar tamaños, permisos, error y proveedores; no ejecutar comandos UFS.

## L073-O — OPAL: ampliación de administración de rangos

**Clasificación:** nuevos números ioctl y separación de autoridad.

Se añaden 242–246: reactivación, configuración de start/length, habilitación/deshabilitación, consulta SUM, reset del stack. Medidas: opal_lr_react 544/1, opal_sum_ranges 280/1, opal_user_lr_setup común 296/8; stack reset sin payload. sed_ioctl exige CAP_SYS_ADMIN y dispositivo soportado; selección de rangos excluyente y sesión administrativa, configuración de rango y habilitación separadas; rango global no admite offset/length. Operaciones serializadas; no asignar autoridad al espacio de usuario por existencia de declaración.

**Evidencia:** [sed-opal.h · 6.18.66 · L1-L220](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/sed-opal.h#L1-L220) · [sed-opal.h · 7.3.10 · L1-L250](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/sed-opal.h#L1-L250) · [sed-opal.c · 7.3.10 · L3045-L3069](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/block/sed-opal.c#L3045-L3069) · [sed-opal.c · 7.3.10 · L3100-L3144](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/block/sed-opal.c#L3100-L3144) · [sed-opal.c · 7.3.10 · L3592-L3608](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/block/sed-opal.c#L3592-L3608) · [sed-opal.c · 7.3.10 · L3677-L3699](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/block/sed-opal.c#L3677-L3699).

**Verificación pendiente:** Verificar rutas de dispositivo, sesiones, validación de rangos, autorización, compat, firmware y errores; no modificar claves ni rangos reales.

## L073-P — OPAL: consulta SUM y reinicio del stack

**Clasificación:** dirección declarada no agota transferencia; recuperación de protocolo.

GET_SUM_STATUS es _IOW pero tras éxito copia al usuario campos de resultado a partir de num_lrs (omite clave/sesión); EFAULT posible después de operación. Proveedor usa sesión Admin1 o Anybody según presencia de clave, sin eludir CAP_SYS_ADMIN de sed_ioctl. STACK_RESET devuelve EBUSY si respuesta pendiente de longitud esperada y EIO si respuesta de fallo; no acredita borrado, restablecimiento de seguridad ni entrega exitosa de datos. No ejecutar operación en este lote.

**Evidencia:** [sed-opal.h · 7.3.10 · L114-L124](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/sed-opal.h#L114-L124) · [sed-opal.h · 7.3.10 · L244-L249](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/sed-opal.h#L244-L249) · [sed-opal.c · 7.3.10 · L3513-L3590](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/block/sed-opal.c#L3513-L3590) · [sed-opal.c · 7.3.10 · L3592-L3608](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/block/sed-opal.c#L3592-L3608).

**Verificación pendiente:** Contrastar documentación de dirección y copy, firmware/transportes, alcance del reset, estados y recuperación en medios de laboratorio autorizados.

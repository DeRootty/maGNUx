# UFS: notificación de QoS DME

> [Índice semántico](README.md) · [Inicio de maGNUx](../../../../../README.md) · [Manifiesto 074](lote-074.json) · [Cruce man-pages](man-pages-lote-074.md)

**02-01-2027 · Linux 6.18.66 → 7.3.10.** Contraste estático focalizado, comparación de identificadores DRBD y microensayo C de layout, sin ejecutar kernel, netlink, ioctl, sysfs, I/O físico ni comandos de dispositivo. Acreditaciones previas sólo contextuales.

## L074-J — Notificación de QoS DME UFS

**Clasificación:** nuevo sysfs y semántica de evento no acumulativo.

dme_qos_notification RW devuelve hexadecimal mediante atomic_read, admite cualquier representación válida de cero y rechaza no cero; store pone cero. En inicialización post-dispositivo pone 0x1 y notifica; en manejo UIC DME error enmascara 0xE y usa atomic_set, no OR ni contador. Lectura no borra, escritura sí; evento nuevo puede sustituir anterior, y limpiar concurrentemente puede perder evidencia. Referencia kernfs se adquiere y libera; ausencia de handle no impide actualización. No acredita rendimiento, auditoría durable, garantías QoS ni clearing de registro HW. Contexto de BSG UFS del 073, diferente superficie.

**Evidencia:** [sysfs-driver-ufs · 7.3.10 · L1770-L1793](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/Documentation/ABI/testing/sysfs-driver-ufs#L1770-L1793) · [ufs-sysfs.c · 7.3.10 · L628-L654](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/ufs/core/ufs-sysfs.c#L628-L654) · [ufs-sysfs.c · 7.3.10 · L672-L692](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/ufs/core/ufs-sysfs.c#L672-L692) · [ufshcd.c · 7.3.10 · L7296-L7311](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/ufs/core/ufshcd.c#L7296-L7311) · [ufshcd.c · 7.3.10 · L9428-L9444](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/ufs/core/ufshcd.c#L9428-L9444) · [ufshcd.c · 7.3.10 · L10082-L10086](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/ufs/core/ufshcd.c#L10082-L10086) · [ufshcd.c · 7.3.10 · L11437-L11442](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/ufs/core/ufshcd.c#L11437-L11442) · [ufshcd.h · 7.3.10 · L1083-L1087](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/ufs/ufshcd.h#L1083-L1087) · [ufshcd.h · 7.3.10 · L1280-L1281](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/ufs/ufshcd.h#L1280-L1281) · [ufshci.h · 7.3.10 · L274-L279](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/ufs/ufshci.h#L274-L279).

**Verificación pendiente:** Contrastar dispositivo/firmware, permisos y rutas de evento, polling, pérdida de bits y concurrentes, lifecycle y lectura hexadecimal; no forzar errores.

# Arranque: reboot-mode y ACPI FPDT

> [Índice semántico](README.md) · [Inicio de maGNUx](../../../../../README.md) · [Manifiesto 076](lote-076.json) · [Cruce man-pages](man-pages-lote-076.md)

**02-01-2027 · Linux 6.18.66 → 7.3.10.** Contraste estático focalizado y microensayos C de cabeceras públicas y modelo de longitud; sin ejecutar kernel, netlink, ioctl, sysfs, firmware ni hardware.

## L076-J — Reboot-mode: descubrimiento de argumentos

**Clasificación:** nueva clase sysfs de observación RO.

La clase reboot-mode crea un dispositivo llamado por nombre de driver con copia de modos obtenidos de propiedades mode-; exige leer u32 y nombre no vacío. Lista declara argumentos conocidos; no lista magic ni autoriza reboot. Notifier intenta coincidencia exacta y después normalización de espacio/coma/barra; sólo si magic distinto de cero llama write, descarta retorno y devuelve NOTIFY_DONE. Por tanto una etiqueta listada (posible magic cero) no acredita cambio persistido ni éxito de reset. Proveedores nvmem/syscon registran callbacks propios sin cambios de blob, no extrapolar qcom u otros. Documento deja KernelVersion TBD, no se asigna versión de introducción exacta.

**Evidencia:** [sysfs-class-reboot-mode-reboot_modes · 7.3.10 · L1-L39](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/Documentation/ABI/testing/sysfs-class-reboot-mode-reboot_modes#L1-L39) · [reboot-mode.c · 7.3.10 · L75-L116](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/power/reset/reboot-mode.c#L75-L116) · [reboot-mode.c · 7.3.10 · L118-L162](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/power/reset/reboot-mode.c#L118-L162) · [reboot-mode.c · 7.3.10 · L170-L228](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/power/reset/reboot-mode.c#L170-L228) · [reboot-mode.c · 7.3.10 · L342-L357](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/power/reset/reboot-mode.c#L342-L357) · [reboot-mode.h · 7.3.10 · L1-L19](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/reboot-mode.h#L1-L19) · [nvmem-reboot-mode.c · 7.3.10 · L20-L68](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/power/reset/nvmem-reboot-mode.c#L20-L68) · [syscon-reboot-mode.c · 7.3.10 · L23-L67](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/power/reset/syscon-reboot-mode.c#L23-L67).

**Verificación pendiente:** Contrastar reboot syscall/competencias previas, DT y nombres, magic cero, resultado de callback, permisos y firmware; no reiniciar.

## L076-K — Reboot-mode: longitud de salida textual

**Clasificación:** discrepancia estática reproducida en modelo C.

Show suma caracteres de cada nombre con espacio, luego reemplaza último espacio por salto de línea pero retorna size + caracteres de la segunda escritura. sysfs_emit_at devuelve cantidad escrita desde offset, sin NUL. Muestra de aritmética (snprintf en buffer acotado, no ejecución kernel): dos modos, size=16, segunda escritura=1, retorno=17, strlen=16 y siguiente byte NUL. Indicio de retorno un byte adicional en ruta no truncada; no confundir con prueba de read real, y faltan límite PAGE_SIZE y caché kernfs. ENODATA si lista vacía. Conservar evidencia sin aconsejar operaciones de reboot.

**Evidencia:** [reboot-mode.c · 7.3.10 · L44-L73](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/power/reset/reboot-mode.c#L44-L73) · [file.c · 7.3.10 · L769-L794](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/sysfs/file.c#L769-L794).

**Verificación pendiente:** Verificar en entorno kernel con lectura no mutante, longitud en límites PAGE_SIZE y compatibilidad parser; no ejecutar reboot.

## L076-L — Reboot-mode: vida y nombre de dispositivo

**Clasificación:** cambios de registro/retirada, incertidumbre de referencia.

El dispositivo se nombra por driver, no identidad física, y copia modos en almacenamiento propio. Si create falla, se ejecuta unregister. Unregister busca por nombre en clase; class_find_device toma referencia que su contrato exige soltar con put_device. Callback focal hace device_unregister y libera datos, no se observa put_device adicional. Preservar posible desequilibrio de referencia y riesgo de confundir instancias del mismo driver (no demostrado en runtime); no inferir disponibilidad persistente del listado ni promesa de lifetime.

**Evidencia:** [reboot-mode.c · 7.3.10 · L118-L162](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/power/reset/reboot-mode.c#L118-L162) · [reboot-mode.c · 7.3.10 · L214-L228](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/power/reset/reboot-mode.c#L214-L228) · [reboot-mode.c · 7.3.10 · L230-L281](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/power/reset/reboot-mode.c#L230-L281) · [class.c · 7.3.10 · L433-L478](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/base/class.c#L433-L478).

**Verificación pendiente:** Contrastar altas duplicadas, error antes/después de registro de notifier, refcount/lifecycle y accesos concurrentes; no desregistrar plataforma.

## L076-M — ACPI FPDT: exposición binaria de subtables

**Clasificación:** dos nuevos bin_attributes de sólo lectura 0400.

FBPT y S3PT presentan bytes brutos de subtables de firmware, distinto de métricas ns ya existentes. Se comprueban dirección física en configuración x86 correspondiente, firma, tamaño de cabecera y longitud de registros, y se mapea la longitud declarada por firmware. bin_attr private apunta a región mapeada; helper copia desde offset con límites en sysfs_kf_bin_read. Si falla crear binario, avisa pero retorna 0; ausencia posible incluso con tabla presente. No se observa copia inmutable ni validación criptográfica de bytes; no certifica tiempo real de arranque, integridad o presencia universal.

**Evidencia:** [sysfs-firmware-acpi · 6.18.66 · L1-L44](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/Documentation/ABI/testing/sysfs-firmware-acpi#L1-L44) · [sysfs-firmware-acpi · 7.3.10 · L1-L48](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/Documentation/ABI/testing/sysfs-firmware-acpi#L1-L48) · [acpi_fpdt.c · 7.3.10 · L144-L219](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/acpi/acpi_fpdt.c#L144-L219) · [acpi_fpdt.c · 7.3.10 · L280-L324](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/acpi/acpi_fpdt.c#L280-L324) · [acpi_fpdt.c · 7.3.10 · L327-L383](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/acpi/acpi_fpdt.c#L327-L383) · [file.c · 7.3.10 · L796-L821](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/sysfs/file.c#L796-L821).

**Verificación pendiente:** Validar límites, vida del mapeo, subtables duplicadas y limpieza, autoridad, consistencia de datos tras S3 y especificación ACPI; no mapear memoria física.

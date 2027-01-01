# NVMe: configfs, sysfs y diagnóstico

> [Índice semántico](README.md) · [Inicio de maGNUx](../../../../../README.md) · [Manifiesto 073](lote-073.json) · [Cruce man-pages](man-pages-lote-073.md)

**01-01-2027 · Linux 6.18.66 → 7.3.10.** Contraste estático focalizado y microensayo C de layout, sin ejecutar kernel, ioctl, sysfs, I/O físico ni comandos de dispositivo. Acreditaciones previas sólo contextuales.

## L073-E — Inventarios nuevos, interfaces de épocas diferentes

**Clasificación:** incorporación documental, no creación masiva de ABI.

configfs-nvmet y sysfs-nvme son archivos nuevos en el extremo destino (50 y 66 líneas What: respectivamente, no número de contratos independientes); declaran grupos de atributos desde 4.x hasta 7.x. addr_treq, device_path, enable, resv_enable y política de hosts ya tienen proveedores en base; no contabilizar todo como novedades. Los dos documentos se incorporan al inventario literal, dejando pendientes sus proveedores y entradas no focalizadas.

**Evidencia:** [configfs-nvmet · 7.3.10 · L1-L352](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/Documentation/ABI/stable/configfs-nvmet#L1-L352) · [sysfs-nvme · 7.3.10 · L1-L453](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/Documentation/ABI/stable/sysfs-nvme#L1-L453) · [configfs.c · 6.18.66 · L185-L223](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/nvme/target/configfs.c#L185-L223) · [configfs.c · 7.3.10 · L185-L223](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/nvme/target/configfs.c#L185-L223) · [configfs.c · 6.18.66 · L539-L574](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/nvme/target/configfs.c#L539-L574) · [configfs.c · 7.3.10 · L539-L574](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/nvme/target/configfs.c#L539-L574) · [configfs.c · 6.18.66 · L703-L730](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/nvme/target/configfs.c#L703-L730) · [configfs.c · 6.18.66 · L790-L810](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/nvme/target/configfs.c#L790-L810) · [configfs.c · 6.18.66 · L1201-L1228](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/nvme/target/configfs.c#L1201-L1228).

**Verificación pendiente:** Cotejar cada What, grupo, versión, alias y proveedor, incluidas variantes transporte/auth/passthru; no declarar cobertura integral NVMe.

## L073-F — Autoridad y estado de target NVMe

**Clasificación:** continuidad focal y ampliación param_mdts.

addr_treq se cambia con puerto inactivo y rechaza combinación TLS 1.3 no especificada; device_path y resv_enable exigen namespace deshabilitado. device_path admite cadena no vacía, el proveedor intenta bloque y, ante -ENOTBLK, fichero: descripción por bloque no agota el contrato. Enable se serializa; allow_any y lista de hosts explícitos son mutuamente excluyentes. Nuevo param_mdts: default interno -1 deja elección al transporte (inicialización acreditada), store sólo acepta 0..NVMET_MAX_MDTS y puerto inactivo; core normaliza fuera de rango a cero. No confundir default interno con valor escribible ni garantía efectiva de transferencia.

**Evidencia:** [configfs.c · 7.3.10 · L185-L223](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/nvme/target/configfs.c#L185-L223) · [configfs.c · 7.3.10 · L304-L329](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/nvme/target/configfs.c#L304-L329) · [configfs.c · 7.3.10 · L539-L574](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/nvme/target/configfs.c#L539-L574) · [configfs.c · 7.3.10 · L731-L757](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/nvme/target/configfs.c#L731-L757) · [configfs.c · 7.3.10 · L818-L837](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/nvme/target/configfs.c#L818-L837) · [configfs.c · 7.3.10 · L1295-L1322](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/nvme/target/configfs.c#L1295-L1322) · [configfs.c · 7.3.10 · L2150-L2162](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/nvme/target/configfs.c#L2150-L2162) · [core.c · 7.3.10 · L373-L383](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/nvme/target/core.c#L373-L383) · [core.c · 7.3.10 · L586-L649](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/nvme/target/core.c#L586-L649).

**Verificación pendiente:** Verificar permisos de configfs, transporte, enable/disable, autenticación, fallo durante habilitación, ficheros vs bloques y límites efectivos.

## L073-G — Temporización, TLS y quirks de host NVMe

**Clasificación:** interfaz preexistente y ampliaciones focales.

ctrl_loss_tmo y reconnect_delay ya existían: off si max_reconnects=-1, timeout derivado del producto y redondeo en configuración; store del retardo destino exige u32 positivo <= INT_MAX. quirks expone nombres de máscara; tls_mode es lectura condicionada por configuración y opciones TCP tls/concat, no prueba de sesión autenticada. admin_timeout/io_timeout nuevos controles en ms, no cero, convertidos a jiffies, rechazan controladores ya iniciados, propagan a colas. No son garantías de latencia física ni evidencia de que una sesión se estableció.

**Evidencia:** [sysfs.c · 6.18.66 · L482-L540](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/nvme/host/sysfs.c#L482-L540) · [sysfs.c · 7.3.10 · L579-L640](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/nvme/host/sysfs.c#L579-L640) · [sysfs.c · 7.3.10 · L706-L812](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/nvme/host/sysfs.c#L706-L812) · [sysfs.c · 7.3.10 · L1074-L1124](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/nvme/host/sysfs.c#L1074-L1124).

**Verificación pendiente:** Revisar cambios de parsing, límites temporales, Kconfig, conectividad, estado, proveedores y compatibilidad de aplicaciones.

## L073-H — Diagnóstico NVMe y alcance de contadores

**Clasificación:** nuevas lecturas/escrituras condicionadas.

Contadores diag por namespace/controller se exponen según visibilidad y multipath; código distingue head y namespace, no sólo configuración. Valores son modificables por store de unsigned long, por lo que no son evidencia inmutable; en reconnects la lectura suma acumulado y actual mientras store modifica acumulado. Cero escrito no acredita necesariamente lectura cero ni ausencia de incidentes. Sin contrastar todos los puntos de incremento ni sincronización global.

**Evidencia:** [sysfs.c · 7.3.10 · L350-L448](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/nvme/host/sysfs.c#L350-L448) · [sysfs.c · 7.3.10 · L1130-L1234](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/nvme/host/sysfs.c#L1130-L1234).

**Verificación pendiente:** Contrastar unidades, puntos de incremento, overflow, concurrencia, multipath, permisos y transporte; no usar como auditoría irreversible.

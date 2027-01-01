# FWCTL BNXT: RPC, mediación DMA y respuesta

> [Índice semántico](README.md) · [Inicio de maGNUx](../../../../../README.md) · [Manifiesto 069](lote-069.json) · [Cruce man-pages](man-pages-lote-069.md)

**01-01-2027 · Linux 6.18.66 → 7.3.10.** Contraste estático focalizado y microensayo C de layout, sin ejecución de ioctl, firmware, kernel, Sphinx ni revisión textual integral. HSI completo y llamantes restantes no cotejados.

## L069-D — Alta de proveedor y capacidades anunciadas

**Clasificación:** incorporación UAPI y proveedor.

BNXT expone struct fwctl_info_bnxt, u32 uctx_caps: cuatro índices de capacidad (0–3), la apertura fija sus cuatro bits (0xf), info devuelve la estructura de tamaño 4. No son cuatro ioctl adicionales ni acreditación del permiso efectivo ni prueba de soporte de cada comando. Macro de máximo por buffer DMA 64 KiB. La documentación describe intercambio HWRM entre buffers y referencia una cabecera interna, no una ABI universal de todos los comandos. No se ejecutan ejemplos ni se certifica el estándar de firmware.

**Evidencia:** [bnxt.h · 7.3.10 · L1-L30](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/fwctl/bnxt.h#L1-L30) · [bnxt_fwctl.rst · 7.3.10 · L1-L74](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/Documentation/userspace-api/fwctl/bnxt_fwctl.rst#L1-L74) · [main.c · 7.3.10 · L15-L60](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/fwctl/bnxt/main.c#L15-L60).

**Verificación pendiente:** Comprobar descubrimiento efectivo, permisos, compat, identidad de dispositivo y validez de catálogo por firmware y plataforma; HSI completo pendiente.

## L069-E — Validación independiente por operación

**Clasificación:** incorporación de barrera específica.

El proveedor aplica lista admitida de comandos y mínimo scope, distingue 33 entradas de descriptor DMA en la tabla de fuente; rechaza por defecto y si ULP está detenido. Para DMA reconocido exige tamaño de estructura exacto; para RPC genérico HWRM exige mínimos de input/output y máximo de entrada HWRM_MAX_REQ_LEN. La comprobación y el envío se serializan en en_dev_lock. Las comprobaciones de núcleo siguen siendo necesarias; no deducir que el proveedor verifica toda semántica interna del firmware ni que scope de lectura significa ausencia de todo efecto.

**Evidencia:** [main.c · 7.3.10 · L60-L114](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/fwctl/bnxt/main.c#L60-L114) · [main.c · 7.3.10 · L114-L261](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/fwctl/bnxt/main.c#L114-L261) · [main.c · 7.3.10 · L269-L326](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/fwctl/bnxt/main.c#L269-L326) · [main.c · 7.3.10 · L384-L483](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/fwctl/bnxt/main.c#L384-L483) · [main.c · 7.3.10 · L515-L579](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/fwctl/bnxt/main.c#L515-L579).

**Verificación pendiente:** Auditar matriz de categorías y permisos frente a especificaciones HSI, firmware, PF/VF y validaciones internas; ensayar denegación y revocación sin presuponer integridad general.

## L069-F — Mediación de DMA y propiedad de memoria

**Clasificación:** incorporación de recorrido y límites focales.

Se extraen direcciones de usuario en campos descritos y se ponen a cero en copia de entrada; longitud little-endian, multiplicación comprobada, positiva y <=64 KiB por búfer; máximo cuatro campos en estructura descriptor, no equivale a máximo RPC total. Se reserva memoria DMA coherente en kernel, copia TO_DEVICE, sustituye con direcciones DMA del kernel, copia FROM_DEVICE en salida y libera. No hay aquí afirmación de aislamiento IOMMU o validez de todos los campos HSI. Se conserva incertidumbre estática: el mismo unmap realiza copyout de los campos FROM_DEVICE ya mapeados tanto en fallo parcial previo al envío como después de un error de transporte; comprobar contenido, validez, efectos y política de error, sin afirmar fuga o explotación reproducida.

**Evidencia:** [main.c · 7.3.10 · L60-L108](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/fwctl/bnxt/main.c#L60-L108) · [main.c · 7.3.10 · L280-L382](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/fwctl/bnxt/main.c#L280-L382) · [main.c · 7.3.10 · L539-L605](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/fwctl/bnxt/main.c#L539-L605).

**Verificación pendiente:** Verificar límites, alineación y layout HSI, fallo parcial, copyout, fallo o reset del firmware y propiedad de buffers; no certificar aislamiento ni efecto sobre usuario.

## L069-G — Respuesta, transporte y estado de firmware

**Clasificación:** incorporación de contrato de respuesta diferenciado.

El proveedor reserva respuesta puesta a cero; bnxt_send_msg copia respuesta limitada a capacidad si hay longitud y devuelve estado de transporte. En fallo de envío, si no hay error_code del firmware, el proveedor refleja rc en campo little-endian de 16 bits; devuelve buffer (salvo errores de validación/reserva/copia), no necesariamente errno por ioctl. No actualiza out_len al valor real de respuesta HWRM; el core comunica longitud del proveedor. Clases internas de timeout 500/2000/60000 ms no son garantías de latencia. No identificar éxito ioctl con éxito firmware; interpretación de códigos de transporte vs firmware y longitud válida pendiente.

**Evidencia:** [main.c · 7.3.10 · L485-L605](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/fwctl/bnxt/main.c#L485-L605) · [bnxt_ulp.c · 7.3.10 · L236-L271](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/net/ethernet/broadcom/bnxt/bnxt_ulp.c#L236-L271) · [main.c · 7.3.10 · L125-L143](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/fwctl/main.c#L125-L143).

**Verificación pendiente:** Contrastar respuestas cortas, sobredimensionadas, error de transporte codificado, error firmware, timeout, reset, validez, copyout y longitud; no ejecutar comandos físicos.

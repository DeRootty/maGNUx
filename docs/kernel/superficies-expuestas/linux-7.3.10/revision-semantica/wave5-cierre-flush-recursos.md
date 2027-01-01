# Wave5: FLUSH, cierre y recursos del proveedor

> [Índice semántico](README.md) · [Inicio de maGNUx](../../../../../README.md) · [Manifiesto 063](lote-063.json) · [Cruce man-pages](man-pages-lote-063.md)

**01-01-2027 · Linux 6.18.66 → 7.3.10.** Contraste estático focalizado. No acredita ejecución, revisión textual integral ni reacción de firmware/hardware. No repite 060–062.

## L063-I — FLUSH: separación de error de firmware y mutex

**Clasificación:** modificación de reintentos y bloqueo.

En base la readquisición de hw_lock sobrescribía ret y usaba disp_idx > 0 mientras mantenía el lock al llamar set_disp_flag (que también intenta adquirirlo). En destino usa mutex_ret, conserva ret de FLUSH y reintenta EBUSY hasta límite con umbral MAX_FIRMWARE_CALL_RETRY=10; incluye índice 0 y libera hw_lock alrededor de set_disp_flag. get_output_info retorna estado, pero su retorno no se comprueba antes de consultar dec_info.index_frame_display. No se afirma que el flush sea correcto en todos los caminos ni que la posible condición se reproduzca.

**Evidencia:** [wave5-vpuapi.c · 6.18.66 · L52-L93](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/media/platform/chips-media/wave5/wave5-vpuapi.c#L52-L93) · [wave5-vpuapi.c · 7.3.10 · L52-L99](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/platform/chips-media/wave5/wave5-vpuapi.c#L52-L99) · [wave5-vpuapi.c · 7.3.10 · L501-L529](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/platform/chips-media/wave5/wave5-vpuapi.c#L501-L529) · [wave5-vpuapi.c · 7.3.10 · L638-L654](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/platform/chips-media/wave5/wave5-vpuapi.c#L638-L654) · [wave5-vpuapi.h · 7.3.10 · L164-L169](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/platform/chips-media/wave5/wave5-vpuapi.h#L164-L169).

**Verificación pendiente:** Probar EBUSY repetido, reentrancia, mutex interrumpido, índice 0 y error de get_output_info, contador exacto de intentos y uso de dec_info no inicializado si falla antes de memset.

## L063-J — Cierre de decodificador e intercambio de resultados

**Clasificación:** modificación de liberación de recursos.

En destino dec_close diferencia ret_mutex de ret, corta tras éxito o razón distinta de STILL_RUNNING, y en el caso pendiente obtiene output info con hw_lock liberado antes de readquirirlo. Se mantiene el límite de reintentos y se libera DMA y auxiliares en el camino de éxito, añadiendo mutex_destroy(feed_lock). El helper común retira instancia de lista protegida y libera contexto M2M antes de close_func; si sigue activo o falla el cierre puede retornar antes de cleanup. La inicialización de feed_lock también ocurre antes de varios fallos de apertura y cleanup_inst llama al helper común. No se acredita simetría de destrucción en todos los extremos.

**Evidencia:** [wave5-vpuapi.c · 6.18.66 · L203-L252](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/media/platform/chips-media/wave5/wave5-vpuapi.c#L203-L252) · [wave5-vpuapi.c · 7.3.10 · L209-L280](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/platform/chips-media/wave5/wave5-vpuapi.c#L209-L280) · [wave5-vpu-dec.c · 7.3.10 · L1902-L1935](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/platform/chips-media/wave5/wave5-vpu-dec.c#L1902-L1935) · [wave5-vpu-dec.c · 7.3.10 · L1990-L2007](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/platform/chips-media/wave5/wave5-vpu-dec.c#L1990-L2007) · [wave5-helper.c · 7.3.10 · L35-L61](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/platform/chips-media/wave5/wave5-helper.c#L35-L61) · [wave5-helper.c · 7.3.10 · L84-L112](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/platform/chips-media/wave5/wave5-helper.c#L84-L112).

**Verificación pendiente:** Contrastar cierre desde NONE, fallos de apertura y firmware, destrucción del mutex, vida de lista y DMA, error output ignorado/error de cierre, PM y concurrencia; revisar resultados observados y ausencia de recursos huérfanos.

## L063-K — Puntero de lectura y diagnóstico

**Clasificación:** modificación de representación de fallo.

wave5_vpu_dec_get_rd_ptr devuelve dma_addr_t: si la toma de mutex falla, antes devolvía ret en ese tipo de dirección; ahora devuelve cero mediante rd_ptr inicializado. streamoff_output copia ese resultado a last_rd_ptr y a punteros de lectura/escritura del estado. Queda por determinar si cero funciona como centinela inequívoco para cada llamante y mapeo DMA. get_output_info añade WARN_ON para argumento nulo manteniendo EINVAL; RESULT_NOT_READY y fallo de consulta pasan de mensaje de error/aviso en ciertos sitios a debug, no a ausencia de fallo.

**Evidencia:** [wave5-vpuapi.c · 6.18.66 · L460-L474](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/media/platform/chips-media/wave5/wave5-vpuapi.c#L460-L474) · [wave5-vpuapi.c · 7.3.10 · L485-L525](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/platform/chips-media/wave5/wave5-vpuapi.c#L485-L525) · [wave5-vpu-dec.c · 7.3.10 · L1488-L1496](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/platform/chips-media/wave5/wave5-vpu-dec.c#L1488-L1496) · [wave5-hw.c · 6.18.66 · L98-L109](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/media/platform/chips-media/wave5/wave5-hw.c#L98-L109) · [wave5-hw.c · 7.3.10 · L98-L109](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/platform/chips-media/wave5/wave5-hw.c#L98-L109) · [wave5-vpu-dec.c · 7.3.10 · L370-L377](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/platform/chips-media/wave5/wave5-vpu-dec.c#L370-L377).

**Verificación pendiente:** Probar interrupción de mutex, DMA con dirección cero, tratamiento de centinela, mensajes y política de observabilidad; sin afirmar que el cambio equivale a errno en ioctl.

## L063-L — Deshacer probe: trabajador e hilo de IRQ

**Clasificación:** modificación de liberación en fallo de registro.

Cuando no hay IRQ se crea hilo, hrtimer y worker de polling; el fallo de registro V4L2 pasa a err_irq_release, que destruye worker si IRQ<0. err_vdi_release detiene hilo si existe, incrementa semáforo y nulifica puntero antes de liberar VDI, reloj y resets. El orden kthread_stop antes de up y el down_interruptible del hilo merecen comprobarse en fallo inyectado; no se acredita bloqueo real. Separar registro devm del modo fallback y revisar etiquetas de fallo previas.

**Evidencia:** [wave5-vpu.c · 6.18.66 · L369-L375](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/media/platform/chips-media/wave5/wave5-vpu.c#L369-L375) · [wave5-vpu.c · 6.18.66 · L409-L425](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/media/platform/chips-media/wave5/wave5-vpu.c#L409-L425) · [wave5-vpu.c · 7.3.10 · L149-L180](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/platform/chips-media/wave5/wave5-vpu.c#L149-L180) · [wave5-vpu.c · 7.3.10 · L338-L373](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/platform/chips-media/wave5/wave5-vpu.c#L338-L373) · [wave5-vpu.c · 7.3.10 · L409-L433](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/platform/chips-media/wave5/wave5-vpu.c#L409-L433).

**Verificación pendiente:** Inyectar fallo en creación de hilo/worker, registro IRQ/V4L2, firmware y desregistro; comprobar timer, semáforo, vida de hilos, orden de cleanup y acceso a recursos.

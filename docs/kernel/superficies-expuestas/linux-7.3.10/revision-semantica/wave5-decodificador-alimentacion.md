# Wave5: alimentación del decodificador y colas de instancias

> [Índice semántico](README.md) · [Inicio de maGNUx](../../../../../README.md) · [Manifiesto 063](lote-063.json) · [Cruce man-pages](man-pages-lote-063.md)

**01-01-2027 · Linux 6.18.66 → 7.3.10.** Contraste estático focalizado. No acredita ejecución, revisión textual integral ni reacción de firmware/hardware. No repite 060–062.

## L063-A — Lista de alimentación por instancia

**Clasificación:** modificación de organización interna de colas.

El extremo base recorre la cola fuente de M2M directamente. El destino inicializa avail_src_bufs y feed_lock al abrir; QBUF de OUTPUT pone consumed=false, inicializa el enlace, añade al final de la lista auxiliar bajo mutex y después entrega a la cola M2M. inst_src_buf_remove extrae el primero bajo mutex y lo desvincula; la cola M2M sigue siendo la referencia para devolver el búfer a user space. No es una nueva UAPI ni equivale a duplicar el payload.

**Evidencia:** [wave5-vpu-dec.c · 6.18.66 · L1164-L1188](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/media/platform/chips-media/wave5/wave5-vpu-dec.c#L1164-L1188) · [wave5-vpuapi.h · 7.3.10 · L813-L831](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/platform/chips-media/wave5/wave5-vpuapi.h#L813-L831) · [wave5-vpu.h · 7.3.10 · L23-L27](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/platform/chips-media/wave5/wave5-vpu.h#L23-L27) · [wave5-vpu-dec.c · 7.3.10 · L1178-L1219](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/platform/chips-media/wave5/wave5-vpu-dec.c#L1178-L1219) · [wave5-vpu-dec.c · 7.3.10 · L1281-L1297](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/platform/chips-media/wave5/wave5-vpu-dec.c#L1281-L1297) · [wave5-vpu-dec.c · 7.3.10 · L1902-L1918](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/platform/chips-media/wave5/wave5-vpu-dec.c#L1902-L1918) · [wave5-vpu-dec.c · 7.3.10 · L180-L215](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/platform/chips-media/wave5/wave5-vpu-dec.c#L180-L215).

**Verificación pendiente:** Verificar vida del nodo de lista, orden QBUF/consumo/DQBUF con hilos e interrupciones y múltiples descriptores; interrupción al adquirir feed_lock puede omitir encolado o confundirse con lista vacía. No declarar pérdida reproducida.

## L063-B — Alimentación incremental y capacidad del anillo

**Clasificación:** modificación del trabajo de copia y propagación.

Ahora se extrae de la lista auxiliar y se intenta copiar un búfer nuevo por ejecución; si se consigue, se marca consumed y se aumenta queuing_num salvo que sea el último del drenaje. Se devuelve ret (inicializado en cero) en lugar de cero incondicional tras el bucle. Ante puntero nulo, espacio insuficiente, fallo de consulta/copia/actualización, la extracción ya ocurrió y no se aprecia reinserción en ese recorrido. En base, la iteración no desvinculaba de M2M. Es una posible pérdida de oportunidad de alimentación, no un fallo probado; separar lista auxiliar, cola M2M, bytes del anillo y consumo real por firmware.

**Evidencia:** [wave5-vpu-dec.c · 6.18.66 · L1179-L1244](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/media/platform/chips-media/wave5/wave5-vpu-dec.c#L1179-L1244) · [wave5-vpu-dec.c · 7.3.10 · L1212-L1278](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/platform/chips-media/wave5/wave5-vpu-dec.c#L1212-L1278) · [wave5-vpu-dec.c · 7.3.10 · L180-L228](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/platform/chips-media/wave5/wave5-vpu-dec.c#L180-L228).

**Verificación pendiente:** Forzar anillo lleno, tamaño igual/mayor, fallo de mapeo o escritura y actualización fallida; comprobar recuperación, retención, orden, valores de consumed y devolución de búferes; revisión de sincronía y contadores.

## L063-C — Admisión al planificador y estado vacío

**Clasificación:** modificación de predicados de disponibilidad.

Si no hay retry, device_run alimenta; si no está en EOS, queuing_num=0 y PIC_RUN, compara la cuenta de instancia con los búferes M2M listos; si coinciden marca empty_queue y libera trabajo. QBUF OUTPUT borra empty_queue; job_ready exige CAPTURE streaming y suficientes búferes, y fuera de drenaje/EOS rechaza ausencia de fuente o empty_queue, así como queuing_fail en PIC_RUN. DEC_GET_QUEUE_STATUS devuelve cuentas almacenadas en dec_info que se actualizan con respuestas del firmware, no una nueva lectura de hardware en cada llamada.

**Evidencia:** [wave5-vpu-dec.c · 7.3.10 · L1352-L1368](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/platform/chips-media/wave5/wave5-vpu-dec.c#L1352-L1368) · [wave5-vpu-dec.c · 7.3.10 · L1672-L1695](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/platform/chips-media/wave5/wave5-vpu-dec.c#L1672-L1695) · [wave5-vpu-dec.c · 7.3.10 · L1833-L1885](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/platform/chips-media/wave5/wave5-vpu-dec.c#L1833-L1885) · [wave5-vpuapi.c · 7.3.10 · L669-L681](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/platform/chips-media/wave5/wave5-vpuapi.c#L669-L681) · [wave5-hw.c · 7.3.10 · L992-L1005](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/platform/chips-media/wave5/wave5-hw.c#L992-L1005) · [wave5-hw.c · 7.3.10 · L1019-L1030](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/platform/chips-media/wave5/wave5-hw.c#L1019-L1030).

**Verificación pendiente:** Probar coherencia temporal de cuentas, alimentación concurrente y desbloqueo por nuevo QBUF, contador negativo/agotado y no confundir cola software con actividad física.

## L063-D — Reintento por cola firmware y canales de error

**Clasificación:** modificación de reintento y clasificación de resultado.

El control de error del firmware puede devolver 0 y escribir fail_res para razones distintas de STILL_RUNNING: el resultado de llamada y la razón de firmware son dos canales. En PIC_RUN, si el retorno de start_decode no es cero se sigue el camino de error; si fail_res es QUEUEING_FAIL se activan retry y queuing_fail, sin descontar queuing_num ni señalar cmd_issued. El siguiente intento omite nueva alimentación cuando retry; finish_decode borra queuing_fail y solicita replanificación. Para otras razones con ret=0 se usa la rama que marca cmd_issued: no se acredita que toda razón diferente de QUEUEING_FAIL equivalga a comando ejecutado.

**Evidencia:** [wave5-hw.c · 7.3.10 · L249-L298](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/platform/chips-media/wave5/wave5-hw.c#L249-L298) · [wave5-hw.c · 7.3.10 · L992-L1005](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/platform/chips-media/wave5/wave5-hw.c#L992-L1005) · [wave5-vpuerror.h · 7.3.10 · L18-L29](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/platform/chips-media/wave5/wave5-vpuerror.h#L18-L29) · [wave5-vpuapi.c · 7.3.10 · L444-L462](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/platform/chips-media/wave5/wave5-vpuapi.c#L444-L462) · [wave5-vpu-dec.c · 7.3.10 · L231-L250](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/platform/chips-media/wave5/wave5-vpu-dec.c#L231-L250) · [wave5-vpu-dec.c · 7.3.10 · L1679-L1695](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/platform/chips-media/wave5/wave5-vpu-dec.c#L1679-L1695) · [wave5-vpu-dec.c · 7.3.10 · L1757-L1775](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/platform/chips-media/wave5/wave5-vpu-dec.c#L1757-L1775) · [wave5-vpu-dec.c · 7.3.10 · L468-L481](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/platform/chips-media/wave5/wave5-vpu-dec.c#L468-L481).

**Verificación pendiente:** Ensayar QUEUEING_FAIL y demás razones con ret y fail_res, falta de IRQ, reintento y contador; verificar que no se duplica alimentación ni se pierde slot.

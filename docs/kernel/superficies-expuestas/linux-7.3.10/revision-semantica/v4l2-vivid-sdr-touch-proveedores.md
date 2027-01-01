# V4L2: vivid y proveedores SDR/touch

> [Índice semántico](README.md) · [Inicio de maGNUx](../../../../../README.md) · [Manifiesto 066](lote-066.json) · [Cruce man-pages](man-pages-lote-066.md)

**01-01-2027 · Linux 6.18.66 → 7.3.10.** Contraste estático focalizado y microensayo local de layout UAPI C3 en espacio de usuario. No acredita ejecución del kernel, revisión textual integral ni reacción de firmware/hardware. No repite trabajo acreditado 060–065.

## L066-N — Vivid: metadata de salida

**Clasificación:** modificación efectiva de gating y procesamiento.

La cola y callbacks ENUM/G/TRY/S de salida dejan de exigir condición webcam en los recorridos eliminados; G ya no comprueba has_meta_out, pero el registro de nodo en vivid-core sigue condicionado por dicha capacidad. Tamaño de estructura y formato VIVID siguen fijos. Al procesar, sólo se aplican cuatro controles si brightness existe. La metadata de captura permanece idéntica (UVC en el callback contrastado), no atribuir simetría de formatos de entrada/salida.

**Evidencia:** [vivid-meta-out.c · 6.18.66 · L16-L35](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/media/test-drivers/vivid/vivid-meta-out.c#L16-L35) · [vivid-meta-out.c · 7.3.10 · L16-L55](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/test-drivers/vivid/vivid-meta-out.c#L16-L55) · [vivid-meta-out.c · 6.18.66 · L127-L170](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/media/test-drivers/vivid/vivid-meta-out.c#L127-L170) · [vivid-meta-out.c · 7.3.10 · L123-L159](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/test-drivers/vivid/vivid-meta-out.c#L123-L159) · [vivid-core.c · 7.3.10 · L837-L845](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/test-drivers/vivid/vivid-core.c#L837-L845) · [vivid-core.c · 7.3.10 · L1689-L1710](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/test-drivers/vivid/vivid-core.c#L1689-L1710) · [vivid-meta-cap.c · 6.18.66 · L130-L165](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/media/test-drivers/vivid/vivid-meta-cap.c#L130-L165) · [vivid-meta-cap.c · 7.3.10 · L130-L165](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/test-drivers/vivid/vivid-meta-cap.c#L130-L165).

**Verificación pendiente:** Ensayar nodos webcam y no webcam, selección de node_type, has_meta_out, consistencia de los cuatro controles, temperatura/otros proveedores y vida de cola; no asumir que nodo ausente se vuelve accesible.

## L066-O — SDR: proveedores y memoria

**Clasificación:** identidad de catálogo focal y cambios de API de asignación.

vivid-sdr-cap.c es idéntico: enumera CU8/CS8, tamaño dos bytes por muestra compleja, TRY fallback y SET rechaza cola ocupada. Airspy enumera RU12LE y HackRF CS8 en sus tablas; único cambio de cada archivo es la llamada kzalloc_obj en lugar de kzalloc previo, no un nuevo formato. Vivid-core cambia además API de reservas de estado, líneas y EDID, sin atribuir cambio de formatos. Contraste de identificadores y alcance de apoyo; equivalencia de nuevas llamadas queda por confirmar con implementación y errores.

**Evidencia:** [vivid-sdr-cap.c · 6.18.66 · L26-L41](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/media/test-drivers/vivid/vivid-sdr-cap.c#L26-L41) · [vivid-sdr-cap.c · 7.3.10 · L26-L41](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/test-drivers/vivid/vivid-sdr-cap.c#L26-L41) · [vivid-sdr-cap.c · 7.3.10 · L457-L511](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/test-drivers/vivid/vivid-sdr-cap.c#L457-L511) · [airspy.c · 6.18.66 · L76-L86](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/media/usb/airspy/airspy.c#L76-L86) · [airspy.c · 7.3.10 · L76-L86](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/usb/airspy/airspy.c#L76-L86) · [airspy.c · 6.18.66 · L974-L986](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/media/usb/airspy/airspy.c#L974-L986) · [airspy.c · 7.3.10 · L974-L986](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/usb/airspy/airspy.c#L974-L986) · [hackrf.c · 6.18.66 · L76-L85](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/media/usb/hackrf/hackrf.c#L76-L85) · [hackrf.c · 7.3.10 · L76-L85](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/usb/hackrf/hackrf.c#L76-L85) · [hackrf.c · 6.18.66 · L1343-L1355](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/media/usb/hackrf/hackrf.c#L1343-L1355) · [hackrf.c · 7.3.10 · L1343-L1355](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/usb/hackrf/hackrf.c#L1343-L1355) · [vivid-core.c · 6.18.66 · L1815-L1874](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/media/test-drivers/vivid/vivid-core.c#L1815-L1874) · [vivid-core.c · 7.3.10 · L1815-L1874](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/test-drivers/vivid/vivid-core.c#L1815-L1874).

**Verificación pendiente:** Contrastar implementación de alloc helpers, overflow y error; probar streaming y formatos soportados en vivid, Airspy y HackRF, sin extrapolar a todos SDR.

## L066-P — Touch: catálogo versus implementación

**Clasificación:** contexto de proveedor con igualdad verificada.

vivid-touch-cap.c no cambia byte a byte; el formato focal retorna TD16. La existencia de los cuatro fourcc de touch en UAPI no implica que vivid o cada sensor anuncie los cuatro. La selección de tipo, tamaño, semántica de delta y entrega son niveles de evidencia distintos.

**Evidencia:** [vivid-touch-cap.c · 6.18.66 · L110-L128](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/media/test-drivers/vivid/vivid-touch-cap.c#L110-L128) · [vivid-touch-cap.c · 7.3.10 · L110-L128](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/test-drivers/vivid/vivid-touch-cap.c#L110-L128) · [vivid-touch-cap.c · 7.3.10 · L177-L200](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/test-drivers/vivid/vivid-touch-cap.c#L177-L200) · [videodev2.h · 7.3.10 · L861-L864](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/videodev2.h#L861-L864).

**Verificación pendiente:** Validar proveedor gráfico/táctil y eventos, formato y matriz, tamaño y signo, coexistencia con video y carga; no certificar hardware.

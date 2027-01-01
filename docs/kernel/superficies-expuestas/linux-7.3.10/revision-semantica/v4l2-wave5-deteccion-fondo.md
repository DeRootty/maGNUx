# V4L2: detección de fondo y proveedor Wave5

> [Índice semántico](README.md) · [Inicio de maGNUx](../../../../../README.md) · [Manifiesto 062](lote-062.json) · [Cruce man-pages](man-pages-lote-062.md)

**01-01-2027 · Linux 6.18.66 → 7.3.10.** Contraste estático focalizado. No acredita ejecución, revisión textual integral, ni disponibilidad por cada nodo. No repite 060/061.

## L062-A — Detección de fondo: identificador y tipo

**Clasificación:** incorporación literal de UAPI y documentación.

El control V4L2_CID_MPEG_VIDEO_BACKGROUND_DETECTION ocupa CODEC_BASE + 238; su tipo genérico es booleano y admite 0/1 con paso 1. La documentación lo dirige al codificador: identificar regiones de fondo y reducir su gasto de bits o saltarlas puede reducir el caudal, sin prometer reducción ni calidad. No es una syscall ni lo anuncia todo codificador.

**Evidencia:** [v4l2-controls.h · 6.18.66 · L449-L464](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/v4l2-controls.h#L449-L464) · [v4l2-controls.h · 7.3.10 · L459-L469](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/v4l2-controls.h#L459-L469) · [ext-ctrls-codec.rst · 7.3.10 · L734-L747](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/Documentation/userspace-api/media/v4l/ext-ctrls-codec.rst#L734-L747) · [v4l2-ctrls-defs.c · 7.3.10 · L888-L894](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/v4l2-core/v4l2-ctrls-defs.c#L888-L894) · [v4l2-ctrls-defs.c · 7.3.10 · L1290-L1323](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/v4l2-core/v4l2-ctrls-defs.c#L1290-L1323).

**Verificación pendiente:** Enumerar CID por nodo y códec, consultar valor/rango y aceptar/rechazar valores; comprobar efecto de codificación con configuración y firmware fijados.

## L062-B — Wave5: registro de control y estado por instancia

**Clasificación:** ampliación de proveedor identificado.

Wave5 enc registra el CID con rango 0–1 y valor inicial 0. Su s_ctrl almacena ctrl->val en enc_param.bg_detection; el bit de enc_wave_param identifica una configuración de la instancia. No hay escritura de registro en ese caso de s_ctrl. El cambio no atribuye soporte a otros dispositivos.

**Evidencia:** [wave5-vpu-enc.c · 7.3.10 · L741-L780](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/platform/chips-media/wave5/wave5-vpu-enc.c#L741-L780) · [wave5-vpu-enc.c · 7.3.10 · L1716-L1728](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/platform/chips-media/wave5/wave5-vpu-enc.c#L1716-L1728) · [wave5-vpuapi.h · 7.3.10 · L570-L576](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/platform/chips-media/wave5/wave5-vpuapi.h#L570-L576).

**Verificación pendiente:** Probar consulta, escritura y simultaneidad de instancias; delimitar autoridad sobre descriptor y estado del codificador.

## L062-C — Wave5: materialización al configurar secuencia

**Clasificación:** modificación de programación del proveedor.

El inicio de OUTPUT multiplano desde NONE obtiene parámetros de apertura a partir de enc_param; copia bg_detection y wave5_vpu_enc_open comprueba parámetros, adquiere hw_lock y persiste open_param. En la inicialización de secuencia el destino escribe SEQ_BG_PARAM_REG_DATA OR bg_detection en lugar de cero; por tanto incluso el valor 0 usa constantes distintas del extremo base. No se acredita que cambiar el control en streaming reprograme una secuencia en curso ni qué hace el firmware con los restantes bits.

**Evidencia:** [wave5-vpu-enc.c · 7.3.10 · L1142-L1152](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/platform/chips-media/wave5/wave5-vpu-enc.c#L1142-L1152) · [wave5-vpu-enc.c · 7.3.10 · L1219-L1233](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/platform/chips-media/wave5/wave5-vpu-enc.c#L1219-L1233) · [wave5-vpu-enc.c · 7.3.10 · L1348-L1374](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/platform/chips-media/wave5/wave5-vpu-enc.c#L1348-L1374) · [wave5-vpuapi.c · 7.3.10 · L714-L740](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/platform/chips-media/wave5/wave5-vpuapi.c#L714-L740) · [wave5-hw.c · 6.18.66 · L1838-L1849](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/media/platform/chips-media/wave5/wave5-hw.c#L1838-L1849) · [wave5-hw.c · 7.3.10 · L49-L54](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/platform/chips-media/wave5/wave5-hw.c#L49-L54) · [wave5-hw.c · 7.3.10 · L1841-L1849](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/platform/chips-media/wave5/wave5-hw.c#L1841-L1849) · [wave5-regdefine.h · 7.3.10 · L572-L578](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/platform/chips-media/wave5/wave5-regdefine.h#L572-L578).

**Verificación pendiente:** Contrastar control previo y posterior al inicio, nueva sesión, calidad y bitrate, firmware, errores y recursos; separar actualizaciones de colas, EOS y decodificador Wave5 pendientes.

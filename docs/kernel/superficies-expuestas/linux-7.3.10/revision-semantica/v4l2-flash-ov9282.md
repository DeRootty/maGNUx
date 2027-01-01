# V4L2: flash externo y sensor OV9282

> [Índice semántico](README.md) · [Inicio de maGNUx](../../../../../README.md) · [Manifiesto 062](lote-062.json) · [Cruce man-pages](man-pages-lote-062.md)

**01-01-2027 · Linux 6.18.66 → 7.3.10.** Contraste estático focalizado. No acredita ejecución, revisión textual integral, ni disponibilidad por cada nodo. No repite 060/061.

## L062-D — Flash externo: nuevos controles y coordinación

**Clasificación:** incorporación literal de UAPI y modificación documental.

FLASH_DURATION (FLASH_CLASS_BASE + 13, entero) describe duración del pulso producido por la fuente externa; la unidad deseada es microsegundos cuando sea posible. FLASH_STROBE_OE (+14, booleano) habilita salida de la señal. El controlador de flash debe elegir EXTERNAL y modo FLASH; la habilitación de la fuente es requisito si está disponible. Se distinguen el sensor generador y el controlador de luz: no se presume coordinación atómica ni que ambos registren los CIDs.

**Evidencia:** [v4l2-controls.h · 6.18.66 · L1180-L1190](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/v4l2-controls.h#L1180-L1190) · [v4l2-controls.h · 7.3.10 · L1189-L1200](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/v4l2-controls.h#L1189-L1200) · [ext-ctrls-flash.rst · 7.3.10 · L88-L112](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/Documentation/userspace-api/media/v4l/ext-ctrls-flash.rst#L88-L112) · [ext-ctrls-flash.rst · 7.3.10 · L199-L231](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/Documentation/userspace-api/media/v4l/ext-ctrls-flash.rst#L199-L231) · [v4l2-ctrls-defs.c · 7.3.10 · L1134-L1142](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/v4l2-core/v4l2-ctrls-defs.c#L1134-L1142) · [v4l2-ctrls-defs.c · 7.3.10 · L1284-L1323](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/v4l2-core/v4l2-ctrls-defs.c#L1284-L1323) · [v4l2-ctrls-defs.c · 7.3.10 · L1625-L1628](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/v4l2-core/v4l2-ctrls-defs.c#L1625-L1628).

**Verificación pendiente:** Consultar ambos nodos, comprobar orden de configuración, unidades, sincronización, autoridad y reacciones al modo incorrecto; otros sensores/controladores pendientes.

## L062-E — OV9282: registro, intervalo y cuantización

**Clasificación:** ampliación de proveedor identificado.

Se registra salida de strobe 0/1, inicial 0, y duración con mínimo 0, máximo inicialmente exposición convertida a µs y paso 1. La conversión de exposición emplea anchura total y pixel rate; el span se calcula mediante división entera con factor 192 y anchura total, con conversión inversa redondeada al alza. try_ctrl selecciona el valor temporal más cercano de dos candidatos (empate al menor). El comentario reconoce interpolación empírica por insuficiencia del datasheet: el paso anunciado de 1 µs no garantiza resolución física de 1 µs.

**Evidencia:** [ov9282.c · 7.3.10 · L513-L520](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/i2c/ov9282.c#L513-L520) · [ov9282.c · 7.3.10 · L560-L586](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/i2c/ov9282.c#L560-L586) · [ov9282.c · 7.3.10 · L663-L693](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/i2c/ov9282.c#L663-L693) · [ov9282.c · 7.3.10 · L1244-L1260](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/i2c/ov9282.c#L1244-L1260).

**Verificación pendiente:** Medir cuantización, redondeo, máximos, coherencia con exposición, anchura y pixel rate; comprobar si el candidato superior puede sobrepasar rango y el tratamiento del valor inicial 0x1a. No es fallo acreditado.

## L062-F — OV9282: reacción hardware y gestión de energía

**Clasificación:** ampliación de programación del proveedor.

Cuando runtime PM no obtiene uso, s_ctrl retorna 0 sin programar el sensor; estando activo cambia el bit de salida del strobe o escribe el span convertido. Al iniciar streaming, tras escribir modo, ejecuta el setup del handler y comprueba su retorno antes de activar streaming. Se distinguen valor registrado y pulso observado; cci devuelve error por las operaciones activas. La migración general a CCI/regmap queda fuera de revisión completa.

**Evidencia:** [ov9282.c · 7.3.10 · L588-L628](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/i2c/ov9282.c#L588-L628) · [ov9282.c · 7.3.10 · L640-L661](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/i2c/ov9282.c#L640-L661) · [ov9282.c · 7.3.10 · L920-L942](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/i2c/ov9282.c#L920-L942) · [ov9282.c · 7.3.10 · L1300-L1310](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/i2c/ov9282.c#L1300-L1310) · [ov9282.c · 7.3.10 · L1341-L1350](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/i2c/ov9282.c#L1341-L1350).

**Verificación pendiente:** Medir salida eléctrica, suspensión/reanudación, setup y restauración ante errores; cotejar CCI, límites y bloqueo del estado, sin atribuir pulsos a una escritura aceptada.

## L062-G — OV9282: rango de duración ligado a exposición

**Clasificación:** modificación de restricciones de control.

La escritura agrupada de exposición/ganancia actualiza el intervalo de FLASH_DURATION a 0..exposure_us. El grupo se libera también tras error de escritura intermedio; devuelve el primer error si lo hubo o el de liberación. La restricción se modifica en este recorrido activo; por separado VBLANK modifica el rango de exposición antes de consultar PM. No se demuestra coherencia temporal para todo cambio de HBLANK, formato, exposición o estado suspendido.

**Evidencia:** [ov9282.c · 7.3.10 · L530-L558](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/i2c/ov9282.c#L530-L558) · [ov9282.c · 7.3.10 · L597-L627](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/i2c/ov9282.c#L597-L627) · [ov9282.c · 7.3.10 · L640-L652](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/i2c/ov9282.c#L640-L652).

**Verificación pendiente:** Probar estados con cambios de temporización y exposición, rango efectivo/valor cacheado, retención y reacción de error; determinar si queda desfasado al cambiar modo o límites.

# AudioReach: topología y configuración Qualcomm Audio Interface

**Lote 059 — Linux 6.18.66 → 7.3.10.** Contraste estático con extremos fijos. [Manifiesto](lote-059.json) · [Índice](README.md) · [Cruce man-pages](man-pages-lote-059.md).

Se separan el contrato de generación de topología, su parser, la selección de módulo y el envío al DSP. Los tokens no son syscalls autónomas; la presencia de código no demuestra disponibilidad efectiva de firmware, audio ni hardware Qualcomm.

## L059-A — Quince tokens QAIF de topología

**Clasificación:** incorporación literal UAPI.

Se incorporan identificadores 262–276: fuente de sincronía, control de salida, máscara de slots, número y ancho de slots, modo de sincronía, inversión y retardo, modo TDM/PCM/I2S, tipo QAIF/QAIF_VA, máscara de lanes, frecuencia de sincronía, tipo de bit clock e inversión interna/externa. Se añaden valores declarativos asociados. No hay cambio de los números anteriores en la comparación focal. El bloque pertenece a AudioReach, no a SST/AVS/SOF del lote 058.

**Evidencia fijada:** [6.18.66 include/uapi/sound/snd_ar_tokens.h](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/sound/snd_ar_tokens.h) · [7.3.10 include/uapi/sound/snd_ar_tokens.h:171–224](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/sound/snd_ar_tokens.h#L171-L224) · [7.3.10 include/uapi/sound/snd_ar_tokens.h:297–334](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/sound/snd_ar_tokens.h#L297-L334) · [6.18.66 sound/soc/qcom/Kconfig](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/sound/soc/qcom/Kconfig) · [7.3.10 sound/soc/qcom/Kconfig](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/sound/soc/qcom/Kconfig) · [6.18.66 sound/soc/qcom/qdsp6/Makefile](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/sound/soc/qcom/qdsp6/Makefile) · [7.3.10 sound/soc/qcom/qdsp6/Makefile](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/sound/soc/qcom/qdsp6/Makefile).

**Pendiente L059-A:** Contrastar generador de blobs, configuración de plataforma y firmware; identificar valores admitidos por cada dispositivo y conservar identidad del namespace.

## L059-B — Parser de tokens y módulos source/sink

**Clasificación:** incorporación de consumidor; validación parcial demostrada.

En destino `audioreach_widget_audio_if_module_load` recorre tuplas little-endian; para campos u16 y u8 rechaza valores que exceden el ancho con -EINVAL, y copia campos u32 sin esa reducción. El dispatch de widget buffer selecciona AUDIO_IF_SOURCE/SINK, propaga el error, conserva ramas I2S/codec DMA/logging/DisplayPort y rechaza módulos desconocidos en ese switch. El límite de ancho no acredita dominio semántico (p. ej. modo 100 dentro de u16); no se presupone rechazo completo de máscaras o valores reservados.

**Evidencia fijada:** [6.18.66 sound/soc/qcom/qdsp6/topology.c:800–850](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/sound/soc/qcom/qdsp6/topology.c#L800-L850) · [7.3.10 sound/soc/qcom/qdsp6/topology.c:777–872](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/sound/soc/qcom/qdsp6/topology.c#L777-L872) · [7.3.10 sound/soc/qcom/qdsp6/topology.c:897–941](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/sound/soc/qcom/qdsp6/topology.c#L897-L941) · [6.18.66 sound/soc/qcom/qdsp6/audioreach.h](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/sound/soc/qcom/qdsp6/audioreach.h) · [7.3.10 sound/soc/qcom/qdsp6/audioreach.h:39–40](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/sound/soc/qcom/qdsp6/audioreach.h#L39-L40).

**Pendiente L059-B:** Fixtures por token y tipo, duplicados, ausentes, valores fuera de ancho, valores reservados, combinaciones y arrays truncados; validar retorno y vida de recursos.

## L059-C — Configuración IPC de interfaz, formato y duración

**Clasificación:** nuevo camino de materialización DSP.

En destino `PARAM_ID_AUDIO_IF_INTF_CFG` define estructura empaquetada; `audioreach_audio_if_set_media_format` compone un `APM_CMD_SET_CFG` con parámetros de interfaz, medio de endpoint y duración de frame. Proyecta campos del módulo, formato de PCM y duración nominal de 1000 µs con normalización habilitada y límites declarados; devuelve resultado de envío síncrono `q6apm_send_cmd_sync`. Acredita transmisión/solicitud, no aceptación física, latencia ni garantía temporal. Las estructuras IPC no son ABI de aplicación directa.

**Evidencia fijada:** [6.18.66 sound/soc/qcom/qdsp6/audioreach.h](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/sound/soc/qcom/qdsp6/audioreach.h) · [7.3.10 sound/soc/qcom/qdsp6/audioreach.h:549–614](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/sound/soc/qcom/qdsp6/audioreach.h#L549-L614) · [6.18.66 sound/soc/qcom/qdsp6/audioreach.c](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/sound/soc/qcom/qdsp6/audioreach.c) · [7.3.10 sound/soc/qcom/qdsp6/audioreach.c:1069–1142](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/sound/soc/qcom/qdsp6/audioreach.c#L1069-L1142) · [7.3.10 sound/soc/qcom/qdsp6/audioreach.c:1536–1546](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/sound/soc/qcom/qdsp6/audioreach.c#L1536-L1546).

**Pendiente L059-C:** Contrastar empaquetado, endianness, identificación de instancia, respuesta y estado efectivo DSP por clocks/slots/lanes; considerar normalización sin inferir latencia.

## L059-D — TDM: parámetros de DAI y precedencia

**Clasificación:** validación focal y composición de valores.

El callback nuevo `q6tdm_set_tdm_slot` admite ancho 16/32, slots 2/4/8/16, rango de DAI TDM y máscara sin bits externos a `GENMASK(slots-1,0)`, eligiendo tx/rx según ID. Conserva esos parámetros en configuración; al construir mensaje QAIF, un valor no cero de cfg prevalece sobre la topología y cero selecciona el valor de módulo. Por tanto no se acredita uso de cero como override del slot_mask. La aceptación interna de un DAI no demuestra flujo físico ni permisos de aplicación.

**Evidencia fijada:** [6.18.66 sound/soc/qcom/qdsp6/q6apm-lpass-dais.c](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/sound/soc/qcom/qdsp6/q6apm-lpass-dais.c) · [7.3.10 sound/soc/qcom/qdsp6/q6apm-lpass-dais.c:361–405](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/sound/soc/qcom/qdsp6/q6apm-lpass-dais.c#L361-L405) · [7.3.10 sound/soc/qcom/qdsp6/q6apm-lpass-dais.c:437–445](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/sound/soc/qcom/qdsp6/q6apm-lpass-dais.c#L437-L445) · [7.3.10 sound/soc/qcom/qdsp6/audioreach.c:1081–1084](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/sound/soc/qcom/qdsp6/audioreach.c#L1081-L1084) · [7.3.10 sound/soc/qcom/qdsp6/audioreach.c:1099–1114](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/sound/soc/qcom/qdsp6/audioreach.c#L1099-L1114).

**Pendiente L059-D:** Probar slots/anchos válidos y no válidos, máscaras tx/rx y cero, precedencia, límites y traducción de ID de DAI; observar DSP y señal física.

## L059-E — Topología común y frontera de validación

**Clasificación:** continuidad focal de envoltura; análisis de dependencias pendiente.

Los selectores de arrays de subgrafo, contenedor y módulo mantienen recorrido por size/num_elems (cambios de const); la carga continúa por snd_soc_tplg_component_load con operaciones AudioReach. No se repite el análisis de envoltura ASoC L058-D. No se concluye que el parser local tolere o rechace todos los blobs malformados: comprobar validación de tamaños, tipos y avance del recorrido en la capa común y en callbacks.

**Evidencia fijada:** [6.18.66 sound/soc/qcom/qdsp6/topology.c:209–306](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/sound/soc/qcom/qdsp6/topology.c#L209-L306) · [7.3.10 sound/soc/qcom/qdsp6/topology.c:209–306](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/sound/soc/qcom/qdsp6/topology.c#L209-L306) · [6.18.66 sound/soc/qcom/qdsp6/topology.c:1353–1353](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/sound/soc/qcom/qdsp6/topology.c#L1353-L1353) · [7.3.10 sound/soc/qcom/qdsp6/topology.c:1458–1458](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/sound/soc/qcom/qdsp6/topology.c#L1458-L1458).

**Pendiente L059-E:** Probar ausencia de array, tamaño cero, num_elems cero y recuento no consistente mediante fixtures controlados; comprobar garantías de la capa común y error efectivo, no clasificar vulnerabilidad sin prueba.

**Límite:** no ejecución, compilación, arquitectura, configuración, permisos, concurrencia ni hardware comprobados. No cotejo exhaustivo de dependencias ni sustitución del corpus bilingüe. Las fuentes permanecen bajo sus licencias originales.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->

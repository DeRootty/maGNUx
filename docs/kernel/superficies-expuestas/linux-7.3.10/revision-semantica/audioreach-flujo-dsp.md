# AudioReach: ciclo de grafo, PCM compartido y señalización DSP

**Lote 059 — Linux 6.18.66 → 7.3.10.** Contraste estático con extremos fijos. [Manifiesto](lote-059.json) · [Índice](README.md) · [Cruce man-pages](man-pages-lote-059.md).

Alcance complementario a los quince tokens QAIF; se delimitan cambios de proveedor encontrados en los mismos archivos. No confundir memoria compartida del DSP con mapeo directamente autorizado del usuario, y no atribuir funcionalidad a todos los dispositivos.

## L059-F — Clocks LPASS y arranque de grafo ligado a trigger

**Clasificación:** cambio de fase y control de proveedor.

Base llama q6apm_graph_start dentro de prepare del DAI LPASS. Destino prepara formato/grafo y usa trigger para START, RESUME o PAUSE_RELEASE si el puerto no está marcado iniciado; si falla retorna error, en éxito marca is_port_started. Introduce set_sysclk MCLK/BCLK que ajusta frecuencia y habilita si hay clock, con devolución de error y limpieza en shutdown. No garantiza transiciones pause/stop completas ni clocks físicos por presencia de callback.

**Evidencia fijada:** [6.18.66 sound/soc/qcom/qdsp6/q6apm-lpass-dais.c:166–219](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/sound/soc/qcom/qdsp6/q6apm-lpass-dais.c#L166-L219) · [7.3.10 sound/soc/qcom/qdsp6/q6apm-lpass-dais.c:203–274](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/sound/soc/qcom/qdsp6/q6apm-lpass-dais.c#L203-L274) · [7.3.10 sound/soc/qcom/qdsp6/q6apm-lpass-dais.c:295–349](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/sound/soc/qcom/qdsp6/q6apm-lpass-dais.c#L295-L349) · [7.3.10 sound/soc/qcom/qdsp6/q6apm-lpass-dais.c:408–445](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/sound/soc/qcom/qdsp6/q6apm-lpass-dais.c#L408-L445).

**Pendiente L059-F:** Matriz prepare/trigger/start/stop/pause/resume, fallos de clk_set_rate y clk_prepare_enable, presencia de clocks, concurrencia y shutdown; observar materialización.

## L059-G — Modo compartido push/pull y selección por dirección

**Clasificación:** nuevo camino condicionado por módulos de grafo.

Destino busca SH_MEM_PULL_MODE para playback y SH_MEM_PUSH_MODE para capture; si no existen recurre a WR/RD_SHARED_MEM_EP. `is_push_pull_mode_from_id` prueba presencia del módulo por dirección, y grafo abierto almacena el estado. En prepare PCM push/pull configura memoria/posición y registro watermark si tamaño cambia; en otro caso asigna fragmentos. Esto modifica una ruta de implementación, no constituye una syscall nueva ni asegura que ambas direcciones estén simultáneamente disponibles.

**Evidencia fijada:** [6.18.66 sound/soc/qcom/qdsp6/q6apm.c:635–690](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/sound/soc/qcom/qdsp6/q6apm.c#L635-L690) · [7.3.10 sound/soc/qcom/qdsp6/q6apm.c:684–708](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/sound/soc/qcom/qdsp6/q6apm.c#L684-L708) · [7.3.10 sound/soc/qcom/qdsp6/q6apm.c:721–767](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/sound/soc/qcom/qdsp6/q6apm.c#L721-L767) · [6.18.66 sound/soc/qcom/qdsp6/q6apm-dai.c](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/sound/soc/qcom/qdsp6/q6apm-dai.c) · [7.3.10 sound/soc/qcom/qdsp6/q6apm-dai.c:240–273](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/sound/soc/qcom/qdsp6/q6apm-dai.c#L240-L273) · [7.3.10 sound/soc/qcom/qdsp6/audioreach.h:19–20](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/sound/soc/qcom/qdsp6/audioreach.h#L19-L20) · [6.18.66 sound/soc/qcom/qdsp6/q6apm.h](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/sound/soc/qcom/qdsp6/q6apm.h) · [7.3.10 sound/soc/qcom/qdsp6/q6apm.h:137–168](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/sound/soc/qcom/qdsp6/q6apm.h#L137-L168).

**Pendiente L059-G:** Prueba por tipo de módulo y dirección; repetir prepare con tamaños iguales y cambios de periodos; comprobar errores, ownership, cierre y recuperación.

## L059-H — Mapeo de datos y posición; propagación de error

**Clasificación:** nuevas regiones y discrepancia de retorno pendiente.

El proveedor distingue handle de datos y de posición, token de mapeo por graph_id y bit de tipo, alineación de tamaño a 4 KiB y flags de propiedad diferenciados. En q6apm_dai_memory_map, tras error de mapear la región de datos la función registra el error pero no retorna antes de mapear posición en push/pull, y sobrescribe ret. Un éxito posterior podría ocultar el error inicial en ese retorno; no se declara defecto reproducido ni inferir autorización/arbitraje IOMMU. Registrar como discrepancia estática focal.

**Evidencia fijada:** [6.18.66 sound/soc/qcom/qdsp6/q6apm.c](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/sound/soc/qcom/qdsp6/q6apm.c) · [7.3.10 sound/soc/qcom/qdsp6/q6apm.c:208–269](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/sound/soc/qcom/qdsp6/q6apm.c#L208-L269) · [7.3.10 sound/soc/qcom/qdsp6/q6apm.c:982–1008](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/sound/soc/qcom/qdsp6/q6apm.c#L982-L1008) · [7.3.10 sound/soc/qcom/qdsp6/q6apm-dai.c:536–573](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/sound/soc/qcom/qdsp6/q6apm-dai.c#L536-L573) · [7.3.10 sound/soc/qcom/qdsp6/audioreach.h:70–72](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/sound/soc/qcom/qdsp6/audioreach.h#L70-L72).

**Pendiente L059-H:** Inyectar fallo de primer mapeo y éxito del segundo y viceversa, confirmar precondiciones/callers, handle, limpieza, atribución IOMMU/SID, tamaños/alineación y retorno; no corregir upstream sin prueba.

## L059-I — Posición PCM y watermark, protección de altavoz

**Clasificación:** nuevas vías de observación y petición DSP; garantía no probada.

En push/pull el puntero PCM lee frame_counter, index y frame_counter de nuevo con READ_ONCE, reintenta hasta diez veces si difieren y usa último índice válido si persiste; convierte bytes a frames. El evento watermark se registra antes del flujo; no acredita sincronización física ni ausencia de carrera. Independientemente incorpora módulos speaker protection y VI: operación normal, configuración de canales (VI rechaza >2), y habilitación si éxito. El nombre protección no demuestra seguridad acústica ni calibración efectiva.

**Evidencia fijada:** [6.18.66 sound/soc/qcom/qdsp6/q6apm-dai.c](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/sound/soc/qcom/qdsp6/q6apm-dai.c) · [7.3.10 sound/soc/qcom/qdsp6/q6apm-dai.c:247–273](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/sound/soc/qcom/qdsp6/q6apm-dai.c#L247-L273) · [7.3.10 sound/soc/qcom/qdsp6/q6apm-dai.c:476–499](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/sound/soc/qcom/qdsp6/q6apm-dai.c#L476-L499) · [7.3.10 sound/soc/qcom/qdsp6/q6apm.c:667–682](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/sound/soc/qcom/qdsp6/q6apm.c#L667-L682) · [6.18.66 sound/soc/qcom/qdsp6/audioreach.c](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/sound/soc/qcom/qdsp6/audioreach.c) · [7.3.10 sound/soc/qcom/qdsp6/audioreach.c:1381–1416](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/sound/soc/qcom/qdsp6/audioreach.c#L1381-L1416) · [7.3.10 sound/soc/qcom/qdsp6/audioreach.c:1523–1539](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/sound/soc/qcom/qdsp6/audioreach.c#L1523-L1539).

**Pendiente L059-I:** Simular lecturas concurrentes, reinicio de contador, tamaño e índice, pérdida de watermark, operación VI y canal; medir flujo/hardware y validar firmware; dividir protección en revisión posterior si exige ingeniería especializada.

**Límite:** no ejecución, compilación, arquitectura, configuración, permisos, concurrencia ni hardware comprobados. No cotejo exhaustivo de dependencias ni sustitución del corpus bilingüe. Las fuentes permanecen bajo sus licencias originales.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->

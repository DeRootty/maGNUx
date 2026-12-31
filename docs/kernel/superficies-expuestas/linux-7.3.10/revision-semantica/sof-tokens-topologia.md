# SOF: incorporación de tokens de topología y contraste de consumidores

**Lote 058 — Linux 6.18.66 → 7.3.10.** Contraste estático con extremos fijos. [Manifiesto](lote-058.json) · [Índice](README.md) · [Cruce man-pages](man-pages-lote-058.md).

Delta independiente de la retirada de cabeceras SST. Se identifica la declaración pública nueva y el consumidor comprobado; no se atribuye automáticamente a Skylake ni se identifica declaración de token con syscall o ejecución de firmware.

## L058-K — Tokens de scheduling y discrepancia de dirección

**Clasificación:** incorporación literal; discrepancia semántica pendiente.

En destino se añaden `SOF_TKN_SCHED_KCPS` (210), `SOF_TKN_SCHED_DIRECTION` (211) y `SOF_TKN_SCHED_DIRECTION_VALID` (212). La tabla IPC4 observada contiene dos registros de `SOF_TKN_SCHED_DIRECTION`, uno WORD para `direction` y otro BOOL para `direction_valid`; no se observa en esa tabla el identificador `DIRECTION_VALID` ni `SCHED_KCPS`. El código posterior utiliza `direction_valid` para publicar la dirección. Se conserva la discordancia literal declaración/tabla sin corregirla ni presumir defecto confirmado: revisar despacho por tipo, generador y resto de consumidores, y no dar 212 por usado en esa tabla.

**Evidencia fijada:** [6.18.66 include/uapi/sound/sof/tokens.h](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/sound/sof/tokens.h) · [7.3.10 include/uapi/sound/sof/tokens.h:59–61](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/sound/sof/tokens.h#L59-L61) · [6.18.66 sound/soc/sof/ipc4-topology.c](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/sound/soc/sof/ipc4-topology.c) · [7.3.10 sound/soc/sof/ipc4-topology.c:79–82](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/sound/soc/sof/ipc4-topology.c#L79-L82) · [7.3.10 sound/soc/sof/ipc4-topology.c:1017–1038](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/sound/soc/sof/ipc4-topology.c#L1017-L1038) · [6.18.66 sound/soc/sof/topology.c](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/sound/soc/sof/topology.c) · [7.3.10 sound/soc/sof/topology.c](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/sound/soc/sof/topology.c).

**Pendiente L058-K:** Diferenciar token 211 WORD/BOOL y 212 BOOL con blobs controlados; localizar un eventual consumidor de 210/212, comprobar generador y firmware; si procede abrir informe técnico posterior.

## L058-L — Dominio y requisitos de memoria de componentes

**Clasificación:** incorporación declarativa y consumidor IPC4 acreditado.

Tokens nuevos 419 (domain ID), 420 (stack bytes), 421 (heap bytes). El parser IPC4 los proyecta sobre `snd_sof_widget`. Para componentes no DP, acumula heap y conserva máximo de stack en pipeline; para DP y otros caminos de mensajes se trasladan valores de dominio, stack y heap. El código demuestra procesamiento focal, no una garantía de asignación real o admisión del recurso en DSP; no se prueba compatibilidad con topologías previas.

**Evidencia fijada:** [6.18.66 include/uapi/sound/sof/tokens.h](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/sound/sof/tokens.h) · [7.3.10 include/uapi/sound/sof/tokens.h:113–115](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/sound/sof/tokens.h#L113-L115) · [6.18.66 sound/soc/sof/ipc4-topology.c](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/sound/soc/sof/ipc4-topology.c) · [7.3.10 sound/soc/sof/ipc4-topology.c:165–170](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/sound/soc/sof/ipc4-topology.c#L165-L170) · [7.3.10 sound/soc/sof/ipc4-topology.c:1421–1428](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/sound/soc/sof/ipc4-topology.c#L1421-L1428) · [7.3.10 sound/soc/sof/ipc4-topology.c:3270–3282](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/sound/soc/sof/ipc4-topology.c#L3270-L3282) · [7.3.10 sound/soc/sof/ipc4-topology.c:3368–3376](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/sound/soc/sof/ipc4-topology.c#L3368-L3376).

**Pendiente L058-L:** Validar valores ausentes, cero, agregación, límites y aceptación IPC/firmware, con trazas por dominio y prueba de rechazo.

## L058-M — Formato AMD ACP I2S en IPC3

**Clasificación:** incorporación de token; consumer focal, proveedor pendiente.

La cabecera de destino declara `SOF_TKN_AMD_ACPI2S_FORMAT` (1703); IPC3 lo parsea como WORD en `sof_ipc_dai_acp_params.format`. Se mantiene como cambio independiente de Intel Skylake; el alcance no abarca el proveedor AMD completo, formatos físicos aceptados ni efectos sobre parámetros ALSA. No se convierte el token en una operación de aplicación independiente.

**Evidencia fijada:** [6.18.66 include/uapi/sound/sof/tokens.h](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/sound/sof/tokens.h) · [7.3.10 include/uapi/sound/sof/tokens.h:226–226](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/sound/sof/tokens.h#L226-L226) · [6.18.66 sound/soc/sof/ipc3-topology.c](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/sound/soc/sof/ipc3-topology.c) · [7.3.10 sound/soc/sof/ipc3-topology.c:295–296](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/sound/soc/sof/ipc3-topology.c#L295-L296).

**Pendiente L058-M:** Contrastar generador AMD, consumidores IPC3 y aceptación de formato bajo firmware y hardware adecuados; conservar como incertidumbre sin prometer cobertura global.

**Límite:** no ejecución, compilación, arquitectura, configuración, permisos, concurrencia ni hardware comprobados. No cotejo exhaustivo de dependencias ni sustitución del corpus bilingüe. Las fuentes permanecen bajo sus licencias originales.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->

# Sonido — cotejo diferencial Linux 6.18.66 → 7.3.10

> [Índice](README.md) · [Manifiesto 047](lote-047.json) · [Cruce man-pages](man-pages-lote-047.md)

**Estado:** estático focalizado. No ensayos, no prueba de hardware/host, no validación humana. Los contratos siguientes distinguen operación observable, protocolo y cambios internos.

## L047-K — Sonido: asignaciones y estabilidad de protocolo

**Clasificación:** sin-delta-publico-localizado.

Los deltas consisten en kmalloc_objs/kzalloc_objs/kzalloc_flex para mensajes de evento, PCM y jack, y retirada de un comentario obsoleto. slab.h confirma GFP_KERNEL por defecto, inicialización con kzalloc y tratamiento de FAM contado cuando proceda; cabecera previa ya cotejada en otros lotes, solo referencia. PCM ops, ctl_msg, chmap y UAPI idénticos. No afirmar estabilidad ALSA completa ni equivalencia compilada; no confundir cambio auxiliar con cambio en ioctl.

**Fuentes:** `sound/virtio/virtio_card.c` ([base](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/sound/virtio/virtio_card.c) · [destino](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/sound/virtio/virtio_card.c)); `sound/virtio/virtio_pcm.c` ([base](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/sound/virtio/virtio_pcm.c) · [destino](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/sound/virtio/virtio_pcm.c)); `sound/virtio/virtio_pcm_msg.c` ([base](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/sound/virtio/virtio_pcm_msg.c) · [destino](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/sound/virtio/virtio_pcm_msg.c)); `sound/virtio/virtio_jack.c` ([base](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/sound/virtio/virtio_jack.c) · [destino](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/sound/virtio/virtio_jack.c)); `sound/virtio/virtio_pcm.h` ([base](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/sound/virtio/virtio_pcm.h) · [destino](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/sound/virtio/virtio_pcm.h)); `sound/virtio/virtio_pcm_ops.c` ([base](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/sound/virtio/virtio_pcm_ops.c) · [destino](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/sound/virtio/virtio_pcm_ops.c)); `sound/virtio/virtio_ctl_msg.c` ([base](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/sound/virtio/virtio_ctl_msg.c) · [destino](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/sound/virtio/virtio_ctl_msg.c)); `sound/virtio/virtio_chmap.c` ([base](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/sound/virtio/virtio_chmap.c) · [destino](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/sound/virtio/virtio_chmap.c)); `include/uapi/linux/virtio_snd.h` ([base](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/virtio_snd.h) · [destino](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/virtio_snd.h)); `include/linux/slab.h` ([base](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/slab.h) · [destino](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/slab.h)).

**Prueba pendiente:** Probar agotamiento de memoria, dimensiones de períodos y scatterlists, negociación y reproducción/captura; proveedores y compat ALSA pendientes.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->

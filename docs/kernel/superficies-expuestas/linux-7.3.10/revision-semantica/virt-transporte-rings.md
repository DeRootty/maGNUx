# Transporte virtio: orden de colas, observación y DMA

> [Índice semántico](README.md) · [Manifiesto lote 044](lote-044.json) · [Cruce man-pages](man-pages-lote-044.md)

**Corte:** Linux 6.18.66 → 7.3.10. Cotejo estático focalizado; separar identidad UAPI, autoridad, observabilidad, implementación y pruebas. Sin ejecución ni certificación de compatibilidad; no duplicar acreditación de 019/020/038–041.

## L044-O — Negociación IN_ORDER y cuatro disposiciones de cola

**Estado:** cambio-de-protocolo-y-reaccion-confirmado.

vring_transport_features conserva VIRTIO_F_IN_ORDER donde antes caía en default y se limpiaba; selección separada de split/packed y de IN_ORDER en constructores. Las cuatro tablas virtqueue_ops distribuyen add/get/poll/reset/resize según layout. En recepción IN_ORDER batch_last guarda id y len de última entrada publicada; en intermedias devuelve total_in_len de la descripción local; en última utiliza longitud publicada. Split avanza last_used_idx y last_used por descriptores liberados; packed avanza índices y wrap y usa head como id. Reset invalida batch_last; se conservan variantes sin IN_ORDER. Contrastar negociación, orden, buffers omitidos y longitudes, wrap, indirectos, resize/reset, rechazo y representación frente a frontend; no confundir capacidad de transporte con syscall nueva.

Fuentes: `drivers/virtio/virtio_ring.c`, `include/uapi/linux/virtio_config.h`, `include/uapi/linux/virtio_ring.h`, `include/linux/virtio.h`.

## L044-P — Observación concurrente y reconocimiento de progreso

**Estado:** cambio-de-concurrencia-localizado.

Accessors vring_read_* usan READ_ONCE para campos escribibles por dispositivo, con conversión de endian; se usan en trayectos split/packed de polling, completados y eventos, conservando barreras de orden. more_used en variantes IN_ORDER comprueba batch_last válido además de los índices/flags, permitiendo progreso de buffers de lote sin nueva publicación. En get packed IN_ORDER carga id y len directamente tras virtio_rmb, no por esos accessors; no afirmar cobertura uniforme ni corrección de toda carrera. Contrastar interrupciones, evento suprimido, wrap, latencia, memoria compartida y dispositivo que contradiga contrato; no certificar concurrencia.

Fuentes: `drivers/virtio/virtio_ring.c`, `include/uapi/linux/virtio_ring.h`.

## L044-Q — Atributo DMA de entrada y garantías del llamante

**Estado:** incorporacion-api-interna-no-syscall.

virtqueue_add_inbuf_cache_clean se exporta GPL e incorpora DMA_ATTR_DEBUGGING_IGNORE_CACHELINES al mapeo de scatterlist; los wrappers anteriores pasan cero. El comentario exige que CPU no ensucie cachelines solapadas mientras disponible y explica supresión de diagnósticos DMA, no demuestra limpieza física ni nueva protección. attr se propaga a map_page_attrs en rutas directas/indirectas, premapped conserva DMA address; no equiparar ausencia de advertencia con seguridad/propiedad. El helper UAPI vring_init reemplaza uintptr_t por unsigned long y retira include stdint.h: revisión de consumidores/compilación y dimensiones pendiente.

Fuentes: `drivers/virtio/virtio_ring.c`, `include/linux/virtio.h`, `include/uapi/linux/virtio_ring.h`.

## Fuentes fijadas

| Ruta | Base | Destino |
|---|---|---|
| `drivers/virtio/virtio_ring.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/virtio/virtio_ring.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/virtio/virtio_ring.c) |
| `include/linux/virtio.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/virtio.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/virtio.h) |
| `include/uapi/linux/virtio_config.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/virtio_config.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/virtio_config.h) |
| `include/uapi/linux/virtio_ring.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/virtio_ring.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/virtio_ring.h) |

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->

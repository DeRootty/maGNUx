# virtio-net: memoria, DMA y ciclo de vida de buffers

> [Índice semántico](README.md) · [Manifiesto lote 043](lote-043.json) · [Cruce man-pages](man-pages-lote-043.md)

**Corte:** Linux 6.18.66 → 7.3.10. Cotejo estático focalizado; separar identidad UAPI, autoridad, observabilidad, implementación y pruebas. Sin ejecución ni certificación de compatibilidad; no duplicar acreditación de 019/020/038–041.

## L043-H — Page pool, propiedad de DMA y sincronización acotada

**Estado:** cambio-de-recursos-y-vida-confirmado.

Small/mergeable RX usan page_pool por cola desde probe/restore, no modo big sin mergeable; se omite pool en cola XSK durante creación. Si virtqueue_dma_dev devuelve dispositivo DMA, configurar DMA_FROM_DEVICE, PP_FLAG_DMA_MAP y PP_FLAG_DMA_SYNC_DEV; si no (p. ej. transporte como VDUSE) solo asignación de memoria. virtnet_rq_submit decide premapped SG DMA frente a inbuf_ctx; receive_buf sincroniza CPU a min(len recibido, capacidad publicada) antes de leer cabecera, y fragmentos tras check_mergeable_len. No equiparar mapping con autorización ni certificar DMA/IOMMU de hardware real. Eliminar DMA manual anterior, conservar dudas de no coherencia, referencias XDP/SKB, liberación y transporte.

Fuentes: `drivers/net/virtio_net.c`, `include/linux/virtio.h`, `include/linux/virtio_config.h`, `include/linux/virtio_ring.h`, `include/uapi/linux/virtio_net.h`.

## L043-I — Contabilidad del buffer y reversión de ciclo de vida

**Estado:** cambio-de-representacion-y-recursos-confirmado.

El contexto small pasa a codificar truesize real más headroom; small y mergeable usan page_pool_alloc_va, skb_mark_for_recycle y page_pool_put_page en fallos; big mantiene páginas encadenadas. Registro de mem model PAGE_POOL o PAGE_SHARED según cola. Restore crea pools antes de device_ready; si falla open resetea dispositivo, libera buffers, destruye pools y borra VQs; probe incorpora rutas free_page_pools/free_irq_moder. En eliminación pools se destruyen después de free_receive_bufs. Verificar desmontaje con referencias pendientes, agotamiento, fallo de reserva y rutas de XDP/AF_XDP; no afirmar que toda asignación o error queda resuelto.

Fuentes: `drivers/net/virtio_net.c`, `include/linux/virtio.h`, `include/uapi/linux/virtio_net.h`.

## Fuentes fijadas

| Ruta | Base | Destino |
|---|---|---|
| `drivers/net/virtio_net.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/net/virtio_net.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/net/virtio_net.c) |
| `include/linux/virtio.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/virtio.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/virtio.h) |
| `include/linux/virtio_config.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/virtio_config.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/virtio_config.h) |
| `include/linux/virtio_ring.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/virtio_ring.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/virtio_ring.h) |
| `include/uapi/linux/virtio_net.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/virtio_net.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/virtio_net.h) |

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->

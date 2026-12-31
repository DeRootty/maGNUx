# Virtio-GPU: negociación, tamaño y mapeo de blobs

> [Índice semántico](README.md) · [Manifiesto lote 046](lote-046.json) · [Cruce man-pages](man-pages-lote-046.md)

**Corte:** Linux 6.18.66 → 7.3.10; contraste estático focalizado. No acredita ejecución, seguridad, compatibilidad o autoridad efectiva. Separar hechos de implementación de comportamiento comprobado.

## L046-F — Feature BLOB_ALIGNMENT y consulta de requisito

**Estado:** incorporacion-uapi-confirmada.

El protocolo incluye bit VIRTIO_GPU_F_BLOB_ALIGNMENT=5 y añade blob_alignment le32 a config. El driver lo negocia y lee el valor cuando está habilitado. DRM getparam incorpora BLOB_ALIGNMENT=9: sin feature devuelve -ENOENT en vez de -EINVAL para parámetro desconocido; con feature entrega alineación. verify_blob aplica IS_ALIGNED(size, alignment) y rechaza con -EINVAL. El header exige alineación de CREATE_BLOB y MAP_BLOB; la suficiencia de alineación de offsets en el código queda pendiente, pues el camino VRAM usa drm_mm_insert_node sin argumento explícito de alineación. No afirmar requisito válido para valor cero/no potencia de dos ni compat completa.

Fuentes: `include/uapi/linux/virtio_gpu.h`, `include/uapi/drm/virtgpu_drm.h`, `drivers/gpu/drm/virtio/virtgpu_kms.c`, `drivers/gpu/drm/virtio/virtgpu_ioctl.c`, `drivers/gpu/drm/virtio/virtgpu_drv.c`, `drivers/gpu/drm/virtio/virtgpu_vram.c`.

## L046-G — Crecimiento del argumento DRM y adaptación por tamaño

**Estado:** cambio-de-abi-localizado.

Añade blob_hints u32 y pad2 u32 al final de drm_virtgpu_resource_create_blob; layout calculado sobre u32/u64: 48→56 bytes, mismos offsets previos y mismo ordinal 0x0a, distinto _IOC_SIZE del ioctl. El núcleo DRM despacha por número, calcula ksize=max(in,out,drv), rellena cola no copiada con ceros y devuelve hasta out_size, tanto en base como destino; ello sustenta hipótesis de valor por omisión cero para llamadas antiguas ordinarias, no garantiza compat nativa/32 bits ni dirección inversa de extensión. Probar matrices de headers/binarios, copy faults, padding, render node y selección de feature.

Fuentes: `include/uapi/drm/virtgpu_drm.h`, `include/uapi/drm/drm.h`, `drivers/gpu/drm/drm_ioctl.c`, `drivers/gpu/drm/virtio/virtgpu_ioctl.c`.

## L046-H — Mapeo diferido: creación frente a disponibilidad

**Estado:** incorporacion-uapi-y-cambio-de-estado-confirmados.

El nuevo hint DRM_VIRTGPU_BLOB_FLAG_HINT_DEFER_MAPPING=1 se copia en params; para VRAM mappable se omite map al crear si presente. mmap comprueba mappable, llama map_deferred (mutex global, reserva sólo si no hay nodo), notifica si STATE_INITIALIZING y espera hasta cambio de estado; si distinto de STATE_OK, -EINVAL. map_deferred no devuelve error del map al llamante: determinar propagación exacta de errores, estado inicial, duración y sincronización. No afirmar mapeo efectivo por recibir handle ni que el hint se aplique a otros tipos de blob. Contrastar presión host-visible, doble mmap, recurso liberado y compat.

Fuentes: `include/uapi/drm/virtgpu_drm.h`, `drivers/gpu/drm/virtio/virtgpu_ioctl.c`, `drivers/gpu/drm/virtio/virtgpu_vram.c`, `drivers/gpu/drm/virtio/virtgpu_drv.h`.

## Fuentes fijadas

| Ruta | Base | Destino |
|---|---|---|
| `drivers/gpu/drm/drm_ioctl.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/gpu/drm/drm_ioctl.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/gpu/drm/drm_ioctl.c) |
| `drivers/gpu/drm/virtio/virtgpu_drv.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/gpu/drm/virtio/virtgpu_drv.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/gpu/drm/virtio/virtgpu_drv.c) |
| `drivers/gpu/drm/virtio/virtgpu_drv.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/gpu/drm/virtio/virtgpu_drv.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/gpu/drm/virtio/virtgpu_drv.h) |
| `drivers/gpu/drm/virtio/virtgpu_ioctl.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/gpu/drm/virtio/virtgpu_ioctl.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/gpu/drm/virtio/virtgpu_ioctl.c) |
| `drivers/gpu/drm/virtio/virtgpu_kms.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/gpu/drm/virtio/virtgpu_kms.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/gpu/drm/virtio/virtgpu_kms.c) |
| `drivers/gpu/drm/virtio/virtgpu_vram.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/gpu/drm/virtio/virtgpu_vram.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/gpu/drm/virtio/virtgpu_vram.c) |
| `include/uapi/drm/drm.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/drm/drm.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/drm/drm.h) |
| `include/uapi/drm/virtgpu_drm.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/drm/virtgpu_drm.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/drm/virtgpu_drm.h) |
| `include/uapi/linux/virtio_gpu.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/virtio_gpu.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/virtio_gpu.h) |

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->

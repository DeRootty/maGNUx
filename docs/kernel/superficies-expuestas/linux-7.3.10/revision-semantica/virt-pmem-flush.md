# Virtio pmem: admisión, finalización y retirada

> [Índice semántico](README.md) · [Manifiesto lote 045](lote-045.json) · [Cruce man-pages](man-pages-lote-045.md)

**Corte:** Linux 6.18.66 → 7.3.10; análisis estático focalizado. No acredita ejecución, compatibilidad o seguridad y no duplica mérito previo.

## L045-I — Cola rota y rechazo de flush

**Estado:** cambio-de-admision-y-error-confirmado.

Se incorpora broken y req_inflight; virtio_pmem_flush comprueba broken antes de reservar y bajo pmem_lock, espera espacio o broken; error EIO, cola rota o kick falso marcan broken y despiertan waiters. async_pmem_flush verifica bajo lock antes de queue_work y devuelve -EIO si rota. GFP_NOIO sustituye GFP_KERNEL para request. No confundir rechazo de transporte con persistencia o resultado individual garantizado. Ensayar -ENOSPC, -EIO, kick falso, desconexión y colas en curso.

Fuentes: `drivers/nvdimm/nd_virtio.c`, `drivers/nvdimm/virtio_pmem.h`, `include/uapi/linux/virtio_pmem.h`.

## L045-J — ACK, visibilidad y finalización de solicitud

**Estado:** cambio-de-observacion-y-reaccion-confirmado.

virtio_pmem_signal_done usa store-release emparejado con load-acquire de done; ACK limpia inflight y despierta un waiter; si broken, sintetiza resp.ret=1 y señala done, si no conserva respuesta host. El waiter devuelve resp.ret cuando done observado, -EIO si despierta por broken sin done; no todos los caminos tienen el mismo resultado. El response queda en grupo DMA_FROM_DEVICE separado. No inferir durabilidad de datos de un ACK ni equivalencia de errno a través de toda la pila block. Contrastar carreras, orden, traducción bio, refs y coherencia.

Fuentes: `drivers/nvdimm/nd_virtio.c`, `drivers/nvdimm/virtio_pmem.h`.

## L045-K — Freeze/remove: drenaje antes de eliminar colas

**Estado:** cambio-de-ciclo-de-vida-confirmado.

Freeze y remove marcan broken bajo lock, drenan la workqueue, resetean, drenan buffers completados y pendientes mediante get_buf/detach_unused_buf, señalan error y sueltan refs; del_vqs protegido contra req_vq nulo. Remove desregistra bus después de reset/drain. init_vq establece req_inflight nulo y broken=false tras obtener cola válida. El wire UAPI pmem no cambia. Contrastar freeze/restore, fallos de init, persistencia real y límites de espera; no declarar que el reset por sí solo finaliza cualquier operación.

Fuentes: `drivers/nvdimm/virtio_pmem.c`, `drivers/nvdimm/nd_virtio.c`, `drivers/nvdimm/virtio_pmem.h`, `include/uapi/linux/virtio_pmem.h`.

## Fuentes fijadas

| Ruta | Base | Destino |
|---|---|---|
| `drivers/nvdimm/nd_virtio.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/nvdimm/nd_virtio.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/nvdimm/nd_virtio.c) |
| `drivers/nvdimm/virtio_pmem.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/nvdimm/virtio_pmem.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/nvdimm/virtio_pmem.c) |
| `drivers/nvdimm/virtio_pmem.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/nvdimm/virtio_pmem.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/nvdimm/virtio_pmem.h) |
| `include/uapi/linux/virtio_pmem.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/virtio_pmem.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/virtio_pmem.h) |

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->

# Virtio-GPU: hibernación, colas y restauración

> [Índice semántico](README.md) · [Manifiesto lote 046](lote-046.json) · [Cruce man-pages](man-pages-lote-046.md)

**Corte:** Linux 6.18.66 → 7.3.10; contraste estático focalizado. No acredita ejecución, seguridad, compatibilidad o autoridad efectiva. Separar hechos de implementación de comportamiento comprobado.

## L046-I — Admisión condicionada al perfil VIRGL

**Estado:** cambio-de-admision-confirmado.

PM_HIBERNATION_PREPARE: si has_virgl_3d devuelve notifier_from_errno(-EPERM), de otro modo establece hibernated; POST lo limpia. Se registra notifier en init y desregistra en deinit. Bajo CONFIG_PM_SLEEP se incorporan freeze/restore. No equivale al permiso del usuario sobre la máquina ni a soporte de toda hibernación; verificar perfiles, suspensión frente a hibernación y dependencia del host.

Fuentes: `drivers/gpu/drm/virtio/virtgpu_kms.c`, `drivers/gpu/drm/virtio/virtgpu_drv.c`.

## L046-J — Espera delimitada de colas y restitución

**Estado:** cambio-de-ciclo-de-vida-confirmado.

Freeze suspende mode_config, unref_all sólo si hibernated, vacía trabajos y espera ctrl/cursor con num_free>=num_max y timeout 5*HZ cada uno; error -ETIMEDOUT y reanudación de mode_config tras helper de restore. Éxito produce reset y del_vqs. Restore busca colas, marca ready y restaura hibernación antes de mode_config_resume; no confundir slots libres con compromiso material del host, ni afirmar un máximo total del procedimiento: flush_work y otros pasos quedan aparte.

Fuentes: `drivers/gpu/drm/virtio/virtgpu_drv.c`, `drivers/gpu/drm/virtio/virtgpu_kms.c`, `drivers/gpu/drm/virtio/virtgpu_vq.c`.

## L046-K — Objeto conservado y recurso reconstruido

**Estado:** cambio-de-identidad-y-reaccion-confirmado.

Se guarda params y restore_node para objetos no-VIRGL y DMA-BUF importados en lista protegida; unref_all usa no_cb para evitar cleanup normal en respuesta, y restore_all recrea blobs/recursos con parámetros y reatacha si procede. Fallo en queue_ctrl_buffer del unref aún llama cleanup; helper de hibernación ignora retorno de restore_all, aunque este registra error, y limpia hibernated antes de invocarlo. No deducir rollback, preservación de contenido ni recuperación universal; VRAM inicializa nodo pero aquí no se observa incorporación a lista. Contrastar fallos parciales, referencias, reinicio de host, objetos exportados y resultados.

Fuentes: `drivers/gpu/drm/virtio/virtgpu_object.c`, `drivers/gpu/drm/virtio/virtgpu_vq.c`, `drivers/gpu/drm/virtio/virtgpu_drv.c`, `drivers/gpu/drm/virtio/virtgpu_vram.c`, `drivers/gpu/drm/virtio/virtgpu_drv.h`.

## L046-L — DMA-BUF importado y resubmission

**Estado:** cambio-de-dependencia-confirmado.

El import conserva params y añade objeto a lista; restore llama virtgpu_dma_buf_obj_resubmit, que exige sgt, reconstruye entradas por sg_dma_address/len y crea blob; no vuelve a probar la validez física del mapping por sí solo. Callback de attach cambia move_notify a invalidate_mappings conservando función, cuya semántica general DMA-BUF queda por contrastar. No garantía de supervivencia de proveedor externo ni sincronización efectiva; ensayar revocación, exportador y presión de memoria.

Fuentes: `drivers/gpu/drm/virtio/virtgpu_prime.c`, `drivers/gpu/drm/virtio/virtgpu_object.c`, `drivers/gpu/drm/virtio/virtgpu_drv.h`.

## Fuentes fijadas

| Ruta | Base | Destino |
|---|---|---|
| `drivers/gpu/drm/virtio/virtgpu_drv.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/gpu/drm/virtio/virtgpu_drv.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/gpu/drm/virtio/virtgpu_drv.c) |
| `drivers/gpu/drm/virtio/virtgpu_drv.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/gpu/drm/virtio/virtgpu_drv.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/gpu/drm/virtio/virtgpu_drv.h) |
| `drivers/gpu/drm/virtio/virtgpu_kms.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/gpu/drm/virtio/virtgpu_kms.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/gpu/drm/virtio/virtgpu_kms.c) |
| `drivers/gpu/drm/virtio/virtgpu_object.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/gpu/drm/virtio/virtgpu_object.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/gpu/drm/virtio/virtgpu_object.c) |
| `drivers/gpu/drm/virtio/virtgpu_prime.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/gpu/drm/virtio/virtgpu_prime.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/gpu/drm/virtio/virtgpu_prime.c) |
| `drivers/gpu/drm/virtio/virtgpu_vq.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/gpu/drm/virtio/virtgpu_vq.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/gpu/drm/virtio/virtgpu_vq.c) |
| `drivers/gpu/drm/virtio/virtgpu_vram.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/gpu/drm/virtio/virtgpu_vram.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/gpu/drm/virtio/virtgpu_vram.c) |

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->

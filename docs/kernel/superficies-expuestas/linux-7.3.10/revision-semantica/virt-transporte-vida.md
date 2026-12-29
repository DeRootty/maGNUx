# Transporte virtio: vida, versión y herramientas

> [Índice semántico](README.md) · [Manifiesto lote 044](lote-044.json) · [Cruce man-pages](man-pages-lote-044.md)

**Corte:** Linux 6.18.66 → 7.3.10. Cotejo estático focalizado; separar identidad UAPI, autoridad, observabilidad, implementación y pruebas. Sin ejecución ni certificación de compatibilidad; no duplicar acreditación de 019/020/038–041.

## L044-R — Vida del nodo, número de VF y reset de MMIO

**Estado:** cambio-de-vida-y-transporte-confirmado.

virtio_dev_remove deja de soltar referencia of_node; unregister_virtio_device guarda np, ejecuta device_unregister y of_node_put. Bus virtio incorpora num_vf delegado al padre, no atribuir autoridad sobre VF. MMIO admite versión 3, exige VERSION_1 para >=2 y, si >=3, tras escribir status cero espera hasta que vm_get_status devuelva cero con fsleep(1000), sin límite explícito en ese bucle; no declarar tiempo garantizado ni bloqueo observado. virtio_vdpa_find_vqs pasa queue_idx (no i) a set_vq_affinity para colas reales tras huecos, incrementa después; comprobar correspondencia IRQ/máscaras y fallo. Contrastar DT, vida, autoridad, reset completado y perfiles MMIO/PCI/vDPA.

Fuentes: `drivers/virtio/virtio.c`, `drivers/virtio/virtio_mmio.c`, `drivers/virtio/virtio_vdpa.c`, `include/linux/virtio.h`.

## L044-S — PCI, identificación, herramientas y límites del ensayo

**Estado:** cribado-de-uapi-y-ensayos-localizado.

PCI common/modern/admin legacy cambian reservas a alocadores tipados conservando ramas de error; virtio_pci.h cambia linux/kernel.h por linux/const.h. virtio_ids.h incorpora VIRTIO_ID_MEDIA=48, no demuestra funcionamiento de dispositivo ni nueva syscall; Kconfig BALLOON sustituye MEMORY_BALLOON, revisión device-specific posterior. tools/virtio Makefile agrega include vhost, desactiva VHOST_VDPA en build fuera de árbol y añade oot-stubs; advierte no soportado en producción. virtio_test pasa next_reset += reset_n en vez de completed, cambia cadencia del ensayo, no resultado ejecutado. virtio_dma_buf y vringh_test cambios de comentario. Contrastar compilación headers y herramientas, configuración/hardware y ensayo reproducible; excluir media y otros dispositivos, no extender mérito a vhost backends.

Fuentes: `drivers/virtio/virtio_pci_common.c`, `drivers/virtio/virtio_pci_modern.c`, `drivers/virtio/virtio_pci_admin_legacy_io.c`, `include/uapi/linux/virtio_pci.h`, `include/uapi/linux/virtio_ids.h`, `drivers/virtio/Kconfig`, `tools/virtio/Makefile`, `tools/virtio/oot-stubs.h`, `tools/virtio/virtio_test.c`, `tools/virtio/vringh_test.c`, `drivers/virtio/virtio_dma_buf.c`, `include/linux/virtio_features.h`.

## Fuentes fijadas

| Ruta | Base | Destino |
|---|---|---|
| `drivers/virtio/Kconfig` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/virtio/Kconfig) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/virtio/Kconfig) |
| `drivers/virtio/virtio.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/virtio/virtio.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/virtio/virtio.c) |
| `drivers/virtio/virtio_dma_buf.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/virtio/virtio_dma_buf.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/virtio/virtio_dma_buf.c) |
| `drivers/virtio/virtio_mmio.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/virtio/virtio_mmio.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/virtio/virtio_mmio.c) |
| `drivers/virtio/virtio_pci_admin_legacy_io.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/virtio/virtio_pci_admin_legacy_io.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/virtio/virtio_pci_admin_legacy_io.c) |
| `drivers/virtio/virtio_pci_common.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/virtio/virtio_pci_common.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/virtio/virtio_pci_common.c) |
| `drivers/virtio/virtio_pci_modern.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/virtio/virtio_pci_modern.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/virtio/virtio_pci_modern.c) |
| `drivers/virtio/virtio_vdpa.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/virtio/virtio_vdpa.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/virtio/virtio_vdpa.c) |
| `include/linux/virtio.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/virtio.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/virtio.h) |
| `include/linux/virtio_features.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/virtio_features.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/virtio_features.h) |
| `include/uapi/linux/virtio_ids.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/virtio_ids.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/virtio_ids.h) |
| `include/uapi/linux/virtio_pci.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/virtio_pci.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/virtio_pci.h) |
| `tools/virtio/Makefile` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/tools/virtio/Makefile) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/tools/virtio/Makefile) |
| `tools/virtio/oot-stubs.h` | Ausente según inventario | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/tools/virtio/oot-stubs.h) |
| `tools/virtio/virtio_test.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/tools/virtio/virtio_test.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/tools/virtio/virtio_test.c) |
| `tools/virtio/vringh_test.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/tools/virtio/vringh_test.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/tools/virtio/vringh_test.c) |

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->

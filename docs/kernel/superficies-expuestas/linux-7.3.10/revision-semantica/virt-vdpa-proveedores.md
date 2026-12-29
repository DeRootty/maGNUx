# vDPA: proveedores Alibaba, PDS, IFCVF, SolidRun y PCI

> [Índice semántico](README.md) · [Manifiesto lote 044](lote-044.json) · [Cruce man-pages](man-pages-lote-044.md)

**Corte:** Linux 6.18.66 → 7.3.10. Cotejo estático focalizado; separar identidad UAPI, autoridad, observabilidad, implementación y pruebas. Sin ejecución ni certificación de compatibilidad; no duplicar acreditación de 019/020/038–041.

## L044-M — Admisión por IRQ de Alibaba y mapeo de notificación PDS

**Estado:** cambio-de-error-y-recursos-confirmado.

eni_vdpa_set_status al transitar DRIVER_OK solicita IRQ; base ignoraba resultado, destino ante fallo WARN_ON y retorna antes de vp_legacy_set_status. Dado callback void, no prometer errno directo a cliente; observar estado previo y notificación. Alibaba incorpora MODULE_DEVICE_TABLE PCI. PDS comprueba vp_modern_map_vq_notify antes de inicializar entrada de cola; null dispara -EINVAL y goto err_unmap en construcción, registra cola fallida; previamente no comprobaba. Contrastar mapeo BAR, recursos/IRQ parciales, rollback y reintento, presencia de firmware y drivers compat. No afirmar hardware funcional.

Fuentes: `drivers/vdpa/alibaba/eni_vdpa.c`, `drivers/vdpa/pds/aux_drv.c`, `drivers/vdpa/pds/vdpa_dev.c`, `drivers/vdpa/pds/vdpa_dev.h`.

## L044-N — Cambios localizados sin nueva semántica externa demostrada

**Estado:** cribado-de-proveedores-y-observacion.

IFCVF cambia reserva de mgmt_dev a kzalloc_obj conservando -ENOMEM; SolidRun cambia tres reservas de cfg/VQ/PF a kzalloc_obj y corrige comentarios de lectura DPU; vp_vdpa cambia reservas tipadas e inhibe logs propios de fallo devm_request_irq manteniendo goto err. Fuente de observación log cambia, no prueba ausencia de otro diagnóstico; no equiparar cambios de helper de reserva con ABI nueva. Cabeceras de proveedores y Makefiles invariantes según hash donde corresponde; conservar verificación de alocadores, firmware, perfiles y comportamiento real. Se limita al inventario seleccionado, no certifica equivalencia.

Fuentes: `drivers/vdpa/ifcvf/ifcvf_main.c`, `drivers/vdpa/ifcvf/ifcvf_base.c`, `drivers/vdpa/solidrun/snet_main.c`, `drivers/vdpa/solidrun/snet_ctrl.c`, `drivers/vdpa/virtio_pci/vp_vdpa.c`, `include/linux/virtio_pci_modern.h`.

## Fuentes fijadas

| Ruta | Base | Destino |
|---|---|---|
| `drivers/vdpa/alibaba/eni_vdpa.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/vdpa/alibaba/eni_vdpa.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/vdpa/alibaba/eni_vdpa.c) |
| `drivers/vdpa/ifcvf/ifcvf_base.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/vdpa/ifcvf/ifcvf_base.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/vdpa/ifcvf/ifcvf_base.c) |
| `drivers/vdpa/ifcvf/ifcvf_main.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/vdpa/ifcvf/ifcvf_main.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/vdpa/ifcvf/ifcvf_main.c) |
| `drivers/vdpa/pds/aux_drv.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/vdpa/pds/aux_drv.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/vdpa/pds/aux_drv.c) |
| `drivers/vdpa/pds/vdpa_dev.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/vdpa/pds/vdpa_dev.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/vdpa/pds/vdpa_dev.c) |
| `drivers/vdpa/pds/vdpa_dev.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/vdpa/pds/vdpa_dev.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/vdpa/pds/vdpa_dev.h) |
| `drivers/vdpa/solidrun/snet_ctrl.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/vdpa/solidrun/snet_ctrl.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/vdpa/solidrun/snet_ctrl.c) |
| `drivers/vdpa/solidrun/snet_main.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/vdpa/solidrun/snet_main.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/vdpa/solidrun/snet_main.c) |
| `drivers/vdpa/virtio_pci/vp_vdpa.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/vdpa/virtio_pci/vp_vdpa.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/vdpa/virtio_pci/vp_vdpa.c) |
| `include/linux/virtio_pci_modern.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/virtio_pci_modern.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/virtio_pci_modern.h) |

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->

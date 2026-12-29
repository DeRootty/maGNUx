# vDPA OCTEON: notificación del dispositivo y ciclo de vida

> [Índice semántico](README.md) · [Manifiesto lote 044](lote-044.json) · [Cruce man-pages](man-pages-lote-044.md)

**Corte:** Linux 6.18.66 → 7.3.10. Cotejo estático focalizado; separar identidad UAPI, autoridad, observabilidad, implementación y pruebas. Sin ejecución ni certificación de compatibilidad; no duplicar acreditación de 019/020/038–041.

## L044-K — Eventos ADD/DEL de firmware y reconocimiento de estado

**Estado:** cambio-de-protocolo-y-vida-confirmado.

Se incorporan estados READY/ADDED/REMOVED (además de los previos), registro de evento y estados NEW/ACTIVE/DONE. Handler del evento comprueba NEW, escribe ACTIVE y programa work. octep_event_work procesa ADD si no ADDED (nombre generado vdpa-<devfn>, config cero), DEL si ADDED, ajusta estado tras registro/desregistro; escribe NACK si ret distinto de cero, en caso contrario ACK y DONE, incluido caso no actuado o evento desconocido. Los eventos firmware son un trayecto de administración distinto del cliente Netlink; ACK no equivale a creación/destrucción efectiva si se omite operación. dev_set_name ahora propaga fallo antes de registro. Contrastar autoridad sobre evento, orden, reentrada, vida del puntero, work/cancelación y recuperación. Sin afirmar soporte del hardware ni conformidad temporal.

Fuentes: `drivers/vdpa/octeon_ep/octep_vdpa.h`, `drivers/vdpa/octeon_ep/octep_vdpa_main.c`, `drivers/vdpa/octeon_ep/octep_vdpa_hw.c`, `include/uapi/linux/vdpa.h`.

## L044-L — IRQ de gestión y datos, cambios de estado y limpieza

**Estado:** cambio-de-recursos-y-uncertainty-estatica.

octep_request_irqs separa handler/count, conserva requested_irqs y cambia entre un vector para eventos y nb_irqs para datos al entrar DRIVER_OK; error en request durante transición establece FAILED sobre estado previo; reset tras DRIVER_OK libera y vuelve a pedir un vector (ret no consumido), setup READY también lo pide sin consumir ret. Se verifica discrepancia estática de límites: reserva irqs por parámetro nb_irqs (puede ser 1) pero free_irqs recorre oct_hw->nb_irqs, corta con cero y no usa requested_irqs como cota. pci_alloc_irq_vectors acepta mín 1 y máx solicitado, bucle recorre solicitado; no afirmar efecto concreto ni fallo explotable sin perfil/ejecución. Registrar revisión de vida del work event, cancelación, asignación parcial, reset y desregistro; tabla PCI exportada MODULE_DEVICE_TABLE. No cambiar código upstream.

Fuentes: `drivers/vdpa/octeon_ep/octep_vdpa.h`, `drivers/vdpa/octeon_ep/octep_vdpa_main.c`.

## Fuentes fijadas

| Ruta | Base | Destino |
|---|---|---|
| `drivers/vdpa/octeon_ep/octep_vdpa.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/vdpa/octeon_ep/octep_vdpa.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/vdpa/octeon_ep/octep_vdpa.h) |
| `drivers/vdpa/octeon_ep/octep_vdpa_hw.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/vdpa/octeon_ep/octep_vdpa_hw.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/vdpa/octeon_ep/octep_vdpa_hw.c) |
| `drivers/vdpa/octeon_ep/octep_vdpa_main.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/vdpa/octeon_ep/octep_vdpa_main.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/vdpa/octeon_ep/octep_vdpa_main.c) |
| `include/uapi/linux/vdpa.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/vdpa.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/vdpa.h) |

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->

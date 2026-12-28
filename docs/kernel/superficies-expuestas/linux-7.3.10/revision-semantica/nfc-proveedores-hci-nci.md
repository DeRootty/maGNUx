# NFC: proveedores HCI/NCI, UART, LLC y asignación

> [Índice semántico](README.md) · [Manifiesto lote 031](lote-031.json) · [Cruce man-pages](man-pages-lote-031.md)

**Corte:** Linux 6.18.66 → 7.3.10. Complementa L029-Q/R sin repetir su cotejo de UAPI, despacho RAW/LLCP/netlink ni propiedad en digital_in_send. Las rutas de controladores fuera de net/nfc no se cierran. Sin ejecución; conservar revisión humana, compatibilidad y pruebas.

## L031-O — HCI/HCP y LLC: asignaciones de proveedores

**Estado:** equivalencia-localizada-de-asignacion.

Los hunks en hci/core.c, hcp.c, llc.c, llc_nop.c y llc_shdlc.c migran asignación de nfc_target, nfc_hci_dev, hci_msg, nfc_llc_engine, nfc_llc, llc_nop y llc_shdlc de kzalloc(sizeof(tipo), GFP_KERNEL) a kzalloc_obj(tipo). La macro de destino usa un objeto de ese tipo y GFP_KERNEL por defecto documentado; se conservan las ramas NULL/ENOMEM de cada sitio. Las cabeceras de HCI y LLC verificadas son idénticas. Esto no es prueba de equivalencia de firmware, protocolo HCP, concurrencia ni todas las secuencias de error. Pendiente inicialización/registro de proveedor, fallos de memoria, intercambio LLC/SHDLC y hardware.

Fuentes: `net/nfc/hci/core.c`, `net/nfc/hci/hcp.c`, `net/nfc/hci/llc.c`, `net/nfc/hci/llc_nop.c`, `net/nfc/hci/llc_shdlc.c`, `include/net/nfc/hci.h`, `include/net/nfc/llc.h`, `include/linux/slab.h`.

## L031-P — NCI: creación de dispositivo y adaptación UART

**Estado:** equivalencia-localizada-de-asignacion-y-registro.

En NCI core.c y hci.c se cambia a kzalloc_obj para nci_dev/nci_hci_dev, manteniendo el rechazo de protocolos no soportados (supported_protocols cero) en nci_allocate_device y devolución NULL en fallo. En uart.c nci_uart_set_driver mantiene EINVAL por índice fuera de rango, ENOENT por driver no registrado, ENOMEM por reserva fallida; se usa kzalloc_obj(*nu). La tabla nci_uart_ldisc se hace const, mantiene N_NCI y nombre n_nci y callbacks de registro/retirada. No se deduce modificación de ioctl o capacidad; pendiente compilación de la tabla, matriz driver y hardware.

Fuentes: `net/nfc/nci/core.c`, `net/nfc/nci/hci.c`, `net/nfc/nci/uart.c`, `include/net/nfc/nci.h`, `include/net/nfc/nci_core.h`, `include/linux/slab.h`.

## L031-Q — NCI UART: admisión del ioctl frente a interfaz de datos

**Estado:** equivalencia-localizada.

En ambos cortes nci_uart_tty_ioctl conserva NCIUARTSETDRIVER: si no hay disc_data delega el índice al selector; con instancia ya asociada retorna EBUSY. Otros comandos van a n_tty_ioctl_helper. La tabla const en destino no cambia la selección ni convierte el proveedor en una interfaz ordinaria de read/write/poll de usuario. La exposición depende del ldisc y el driver registrado; pendiente permisos del TTY, compat, perfil, cierre y rebind, regresión con controlador. No confundir haber asociado un driver con acceso efectivo al controlador NFC.

Fuentes: `net/nfc/nci/uart.c`, `net/nfc/Kconfig`, `include/net/nfc/nci_core.h`.

## L031-R — NFC digital, descubrimiento LLCP y elemento seguro: asignación

**Estado:** equivalencia-localizada-de-asignacion.

En digital_technology.c cambian tres asignaciones de nfc_target, conservando ENOMEM y sus salidas de limpieza; en llcp_commands.c la reserva de TLV SDP respuesta/solicitud pasa a kzalloc_obj, conservando retorno NULL y la cota anterior a la reserva de solicitud. llcp_core.c conserva rama ENOMEM en reserva de estado local; core.c cambia reserva de nfc_se y nfc_dev, manteniendo EALREADY de duplicado SE y ENOMEM. No se repite L029-R, que trató liberación de skb al fallar envío digital. Pendiente temporización, visibilidad de alta, fallos de reserva, callbacks y firmware/hardware; no se acredita equivalencia de todos los flujos NFC ni autoridad SE/APDU.

Fuentes: `net/nfc/digital_technology.c`, `net/nfc/llcp_commands.c`, `net/nfc/llcp_core.c`, `net/nfc/core.c`, `include/net/nfc/digital.h`, `include/net/nfc/nfc.h`, `include/linux/slab.h`.

## Fuentes fijadas

| Ruta | Base | Destino |
|---|---|---|
| `include/linux/slab.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/slab.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/slab.h) |
| `include/net/nfc/digital.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/net/nfc/digital.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/net/nfc/digital.h) |
| `include/net/nfc/hci.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/net/nfc/hci.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/net/nfc/hci.h) |
| `include/net/nfc/llc.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/net/nfc/llc.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/net/nfc/llc.h) |
| `include/net/nfc/nci.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/net/nfc/nci.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/net/nfc/nci.h) |
| `include/net/nfc/nci_core.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/net/nfc/nci_core.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/net/nfc/nci_core.h) |
| `include/net/nfc/nfc.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/net/nfc/nfc.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/net/nfc/nfc.h) |
| `net/nfc/Kconfig` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/nfc/Kconfig) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/nfc/Kconfig) |
| `net/nfc/core.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/nfc/core.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/nfc/core.c) |
| `net/nfc/digital_technology.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/nfc/digital_technology.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/nfc/digital_technology.c) |
| `net/nfc/hci/core.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/nfc/hci/core.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/nfc/hci/core.c) |
| `net/nfc/hci/hcp.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/nfc/hci/hcp.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/nfc/hci/hcp.c) |
| `net/nfc/hci/llc.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/nfc/hci/llc.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/nfc/hci/llc.c) |
| `net/nfc/hci/llc_nop.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/nfc/hci/llc_nop.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/nfc/hci/llc_nop.c) |
| `net/nfc/hci/llc_shdlc.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/nfc/hci/llc_shdlc.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/nfc/hci/llc_shdlc.c) |
| `net/nfc/llcp_commands.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/nfc/llcp_commands.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/nfc/llcp_commands.c) |
| `net/nfc/llcp_core.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/nfc/llcp_core.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/nfc/llcp_core.c) |
| `net/nfc/nci/core.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/nfc/nci/core.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/nfc/nci/core.c) |
| `net/nfc/nci/hci.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/nfc/nci/hci.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/nfc/nci/hci.c) |
| `net/nfc/nci/uart.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/nfc/nci/uart.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/nfc/nci/uart.c) |

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->

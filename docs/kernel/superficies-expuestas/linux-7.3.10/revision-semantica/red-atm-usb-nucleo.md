# USB/ATM: proveedor, circuitos AAL5 y desconexión

> [Índice semántico](README.md) · [Manifiesto lote 037](lote-037.json) · [Cruce man-pages](man-pages-lote-037.md)

**Corte:** Linux 6.18.66 → 7.3.10. Inventario completo de drivers/usb/atm, referenciado al núcleo ATM ya acreditado en 036. Cotejo estático focalizado; sin ejecución, certificación de compat ni validación de hardware.

## L037-A — Conservación de USB_ATM y selección de proveedor

**Estado:** equivalencia-estatica-localizada.

Los dos árboles contienen las ocho mismas rutas USB/ATM: Kconfig/Makefile/usbatm.h/xusbatm.c idénticos y cuatro C modificados. CONFIG_USB_ATM depende de ATM y selecciona CRC32; SPEEDTOUCH, CXACRU, UEAGLEATM requieren FW_LOADER, XUSBATM es proveedor parametrizado. El Makefile USB llega a atm/ bajo CONFIG_USB_ATM. usbatm_atm_init registra atm_dev asociado a interfaz USB, rango VPI 8/VCI 16 y señal inicial desconocida; atm_dev->dev_data se publica tras iniciar proveedor y tomar referencia. Por tanto no es correcto inferir que Solos sea el único proveedor ATM por inventario drivers/atm del 036. Pendiente configuración, firmware/USB, LSM y ejecución.

Fuentes: `drivers/usb/Kconfig`, `drivers/usb/Makefile`, `drivers/usb/atm/Kconfig`, `drivers/usb/atm/Makefile`, `drivers/usb/atm/usbatm.c`, `drivers/usb/atm/usbatm.h`, `net/atm/resources.c`, `include/linux/atmdev.h`.

## L037-B — Apertura y cierre de VCC en USB ATM

**Estado:** equivalencia-localizada-con-adaptacion-de-asignacion.

usbatm_atm_open admite únicamente AAL5 y max_sdu de recepción en rango (EINVAL); ausencia de instance o desconexión ENODEV, VPI/VCI duplicado EADDRINUSE. Toma mutex, reserva estado y buffer SAR, devuelve ENOMEM y limpia si falla; kzalloc(sizeof(struct usbatm_vcc_data), GFP_KERNEL) pasa a kzalloc_obj del mismo tipo. Tras alta de lista, con tasklet RX suspendida, marca ADDR/PARTIAL/READY; close cancela envío, retira caché/lista, libera y limpia flags/VPI/VCI. No deducir éxito de creación PVC ni AAL0 soportado por este proveedor aunque núcleo lo admita. Pendiente presión de memoria, carreras, compat y hardware.

Fuentes: `drivers/usb/atm/usbatm.c`, `include/linux/slab.h`, `include/linux/atmdev.h`, `include/uapi/linux/atm.h`, `net/atm/common.c`.

## L037-C — Emisión, recepción SAR y contadores

**Estado:** equivalencia-estatica-localizada.

Send rechaza falta/desconexión de dispositivo ENODEV, AAL distinto de AAL5 o exceso ATM_MAX_AAL5_PDU EINVAL; prepara control CRC y encola trabajo asincrónico (éxito no entrega confirmada). En recepción se comprueban tamaño PDU reconstruido, longitud en buffer, CRC; los fallos incrementan rx_err o rx_drop, atm_charge limita memoria y los paquetes válidos se entregan por callback. Solo cambia reserva en open dentro de usbatm.c. Helpers eliminados del núcleo ATM 036 no implican que este camino use atm_alloc_charge: usa atm_charge conservado. Pendiente fragmentos, URB, contabilidad, pérdidas, saturación, HW y ensayos.

Fuentes: `drivers/usb/atm/usbatm.c`, `drivers/usb/atm/usbatm.h`, `net/atm/atm_misc.c`, `net/atm/common.c`, `net/atm/raw.c`, `include/uapi/linux/atm.h`.

## L037-D — Ioctl, observación y vida de dispositivo USB ATM

**Estado:** equivalencia-localizada-con-dependencia-de-despacho.

Callback usbatm_atm_ioctl devuelve ENODEV si instancia ausente/desconectada, ATM_QUERYLOOP copia ATM_LM_NONE como int (EFAULT en copia) y otro comando ENOIOCTLCMD. No tiene compat_ioctl propio en atmdev_ops; remitir al despacho genérico L036-Q/R y no inferir error universal. proc_read condicionado ofrece descripción, MAC, estadísticas AAL5 y estado de línea. Parámetros num_rcv_urbs/num_snd_urbs/rcv_buf_bytes/snd_buf_bytes son de lectura en sysfs. Disconnect invalida datos USB, marca disconnected, espera hilo, llama vcc_release_async, detiene URB/timers, llama atm_stop/unbind y desregistra ATM, suelta referencia. Pendiente autoridad, orden de efectos, copyout y hot-unplug bajo carga.

Fuentes: `drivers/usb/atm/usbatm.c`, `drivers/usb/atm/usbatm.h`, `net/atm/resources.c`, `net/atm/common.c`, `include/linux/atmdev.h`, `include/uapi/linux/atmdev.h`, `include/linux/usb.h`.

## Fuentes fijadas

| Ruta | Base | Destino |
|---|---|---|
| `drivers/usb/Kconfig` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23237a9f85123eb7a37eecc76776/drivers/usb/Kconfig) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773370ee0cc0/drivers/usb/Kconfig) |
| `drivers/usb/Makefile` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23237a9f85123eb7a37eecc76776/drivers/usb/Makefile) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773370ee0cc0/drivers/usb/Makefile) |
| `drivers/usb/atm/Kconfig` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23237a9f85123eb7a37eecc76776/drivers/usb/atm/Kconfig) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773370ee0cc0/drivers/usb/atm/Kconfig) |
| `drivers/usb/atm/Makefile` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23237a9f85123eb7a37eecc76776/drivers/usb/atm/Makefile) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773370ee0cc0/drivers/usb/atm/Makefile) |
| `drivers/usb/atm/usbatm.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23237a9f85123eb7a37eecc76776/drivers/usb/atm/usbatm.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773370ee0cc0/drivers/usb/atm/usbatm.c) |
| `drivers/usb/atm/usbatm.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23237a9f85123eb7a37eecc76776/drivers/usb/atm/usbatm.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773370ee0cc0/drivers/usb/atm/usbatm.h) |
| `include/linux/atmdev.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23237a9f85123eb7a37eecc76776/include/linux/atmdev.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773370ee0cc0/include/linux/atmdev.h) |
| `include/linux/slab.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23237a9f85123eb7a37eecc76776/include/linux/slab.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773370ee0cc0/include/linux/slab.h) |
| `include/linux/usb.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23237a9f85123eb7a37eecc76776/include/linux/usb.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773370ee0cc0/include/linux/usb.h) |
| `include/uapi/linux/atm.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23237a9f85123eb7a37eecc76776/include/uapi/linux/atm.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773370ee0cc0/include/uapi/linux/atm.h) |
| `include/uapi/linux/atmdev.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23237a9f85123eb7a37eecc76776/include/uapi/linux/atmdev.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773370ee0cc0/include/uapi/linux/atmdev.h) |
| `net/atm/atm_misc.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23237a9f85123eb7a37eecc76776/net/atm/atm_misc.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773370ee0cc0/net/atm/atm_misc.c) |
| `net/atm/common.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23237a9f85123eb7a37eecc76776/net/atm/common.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773370ee0cc0/net/atm/common.c) |
| `net/atm/raw.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23237a9f85123eb7a37eecc76776/net/atm/raw.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773370ee0cc0/net/atm/raw.c) |
| `net/atm/resources.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23237a9f85123eb7a37eecc76776/net/atm/resources.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773370ee0cc0/net/atm/resources.c) |

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->

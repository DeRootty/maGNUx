# ATM: ioctl, observación y fronteras UAPI

> [Índice semántico](README.md) · [Manifiesto lote 036](lote-036.json) · [Cruce man-pages](man-pages-lote-036.md)

**Corte:** Linux 6.18.66 → 7.3.10. Despacho de dispositivos, compat y observación administrativa; no certificación de tamaño o retorno por driver. Cotejo estático focalizado; sin ejecución, certificación de compat ni validación de hardware.

## L036-Q — Ioctl restante y orden de error de sioc_len

**Estado:** cambio-de-contrato-confirmado-estaticamente.

vcc_ioctl conserva SIOCOUTQ/INQ condicionadas a estado (OUTQ también READY), ATM_SETSC obsoleto con éxito local, autoload backend y registro de handlers. atm_dev_ioctl base lee sioc_len por get_user antes de buscar dev; destino lo elimina, conserva búsqueda y -ENODEV y put_user de tamaño si no cero al final. Para comandos que mutan estado o retornan sin escribir longitud, no se puede asumir EFAULT anterior; cambia orden de verificación y posibilidad de efectos antes de error de escritura. ATM_GETNAMES usa camino separado. Se conservan CAP_NET_ADMIN para SETESIF/SETESI (este comprueba EEXIST primero), GETSTATZ, SETLOOP/SETCIRANGE. Pendiente matriz nativo/compat, permisos, copyout y callback de cada driver.

Fuentes: `net/atm/ioctl.c`, `net/atm/resources.c`, `net/atm/resources.h`, `include/uapi/linux/atmdev.h`, `include/uapi/linux/atmioc.h`, `net/socket.c`.

## L036-R — SONET: cabecera conservada y retirada de tratamiento especial

**Estado:** retirada-de-despacho-especifico-confirmada.

sonet.h público permanece idéntico; destino quita inclusión y switch SONET_GETSTAT/GETSTATZ/GETDIAG/SETDIAG/CLRDIAG/SETFRAMING/GETFRAMING/GETFRSENSE de compat; resources.c quita chequeo especial CAP_NET_ADMIN para cuatro comandos SONET de mutación/puesta a cero. Drivers PHY del inventario retirados; no se acredita un proveedor alternativo y el despacho por defecto puede derivar a callback de driver. No inferir bypass efectivo ni error universal. También se quitan helpers internos atm_alloc_charge y atm_pcr_goal y varios callbacks, no nuevas syscalls. Pendiente consumidores, autorizaciones, tamaños de ioctl, compat, hardware y módulos externos.

Fuentes: `net/atm/ioctl.c`, `net/atm/resources.c`, `net/atm/atm_misc.c`, `include/linux/atmdev.h`, `include/uapi/linux/sonet.h`, `drivers/atm/Kconfig`, `drivers/atm/Makefile`.

## L036-S — Proc, sysfs y continuidad de identificadores

**Estado:** retirada-parcial-de-observacion-confirmada.

Base /proc/net/atm (raíz en init_net.proc_net) crea devices, pvc, svc y vc; destino quita svc, detalle CLIP PVC y etiqueta SVC en vc, conserva otras tres entradas 0444. Retira atributo sysfs atmaddress (registro local SVC), conserva address (ESI), atmindex, carrier, type y link_rate. atm.h, atmapi.h, atmioc.h, atmppp.h, atmbr2684.h, atmsap.h y sonet.h idénticas; atmdev.h cambia controles pero conserva valores ATM_VS_* y campo de estadísticas AAL34. Documento atm.rst idéntico aún remite a herramientas externas, no demuestra funcionalidad. Pendiente rutas observadas, permisos, contadores, headers exportados/libc y revisión textual.

Fuentes: `net/atm/proc.c`, `net/atm/atm_sysfs.c`, `include/uapi/linux/atm.h`, `include/uapi/linux/atmapi.h`, `include/uapi/linux/atmioc.h`, `include/uapi/linux/atmppp.h`, `include/uapi/linux/atmbr2684.h`, `include/uapi/linux/atmsap.h`, `include/uapi/linux/sonet.h`, `include/uapi/linux/atmdev.h`, `include/linux/atm.h`, `Documentation/networking/atm.rst`.

## Fuentes fijadas

| Ruta | Base | Destino |
|---|---|---|
| `Documentation/networking/atm.rst` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/Documentation/networking/atm.rst) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/Documentation/networking/atm.rst) |
| `drivers/atm/Kconfig` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/atm/Kconfig) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/atm/Kconfig) |
| `drivers/atm/Makefile` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/atm/Makefile) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/atm/Makefile) |
| `include/linux/atm.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/atm.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/atm.h) |
| `include/linux/atmdev.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/atmdev.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/atmdev.h) |
| `include/uapi/linux/atm.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/atm.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/atm.h) |
| `include/uapi/linux/atmapi.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/atmapi.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/atmapi.h) |
| `include/uapi/linux/atmbr2684.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/atmbr2684.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/atmbr2684.h) |
| `include/uapi/linux/atmdev.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/atmdev.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/atmdev.h) |
| `include/uapi/linux/atmioc.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/atmioc.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/atmioc.h) |
| `include/uapi/linux/atmppp.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/atmppp.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/atmppp.h) |
| `include/uapi/linux/atmsap.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/atmsap.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/atmsap.h) |
| `include/uapi/linux/sonet.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/sonet.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/sonet.h) |
| `net/atm/atm_misc.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/atm/atm_misc.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/atm/atm_misc.c) |
| `net/atm/atm_sysfs.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/atm/atm_sysfs.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/atm/atm_sysfs.c) |
| `net/atm/ioctl.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/atm/ioctl.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/atm/ioctl.c) |
| `net/atm/proc.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/atm/proc.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/atm/proc.c) |
| `net/atm/resources.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/atm/resources.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/atm/resources.c) |
| `net/atm/resources.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/atm/resources.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/atm/resources.h) |
| `net/socket.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/socket.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/socket.c) |

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->

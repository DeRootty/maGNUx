# CAIF: retirada de transportes TTY, virtio y USB

> [Índice semántico](README.md) · [Manifiesto lote 034](lote-034.json) · [Cruce man-pages](man-pages-lote-034.md)

**Corte:** Linux 6.18.66 → 7.3.10. Registro antiguo de proveedores y permanencia condicionada de identificadores. Cotejo estático focalizado; sin ejecución, certificación de compat ni validación de hardware.

## L034-N — Transporte serial y disciplina N_CAIF

**Estado:** retirada-de-proveedor-confirmada-en-arbol.

Base drivers/net/caif/Kconfig ofrece CAIF_TTY dependiente de CAIF y TTY, Makefile construye caif_serial; registra tty_ldisc_ops N_CAIF y alias de módulo, apertura registra net_device y salida lo retira. Destino elimina source de drivers/net/Kconfig, subdirectorio y entrada CONFIG_CAIF. UAPI tty.h conserva N_CAIF=20. Tty_ldisc_get ya cotejado intenta obtener ops; ante fallo sin CAP_SYS_MODULE ni autoload devuelve EPERM, con autoload autorizado intenta módulo y reconsulta; si no registrado, get_ldops retorna EINVAL. No deducir un único errno TIOCSETD ni que la disciplina sea accesible por el mero número. Pendiente módulos externos, credenciales, TTY, errores y hardware.

Fuentes: `drivers/net/caif/Kconfig`, `drivers/net/caif/Makefile`, `drivers/net/caif/caif_serial.c`, `drivers/net/Kconfig`, `drivers/net/Makefile`, `include/uapi/linux/tty.h`, `drivers/tty/tty_ldisc.c`.

## L034-O — Transportes virtio y USB CDC NCM

**Estado:** retirada-de-proveedores-confirmada-en-arbol.

Base CONFIG_CAIF_VIRTIO selecciona transportes necesarios y caif_virtio registra driver virtio con tabla VIRTIO_ID_CAIF, crea/netdev y retira dispositivo en remove. CONFIG_CAIF_USB construye caif_usb; notifier identifica dispositivo CDC NCM compatible y registra receptor ETH_P_802_EX1 para ese enlace (distinto de ETH_P_CAIF del core). Ambos archivos y selección CAIF desaparecen. VIRTIO_ID_CAIF=12 y ETH_P_802_EX1/ETH_P_CAIF subsisten, no acreditan proveedor. No afirmar retirada de virtio genérico ni de todo CDC NCM; no probar host, modem, DMA ni hardware. Pendiente negociación, selección USB, módulo, autoridad, consumidores y compat.

Fuentes: `drivers/net/caif/Kconfig`, `drivers/net/caif/Makefile`, `drivers/net/caif/caif_virtio.c`, `net/caif/caif_usb.c`, `net/caif/Kconfig`, `net/caif/Makefile`, `include/uapi/linux/virtio_ids.h`, `include/uapi/linux/if_ether.h`.

## Fuentes fijadas

| Ruta | Base | Destino |
|---|---|---|
| `drivers/net/Kconfig` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/net/Kconfig) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/net/Kconfig) |
| `drivers/net/Makefile` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/net/Makefile) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/net/Makefile) |
| `drivers/net/caif/Kconfig` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/net/caif/Kconfig) | Ausente según inventario de directorio o consulta específica |
| `drivers/net/caif/Makefile` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/net/caif/Makefile) | Ausente según inventario de directorio o consulta específica |
| `drivers/net/caif/caif_serial.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/net/caif/caif_serial.c) | Ausente según inventario de directorio o consulta específica |
| `drivers/net/caif/caif_virtio.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/net/caif/caif_virtio.c) | Ausente según inventario de directorio o consulta específica |
| `drivers/tty/tty_ldisc.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/tty/tty_ldisc.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/tty/tty_ldisc.c) |
| `include/uapi/linux/if_ether.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/if_ether.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/if_ether.h) |
| `include/uapi/linux/tty.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/tty.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/tty.h) |
| `include/uapi/linux/virtio_ids.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/virtio_ids.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/virtio_ids.h) |
| `net/caif/Kconfig` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/caif/Kconfig) | Ausente según inventario de directorio o consulta específica |
| `net/caif/Makefile` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/caif/Makefile) | Ausente según inventario de directorio o consulta específica |
| `net/caif/caif_usb.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/caif/caif_usb.c) | Ausente según inventario de directorio o consulta específica |

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->

# ATM: CLIP, LANE, MPOA y controladores retirados

> [Índice semántico](README.md) · [Manifiesto lote 036](lote-036.json) · [Cruce man-pages](man-pages-lote-036.md)

**Corte:** Linux 6.18.66 → 7.3.10. Inventarios completos de net/atm y drivers/atm; revisión de fronteras seleccionadas, no de cuerpos de todos los drivers. Cotejo estático focalizado; sin ejecución, certificación de compat ni validación de hardware.

## L036-J — Retirada CLIP/ATMARP

**Estado:** retirada-de-proveedor-confirmada-en-arbol.

Base CONFIG_ATM_CLIP y ATM_CLIP_NO_ICMP; clip_ioctl reconoce SIOCMKCLIP, ATMARPD_CTRL, ATMARP_MKIP/SETENTRY/ENCAP, comprueba CAP_NET_ADMIN; registra ioctl, notifiers y dispositivos, proc arp condicionado. Destino retira configuración, clip.c, carga automática clip y atmarp.h/atmclip.h. No equivale a desaparición de IP o ARP genérico. Pendiente migración, perfiles y prueba histórica.

Fuentes: `net/atm/Kconfig`, `net/atm/Makefile`, `net/atm/clip.c`, `net/atm/ioctl.c`, `include/uapi/linux/atmarp.h`, `include/uapi/linux/atmclip.h`.

## L036-K — Retirada LANE/LEC y MPOA

**Estado:** retirada-de-proveedor-confirmada-en-arbol.

Base CONFIG_ATM_LANE y ATM_MPOA (este depende de INET y LANE); lane_ioctl controla ATMLEC_CTRL/MCAST/DATA con CAP_NET_ADMIN, y atm_mpoa_ioctl ATMMPC_CTRL/DATA con CAP_NET_ADMIN. Registro de ioctl, notifiers y caches MPOA, proc lec/mpc condicionados. Destino quita opciones y objetos, lec.c/h/lec_arpc.h, mpc.c/h, mpoa_caches.c/h y mpoa_proc.c, autoload lec/mpoa y cabeceras atmlec.h/atmmpc.h. No confundir con bridge Ethernet genérico. Pendiente autoridad, caches, compat, herramientas y ensayos históricos.

Fuentes: `net/atm/Kconfig`, `net/atm/Makefile`, `net/atm/lec.c`, `net/atm/lec.h`, `net/atm/lec_arpc.h`, `net/atm/mpc.c`, `net/atm/mpc.h`, `net/atm/mpoa_caches.c`, `net/atm/mpoa_caches.h`, `net/atm/mpoa_proc.c`, `net/atm/ioctl.c`, `include/uapi/linux/atmlec.h`, `include/uapi/linux/atmmpc.h`.

## L036-L — Dummy y ATM sobre TCP retirados

**Estado:** retirada-de-proveedor-y-controles-confirmada.

Base CONFIG_ATM_DUMMY registra dispositivo dummy con open/close/send y READY; CONFIG_ATM_TCP registra dispositivos virtuales y controles SIOCSIFATMTCP, ATMTCP_CREATE/REMOVE bajo CAP_NET_ADMIN, protocolo de control open/close. Destino retira ambas opciones, objetos adummy.c/atmtcp.c, headers atm_tcp.h público e interno (ausencia interna corroborada por consulta 404). No equivale a retirada de TCP ni a prueba de que no existan alternativas de simulación. Pendiente pruebas de regresión, migración y autoridad.

Fuentes: `drivers/atm/Kconfig`, `drivers/atm/Makefile`, `drivers/atm/adummy.c`, `drivers/atm/atmtcp.c`, `include/linux/atm_tcp.h`, `include/uapi/linux/atm_tcp.h`.

## L036-M — Inventario de controladores ATM y supervivencia Solos

**Estado:** retirada-y-equivalencia-localizada-de-proveedor.

drivers/atm pasa de 30 entradas a 4 (26 retiradas). Kconfig/Makefile eliminan LANAI, ENI, NICSTAR, IDT77252, IA, FORE200E, HE, DUMMY/TCP y objetos PHY auxiliares; quedan Kconfig, Makefile, solos-pci.c y solos-attrlist.c; ATM_SOLOS permanece. Cabeceras públicas atm_eni.h, atm_he.h, atm_idt77105.h, atm_nicstar.h y atm_zatm.h desaparecen. Solos conserva open/close/send y PCI 10ee:0300, cambia inicializador de ID a PCI_DEVICE y asignación a kzalloc_obj, quita callbacks NULL de estructura ya recortada. No se acreditan cuerpos de otros drivers retirados, ni se afirma que Solos sea único proveedor ATM global: USB/ATM y externos quedan fuera. Pendiente hardware, firmware, perfiles, módulos y pruebas.

Fuentes: `drivers/atm/Kconfig`, `drivers/atm/Makefile`, `drivers/atm/solos-pci.c`, `drivers/atm/solos-attrlist.c`, `include/linux/atmdev.h`, `include/linux/slab.h`, `include/uapi/linux/atm_eni.h`, `include/uapi/linux/atm_he.h`, `include/uapi/linux/atm_idt77105.h`, `include/uapi/linux/atm_nicstar.h`, `include/uapi/linux/atm_zatm.h`.

## Fuentes fijadas

| Ruta | Base | Destino |
|---|---|---|
| `drivers/atm/Kconfig` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/atm/Kconfig) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/atm/Kconfig) |
| `drivers/atm/Makefile` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/atm/Makefile) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/atm/Makefile) |
| `drivers/atm/adummy.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/atm/adummy.c) | Ausente según inventario de directorio o consulta específica |
| `drivers/atm/atmtcp.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/atm/atmtcp.c) | Ausente según inventario de directorio o consulta específica |
| `drivers/atm/solos-attrlist.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/atm/solos-attrlist.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/atm/solos-attrlist.c) |
| `drivers/atm/solos-pci.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/atm/solos-pci.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/atm/solos-pci.c) |
| `include/linux/atm_tcp.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/atm_tcp.h) | Ausente según inventario de directorio o consulta específica |
| `include/linux/atmdev.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/atmdev.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/atmdev.h) |
| `include/linux/slab.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/slab.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/slab.h) |
| `include/uapi/linux/atm_eni.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/atm_eni.h) | Ausente según inventario de directorio o consulta específica |
| `include/uapi/linux/atm_he.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/atm_he.h) | Ausente según inventario de directorio o consulta específica |
| `include/uapi/linux/atm_idt77105.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/atm_idt77105.h) | Ausente según inventario de directorio o consulta específica |
| `include/uapi/linux/atm_nicstar.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/atm_nicstar.h) | Ausente según inventario de directorio o consulta específica |
| `include/uapi/linux/atm_tcp.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/atm_tcp.h) | Ausente según inventario de directorio o consulta específica |
| `include/uapi/linux/atm_zatm.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/atm_zatm.h) | Ausente según inventario de directorio o consulta específica |
| `include/uapi/linux/atmarp.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/atmarp.h) | Ausente según inventario de directorio o consulta específica |
| `include/uapi/linux/atmclip.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/atmclip.h) | Ausente según inventario de directorio o consulta específica |
| `include/uapi/linux/atmlec.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/atmlec.h) | Ausente según inventario de directorio o consulta específica |
| `include/uapi/linux/atmmpc.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/atmmpc.h) | Ausente según inventario de directorio o consulta específica |
| `net/atm/Kconfig` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/atm/Kconfig) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/atm/Kconfig) |
| `net/atm/Makefile` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/atm/Makefile) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/atm/Makefile) |
| `net/atm/clip.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/atm/clip.c) | Ausente según inventario de directorio o consulta específica |
| `net/atm/ioctl.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/atm/ioctl.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/atm/ioctl.c) |
| `net/atm/lec.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/atm/lec.c) | Ausente según inventario de directorio o consulta específica |
| `net/atm/lec.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/atm/lec.h) | Ausente según inventario de directorio o consulta específica |
| `net/atm/lec_arpc.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/atm/lec_arpc.h) | Ausente según inventario de directorio o consulta específica |
| `net/atm/mpc.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/atm/mpc.c) | Ausente según inventario de directorio o consulta específica |
| `net/atm/mpc.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/atm/mpc.h) | Ausente según inventario de directorio o consulta específica |
| `net/atm/mpoa_caches.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/atm/mpoa_caches.c) | Ausente según inventario de directorio o consulta específica |
| `net/atm/mpoa_caches.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/atm/mpoa_caches.h) | Ausente según inventario de directorio o consulta específica |
| `net/atm/mpoa_proc.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/atm/mpoa_proc.c) | Ausente según inventario de directorio o consulta específica |

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->

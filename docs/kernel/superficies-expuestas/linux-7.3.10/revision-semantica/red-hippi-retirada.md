# HIPPI: retirada de dispositivo, enlace y control; identificadores residuales

> [Índice semántico](README.md) · [Manifiesto lote 034](lote-034.json) · [Cruce man-pages](man-pages-lote-034.md)

**Corte:** Linux 6.18.66 → 7.3.10. No es una familia de socket; contratos de dispositivo/red, no equivalencia de códigos y proveedor. Cotejo estático focalizado; sin ejecución, certificación de compat ni validación de hardware.

## L034-P — Construcción y registro RoadRunner HIPPI

**Estado:** retirada-de-proveedor-confirmada-en-arbol.

Base CONFIG_HIPPI dependía de INET y PCI; CONFIG_ROADRUNNER componía rrunner.o. rr_driver se registra como PCI con tabla y probe/remove; al detectar dispositivo, probe asigna alloc_hippi_dev, configura netdev_ops y registra netdev; remove desregistra. Destino quita source drivers/net/hippi/Kconfig, entrada CONFIG_HIPPI y directorio completo (cuatro archivos base verificados). No atribuir retirada a AF propia, ni garantizar que hardware funcionaba en base o que otro proveedor externo no pueda existir. Pendiente perfiles, DMA, firmware y dispositivo real.

Fuentes: `drivers/net/hippi/Kconfig`, `drivers/net/hippi/Makefile`, `drivers/net/hippi/rrunner.c`, `drivers/net/hippi/rrunner.h`, `drivers/net/Kconfig`, `drivers/net/Makefile`, `net/802/hippi.c`.

## L034-Q — Capa HIPPI genérica y representación de enlace

**Estado:** retirada-de-proveedor-confirmada-en-arbol.

Base net/802/hippi.c exporta hippi_type_trans, hippi_mac_addr, hippi_neigh_setup_dev y alloc_hippi_dev; setup usa ARPHRD_HIPPI, longitud de header/dirección, MTU 65280 y límites, header_ops para tramas, trata dirección de destino no resuelta; vecino deshabilita multicast probes y unicast salvo IPv6. Destino quita CONFIG_HIPPI += hippi.o y elimina hippi.c y linux/hippidevice.h (404 específico). UAPI if_hippi.h conserva constantes y estructuras, ARPHRD_HIPPI=780 queda; no demuestra que interfaz pueda registrarse. No documentar nuevo formato de enlace ni afirmar que ARP IP genérico desaparece. Pendiente herramientas, consumidores, vecinos, hardware, headers exportados.

Fuentes: `net/802/hippi.c`, `net/802/Makefile`, `include/linux/hippidevice.h`, `include/uapi/linux/if_hippi.h`, `include/uapi/linux/if_arp.h`, `net/ipv4/arp.c`.

## L034-R — Ioctl privado de dispositivo HIPPI y despacho genérico

**Estado:** retirada-de-control-especifico-confirmada.

Base rr_netdev_ops dispone ndo_siocdevprivate. El proveedor distingue operaciones privadas de consulta/actualización de firmware con CAP_SYS_RAWIO y rechazo mientras firmware está activo; devuelve ID por copia a usuario en otro comando sin ese chequeo local explícito. No certificar autorización integral ni resultado material de firmware. El dispatcher net/socket.c y dev_ioctl.c conserva rango SIOCDEVPRIVATE y llamada a ndo_siocdevprivate; en destino, con dispositivo seleccionado, si no hay callback EOPNOTSUPP, si no presente ENODEV en esa ruta. Las operaciones del driver retirado no se preservan por el número privado del dispatcher compartido; otros drivers pueden usar los mismos números. Pendiente credenciales, copyout, compat, hardware/módulos y revisión humana.

Fuentes: `drivers/net/hippi/rrunner.c`, `drivers/net/hippi/rrunner.h`, `net/socket.c`, `net/core/dev_ioctl.c`.

## L034-S — Identificadores, UAPI y documentación frente a disponibilidad

**Estado:** diferencia-de-disponibilidad-confirmada-con-limites.

En destino se conservan AF/PF_APPLETALK=5 y AF/PF_CAIF=37, SOL_ATALK/SOL_CAIF, N_CAIF, VIRTIO_ID_CAIF, ARPHRD_HIPPI/CAIF/LOCALTLK y los tipos Ethernet seleccionados, junto con UAPI atalk.h e if_hippi.h. Se retiran las dos cabeceras UAPI CAIF y documentación networking/caif (tres archivos e índice padre sin caif/index). En __sock_create ya acreditado se puede intentar carga de familia; si pf sigue ausente tras checks anteriores EAFNOSUPPORT. No deducir mismo errno ante permiso/asignación, registro ajeno o módulo, ni extrapolar retiro HIPPI a familia de sockets. Los 48 blobs base de siete directorios retirados más tres rutas individuales (hippi.c y dos cabeceras internas) acreditan 51 retiradas seleccionadas, no 51 contratos ni porcentaje global. Pendiente libc/toolchain, módulos externos, versiones instaladas, revisión de manual y ejecución de matriz de disponibilidad.

Fuentes: `include/linux/socket.h`, `include/uapi/linux/atalk.h`, `include/uapi/linux/if_hippi.h`, `include/uapi/linux/if_arp.h`, `include/uapi/linux/if_ether.h`, `include/uapi/linux/tty.h`, `include/uapi/linux/virtio_ids.h`, `include/uapi/linux/caif/caif_socket.h`, `include/uapi/linux/caif/if_caif.h`, `Documentation/networking/caif/index.rst`, `Documentation/networking/caif/caif.rst`, `Documentation/networking/caif/linux_caif.rst`, `Documentation/networking/index.rst`, `net/socket.c`.

## Fuentes fijadas

| Ruta | Base | Destino |
|---|---|---|
| `Documentation/networking/caif/caif.rst` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/Documentation/networking/caif/caif.rst) | Ausente según inventario de directorio o consulta específica |
| `Documentation/networking/caif/index.rst` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/Documentation/networking/caif/index.rst) | Ausente según inventario de directorio o consulta específica |
| `Documentation/networking/caif/linux_caif.rst` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/Documentation/networking/caif/linux_caif.rst) | Ausente según inventario de directorio o consulta específica |
| `Documentation/networking/index.rst` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/Documentation/networking/index.rst) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/Documentation/networking/index.rst) |
| `drivers/net/Kconfig` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/net/Kconfig) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/net/Kconfig) |
| `drivers/net/Makefile` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/net/Makefile) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/net/Makefile) |
| `drivers/net/hippi/Kconfig` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/net/hippi/Kconfig) | Ausente según inventario de directorio o consulta específica |
| `drivers/net/hippi/Makefile` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/net/hippi/Makefile) | Ausente según inventario de directorio o consulta específica |
| `drivers/net/hippi/rrunner.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/net/hippi/rrunner.c) | Ausente según inventario de directorio o consulta específica |
| `drivers/net/hippi/rrunner.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/net/hippi/rrunner.h) | Ausente según inventario de directorio o consulta específica |
| `include/linux/hippidevice.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/hippidevice.h) | Ausente según inventario de directorio o consulta específica |
| `include/linux/socket.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/socket.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/socket.h) |
| `include/uapi/linux/atalk.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/atalk.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/atalk.h) |
| `include/uapi/linux/caif/caif_socket.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/caif/caif_socket.h) | Ausente según inventario de directorio o consulta específica |
| `include/uapi/linux/caif/if_caif.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/caif/if_caif.h) | Ausente según inventario de directorio o consulta específica |
| `include/uapi/linux/if_arp.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/if_arp.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/if_arp.h) |
| `include/uapi/linux/if_ether.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/if_ether.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/if_ether.h) |
| `include/uapi/linux/if_hippi.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/if_hippi.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/if_hippi.h) |
| `include/uapi/linux/tty.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/tty.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/tty.h) |
| `include/uapi/linux/virtio_ids.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/virtio_ids.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/virtio_ids.h) |
| `net/802/Makefile` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/802/Makefile) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/802/Makefile) |
| `net/802/hippi.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/802/hippi.c) | Ausente según inventario de directorio o consulta específica |
| `net/core/dev_ioctl.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/core/dev_ioctl.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/core/dev_ioctl.c) |
| `net/ipv4/arp.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/ipv4/arp.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/ipv4/arp.c) |
| `net/socket.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/socket.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/socket.c) |

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->

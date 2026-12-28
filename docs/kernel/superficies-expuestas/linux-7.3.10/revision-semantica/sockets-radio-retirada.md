# AX.25, ROSE y NET/ROM: retirada de proveedores

> [Índice semántico](README.md) · [Manifiesto lote 033](lote-033.json) · [Cruce man-pages](man-pages-lote-033.md)

**Corte:** Linux 6.18.66 → 7.3.10. Inventario de árboles y fuentes base seleccionadas; ausencia de las rutas en destino corroborada por padre y consulta específica. Cotejo estático focalizado; sin ejecución, certificación de compat ni validación de hardware.

## L033-N — Retirada de construcción del conjunto de radio

**Estado:** retirada-de-proveedores-confirmada-en-arbol.

En base net/Kconfig incluía net/ax25/Kconfig (menu HAMRADIO, AX25 y dependientes NETROM/ROSE, submenú drivers hamradio). Destino retira ese source; net/Makefile elimina las tres entradas CONFIG_AX25/NETROM/ROSE y drivers/net/Makefile quita CONFIG_HAMRADIO. Los listados de net y drivers/net de destino no contienen ax25, rose, netrom ni hamradio; cuatro consultas específicas 404, corroboradas por padres. Los inventarios previos contienen 20, 11, 10 y 13 entradas respectivamente: 54 rutas inventariadas, no 54 blobs acreditados en esta selección. El proveedor X25 y LAPB permanecen referenciados. No afirmar desaparición universal de todo radio/HDLC ni equivalencia con hardware externo. Pendiente comparación de configuraciones reales, otros consumidores y módulos de terceros.

Fuentes: `net/Kconfig`, `net/Makefile`, `net/ax25/Kconfig`, `net/ax25/Makefile`, `net/rose/Makefile`, `net/netrom/Makefile`, `drivers/net/Makefile`, `drivers/net/hamradio/Kconfig`, `drivers/net/hamradio/Makefile`.

## L033-O — AX.25: registro, bind y controles retirados

**Estado:** retirada-de-proveedor-confirmada-en-arbol.

Base ax25_init registra PF_AX25, alias, notifier y proc ax25, ax25_route y ax25_calls. ax25_create restringe init_net, protocolo de ocho bits y SOCK_DGRAM/SEQPACKET/RAW (este último CAP_NET_RAW). Bind considera política UID y CAP_NET_ADMIN; ioctl de UID/ruta/control tiene comprobaciones localizadas de capacidad, sysctl por interfaz net/ax25/<nombre>. Las fuentes de registro, rutas/UID y construcción faltan en destino; no se puede atribuir a los comandos UAPI remanentes un proveedor operativo. No se inventan rutas de reemplazo, errno de cada comando ni se valida funcionamiento base. Pendiente revisión humana de casos de HW, autoridad, compat, integración de aplicaciones y otros consumidores de AX25.

Fuentes: `net/ax25/af_ax25.c`, `net/ax25/ax25_dev.c`, `net/ax25/ax25_route.c`, `net/ax25/ax25_uid.c`, `net/ax25/sysctl_net_ax25.c`, `net/ax25/Makefile`, `include/uapi/linux/ax25.h`, `include/net/ax25.h`.

## L033-P — ROSE: socket y plano de administración retirados

**Estado:** retirada-de-proveedor-confirmada-en-arbol.

Base rose_create restringe init_net, SOCK_SEQPACKET y protocolo cero; rose_proto_init registra PF_ROSE, alias, notifier, proc rose/rose_neigh/rose_nodes/rose_routes y sysctl net/rose si perfil, y dispositivos de red ROSE. ioctl de rutas/control contiene comprobaciones CAP_NET_ADMIN. Destino omite directorio, Kconfig/Makefile y cabecera UAPI linux/rose.h; include/net/rose.h queda esencialmente en ROSE_ADDR_LEN. El nombre ROSE (X.25 PLP sobre AX.25) no es el proveedor AF_X25 aún presente. Pendiente programas que incluyen ese header, constantes libc históricas, rutas, dispositivos y pruebas de migración.

Fuentes: `net/rose/af_rose.c`, `net/rose/rose_dev.c`, `net/rose/rose_route.c`, `net/rose/sysctl_net_rose.c`, `net/rose/Makefile`, `include/uapi/linux/rose.h`, `include/net/rose.h`, `net/ax25/Kconfig`.

## L033-Q — NET/ROM: registro y control retirados

**Estado:** retirada-de-proveedor-confirmada-en-arbol.

Base nr_create exige init_net, SOCK_SEQPACKET y protocolo cero; nr_proto_init registra PF_NETROM, alias y notifier; proc nr/nr_neigh/nr_nodes y sysctl net/netrom, además de dispositivos NR. Controles de ruta incluyen CAP_NET_ADMIN; el proveedor se construía sobre AX25. Directorio y cabeceras internas/UAPI linux/netrom.h faltan en destino, además de entrada de construcción; no adjudicar a aplicaciones un reemplazo automático. Pendiente consumo de headers/libc, rutas y control, compat y ejecución base/destino.

Fuentes: `net/netrom/af_netrom.c`, `net/netrom/nr_route.c`, `net/netrom/nr_dev.c`, `net/netrom/sysctl_net_netrom.c`, `net/netrom/Makefile`, `include/net/netrom.h`, `include/uapi/linux/netrom.h`, `net/ax25/Kconfig`.

## Fuentes fijadas

| Ruta | Base | Destino |
|---|---|---|
| `drivers/net/Makefile` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/net/Makefile) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/net/Makefile) |
| `drivers/net/hamradio/Kconfig` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/net/hamradio/Kconfig) | Ausente según inventario de directorio o consulta específica |
| `drivers/net/hamradio/Makefile` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/net/hamradio/Makefile) | Ausente según inventario de directorio o consulta específica |
| `include/net/ax25.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/net/ax25.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/net/ax25.h) |
| `include/net/netrom.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/net/netrom.h) | Ausente según inventario de directorio o consulta específica |
| `include/net/rose.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/net/rose.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/net/rose.h) |
| `include/uapi/linux/ax25.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/ax25.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/ax25.h) |
| `include/uapi/linux/netrom.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/netrom.h) | Ausente según inventario de directorio o consulta específica |
| `include/uapi/linux/rose.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/rose.h) | Ausente según inventario de directorio o consulta específica |
| `net/Kconfig` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/Kconfig) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/Kconfig) |
| `net/Makefile` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/Makefile) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/Makefile) |
| `net/ax25/Kconfig` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/ax25/Kconfig) | Ausente según inventario de directorio o consulta específica |
| `net/ax25/Makefile` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/ax25/Makefile) | Ausente según inventario de directorio o consulta específica |
| `net/ax25/af_ax25.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/ax25/af_ax25.c) | Ausente según inventario de directorio o consulta específica |
| `net/ax25/ax25_dev.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/ax25/ax25_dev.c) | Ausente según inventario de directorio o consulta específica |
| `net/ax25/ax25_route.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/ax25/ax25_route.c) | Ausente según inventario de directorio o consulta específica |
| `net/ax25/ax25_uid.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/ax25/ax25_uid.c) | Ausente según inventario de directorio o consulta específica |
| `net/ax25/sysctl_net_ax25.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/ax25/sysctl_net_ax25.c) | Ausente según inventario de directorio o consulta específica |
| `net/netrom/Makefile` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/netrom/Makefile) | Ausente según inventario de directorio o consulta específica |
| `net/netrom/af_netrom.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/netrom/af_netrom.c) | Ausente según inventario de directorio o consulta específica |
| `net/netrom/nr_dev.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/netrom/nr_dev.c) | Ausente según inventario de directorio o consulta específica |
| `net/netrom/nr_route.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/netrom/nr_route.c) | Ausente según inventario de directorio o consulta específica |
| `net/netrom/sysctl_net_netrom.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/netrom/sysctl_net_netrom.c) | Ausente según inventario de directorio o consulta específica |
| `net/rose/Makefile` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/rose/Makefile) | Ausente según inventario de directorio o consulta específica |
| `net/rose/af_rose.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/rose/af_rose.c) | Ausente según inventario de directorio o consulta específica |
| `net/rose/rose_dev.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/rose/rose_dev.c) | Ausente según inventario de directorio o consulta específica |
| `net/rose/rose_route.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/rose/rose_route.c) | Ausente según inventario de directorio o consulta específica |
| `net/rose/sysctl_net_rose.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/rose/sysctl_net_rose.c) | Ausente según inventario de directorio o consulta específica |

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->

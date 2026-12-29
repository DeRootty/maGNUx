# Bonding: admisión, observación y LACP

> [Índice semántico](README.md) · [Manifiesto lote 041](lote-041.json) · [Cruce man-pages](man-pages-lote-041.md)

**Corte:** Linux 6.18.66 → 7.3.10. Cotejo estático focalizado; separar identidad UAPI, autoridad, observabilidad, implementación y pruebas. Sin ejecución ni certificación de compatibilidad; no duplicar acreditación de 019/020/039/040.

## L041-H — Admisión de puertos y diagnóstico de opciones

**Estado:** cambio-de-admision-y-diagnostico-confirmado.

bond_enslave añade ARPHRD_IEEE802154, ARPHRD_IEEE802154_MONITOR y ARPHRD_6LOWPAN a la exclusión preexistente de CAN, con -EPERM y extack ampliado. No extrapolar a todos los tipos no Ethernet. bond_changelink mantiene -EINVAL cuando ARP_VALIDATE no nulo coincide con MII monitoring, pero apunta extack a IFLA_BOND_ARP_VALIDATE en lugar de ARP_INTERVAL. if_bonding.h idéntico; no se acredita nuevo ioctl. El encabezado privado bonding_priv.h desaparece y referencias DRV_NAME pasan a KBUILD_MODNAME en proc y drvinfo; no afirmar cambio de nombre concreto sin build. Admisión, compat, diagnóstico y perfiles pendientes.

Fuentes: `drivers/net/bonding/bond_main.c`, `drivers/net/bonding/bond_netlink.c`, `drivers/net/bonding/bonding_priv.h`, `drivers/net/bonding/bond_procfs.c`, `include/uapi/linux/if_bonding.h`.

## L041-I — Dump Netlink, sysfs y proc: coherencia local de lectura

**Estado:** cambio-de-observacion-concurrente-confirmado.

bond_fill_info toma RCU, captura mode y miimon y usa READ_ONCE para parámetros; ACTIVE_SLAVE se emite si el modo capturado usa primary y el ifindex es no nulo; el helper anterior también consultaba modo, no un atributo nuevo. Calcula retardos con miimon capturado; target IPv4 se lee en local. bond_options escribe campos con WRITE_ONCE; vistas sysfs y proc adoptan lecturas únicas, algunas reutilizan el valor al formar etiqueta y número. CAP_NET_ADMIN sigue condicionando actor LACP en dump y vistas; comentario reconoce pequeña carrera al copiar actor_system. No garantiza snapshot conjunto ni permisos efectivos. Fallos de nla_put retornan -EMSGSIZE tras liberar RCU; ensayar cambio de modo, dump y lecturas simultáneas.

Fuentes: `drivers/net/bonding/bond_netlink.c`, `drivers/net/bonding/bond_options.c`, `drivers/net/bonding/bond_sysfs.c`, `drivers/net/bonding/bond_procfs.c`, `include/net/bonding.h`.

## L041-J — Selección de agregador 802.3ad y velocidades

**Estado:** cambio-de-implementacion-y-observacion-confirmado.

__get_link_speed y __get_agg_bandwidth incorporan SPEED_80000 y SPEED_1600000 (80.000 y 1.600.000 Mb/s); las entradas pasan a la codificación interna del actor y producto nports por velocidad. No son velocidades medidas ni se afirma soporte hardware o nuevo número ethtool; ethtool general ya 020. La consulta __bond_3ad_get_active_agg_info salta esclavos con ad_slave_info NULL antes de acceder al port; estado habilitado y churn se observan/escriben con READ_ONCE/WRITE_ONCE. Pendiente capacidad, desbordamiento de ancho agregado u32, concurrencia de selección, LACP estricto, hardware y ensayos.

Fuentes: `drivers/net/bonding/bond_3ad.c`, `drivers/net/bonding/bond_netlink.c`, `drivers/net/bonding/bond_procfs.c`, `drivers/net/bonding/bond_options.c`.

## Fuentes fijadas

| Ruta | Base | Destino |
|---|---|---|
| `drivers/net/bonding/bond_3ad.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/net/bonding/bond_3ad.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/net/bonding/bond_3ad.c) |
| `drivers/net/bonding/bond_main.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/net/bonding/bond_main.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/net/bonding/bond_main.c) |
| `drivers/net/bonding/bond_netlink.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/net/bonding/bond_netlink.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/net/bonding/bond_netlink.c) |
| `drivers/net/bonding/bond_options.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/net/bonding/bond_options.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/net/bonding/bond_options.c) |
| `drivers/net/bonding/bond_procfs.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/net/bonding/bond_procfs.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/net/bonding/bond_procfs.c) |
| `drivers/net/bonding/bond_sysfs.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/net/bonding/bond_sysfs.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/net/bonding/bond_sysfs.c) |
| `drivers/net/bonding/bonding_priv.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/net/bonding/bonding_priv.h) | Ausente según inventario |
| `include/net/bonding.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/net/bonding.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/net/bonding.h) |
| `include/uapi/linux/if_bonding.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/if_bonding.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/if_bonding.h) |

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->

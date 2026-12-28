# Túneles IPIP/GRE IPv4: control, cabeceras, estadísticas y Open vSwitch

> [Índice semántico](README.md) · [Manifiesto lote 038](lote-038.json) · [Cruce man-pages](man-pages-lote-038.md)

**Corte:** Linux 6.18.66 → 7.3.10. La ruta forward de IPIP ya fue documentada en 021; se usa como referencia, sin reapertura de mérito previo. Cotejo estático focalizado; sin ejecución, certificación de compat ni validación de hardware.

## L038-J — IPIP/GRE y control de túnel: disponibilidad y MTU

**Estado:** cambio-de-helper-interno-confirmado-estaticamente.

Kconfig conserva NET_IPIP, NET_IPGRE_DEMUX, NET_IPGRE, NET_FOU_IP_TUNNELS; UAPI if_tunnel.h idéntica (ioctl y parámetros), siguen registrándose tipos IPIP, gre/gretap/erspan. Base exportaba __ip_tunnel_change_mtu(dev,new_mtu,strict) con modo no estricto que recortaba límite; wrapper ip_tunnel_change_mtu era estricto. Destino elimina export y prototipo internos, mantiene función pública de driver estricta EINVAL fuera de ETH_MIN_MTU/max_mtu calculado según cabeceras; GRETAP fallback OVS que lo llamaba con strict=false desaparece (M). No atribuir cambio de rango de usuarios de wrapper ni eliminación del ioctl por borrar helper. Pendiente offload, MTU extremo, compat y herramienta.

Fuentes: `net/ipv4/Kconfig`, `net/ipv4/Makefile`, `net/ipv4/ipip.c`, `net/ipv4/ip_gre.c`, `net/ipv4/ip_tunnel.c`, `include/net/ip_tunnels.h`, `include/uapi/linux/if_tunnel.h`, `include/uapi/linux/if_link.h`.

## L038-K — IPIP y GRE: contadores ICMP y ruta de envío

**Estado:** cambio-de-acceso-concurrente-confirmado-estaticamente.

ipip_err e ipgre_err leen err_time y err_count con READ_ONCE y escriben mediante WRITE_ONCE; ip_tunnel_xmit toma copia local, decrementa con WRITE_ONCE si ventana IPTUNNEL_ERR_TIMEO válida y notifica dst_link_failure, o pone cero. Esto no es una operación atómica de incremento/decremento ni prueba una carrera resuelta globalmente. ip_tunnel_core.c añade net_cookie al mensaje crítico de bucle, conserva incremento de tx_errors. Ndo_fill_forward_path nuevo en IPIP (DEV_PATH_TUN, rechazo de collect_md, tráfico no IPv4 y TOS heredado) ya documentado L021, no nuevo mérito. Pendiente ICMP, pérdida de contadores, PMTU, logs, namespaces y flujo offload.

Fuentes: `net/ipv4/ipip.c`, `net/ipv4/ip_gre.c`, `net/ipv4/ip_tunnel.c`, `net/ipv4/ip_tunnel_core.c`, `include/linux/netdevice.h`, `include/net/ip_tunnels.h`.

## L038-L — Demultiplexación GRE, cabecera y estadísticas de recepción

**Estado:** cambio-de-observabilidad-y-representacion-confirmado-estaticamente.

gre_demux ahora separa ausencia de proto/handler (rx_nohandler) de descartes de versión/longitud (rx_dropped); ambos liberan skb y retornan NET_RX_DROP. En ip_gre recepción añade rx_dropped en ruta drop, incluida salida ICMP_PORT_UNREACH; ipgre_header inicializa a cero needed bytes después de skb_push antes de formar cabecera. La diferencia es contabilidad e inicialización, no nueva numeración de protocolo. No inferir correspondencia uno-a-uno con estadísticas de interfaz observadas ni protección integral. Pendiente paquetes erróneos, nohandler, GRE/ERSPAN, checksum, longitud y pruebas.

Fuentes: `net/ipv4/gre_demux.c`, `net/ipv4/ip_gre.c`, `include/net/gre.h`, `include/uapi/linux/if_tunnel.h`, `include/linux/netdevice.h`.

## L038-M — Open vSwitch: retirada de proveedor GRE heredado

**Estado:** retirada-de-proveedor-y-migracion-confirmadas-estaticamente.

gretap_fb_dev_create desaparece de ip_gre.c y gre.h, vport-gre.c desaparece del directorio OVS (404 destino y listado completo); Kconfig y Makefile ya no ofrecen módulo GRE heredado. UAPI conserva número OVS_VPORT_TYPE_GRE pero lo documenta legacy no soportado: crear previamente dispositivo RTM_NEWLINK gre/gretap y añadir como OVS_VPORT_TYPE_NETDEV. vport.c elimina request_module(vport-type-*) y retorna EAFNOSUPPORT sin ops; vport-netdev ahora valida NETREG_REGISTERED bajo RTNL y retira helper de destrucción del túnel generado. Esto es pérdida de camino de creación legado, no eliminación del protocolo GRE ni de los tipos rtnetlink. Otros dos vports legacy ausentes por inventario (Geneve/VXLAN) quedan como candidatos; no acreditar sus cuerpos ni redo Geneve 019. Pendiente consumidores OVS, migración de configuración, errores netlink, autoridad, eliminación y ensayos.

Fuentes: `net/ipv4/ip_gre.c`, `include/net/gre.h`, `net/ipv4/ip_tunnel.c`, `net/openvswitch/vport-gre.c`, `net/openvswitch/Kconfig`, `net/openvswitch/Makefile`, `net/openvswitch/vport.c`, `net/openvswitch/vport-netdev.c`, `include/uapi/linux/openvswitch.h`.

## Fuentes fijadas

| Ruta | Base | Destino |
|---|---|---|
| `include/linux/netdevice.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/netdevice.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/netdevice.h) |
| `include/net/gre.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/net/gre.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/net/gre.h) |
| `include/net/ip_tunnels.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/net/ip_tunnels.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/net/ip_tunnels.h) |
| `include/uapi/linux/if_link.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/if_link.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/if_link.h) |
| `include/uapi/linux/if_tunnel.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/if_tunnel.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/if_tunnel.h) |
| `include/uapi/linux/openvswitch.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/openvswitch.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/openvswitch.h) |
| `net/ipv4/Kconfig` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/ipv4/Kconfig) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/ipv4/Kconfig) |
| `net/ipv4/Makefile` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/ipv4/Makefile) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/ipv4/Makefile) |
| `net/ipv4/gre_demux.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/ipv4/gre_demux.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/ipv4/gre_demux.c) |
| `net/ipv4/ip_gre.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/ipv4/ip_gre.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/ipv4/ip_gre.c) |
| `net/ipv4/ip_tunnel.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/ipv4/ip_tunnel.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/ipv4/ip_tunnel.c) |
| `net/ipv4/ip_tunnel_core.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/ipv4/ip_tunnel_core.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/ipv4/ip_tunnel_core.c) |
| `net/ipv4/ipip.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/ipv4/ipip.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/ipv4/ipip.c) |
| `net/openvswitch/Kconfig` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/openvswitch/Kconfig) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/openvswitch/Kconfig) |
| `net/openvswitch/Makefile` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/openvswitch/Makefile) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/openvswitch/Makefile) |
| `net/openvswitch/vport-gre.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/openvswitch/vport-gre.c) | Ausente según inventario de directorio o consulta específica |
| `net/openvswitch/vport-netdev.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/openvswitch/vport-netdev.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/openvswitch/vport-netdev.c) |
| `net/openvswitch/vport.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/openvswitch/vport.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/openvswitch/vport.c) |

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->

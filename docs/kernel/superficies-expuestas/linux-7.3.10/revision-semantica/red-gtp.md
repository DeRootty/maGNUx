# GTP: control de enlace, contexto PDP, sockets y Echo

> [Índice semántico](README.md) · [Manifiesto lote 039](lote-039.json) · [Cruce man-pages](man-pages-lote-039.md)

**Corte:** Linux 6.18.66 → 7.3.10. Proveedor GTP v0/v1-U; no certificación de protocolo móvil, entorno radio ni aplicaciones externas. Cotejo estático focalizado; sin ejecución, certificación de compat ni validación de hardware.

## L039-K — Creación de GTP y propiedad de sockets

**Estado:** equivalencia-localizada-con-adaptacion-de-proveedor.

IFLA_GTP_* y CONFIG_GTP conservados; hashsize por defecto 1024 si falta/cero, role GGSN por defecto y >SGSN EINVAL, LOCAL6 sin IPv6 compilado EAFNOSUPPORT. CREATE_SOCKETS crea sockets propios, error de segundo libera primero; alternativa FD0/FD1 requiere al menos atributo, fd válido UDP datagram IPv4/IPv6, IPv6-only obligatorio, sk_user_data ocupado EBUSY, familias de sockets distintas EINVAL con limpieza. Setup y release reciben struct sock directamente en ambos caminos; sockets prestados conservan sock_hold/desactivación separada frente a propiedad kernel. Dos arrays hash pasan kmalloc_objs con flags; registro y rollback sincronizado conservados. Pendiente fd heredados, autoridad, namespace cruzado, memoria, vida y ejecución.

Fuentes: `drivers/net/gtp.c`, `drivers/net/Kconfig`, `drivers/net/Makefile`, `include/uapi/linux/if_link.h`, `include/uapi/linux/udp.h`, `include/net/gtp.h`, `include/net/udp_tunnel.h`, `net/ipv4/udp_tunnel_core.c`, `include/linux/slab.h`.

## L039-L — Control Generic Netlink y contexto PDP

**Estado:** equivalencia-estatica-localizada-con-adaptacion-de-asignacion.

UAPI gtp.h idéntica; GTP_CMD_NEWPDP/DELPDP/GETPDP (do/dump)/ECHOREQ conservan GENL_ADMIN_PERM, no GENL_UNS_ADMIN_PERM de WireGuard/OVS. NEWPDP exige VERSION/LINK, v0 TID/FLOW y v1 I_TEI/O_TEI, otros EINVAL; busca dispositivo por ifindex en net de socket o NET_NS_FD, ausencia GTP/sock ENODEV bajo RTNL. PDP exige peer del tipo de socket y MS de familia solicitada, rechaza EINVAL/EAFNOSUPPORT según condición; EXCL en encontrado EEXIST, REPLACE EOPNOTSUPP, posible actualización existente sin flags. Reserva de contexto GFP_ATOMIC cambia a kmalloc_obj, sock_hold y limpieza; mutex gtp_pdp_lock, alta exitosa notifica NEWPDP, GET/DEL y dump conservados. No deducir transacción, permisos efectivos trans-netns ni éxito radio. Pendiente copyout/dump, namespaces, referencias, memoria y protocolo.

Fuentes: `drivers/net/gtp.c`, `include/uapi/linux/gtp.h`, `include/net/gtp.h`, `include/net/genetlink.h`, `net/netlink/genetlink.c`, `include/linux/slab.h`, `Documentation/networking/gtp.rst`.

## L039-M — Echo IPv4, lookup IPv6 y entrega de datagramas

**Estado:** cambio-de-representacion-y-adaptacion-confirmado-estaticamente.

gtp0_send_echo_resp_ip y gtp1u_send_echo_resp tras resolver ruta hacia emisor asignan skb->dev=NULL antes de udp_tunnel_xmit_skb; base no lo hacía. Cambio de asociación de skb a entrada en camino de respuesta, no nuevo mensaje/puerto o semántica general de toda trama GTP. Ruta IPv6 cambia ipv6_stub->ipv6_dst_lookup_flow a ip6_dst_lookup_flow y conserva traducción de error ENETUNREACH. gtp_encap_recv conserva selección UDP_ENCAP_GTP0/1U y retorno al socket si falta contexto u operación no consumida; no garantizar entrega a la aplicación. Documentación gtp.rst y cabeceras GTP idénticas, sin prueba de interoperabilidad. Pendiente Echo, ruta, namespaces, estado de skb, registros, encap_destroy y pruebas con proveedor.

Fuentes: `drivers/net/gtp.c`, `include/net/gtp.h`, `include/uapi/linux/gtp.h`, `include/net/ipv6.h`, `include/net/udp_tunnel.h`, `net/ipv4/udp_tunnel_core.c`, `include/linux/skbuff.h`, `Documentation/networking/gtp.rst`.

## Fuentes fijadas

| Ruta | Base | Destino |
|---|---|---|
| `Documentation/networking/gtp.rst` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/Documentation/networking/gtp.rst) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/Documentation/networking/gtp.rst) |
| `drivers/net/Kconfig` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/net/Kconfig) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/net/Kconfig) |
| `drivers/net/Makefile` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/net/Makefile) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/net/Makefile) |
| `drivers/net/gtp.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/net/gtp.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/net/gtp.c) |
| `include/linux/skbuff.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/skbuff.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/skbuff.h) |
| `include/linux/slab.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/slab.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/slab.h) |
| `include/net/genetlink.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/net/genetlink.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/net/genetlink.h) |
| `include/net/gtp.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/net/gtp.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/net/gtp.h) |
| `include/net/ipv6.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/net/ipv6.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/net/ipv6.h) |
| `include/net/udp_tunnel.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/net/udp_tunnel.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/net/udp_tunnel.h) |
| `include/uapi/linux/gtp.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/gtp.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/gtp.h) |
| `include/uapi/linux/if_link.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/if_link.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/if_link.h) |
| `include/uapi/linux/udp.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/udp.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/udp.h) |
| `net/ipv4/udp_tunnel_core.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/ipv4/udp_tunnel_core.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/ipv4/udp_tunnel_core.c) |
| `net/netlink/genetlink.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/netlink/genetlink.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/netlink/genetlink.c) |

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->

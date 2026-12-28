# L2TP: construcción, UDP, netlink, IP y observación

> [Índice semántico](README.md) · [Manifiesto lote 035](lote-035.json) · [Cruce man-pages](man-pages-lote-035.md)

**Corte:** Linux 6.18.66 → 7.3.10. Inventario completo de net/l2tp; selección de auxiliares UDP/genetlink y documentación. L2TP/IP usa AF_INET/AF_INET6 y protocolo IP, no se presume nueva familia AF. Cotejo estático focalizado; sin ejecución, certificación de compat, autoridad efectiva ni hardware.

## L035-I — Configuración de L2TP y encapsulación UDP

**Estado:** cambio-de-disponibilidad-y-adaptacion-localizada.

Se elimina depends on (IPV6 || IPV6=n) de L2TP, pero permanecen INET y select NET_UDP_TUNNEL, así como condiciones L2TP_V3/L2TP_IP/L2TP_ETH; cambia el conjunto de configuraciones candidatas (en particular IPV6=m frente a L2TP=y) sin garantizar compilación o ejecución. En l2tp_xmit se conserva el descarte udp_len > U16_MAX y NET_XMIT_DROP; udp_set_len_short sigue asignando htons(len) y añade aviso DEBUG_NET sobre límite GRO_LEGACY_MAX_SIZE; no adopta longitud cero de udp_set_len ni habilita jumbogramas por ese cambio. setup_udp_tunnel_sock recibe sock->sk en vez de struct socket: cuerpo seleccionado antes extraía el mismo sk, mantiene callbacks, csum y criterios GRO. Cambios de asignación tipada conservan flags en puntos revisados. Pendiente matriz Kconfig/linkage, UDP v4/v6, GRO, límites, referencias, checksums y ejecución.

Fuentes: `net/l2tp/Kconfig`, `net/l2tp/Makefile`, `net/l2tp/l2tp_core.c`, `include/linux/udp.h`, `include/net/udp_tunnel.h`, `net/ipv4/udp_tunnel_core.c`, `include/linux/slab.h`.

## L035-J — Multicast de eventos L2TP por namespace

**Estado:** cambio-semantico-confirmado-en-codigo.

l2tp_tunnel_notify y l2tp_session_notify sustituyen genlmsg_multicast_allns por genlmsg_multicast_netns con tunnel->l2tp_net o session->tunnel->l2tp_net y GFP_KERNEL. El alcance directo de emisión deja de ser todos los namespaces y pasa al namespace del túnel; genlmsg_multicast_netns está documentado como emisión a netns específico. Se mantiene grupo 0 y tratamiento ESRCH como éxito sin oyentes; crear/modificar/borrar disparan las notificaciones seleccionadas, no inferir que recepción de evento garantiza commit o que todos los errores de notificación se propagan a la orden. Familia netnsok, operaciones tunnel/session con GENL_UNS_ADMIN_PERM salvo NOOP; no certificar acceso efectivo ni observación por intermediarios. Pendiente aislamiento y escucha inter-netns, reglas multicast, orden/confirmación de eventos, autorización y pruebas.

Fuentes: `net/l2tp/l2tp_netlink.c`, `net/l2tp/l2tp_core.c`, `net/l2tp/l2tp_core.h`, `include/net/genetlink.h`, `include/uapi/linux/l2tp.h`.

## L035-K — Política de tamaños de direcciones IPv6 en Generic Netlink

**Estado:** cambio-semantico-confirmado-en-codigo.

L2TP_ATTR_IP6_SADDR y DADDR pasan de NLA_BINARY con len sizeof(in6_addr) (máximo) a NLA_POLICY_EXACT_LEN (rango mínimo y máximo de 16 bytes). lib/nlattr.c idéntico: caso binario anterior comprueba máximo si len; range valida longitud y retorna ERANGE con extack de tamaño binario fuera de rango. El parseo de direcciones en túnel usa ambos atributos IPv6 mediante nla_data cuando CONFIG_IPV6; si no, prueba par IPv4 o EINVAL. Números UAPI l2tp.h son idénticos; no confundir cambio de política con atributo nuevo ni asumir mismo errno si mensaje previamente rechazado o mediado. Pendiente casos cortos, largos, 16 exactos, pares incompletos, controles no estrictos, FD suministrado, perfiles y ejecución.

Fuentes: `net/l2tp/l2tp_netlink.c`, `net/l2tp/l2tp_core.c`, `include/net/netlink.h`, `lib/nlattr.c`, `include/uapi/linux/l2tp.h`.

## L035-L — L2TP/IP v4/v6 y revalidación flowlabel

**Estado:** cambio-semantico-localizado.

Bind/connect de IPv4 e IPv6 pasan a sockaddr_unsized, incluido kernel_bind/kernel_connect del core; mantienen estructuras sockaddr_l2tpip/6 y longitudes locales seleccionadas. En l2tp_ip6_sendmsg puede adquirirse flowlabel desde dirección con SNDFLOW; tras ip6_datagram_send_ctl, destino libera referencia si su label no coincide con fl6.flowlabel enmascarado y la pone NULL; si el valor efectivo no es cero y no hay referencia, realiza lookup y retorna EINVAL si falla. Base no descartaba referencia previa divergente antes de la mezcla de opciones. No asumir efecto de todos los cmsg, rutas, autorización o que cada paquete salga. Pendiente orden de cmsg, referencias/errores, opciones IPv6, filtro de origen, compat y ejecución.

Fuentes: `net/l2tp/l2tp_ip.c`, `net/l2tp/l2tp_ip6.c`, `net/l2tp/l2tp_core.c`, `include/uapi/linux/l2tp.h`, `include/linux/net.h`.

## L035-M — Debugfs de estadísticas y nombre del pseudowire Ethernet

**Estado:** cambio-de-representacion-y-adaptacion-localizada.

l2tp_debugfs cambia la primera etiqueta rx por tx, conservando orden y lecturas de stats.tx_* y stats.rx_*: corrige representación textual de contadores, no los redefine. En l2tp_eth la copia de nombre de IFNAMSIZ pasa de strscpy explícito a strscpy inferido por array; nombre enum por defecto pasa de strcpy a strscpy. El código conserva elección NET_NAME_USER/NET_NAME_ENUM; confirmar los límites del macro y rechazos del registro con pruebas; no afirmar nueva nomenclatura, ABI estable de debugfs ni exactitud de estadísticas hardware. Pendiente consumidores, concurrencia, netdev, autorización y casos nombres largos/borde.

Fuentes: `net/l2tp/l2tp_debugfs.c`, `net/l2tp/l2tp_eth.c`, `include/linux/string.h`, `net/l2tp/l2tp_core.h`, `Documentation/networking/l2tp.rst`.

## Fuentes fijadas

| Ruta | Base | Destino |
|---|---|---|
| `Documentation/networking/l2tp.rst` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/Documentation/networking/l2tp.rst) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/Documentation/networking/l2tp.rst) |
| `include/linux/net.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/net.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/net.h) |
| `include/linux/slab.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/slab.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/slab.h) |
| `include/linux/string.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/string.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/string.h) |
| `include/linux/udp.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/udp.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/udp.h) |
| `include/net/genetlink.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/net/genetlink.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/net/genetlink.h) |
| `include/net/netlink.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/net/netlink.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/net/netlink.h) |
| `include/net/udp_tunnel.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/net/udp_tunnel.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/net/udp_tunnel.h) |
| `include/uapi/linux/l2tp.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/l2tp.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/l2tp.h) |
| `lib/nlattr.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/lib/nlattr.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/lib/nlattr.c) |
| `net/ipv4/udp_tunnel_core.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/ipv4/udp_tunnel_core.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/ipv4/udp_tunnel_core.c) |
| `net/l2tp/Kconfig` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/l2tp/Kconfig) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/l2tp/Kconfig) |
| `net/l2tp/Makefile` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/l2tp/Makefile) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/l2tp/Makefile) |
| `net/l2tp/l2tp_core.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/l2tp/l2tp_core.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/l2tp/l2tp_core.c) |
| `net/l2tp/l2tp_core.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/l2tp/l2tp_core.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/l2tp/l2tp_core.h) |
| `net/l2tp/l2tp_debugfs.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/l2tp/l2tp_debugfs.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/l2tp/l2tp_debugfs.c) |
| `net/l2tp/l2tp_eth.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/l2tp/l2tp_eth.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/l2tp/l2tp_eth.c) |
| `net/l2tp/l2tp_ip.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/l2tp/l2tp_ip.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/l2tp/l2tp_ip.c) |
| `net/l2tp/l2tp_ip6.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/l2tp/l2tp_ip6.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/l2tp/l2tp_ip6.c) |
| `net/l2tp/l2tp_netlink.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/l2tp/l2tp_netlink.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/l2tp/l2tp_netlink.c) |

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->

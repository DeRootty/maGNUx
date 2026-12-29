# VXLAN: sockets, vecinos y encapsulación

> [Índice semántico](README.md) · [Manifiesto lote 039](lote-039.json) · [Cruce man-pages](man-pages-lote-039.md)

**Corte:** Linux 6.18.66 → 7.3.10. Inventario de seis archivos del proveedor VXLAN y cabeceras directas; NHA_DST_PORT ya L019-L, no se recontabiliza. Cotejo estático focalizado; sin ejecución, certificación de compat ni validación de hardware.

## L039-A — Disponibilidad, identificación de socket y liberación RCU

**Estado:** cambio-de-vida-de-recurso-confirmado-estaticamente.

Se conservan CONFIG_VXLAN, Makefile, kind vxlan y selección por familia, puerto UDP, flags de recepción e interfaz vinculada. vxlan_sock cambia struct socket *sock por struct sock *sk y añade rcu_head; vxlan_create_sock devuelve sock->sk tras udp_allow_gso. La preparación de la retirada quita de hlist y notifica el puerto; vxlan_sock_release anula los punteros RCU de dispositivo, elimina VNI/dev de socket, deja de llamar synchronize_net allí y tras último refcount ejecuta udp_tunnel_sock_release(sk) y kfree_rcu en vez de kfree inmediato. Compare helpers de 035/038 sin duplicar mérito. No equivale a desaparición del recurso de forma sincrónica ni garantiza seguridad de todas las carreras. Pendiente reader, socket compartido, multicast, desmontaje y namespace.

Fuentes: `drivers/net/Kconfig`, `drivers/net/Makefile`, `drivers/net/vxlan/Makefile`, `drivers/net/vxlan/vxlan_core.c`, `include/net/vxlan.h`, `include/net/udp_tunnel.h`, `net/ipv4/udp_tunnel_core.c`.

## L039-B — Vecindad IPv6 y grupos multicast

**Estado:** cambio-de-admision-localizado.

En proxy de vecino IPv6, base obtenía __in6_dev_get(dev) y salía si faltaba, destino comprueba ipv6_mod_enabled; neigh_lookup usa &nd_tbl directamente. En route short circuit IPv6 cambia prueba ipv6_stub->nd_tbl a ipv6_mod_enabled, conservando pskb_network_may_pull y L3MISS. Multicast join/drop usa ipv6_sock_mc_join/drop en vez de stub y struct sock directo, bajo lock_sock, IPv4 mantiene ip_mc_join/leave. Diferencia de condición local (estado global IPv6 frente a estado del dispositivo) y llamadas; pendiente dispositivos sin inet6_dev, inicialización, callbacks, multicast/VRF, L3MISS y errores.

Fuentes: `drivers/net/vxlan/vxlan_core.c`, `drivers/net/vxlan/vxlan_multicast.c`, `drivers/net/vxlan/vxlan_private.h`, `include/net/ipv6.h`, `include/net/ndisc.h`, `include/net/vxlan.h`.

## L039-C — Encapsulación doble y GSO parcial

**Estado:** cambio-de-capacidad-y-representacion-confirmado-estaticamente.

vxlan_build_skb llama udp_tunnel_handle_partial antes de iptunnel_handle_offloads: reconoce SKB_GSO_PARTIAL y quita tipos de encapsulación/partial correspondientes; udp_tunnel_set_inner_protocol no sobrescribe inner protocol en encapsulación doble. En setup añade UDP_TUNNEL_PARTIAL_FEATURES y NETIF_F_GSO_PARTIAL a hw_features, hw_enc_features, gso_partial_features, mangleid_features y tso_max_size GSO_MAX_SIZE; no activa por defecto las features parciales en dev->features. Diferenciar posibilidad de negociación de offload del éxito real y de máxima longitud de datagrama externo. Pendiente túneles anidados, software/HW, ethtool, checksum, MTU, GSO/GRO y rendimiento.

Fuentes: `drivers/net/vxlan/vxlan_core.c`, `include/net/udp_tunnel.h`, `include/linux/netdevice.h`, `include/net/vxlan.h`, `net/ipv4/udp_tunnel_core.c`, `net/ipv6/ip6_udp_tunnel.c`.

## L039-D — FDB: selección de nexthop y alcance de NHA_DST_PORT

**Estado:** referencia-previa-y-adaptacion-de-asignacion.

El contrato NHA_DST_PORT fue acreditado L019-L (be16 mínimo 1, FDB + gateway, copia de remote_port y fallback puerto por defecto): no se reabre ni contabiliza como nuevo cambio. Las reservas vxlan_rdst y vxlan_fdb pasan kmalloc_obj GFP_ATOMIC, conservan ENOMEM y inicialización de clave. Se incorpora evidencia de cobertura del test test_vxlan_nh en R: contadores de grupo y filtro por puerto específico; identidad de funciones restantes no equivale a entrega ni compat de herramienta. Pendiente perfiles, FDB, aprendizaje, gestión de recursos y ensayo de selección.

Fuentes: `drivers/net/vxlan/vxlan_core.c`, `include/net/vxlan.h`, `include/net/nexthop.h`, `include/uapi/linux/nexthop.h`, `net/ipv4/nexthop.c`, `include/linux/slab.h`, `tools/testing/selftests/net/test_vxlan_nh.sh`.

## Fuentes fijadas

| Ruta | Base | Destino |
|---|---|---|
| `drivers/net/Kconfig` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/net/Kconfig) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/net/Kconfig) |
| `drivers/net/Makefile` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/net/Makefile) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/net/Makefile) |
| `drivers/net/vxlan/Makefile` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/net/vxlan/Makefile) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/net/vxlan/Makefile) |
| `drivers/net/vxlan/vxlan_core.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/net/vxlan/vxlan_core.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/net/vxlan/vxlan_core.c) |
| `drivers/net/vxlan/vxlan_multicast.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/net/vxlan/vxlan_multicast.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/net/vxlan/vxlan_multicast.c) |
| `drivers/net/vxlan/vxlan_private.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/net/vxlan/vxlan_private.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/net/vxlan/vxlan_private.h) |
| `include/linux/netdevice.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/netdevice.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/netdevice.h) |
| `include/linux/slab.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/slab.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/slab.h) |
| `include/net/ipv6.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/net/ipv6.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/net/ipv6.h) |
| `include/net/ndisc.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/net/ndisc.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/net/ndisc.h) |
| `include/net/nexthop.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/net/nexthop.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/net/nexthop.h) |
| `include/net/udp_tunnel.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/net/udp_tunnel.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/net/udp_tunnel.h) |
| `include/net/vxlan.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/net/vxlan.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/net/vxlan.h) |
| `include/uapi/linux/nexthop.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/nexthop.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/nexthop.h) |
| `net/ipv4/nexthop.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/ipv4/nexthop.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/ipv4/nexthop.c) |
| `net/ipv4/udp_tunnel_core.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/ipv4/udp_tunnel_core.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/ipv4/udp_tunnel_core.c) |
| `net/ipv6/ip6_udp_tunnel.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/ipv6/ip6_udp_tunnel.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/ipv6/ip6_udp_tunnel.c) |
| `tools/testing/selftests/net/test_vxlan_nh.sh` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/tools/testing/selftests/net/test_vxlan_nh.sh) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/tools/testing/selftests/net/test_vxlan_nh.sh) |

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->

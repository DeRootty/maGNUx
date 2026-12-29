# BareUDP: configuración, ciclo de vida y protocolo interior

> [Índice semántico](README.md) · [Manifiesto lote 039](lote-039.json) · [Cruce man-pages](man-pages-lote-039.md)

**Corte:** Linux 6.18.66 → 7.3.10. Control por rtnetlink y uso de metadatos de túnel; no nueva syscall ni ejecución de túneles. Cotejo estático focalizado; sin ejecución, certificación de compat ni validación de hardware.

## L039-G — Creación y admisión de configuración BareUDP

**Estado:** equivalencia-estatica-localizada-con-cambio-de-proteccion.

IFLA_BAREUDP_PORT/ETHERTYPE obligatorios (EINVAL), SRCPORT_MIN y MULTIPROTO_MODE opcionales; modo multi solo ETH_P_IP o ETH_P_MPLS_UC, demás EINVAL; duplicación de puerto en namespace del túnel EBUSY, register_netdevice antes de alta de lista, MTU por dev_set_mtu. Bareudp_net añade mutex; búsqueda y alta se protegen por separado, no se afirma atomicidad nueva de comprobar y reservar. kind bareudp y fill_info conservados. Distinguir namespace de enlace y dispositivo, autoridad RTNL y configuración de módulos; pendiente duplicación, atributos, rollback MTU y concurrencia.

Fuentes: `drivers/net/bareudp.c`, `drivers/net/Kconfig`, `drivers/net/Makefile`, `include/uapi/linux/if_link.h`, `net/core/rtnetlink.c`, `Documentation/networking/bareudp.rst`.

## L039-H — Baja de interfaz y salida de namespace

**Estado:** cambio-de-sincronizacion-y-vida-confirmado-estaticamente.

Se añade __bareudp_dellink(net,dev,head): list_del_init y unregister_netdevice_queue_net con red explícita. Dellink toma mutex de bareudp->net, comprueba lista no vacía, pasa dev_net(dev). Exit_rtnl toma mutex y recorre lista segura llamando helper con el net de salida; nuevo exit comprueba WARN_ON_ONCE si no vacía. Base list_del sin ese mutex y unregister_netdevice_queue; exit_rtnl llamaba dellink. No confundir red de ubicación del dispositivo y red propietaria del túnel; comprobación final es diagnóstico, no prueba de rollback o ausencia de fugas. Pendiente dispositivos trasladados, teardown simultáneo, referencias/lista, locks y pruebas.

Fuentes: `drivers/net/bareudp.c`, `net/core/rtnetlink.c`, `include/linux/netdevice.h`.

## L039-I — Transmisión: protocolo interior efectivo e indicación de error

**Estado:** cambio-de-representacion-confirmado-estaticamente.

Bareudp_proto_valid conserva admisión del EtherType configurado o IPv6/MPLS multicast según multi. Xmit exige metadata de túnel con IP_TUNNEL_INFO_TX; por falta EINVAL al camino de descarte; devuelve NETDEV_TX_OK tras liberar y cuenta tx_errors, además collisions para ELOOP o carrier para ENETUNREACH. En IPv4 cambia skb_set_inner_protocol(bareudp->ethertype) por skb->protocol; en IPv6 añade la asignación del protocolo real antes de udp_tunnel6_xmit_skb. Puede afectar clasificación/offload en multiprotocolo, no cambia valor configurado de ETHERTYPE en fill_info. Recibe y discrimina versión IP, MPLS y multicast, mantiene descarte de inválidos y metadata. Pendiente GSO, checksum, multi, ruta, MTU, counters y herramientas.

Fuentes: `drivers/net/bareudp.c`, `include/net/dst_metadata.h`, `include/net/ip_tunnels.h`, `include/net/udp_tunnel.h`, `include/uapi/linux/if_ether.h`, `include/linux/skbuff.h`, `Documentation/networking/bareudp.rst`, `tools/testing/selftests/net/bareudp.sh`.

## L039-J — Socket UDP, ruta y parada BareUDP

**Estado:** cambio-de-ciclo-de-referencia-confirmado-estaticamente.

Socket de encapsulación pasa a struct sock __rcu *sk; create devuelve sock->sk tras udp_allow_gso, setup y RCU publish. Stop toma rtnl_dereference, anula puntero y llama udp_tunnel_sock_release(sk) sin synchronize_net explícito en esta función; helper común limpia sk_user_data, shutdown y release. Transmisión y metadata IPv6 toman sk por RCU, ausencia ESHUTDOWN, ruta IPv6 recibe sk directamente. No inferir seguridad global de eliminación de barrera ni que error local llegue como errno de un send de usuario. Prueba bareudp.sh y documentación idénticas, sin ejecutarlas. Pendiente apertura fallida, carreras TX/stop, red de origen, IPv6 deshabilitado, refcounts, offload y ensayo.

Fuentes: `drivers/net/bareudp.c`, `include/net/udp_tunnel.h`, `net/ipv4/udp_tunnel_core.c`, `net/ipv6/ip6_udp_tunnel.c`, `include/net/ipv6.h`, `tools/testing/selftests/net/bareudp.sh`, `Documentation/networking/bareudp.rst`.

## Fuentes fijadas

| Ruta | Base | Destino |
|---|---|---|
| `Documentation/networking/bareudp.rst` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/Documentation/networking/bareudp.rst) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/Documentation/networking/bareudp.rst) |
| `drivers/net/Kconfig` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/net/Kconfig) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/net/Kconfig) |
| `drivers/net/Makefile` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/net/Makefile) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/net/Makefile) |
| `drivers/net/bareudp.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/net/bareudp.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/net/bareudp.c) |
| `include/linux/netdevice.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/netdevice.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/netdevice.h) |
| `include/linux/skbuff.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/skbuff.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/skbuff.h) |
| `include/net/dst_metadata.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/net/dst_metadata.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/net/dst_metadata.h) |
| `include/net/ip_tunnels.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/net/ip_tunnels.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/net/ip_tunnels.h) |
| `include/net/ipv6.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/net/ipv6.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/net/ipv6.h) |
| `include/net/udp_tunnel.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/net/udp_tunnel.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/net/udp_tunnel.h) |
| `include/uapi/linux/if_ether.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/if_ether.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/if_ether.h) |
| `include/uapi/linux/if_link.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/if_link.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/if_link.h) |
| `net/core/rtnetlink.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/core/rtnetlink.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/core/rtnetlink.c) |
| `net/ipv4/udp_tunnel_core.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/ipv4/udp_tunnel_core.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/ipv4/udp_tunnel_core.c) |
| `net/ipv6/ip6_udp_tunnel.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/ipv6/ip6_udp_tunnel.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/ipv6/ip6_udp_tunnel.c) |
| `tools/testing/selftests/net/bareudp.sh` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/tools/testing/selftests/net/bareudp.sh) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/tools/testing/selftests/net/bareudp.sh) |

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->

# FOU/GUE, transporte UDP y pruebas de túneles

> [Índice semántico](README.md) · [Manifiesto lote 038](lote-038.json) · [Cruce man-pages](man-pages-lote-038.md)

**Corte:** Linux 6.18.66 → 7.3.10. Cruce con las fuentes UDP y Netlink anteriormente acreditadas; solo deltas propios y límites de prueba. Cotejo estático focalizado; sin ejecución, certificación de compat ni validación de hardware.

## L038-Q — FOU/GUE: política de control y socket del túnel

**Estado:** adaptacion-interna-con-equivalencia-localizada.

fou.yaml idéntico; encabezado UAPI y fou_nl.c/h únicamente añaden comentario de regeneración. ADD/DEL conservan GENL_ADMIN_PERM (no GENL_UNS_ADMIN_PERM), GET no tiene dicho flag; no confundir con WireGuard. fou pasa de struct socket *sock a struct sock *sk; configuración, comparación, fill_info, release y error usan sk, setup helper adaptado al mismo contrato común del 035; release borra sk_user_data, shutdown y sock_release. reserva tipada de fou y estructuras NIC, no cambio por sí mismo de UAPI. Pendiente autoridad efectiva, lookup por netns, altas repetidas, fallos y ciclo de vida de socket y NIC.

Fuentes: `Documentation/netlink/specs/fou.yaml`, `include/uapi/linux/fou.h`, `net/ipv4/fou_core.c`, `net/ipv4/fou_nl.c`, `net/ipv4/fou_nl.h`, `net/ipv4/udp_tunnel_core.c`, `net/ipv4/udp_tunnel_nic.c`, `net/ipv6/ip6_udp_tunnel.c`, `include/net/udp_tunnel.h`, `include/linux/slab.h`, `net/netlink/genetlink.c`.

## L038-R — FOU/GUE: skb compartido y representación de longitud UDP

**Estado:** cambio-de-recepcion-y-representacion-confirmado-estaticamente.

fou_recv_pull incorpora skb_unclone GFP_ATOMIC (ENOMEM si falla, camino receptor descarta); GUE tras validar flags ejecuta unclone y recalcula puntero guehdr, descarta si falla. Así las modificaciones locales de cabecera se hacen tras separación de skb compartido, no garantía general de concurrencia. FOU y UDP túnel IPv4/IPv6 usan udp_set_len: htons(len) si menor que GRO_LEGACY_MAX_SIZE, cero en otro caso (representación interna GSO/BIG TCP; no afirmar datagrama gigante emitido). Se quita condición UDPLITE en recursión de error GUE IPv4/6, conserva rechazo UDP, no incorpora soporte UDPLITE por ello. ip6_offload limita cadena de extensiones en GRO para evitar agregación y cambia tratamiento jumbo/offload; no reabrir el cotejo UDP anterior ni afirmar identidad en hardware. Pendiente multicast, skb, fragmentos, memoria, GRO/GSO, checksum y paquetes grandes.

Fuentes: `net/ipv4/fou_core.c`, `net/ipv6/fou6.c`, `net/ipv4/udp_tunnel_core.c`, `net/ipv6/ip6_udp_tunnel.c`, `include/linux/udp.h`, `include/net/udp.h`, `net/ipv6/ip6_offload.c`, `include/net/ipv6.h`, `include/net/gro.h`.

## L038-S — Pruebas incorporadas y cribado de topología

**Estado:** incorporacion-de-pruebas-sin-ejecucion.

Se incorporan fou_mcast_encap.sh (FOU/GRETAP IPv4/IPv6 multicast, deshabilita early demux para alcanzar entrega multicast y comprueba ping) e ip6_tunnel.sh (dos netns y par veth, modos ipip6/ip6ip6 y ping de las dos familias). gre_gso, gre_ipv6_lladdr e ip6_gre_headroom permanecen idénticos; gre_multipath, gre_multipath_nh, gre_multipath_nh_res e ipip_lib retiran dirección IPv6 de h1_create, sin certificar cobertura equivalente. rt-link.yaml cribado con UAPI if_link y proveedores; no identificar disponibilidad por nombre de tipo en documentación. Se preserva prueba humana: perfiles, herramientas, namespace, multicast, PMTU, estadísticas, offload, OVS y errores. No se ejecutó ningún selftest ni se certificó que el runner incluya automáticamente nuevos scripts.

Fuentes: `tools/testing/selftests/net/fou_mcast_encap.sh`, `tools/testing/selftests/net/ip6_tunnel.sh`, `tools/testing/selftests/net/gre_gso.sh`, `tools/testing/selftests/net/gre_ipv6_lladdr.sh`, `tools/testing/selftests/net/ip6_gre_headroom.sh`, `tools/testing/selftests/net/forwarding/gre_multipath.sh`, `tools/testing/selftests/net/forwarding/gre_multipath_nh.sh`, `tools/testing/selftests/net/forwarding/gre_multipath_nh_res.sh`, `tools/testing/selftests/net/forwarding/ipip_lib.sh`, `tools/testing/selftests/net/forwarding/ip6gre_lib.sh`, `Documentation/netlink/specs/rt-link.yaml`, `include/uapi/linux/if_link.h`.

## Fuentes fijadas

| Ruta | Base | Destino |
|---|---|---|
| `Documentation/netlink/specs/fou.yaml` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/Documentation/netlink/specs/fou.yaml) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/Documentation/netlink/specs/fou.yaml) |
| `Documentation/netlink/specs/rt-link.yaml` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/Documentation/netlink/specs/rt-link.yaml) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/Documentation/netlink/specs/rt-link.yaml) |
| `include/linux/slab.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/slab.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/slab.h) |
| `include/linux/udp.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/udp.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/udp.h) |
| `include/net/gro.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/net/gro.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/net/gro.h) |
| `include/net/ipv6.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/net/ipv6.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/net/ipv6.h) |
| `include/net/udp.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/net/udp.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/net/udp.h) |
| `include/net/udp_tunnel.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/net/udp_tunnel.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/net/udp_tunnel.h) |
| `include/uapi/linux/fou.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/fou.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/fou.h) |
| `include/uapi/linux/if_link.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/if_link.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/if_link.h) |
| `net/ipv4/fou_core.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/ipv4/fou_core.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/ipv4/fou_core.c) |
| `net/ipv4/fou_nl.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/ipv4/fou_nl.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/ipv4/fou_nl.c) |
| `net/ipv4/fou_nl.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/ipv4/fou_nl.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/ipv4/fou_nl.h) |
| `net/ipv4/udp_tunnel_core.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/ipv4/udp_tunnel_core.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/ipv4/udp_tunnel_core.c) |
| `net/ipv4/udp_tunnel_nic.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/ipv4/udp_tunnel_nic.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/ipv4/udp_tunnel_nic.c) |
| `net/ipv6/fou6.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/ipv6/fou6.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/ipv6/fou6.c) |
| `net/ipv6/ip6_offload.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/ipv6/ip6_offload.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/ipv6/ip6_offload.c) |
| `net/ipv6/ip6_udp_tunnel.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/ipv6/ip6_udp_tunnel.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/ipv6/ip6_udp_tunnel.c) |
| `net/netlink/genetlink.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/netlink/genetlink.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/netlink/genetlink.c) |
| `tools/testing/selftests/net/forwarding/gre_multipath.sh` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/tools/testing/selftests/net/forwarding/gre_multipath.sh) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/tools/testing/selftests/net/forwarding/gre_multipath.sh) |
| `tools/testing/selftests/net/forwarding/gre_multipath_nh.sh` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/tools/testing/selftests/net/forwarding/gre_multipath_nh.sh) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/tools/testing/selftests/net/forwarding/gre_multipath_nh.sh) |
| `tools/testing/selftests/net/forwarding/gre_multipath_nh_res.sh` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/tools/testing/selftests/net/forwarding/gre_multipath_nh_res.sh) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/tools/testing/selftests/net/forwarding/gre_multipath_nh_res.sh) |
| `tools/testing/selftests/net/forwarding/ip6gre_lib.sh` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/tools/testing/selftests/net/forwarding/ip6gre_lib.sh) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/tools/testing/selftests/net/forwarding/ip6gre_lib.sh) |
| `tools/testing/selftests/net/forwarding/ipip_lib.sh` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/tools/testing/selftests/net/forwarding/ipip_lib.sh) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/tools/testing/selftests/net/forwarding/ipip_lib.sh) |
| `tools/testing/selftests/net/fou_mcast_encap.sh` | Ausente según inventario de directorio | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/tools/testing/selftests/net/fou_mcast_encap.sh) |
| `tools/testing/selftests/net/gre_gso.sh` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/tools/testing/selftests/net/gre_gso.sh) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/tools/testing/selftests/net/gre_gso.sh) |
| `tools/testing/selftests/net/gre_ipv6_lladdr.sh` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/tools/testing/selftests/net/gre_ipv6_lladdr.sh) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/tools/testing/selftests/net/gre_ipv6_lladdr.sh) |
| `tools/testing/selftests/net/ip6_gre_headroom.sh` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/tools/testing/selftests/net/ip6_gre_headroom.sh) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/tools/testing/selftests/net/ip6_gre_headroom.sh) |
| `tools/testing/selftests/net/ip6_tunnel.sh` | Ausente según inventario de directorio | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/tools/testing/selftests/net/ip6_tunnel.sh) |

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->

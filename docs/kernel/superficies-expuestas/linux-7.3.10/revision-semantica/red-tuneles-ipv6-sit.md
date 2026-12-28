# SIT, ip6tnl y GRE IPv6: parámetros, TLV, PMTU y cabeceras

> [Índice semántico](README.md) · [Manifiesto lote 038](lote-038.json) · [Cruce man-pages](man-pages-lote-038.md)

**Corte:** Linux 6.18.66 → 7.3.10. Incluye cambios focalizados de ip6_tunnel sin repetir el contrato flowtable ya documentado en 021. Cotejo estático focalizado; sin ejecución, certificación de compat ni validación de hardware.

## L038-N — SIT: PRL, 6rd, nombres y sincronización de error

**Estado:** adaptacion-y-equivalencia-localizada.

IPV6_SIT/IPV6_SIT_6RD y UAPI if_tunnel.h se conservan; callbacks PRL GET/ADD/DEL/CHG y 6rd siguen registrados. GET PRL rechaza fallback (EINVAL), copy_from_user EFAULT, limita cardinalidad según dirección, rama de reserva más amplia si capaz CAP_NET_ADMIN, retry GFP_ATOMIC, ENOMEM y copyout/put_user EFAULT. Reservas pasan a kzalloc_objs/obj, put de longitud permanece; cambios de PRL/6rd requieren ns_capable del net de túnel. Copias de nombre pasan a strscpy y err_count/time a READ_ONCE/WRITE_ONCE tanto ICMP como salida; no prueba de contador atómico. Pendiente compat, configuración 6rd, PRL, memoria, copyout y autoridad.

Fuentes: `net/ipv6/sit.c`, `net/ipv6/Kconfig`, `net/ipv6/Makefile`, `include/uapi/linux/if_tunnel.h`, `include/net/ip_tunnels.h`, `include/linux/slab.h`.

## L038-O — ip6tnl: límite de opciones y corrección de familia PMTU

**Estado:** cambio-de-validacion-y-despacho-confirmado-estaticamente.

ip6_tnl_parse_tlv_enc_lim incorpora máximo 8 iteraciones TLV por cabecera Destination Options; si supera el límite abandona ese bucle, sigue recorrido de extensiones y retorna 0 si no encuentra opción. Límite externo IP6_MAX_EXT_HDRS_CNT ya presente en base; no afirmar rechazo de todo paquete al noveno TLV. En ip4ip6_err, caso ICMP_FRAG_NEEDED usa dst4_mtu en vez de dst6_mtu sobre ruta de paquete IPv4 interior antes de skb_dst_update_pmtu_no_confirm. Cambia consulta de familia, no necesariamente MTU resultante en cada ruta. Iterador RCU común, err_count/time con accesos anotados; nuevo ndo_fill_forward_path para IPv6-in-IPv6 ya acreditado L021, no repetido. Pendiente opciones múltiples, fragmentación, ICMP, rutas y PMTU.

Fuentes: `net/ipv6/ip6_tunnel.c`, `include/net/ipv6.h`, `include/net/ip6_tunnel.h`, `include/net/ip_tunnels.h`, `include/net/ip.h`, `include/uapi/linux/if_tunnel.h`, `include/linux/netdevice.h`.

## L038-P — GRE IPv6: tamaño de cabecera y recepción

**Estado:** cambio-de-representacion-y-observabilidad-confirmado-estaticamente.

ip6gre_header calcula needed=t->hlen+sizeof(ipv6hdr), amplía headroom si hace falta; destino inicializa needed bytes a cero, fija payload_len=htons(t->hlen+len) y retorna ±needed (antes ±t->hlen), según dirección remota no nula o resolución pendiente. Ruta de fallo de ampliación ya retornaba -needed. ip6gre receive contabiliza rx_dropped antes de liberar, err_count/time pasa a READ_ONCE/WRITE_ONCE. Se conservan tipos ip6gre/ip6gretap/ip6erspan. Este cambio de longitud de callback interno puede repercutir en el ensamblado/observación de skb, no una nueva constante de ABI. Pendiente tráfico, headroom, resolución, longitudes límite, GSO, ERSPAN y medición.

Fuentes: `net/ipv6/ip6_gre.c`, `net/ipv6/ip6_tunnel.c`, `include/net/ip6_tunnel.h`, `include/net/gre.h`, `include/uapi/linux/if_tunnel.h`, `tools/testing/selftests/net/ip6_gre_headroom.sh`.

## Fuentes fijadas

| Ruta | Base | Destino |
|---|---|---|
| `include/linux/netdevice.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/netdevice.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/netdevice.h) |
| `include/linux/slab.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/slab.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/slab.h) |
| `include/net/gre.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/net/gre.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/net/gre.h) |
| `include/net/ip.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/net/ip.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/net/ip.h) |
| `include/net/ip6_tunnel.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/net/ip6_tunnel.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/net/ip6_tunnel.h) |
| `include/net/ip_tunnels.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/net/ip_tunnels.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/net/ip_tunnels.h) |
| `include/net/ipv6.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/net/ipv6.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/net/ipv6.h) |
| `include/uapi/linux/if_tunnel.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/if_tunnel.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/if_tunnel.h) |
| `net/ipv6/Kconfig` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/ipv6/Kconfig) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/ipv6/Kconfig) |
| `net/ipv6/Makefile` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/ipv6/Makefile) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/ipv6/Makefile) |
| `net/ipv6/ip6_gre.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/ipv6/ip6_gre.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/ipv6/ip6_gre.c) |
| `net/ipv6/ip6_tunnel.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/ipv6/ip6_tunnel.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/ipv6/ip6_tunnel.c) |
| `net/ipv6/sit.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/ipv6/sit.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/ipv6/sit.c) |
| `tools/testing/selftests/net/ip6_gre_headroom.sh` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/tools/testing/selftests/net/ip6_gre_headroom.sh) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/tools/testing/selftests/net/ip6_gre_headroom.sh) |

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->

# Open vSwitch: extracción de claves, reescritura IP y fragmentación

> [Índice semántico](README.md) · [Manifiesto lote 040](lote-040.json) · [Cruce man-pages](man-pages-lote-040.md)

**Corte:** Linux 6.18.66 → 7.3.10. Cotejo estático focalizado. Diferenciar delta de comportamiento, documentación, implementación y cobertura de pruebas. No ejecución ni certificación de compatibilidad; no repetir mérito de L038-M ni L039-N–S.

## L040-D — Extracción de clave IPv6: offset de transporte representable

**Estado:** cambio-de-validacion-confirmado-estaticamente.

parse_ipv6hdr sustituye skb_set_transport_header por skb_set_transport_header_careful(skb,payload_ofs), cuyo cuerpo en ambos cortes verifica que offset más headroom cabe en transport_header y no coincide con su centinela de todo unos. Si falla devuelve -EPROTO antes de asignar nexthdr. No confundir error interno con errno devuelto directamente al cliente: key_extract_l3l4 (invocada por key_extract), en la rama IPv6, trata -EPROTO restaurando transport_header a network_header y retorna 0 sin extraer L4; el protocolo se inicializó a NEXTHDR_NONE. Fragmentos posteriores retornan antes como antes. Pendiente jumbograms, offsets, claves observadas, tráfico y fallos; no afirmar descarte universal.

Fuentes: `net/openvswitch/flow.c`, `include/linux/skbuff.h`, `net/openvswitch/flow.h`, `net/openvswitch/flow_netlink.c`.

## L040-E — SET IPv4: escritura de TCP/UDP y punteros tras posible movimiento

**Estado:** cambio-de-validacion-y-vida-de-buffer-confirmado-estaticamente.

update_ip_l4_checksum sustituye prueba de longitud total por skb_ensure_writable hasta cabecera TCP/UDP, que puede hacer pull y descompartir head mediante pskb_expand_head (proveedor conserva cuerpo en ambos cortes). Preserva exclusión de fragmentos no iniciales y condición checksum UDP no cero o CHECKSUM_PARTIAL. set_ip_addr toma valor antiguo, relee ip_hdr tras actualización L4 y no mantiene puntero a campo; set_ipv4 relee nh tras cada cambio src/dst, actualiza clave, borra hash y CT. Si ensure_writable falla se omite actualización L4 pero helper no propaga error: no afirmar rollback ni garantía de checksum bajo fallo. Pendientes clones, no linealidad, offload, memoria y tests.

Fuentes: `net/openvswitch/actions.c`, `include/linux/skbuff.h`, `net/core/skbuff.c`, `net/openvswitch/conntrack.c`, `net/openvswitch/flow.h`.

## L040-F — SET IPv6: escritura TCP/UDP/ICMPv6 y dirección estable

**Estado:** cambio-de-validacion-y-vida-de-buffer-confirmado-estaticamente.

update_ipv6_checksum comprueba escritura efectiva hasta la cabecera L4 en TCP, UDP e ICMPv6; ya no hay retorno separado NEXTHDR_FRAGMENT, pero tampoco rama de escritura para dicho protocolo. Copia old_addr a array local y masked a valor local del llamador, recarga ipv6_hdr tras helper que puede mover head incluso en fallo; set_ipv6 relee nh tras cada reescritura. Condición de recálculo de destino por routing header preservada. Igual que IPv4, fracaso de ensure_writable no se propaga desde el helper, no garantizar atomicidad ni checksums bajo error. Pendientes fragmentos, routing header, clones/no linealidad, ICMPv6, offload y pruebas.

Fuentes: `net/openvswitch/actions.c`, `include/linux/skbuff.h`, `net/core/skbuff.c`, `net/openvswitch/flow.c`, `include/net/ipv6.h`.

## L040-G — Fragmentación IPv6 de salida: proveedor directo

**Estado:** cambio-de-ruta-interna-de-proveedor-confirmado.

ovs_fragment llama ip6_fragment directamente en vez de ipv6_stub->ipv6_fragment. Se conserva rama ETH_P_IPV6, MRU, configuración dst temporal y refdst_drop; el retorno del helper no se propaga desde ovs_fragment (void) en ninguno de los cortes. ip6_route.h destino declara proveedor si CONFIG_IPV6 está habilitada y ofrece stub que consume skb y devuelve -EAFNOSUPPORT en caso contrario; ipv6_stubs.h desaparece del listado destino. El archivo net/ipv6/ip6_output.c aporta proveedor, no se cotejan todos sus cambios; no afirmar equivalencia de carga modular ni desaparición de IPv6. Distinto del cambio de vecinos/proveedores de túneles L039. Ensayar configuraciones, fragmentación y observaciones de descarte.

Fuentes: `net/openvswitch/actions.c`, `include/net/ip6_route.h`, `include/net/ipv6_stubs.h`, `net/ipv6/ip6_output.c`, `include/net/ipv6.h`.

## Fuentes fijadas

| Ruta | Base | Destino |
|---|---|---|
| `include/linux/skbuff.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/skbuff.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/skbuff.h) |
| `include/net/ip6_route.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/net/ip6_route.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/net/ip6_route.h) |
| `include/net/ipv6.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/net/ipv6.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/net/ipv6.h) |
| `include/net/ipv6_stubs.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/net/ipv6_stubs.h) | Ausente según inventario |
| `net/core/skbuff.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/core/skbuff.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/core/skbuff.c) |
| `net/ipv6/ip6_output.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/ipv6/ip6_output.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/ipv6/ip6_output.c) |
| `net/openvswitch/actions.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/openvswitch/actions.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/openvswitch/actions.c) |
| `net/openvswitch/conntrack.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/openvswitch/conntrack.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/openvswitch/conntrack.c) |
| `net/openvswitch/flow.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/openvswitch/flow.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/openvswitch/flow.c) |
| `net/openvswitch/flow.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/openvswitch/flow.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/openvswitch/flow.h) |
| `net/openvswitch/flow_netlink.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/openvswitch/flow_netlink.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/openvswitch/flow_netlink.c) |

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->

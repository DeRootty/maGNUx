# Flowtable: caminos de forwarding, offload y límites de observación

> [Índice semántico](README.md) · [Evidencia lote 021](lote-021.json)

**Alcance:** comparación estática de las dos revisiones fijadas; no se ha ejecutado ninguno de los kernels.

## L021-V — Nuevos caminos software IPIP e IPv6-in-IPv6

Se introduce camino DEV_PATH_TUN en proveedores IPIP e ip6_tunnel y se guarda tupla de túnel/dst. IPIP solo inner IPv4, rechaza collect_md y TOS heredado; IPv6-in-IPv6 solo inner IPv6, rechaza collect_md, herencia de traffic class/flowlabel/fwmark y exige IGN_ENCAP_LIMIT. El recorrido admite un único túnel y límites de encapsulaciones, exige dispositivo elegible de flowtable; si no resuelve camino, libera referencias y nft_flow_route falla ENOENT, expresión flow offload sale NFT_BREAK. En recepción fastpath se reconoce IPIP/IPv6, se descarta elegibilidad de fragmentos/opciones IPv4, TTL/hop <=1 y extensiones IPv6 en rama de túnel; si no coincide flujo o no se admite, retorna NF_ACCEPT al camino normal del hook. No es soporte genérico de todo GRE/VXLAN, túneles anidados o de todo tráfico IPv6 ni un veredicto final del cortafuegos.


## L021-W — Encapsulación de salida, PPPoE/GSO y rutas caducadas

Destino incorpora reconstrucción de encapsulaciones VLAN/PPPoE/túnel del camino inverso; para PPPoE directo registra needs_gso_segment y puede segmentar software antes de encapsular y enviar. El camino considera MTU, writable/headroom y referencias de ruta. Errores de push, segmentación o proveedor tienen ramas de rechazo; no asumir que todo fallo vuelve al slow path ni que todo GSO termina como una sola trama. Al recoger flowtable, se comprueba dst_cache/cookie de ambas direcciones además de estado conntrack; no conservar indefinidamente una ruta caducada. Diferenciar fastpath software y driver hardware: configurar NFT_FLOWTABLE_HW_OFFLOAD no garantiza instalación física ni que se contabilice la misma muestra en ambos planos. Faltan pruebas de PMTU, encapsulación, NAT, rutas retiradas y dispositivos concretos.


## L021-X — Connlimit actualizable sin sustituir el conteo

Nft objeto connlimit pasa a tener ops->update: una actualización válida de objeto existente modifica limit e invert usando WRITE_ONCE; eval lee ambos con READ_ONCE y conserva la lista original. El camino general NEWOBJ antes no actualizaba objeto sin callback; siguen los flags y validaciones de creación. No equivale a vaciar/recontar todas las conexiones ni a leer ambas variables como par atómico. nf_conncount pasa a raíces por instancia con lock y seqcount, búsqueda reintenta bajo lock si hubo modificación y GC permite ceder/resumir; usa tuple original y zona de conexión encontrada. No asumir exactitud instantánea ni una nueva política de limitación por el cambio de estructura. Verificar límites de conteo, duplicados y concurrencia con actualizaciones, no confundir connlimit por objeto con nf_conntrack_max global.

**Ensayos y límites:** Ensayar flow offload software y hardware por separado, IPIP/IP6 válidos y no elegibles, VLAN/PPPoE/GSO y MTU, invalidación de ruta, fallo de transmisión, actualización connlimit con conexiones vivas/concurrencia. Se conserva pendiente BPF/XDP y traffic control/qdisc.

## Fuentes fijadas

| Ruta | Base | Destino |
|---|---|---|
| `include/net/netfilter/nf_flow_table.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/net/netfilter/nf_flow_table.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/net/netfilter/nf_flow_table.h) |
| `net/ipv4/ipip.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/ipv4/ipip.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/ipv4/ipip.c) |
| `net/ipv6/ip6_tunnel.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/ipv6/ip6_tunnel.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/ipv6/ip6_tunnel.c) |
| `net/netfilter/nf_conncount.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/netfilter/nf_conncount.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/netfilter/nf_conncount.c) |
| `net/netfilter/nf_flow_table_core.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/netfilter/nf_flow_table_core.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/netfilter/nf_flow_table_core.c) |
| `net/netfilter/nf_flow_table_ip.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/netfilter/nf_flow_table_ip.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/netfilter/nf_flow_table_ip.c) |
| `net/netfilter/nf_flow_table_offload.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/netfilter/nf_flow_table_offload.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/netfilter/nf_flow_table_offload.c) |
| `net/netfilter/nf_flow_table_path.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/netfilter/nf_flow_table_path.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/netfilter/nf_flow_table_path.c) |
| `net/netfilter/nf_tables_api.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/netfilter/nf_tables_api.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/netfilter/nf_tables_api.c) |
| `net/netfilter/nft_connlimit.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/netfilter/nft_connlimit.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/netfilter/nft_connlimit.c) |
| `net/netfilter/nft_flow_offload.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/netfilter/nft_flow_offload.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/netfilter/nft_flow_offload.c) |

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->

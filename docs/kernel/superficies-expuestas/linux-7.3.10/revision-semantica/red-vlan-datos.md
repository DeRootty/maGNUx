# VLAN 802.1Q: integridad de metadatos y lectura protocolaria

> [Índice semántico](README.md) · [Manifiesto lote 042](lote-042.json) · [Cruce man-pages](man-pages-lote-042.md)

**Corte:** Linux 6.18.66 → 7.3.10. Cotejo estático focalizado; separar identidad UAPI, autoridad, observabilidad, implementación y pruebas. Sin ejecución ni certificación de compatibilidad; no duplicar acreditación de 019/020/038–041.

## L042-D — Inserción y retirada de etiquetas con metadatos de skb

**Estado:** cambio-de-manipulacion-interna-confirmado.

__vlan_insert_inner_tag contempla skb_metadata_len si mac_len supera ETH_TLEN; reserva meta_len+VLAN_HLEN en skb_cow_head en vez de solo VLAN_HLEN, mantiene retornos -EINVAL para pull y -ENOMEM para cow. Tras push mueve cabecera y metadatos con skb_postpush_data_move, que usa skb_data_move; vlan_remove_tag pasa de retorno puntero a void y llama __skb_pull seguido de skb_postpull_data_move. Los dos helpers de skbuff.h previamente acreditado en 040 mueven también metadatos. No inferir cambio de firma user space ni resultado en cada callsite, ni ausencia de pérdida/truncado. Pendiente tráfico VLAN simple/apilado, XDP/metadatos, skb no lineal, headroom y offload.

Fuentes: `include/linux/if_vlan.h`, `include/linux/skbuff.h`, `net/8021q/vlan_core.c`.

## L042-E — Lectura de EtherType y profundidad con proveedor externo al encabezado

**Estado:** cambio-de-implementacion-confirmado.

__vlan_get_protocol_offset deja de ser inline con parámetro depth y se implementa en net/core/skbuff.c, devuelve struct vlan_type_depth; wrapper vlan_get_protocol_offset_inline invoca solo si tipo VLAN y actualiza depth si res.type no nulo; para no VLAN escribe skb->mac_len. Conserva recorrido con skb_header_pointer, VLAN_MAX_DEPTH y fallo con tipo 0 ante truncado/exceso; WARN_ON pasa a WARN_ON_ONCE para mac_len insuficiente. Caso límite de EtherType encapsulado cero: antes se escribía depth al salir del recorrido, ahora no. Tipo/depth y símbolo exportado son internos, no una nueva syscall o ABI estable de módulo. Pendientes valores cero, profundidad máxima, offset, endian, consumidores y compat.

Fuentes: `include/linux/if_vlan.h`, `net/core/skbuff.c`, `include/uapi/linux/if_ether.h`.

## Fuentes fijadas

| Ruta | Base | Destino |
|---|---|---|
| `include/linux/if_vlan.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/if_vlan.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/if_vlan.h) |
| `include/linux/skbuff.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/skbuff.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/skbuff.h) |
| `include/uapi/linux/if_ether.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/if_ether.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/if_ether.h) |
| `net/8021q/vlan_core.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/8021q/vlan_core.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/8021q/vlan_core.c) |
| `net/core/skbuff.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/core/skbuff.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/core/skbuff.c) |

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->

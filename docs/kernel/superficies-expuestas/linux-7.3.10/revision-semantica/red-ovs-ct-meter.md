# Open vSwitch: conntrack, límites y medidores

> [Índice semántico](README.md) · [Manifiesto lote 040](lote-040.json) · [Cruce man-pages](man-pages-lote-040.md)

**Corte:** Linux 6.18.66 → 7.3.10. Cotejo estático focalizado. Diferenciar delta de comportamiento, documentación, implementación y cobertura de pruebas. No ejecución ni certificación de compatibilidad; no repetir mérito de L038-M ni L039-N–S.

## L040-H — Conntrack de skb: liberación y vaciado de referencia

**Estado:** cambio-de-vida-de-recurso-confirmado-estaticamente.

skb_nfct_cached, __ovs_ct_lookup con template y ovs_ct_clear sustituyen nf_ct_put por nf_reset_ct(skb): helper existente libera referencia y pone _nfct a cero con CONFIG_NF_CONNTRACK. Después se establece NULL/0, template IP_CT_NEW con nueva referencia o NULL/IP_CT_UNTRACKED, respectivamente; ovs_ct_clear conserva limpieza de clave si no NULL. Se reduce ventana de referencia vieja en skb, no implica creación de una nueva acción CT_CLEAR ni cambio de ABI. El nf_ct_put anterior bajaba refcount si ct no NULL. Pendiente template, referencias, zonas, concurrencia, errores y ensayos; no repetir L021 sobre proveedor Netfilter.

Fuentes: `net/openvswitch/conntrack.c`, `net/openvswitch/conntrack.h`, `include/linux/skbuff.h`, `include/net/netfilter/nf_conntrack.h`, `include/linux/netfilter.h`.

## L040-I — Límites CT por zona: anotación de protección y reservas

**Estado:** cambio-de-implementacion-y-comprobacion-de-bloqueo.

ct_limit_set añade condición lockdep_ovsl_is_held al recorrido hlist_for_each_entry_rcu, llamada bajo ovs_lock al instalar límite; sustituir/retirar elemento sigue por RCU. No es nuevo lock ni cambio de política de autorización. ct_limit_init usa macros tipadas para info y array; setter conserva GFP_KERNEL_ACCOUNT para límite de zona y -ENOMEM. SET/DEL mantienen GENL_UNS_ADMIN_PERM, GET sin ese flag. No prometer transacción global ni equivalencia de carreras; pendientes configuración lockdep, RCU, cargas/fallos y ensayos.

Fuentes: `net/openvswitch/conntrack.c`, `net/openvswitch/conntrack.h`, `net/openvswitch/datapath.c`, `net/openvswitch/datapath.h`, `include/linux/slab.h`, `include/uapi/linux/openvswitch.h`.

## L040-J — Meter: reserva de arrays flexibles contabilizados

**Estado:** cambio-de-asignacion-tipificada-confirmado-estaticamente.

dp_meter_instance_alloc cambia kvzalloc(struct_size(...)) por kvzalloc_flex; dp_meter_create cambia kzalloc(struct_size(...)) por kzalloc_flex con GFP_KERNEL_ACCOUNT. meter.h idéntico: dp_meters __counted_by(n_meters) y bands __counted_by(n_bands), u32 y u16 respectivamente. Macro destino calcula struct_size_t, inicializa contador flexible si corresponde; las asignaciones explícitas posteriores n_meters/n_bands permanecen. Mantiene retorno NULL/-ENOMEM y contabilidad; no acreditar nueva acción o unidad de medida, ni asumir efecto de desbordamiento en todo compilador. SET/DEL GENL_UNS_ADMIN_PERM; GET sin flag. Pendientes perfiles de compilador, límites, tamaño, estadísticas, pruebas y fallos.

Fuentes: `net/openvswitch/meter.c`, `net/openvswitch/meter.h`, `include/linux/slab.h`, `include/uapi/linux/openvswitch.h`, `net/openvswitch/datapath.c`.

## Fuentes fijadas

| Ruta | Base | Destino |
|---|---|---|
| `include/linux/netfilter.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/netfilter.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/netfilter.h) |
| `include/linux/skbuff.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/skbuff.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/skbuff.h) |
| `include/linux/slab.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/slab.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/slab.h) |
| `include/net/netfilter/nf_conntrack.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/net/netfilter/nf_conntrack.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/net/netfilter/nf_conntrack.h) |
| `include/uapi/linux/openvswitch.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/openvswitch.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/openvswitch.h) |
| `net/openvswitch/conntrack.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/openvswitch/conntrack.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/openvswitch/conntrack.c) |
| `net/openvswitch/conntrack.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/openvswitch/conntrack.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/openvswitch/conntrack.h) |
| `net/openvswitch/datapath.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/openvswitch/datapath.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/openvswitch/datapath.c) |
| `net/openvswitch/datapath.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/openvswitch/datapath.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/openvswitch/datapath.h) |
| `net/openvswitch/meter.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/openvswitch/meter.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/openvswitch/meter.c) |
| `net/openvswitch/meter.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/openvswitch/meter.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/openvswitch/meter.h) |

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->

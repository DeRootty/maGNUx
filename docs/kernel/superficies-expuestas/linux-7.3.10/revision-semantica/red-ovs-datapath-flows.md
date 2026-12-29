# Open vSwitch: representación UAPI, datapath y tabla de flujos

> [Índice semántico](README.md) · [Manifiesto lote 040](lote-040.json) · [Cruce man-pages](man-pages-lote-040.md)

**Corte:** Linux 6.18.66 → 7.3.10. Cotejo estático focalizado. Diferenciar delta de comportamiento, documentación, implementación y cobertura de pruebas. No ejecución ni certificación de compatibilidad; no repetir mérito de L038-M ni L039-N–S.

## L040-A — Identidad UAPI, documentación y despacho de control

**Estado:** invariancia-localizada-y-documentacion-ampliada.

La comparación del encabezado openvswitch.h tras retirar comentarios C/C++ y espacios produce secuencia idéntica (no es compilación ni prueba ABI). Se documentan MASKS_CACHE_SIZE, USER_FEATURES, PROBE, IFINDEX, NETNSID, estadísticas de upcall y acciones RECIRC/HASH/DEC_TTL; los marcadores private/public son comentarios, los ARG internos siguen bajo __KERNEL__. No contar como nuevos atributos, ni repetir retirada legacy/OPTIONS y YAML ovs_packet de L038-M/L039-N–Q. Los YAML ovs_datapath y ovs_flow son idénticos. En datapath y flow, NEW/DEL/SET mantienen GENL_UNS_ADMIN_PERM, GET/dump sin ese flag; packet EXECUTE ya L039-Q. El permiso declarado no certifica autoridad efectiva (namespaces/LSM). No hay nueva familia o número acreditados; cotejo de documentación, clientes y compat pendientes.

Fuentes: `include/uapi/linux/openvswitch.h`, `net/openvswitch/datapath.c`, `Documentation/netlink/specs/ovs_datapath.yaml`, `Documentation/netlink/specs/ovs_flow.yaml`, `Documentation/netlink/specs/ovs_packet.yaml`, `include/net/genetlink.h`, `include/uapi/linux/genetlink.h`.

## L040-B — Creación de datapath y reservas de puertos

**Estado:** cambio-de-implementacion-sin-delta-uapi-probado.

ovs_dp_vport_init pasa de kmalloc_array a kmalloc_objs(struct hlist_head, DP_VPORT_HASH_BUCKETS), y ovs_dp_cmd_new de kzalloc por sizeof a kzalloc_obj; macros con GFP_KERNEL por defecto, mantienen distinción memoria inicializada y no inicializada, errores de reserva -ENOMEM y limpieza. El campo parms.options retirado pertenece al cambio legacy anterior; tampoco recontabilizar el tipado de la reserva de clave/UFID ya consignado L039-Q. El cambio no introduce un nuevo comando ni modifica límites numéricos de puertos por sí mismo. Perfiles de memoria, fallos parciales y ejecución pendientes.

Fuentes: `net/openvswitch/datapath.c`, `net/openvswitch/datapath.h`, `include/linux/slab.h`, `net/openvswitch/flow_netlink.c`.

## L040-C — Tabla de flows, caché de máscaras y semilla hash

**Estado:** cambio-de-implementacion-y-aleatoriedad-localizados.

table_instance_alloc usa kmalloc_obj y kvmalloc_objs; la semilla u32 se obtiene mediante get_random_u32 en vez de get_random_bytes sobre sizeof(u32). Ambos disponibles en los encabezados de ambos cortes; no se ha cotejado íntegramente el proveedor de aleatoriedad ni se acredita equivalencia criptográfica o de rendimiento. tbl_mask_cache_alloc, mask_alloc y rebalance usan macros tipadas con GFP_KERNEL por defecto; se conservan comprobaciones de tamaño observadas, ruta NULL y retorno temprano en rebalance. flow_table.h y flow.h idénticos. Cambios del mecanismo/recursos, no nueva selección pública de hash ni capacidad; pendiente fallos de memoria, distribución, RCU, colisiones y tests.

Fuentes: `net/openvswitch/flow_table.c`, `net/openvswitch/flow_table.h`, `net/openvswitch/flow.h`, `include/linux/slab.h`, `include/linux/random.h`.

## Fuentes fijadas

| Ruta | Base | Destino |
|---|---|---|
| `Documentation/netlink/specs/ovs_datapath.yaml` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/Documentation/netlink/specs/ovs_datapath.yaml) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/Documentation/netlink/specs/ovs_datapath.yaml) |
| `Documentation/netlink/specs/ovs_flow.yaml` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/Documentation/netlink/specs/ovs_flow.yaml) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/Documentation/netlink/specs/ovs_flow.yaml) |
| `Documentation/netlink/specs/ovs_packet.yaml` | Ausente según inventario | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/Documentation/netlink/specs/ovs_packet.yaml) |
| `include/linux/random.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/random.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/random.h) |
| `include/linux/slab.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/slab.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/slab.h) |
| `include/net/genetlink.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/net/genetlink.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/net/genetlink.h) |
| `include/uapi/linux/genetlink.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/genetlink.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/genetlink.h) |
| `include/uapi/linux/openvswitch.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/openvswitch.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/openvswitch.h) |
| `net/openvswitch/datapath.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/openvswitch/datapath.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/openvswitch/datapath.c) |
| `net/openvswitch/datapath.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/openvswitch/datapath.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/openvswitch/datapath.h) |
| `net/openvswitch/flow.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/openvswitch/flow.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/openvswitch/flow.h) |
| `net/openvswitch/flow_netlink.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/openvswitch/flow_netlink.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/openvswitch/flow_netlink.c) |
| `net/openvswitch/flow_table.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/openvswitch/flow_table.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/openvswitch/flow_table.c) |
| `net/openvswitch/flow_table.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/openvswitch/flow_table.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/openvswitch/flow_table.h) |

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->

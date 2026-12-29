# Open vSwitch: psample, observación y límites de proveedor

> [Índice semántico](README.md) · [Manifiesto lote 040](lote-040.json) · [Cruce man-pages](man-pages-lote-040.md)

**Corte:** Linux 6.18.66 → 7.3.10. Cotejo estático focalizado. Diferenciar delta de comportamiento, documentación, implementación y cobertura de pruebas. No ejecución ni certificación de compatibilidad; no repetir mérito de L038-M ni L039-N–S.

## L040-K — Muestreo de paquetes y vida de grupos psample

**Estado:** cambio-de-reserva-y-control-invariante-localizados.

Inventario completo net/psample: tres entradas en ambos cortes; única diferencia en psample.c, kzalloc_obj(*group,GFP_ATOMIC) sustituye kzalloc(sizeof(*group),GFP_ATOMIC), conserva NULL, inicialización de net/group_num, lista, notificación NEW y destrucción mediante DEL y kfree_rcu. GET_GROUP dump sin flag de admin en ops; grupo multicast SAMPLE requiere GENL_MCAST_CAP_NET_ADMIN y CONFIG no lo declara; netnsok true. PSAMPLE UAPI y encabezado net/psample.h idénticos. OVS execute_psample conserva grupo local en net del datapath, in_ifindex, cookie, truncamiento min(len,cutlen), rate_as_probability, probabilidad o U32_MAX, llamada a proveedor y stub si no configurado; no confundir con upcall MISS/ACTION ya L039-Q. No se halló psample.yaml en listado consultado, no ausencia global de documentación. Pendientes autorización efectiva, coherencia, receptores, pruebas y pérdidas.

Fuentes: `net/psample/psample.c`, `net/psample/Kconfig`, `net/psample/Makefile`, `include/net/psample.h`, `include/uapi/linux/psample.h`, `net/openvswitch/actions.c`, `net/openvswitch/flow_netlink.c`, `include/uapi/linux/openvswitch.h`, `include/linux/slab.h`, `include/net/genetlink.h`.

## Fuentes fijadas

| Ruta | Base | Destino |
|---|---|---|
| `include/linux/slab.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/slab.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/slab.h) |
| `include/net/genetlink.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/net/genetlink.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/net/genetlink.h) |
| `include/net/psample.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/net/psample.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/net/psample.h) |
| `include/uapi/linux/openvswitch.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/openvswitch.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/openvswitch.h) |
| `include/uapi/linux/psample.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/psample.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/psample.h) |
| `net/openvswitch/actions.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/openvswitch/actions.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/openvswitch/actions.c) |
| `net/openvswitch/flow_netlink.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/openvswitch/flow_netlink.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/openvswitch/flow_netlink.c) |
| `net/psample/Kconfig` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/psample/Kconfig) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/psample/Kconfig) |
| `net/psample/Makefile` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/psample/Makefile) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/psample/Makefile) |
| `net/psample/psample.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/psample/psample.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/psample/psample.c) |

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->

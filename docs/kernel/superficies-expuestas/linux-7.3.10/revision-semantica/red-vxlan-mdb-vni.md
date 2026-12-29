# VXLAN: MDB, VNI, estadísticas y notificaciones

> [Índice semántico](README.md) · [Manifiesto lote 039](lote-039.json) · [Cruce man-pages](man-pages-lote-039.md)

**Corte:** Linux 6.18.66 → 7.3.10. Fronteras de control RTM_* y observación, referencias generales RTNL ya acreditadas; sin prueba de entrega Netlink. Cotejo estático focalizado; sin ejecución, certificación de compat ni validación de hardware.

## L039-E — MDB: altas, reemplazos, eliminación y asignación

**Estado:** equivalencia-estatica-localizada-con-adaptacion-de-asignacion.

vxlan_mdb.c conserva admisión: puerto debe ser el propio VXLAN, CREATE/REPLACE exige MDB_PERMANENT, flags/VID inválidos e IP de grupo no IPv4/IPv6 rechazados EINVAL con extack, atributos adicionales requeridos. Remote existente sin REPLACE EEXIST, ausente sin CREATE ENOENT, eliminación requiere grupo y remoto; actualizaciones exitosas incrementan mdb_seq. Las cinco reservas de fuente, rdst, entrada de fuente, remoto y MDB cambian a kzalloc_obj con ramas ENOMEM/cleanup conservadas; no se acredita equivalencia de recursos. MDB add/del bajo RTNL, GET/dump conservados; test_vxlan_mdb idéntico. No atribuir autoridad a sola existencia de callback; remitir al despacho RTNL y pendientes de filtros y multicast.

Fuentes: `drivers/net/vxlan/vxlan_mdb.c`, `drivers/net/vxlan/vxlan_core.c`, `include/uapi/linux/if_bridge.h`, `include/uapi/linux/rtnetlink.h`, `net/core/rtnetlink.c`, `include/linux/slab.h`, `tools/testing/selftests/net/test_vxlan_mdb.sh`.

## L039-F — VNI: copia de contadores y confirmación de expectativas de evento

**Estado:** cambio-de-observacion-y-prueba-confirmado-estaticamente.

vxlan_vnifilter_stats_get sustituye memcpy por u64_stats_copy dentro del bucle fetch_begin/retry por CPU; helper 64 bits usa local64_read por elemento y 32 bits memcpy; no snapshot global simultáneo. Reserva nodo/grupo tipada. RTM_GET/NEW/DELTUNNEL de PF_BRIDGE conserva validación de dev, VXLAN_F_VNIFILTER y atributos; NEW nuevo emite RTM_NEWTUNNEL, actualización solo si changed, DEL existente emite RTM_DELTUNNEL, ausente ENOENT antes de notificación. Notifica RTNLGRP_TUNNEL en net de dispositivo con ruta de error ENOBUFS/EMSGSIZE, no garantía recepción. Rangos se procesan uno a uno hasta error, no transacción; en alta se notifica después de update_group incluso si este retorna error. Nuevo test registrado en Makefile comprueba seis escenarios de monitor (alta/alta remoto/baja/repetición sin cambio/cambio remoto/baja inexistente), no ejecución. Pendiente concurrencia, contadores, efectos parciales, suscripción, pérdidas y autoridad.

Fuentes: `drivers/net/vxlan/vxlan_vnifilter.c`, `include/linux/u64_stats_sync.h`, `include/uapi/linux/if_link.h`, `include/uapi/linux/rtnetlink.h`, `net/core/rtnetlink.c`, `tools/testing/selftests/net/test_vxlan_vnifilter_notify.sh`, `tools/testing/selftests/net/test_vxlan_vnifiltering.sh`, `tools/testing/selftests/net/Makefile`, `include/linux/slab.h`.

## Fuentes fijadas

| Ruta | Base | Destino |
|---|---|---|
| `drivers/net/vxlan/vxlan_core.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/net/vxlan/vxlan_core.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/net/vxlan/vxlan_core.c) |
| `drivers/net/vxlan/vxlan_mdb.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/net/vxlan/vxlan_mdb.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/net/vxlan/vxlan_mdb.c) |
| `drivers/net/vxlan/vxlan_vnifilter.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/net/vxlan/vxlan_vnifilter.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/net/vxlan/vxlan_vnifilter.c) |
| `include/linux/slab.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/slab.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/slab.h) |
| `include/linux/u64_stats_sync.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/u64_stats_sync.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/u64_stats_sync.h) |
| `include/uapi/linux/if_bridge.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/if_bridge.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/if_bridge.h) |
| `include/uapi/linux/if_link.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/if_link.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/if_link.h) |
| `include/uapi/linux/rtnetlink.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/rtnetlink.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/rtnetlink.h) |
| `net/core/rtnetlink.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/core/rtnetlink.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/core/rtnetlink.c) |
| `tools/testing/selftests/net/Makefile` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/tools/testing/selftests/net/Makefile) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/tools/testing/selftests/net/Makefile) |
| `tools/testing/selftests/net/test_vxlan_mdb.sh` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/tools/testing/selftests/net/test_vxlan_mdb.sh) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/tools/testing/selftests/net/test_vxlan_mdb.sh) |
| `tools/testing/selftests/net/test_vxlan_vnifilter_notify.sh` | Ausente según inventario de directorio | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/tools/testing/selftests/net/test_vxlan_vnifilter_notify.sh) |
| `tools/testing/selftests/net/test_vxlan_vnifiltering.sh` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/tools/testing/selftests/net/test_vxlan_vnifiltering.sh) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/tools/testing/selftests/net/test_vxlan_vnifiltering.sh) |

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->

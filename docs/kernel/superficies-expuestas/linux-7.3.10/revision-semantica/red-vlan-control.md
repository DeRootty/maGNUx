# VLAN 802.1Q: propagación, QoS y ciclo de vida

> [Índice semántico](README.md) · [Manifiesto lote 042](lote-042.json) · [Cruce man-pages](man-pages-lote-042.md)

**Corte:** Linux 6.18.66 → 7.3.10. Cotejo estático focalizado; separar identidad UAPI, autoridad, observabilidad, implementación y pruebas. Sin ejecución ni certificación de compatibilidad; no duplicar acreditación de 019/020/038–041.

## L042-A — Propagación diferida de estado, MTU y características

**Estado:** cambio-de-programacion-y-efecto-confirmado.

vlan_device_event programa VLAN_WORK_MTU cuando el MTU VLAN supera al inferior, VLAN_WORK_FEATURES ante cambio de características y VLAN_WORK_LINK_STATE ante UP/DOWN; antes efectuaba operaciones directamente en el notifier. vlan_dev_work comprueba en ejecución MTU y flags actuales del real_dev; respeta loose binding y vlan_stacked_transfer_operstate mantiene la distinción BRIDGE_BINDING. Hereda headroom/tailroom, hard_header_len, FCoE y dst release antes de actualizar features. vlan_dev_open cancela LINK_STATE tras la comprobación de ENETDOWN; close también cancela. Se incorpora ndo_work; cambio observable potencial de orden y latencia, no plazo garantizado ni propagación síncrona de error posterior de netif_change_flags/netif_set_mtu. netdevice.h declara planificador/cancelación; no se reabre el cotejo general de dev.c ya 019/020/022/023. Pendiente implementación del planificador, locks, carreras, convergencia y topologías apiladas; bond_vlan_real_dev ya 041, no nueva acreditación.

Fuentes: `net/8021q/vlan.c`, `net/8021q/vlan_dev.c`, `net/8021q/vlan.h`, `include/linux/netdevice.h`, `tools/testing/selftests/drivers/net/bonding/bond_vlan_real_dev.sh`.

## L042-B — Mapas de prioridad de egreso: ausencia, borrado y lectura RCU

**Estado:** cambio-de-representacion-y-recursos-confirmado.

vlan_dev_set_egress_priority elimina nodo existente cuando QoS enmascarado es cero, decrementa nr_egress_mappings, publica enlace con RCU y libera kfree_rcu; si no había nodo y QoS es cero devuelve 0 sin nueva reserva. Antes conservaba nodo con QoS cero y podía necesitar memoria incluso para ese caso. Para valor no cero conserva actualización por prioridad y reserva con -ENOBUFS si falla. Lookup usa RCU y READ_ONCE, escritura WRITE_ONCE; teardown retira nodos y reinicia contador. vlan_fill_info itera con rcu_dereference_rtnl y ya no necesita omitir nodo de QoS cero; proc recorre bajo RCU, tampoco presenta nodos cero residuales. Distinguir mapa vacío de asignación observable cero; sin nuevo atributo ni snapshot transaccional. Pendientes valores extremos, cambio/dump/proc concurrente, presiones de memoria y compatibilidad cliente.

Fuentes: `net/8021q/vlan_dev.c`, `net/8021q/vlan_netlink.c`, `net/8021q/vlanproc.c`, `include/linux/if_vlan.h`, `include/uapi/linux/if_vlan.h`, `include/uapi/linux/if_link.h`.

## L042-C — Liberación de promisc/allmulti y descarga del dispositivo

**Estado:** cambio-de-ciclo-de-vida-confirmado.

vlan_dev_uninit devuelve al real_dev referencias de promiscuidad y allmulti si los flags respectivos están activos y marca uninit; vlan_dev_change_rx_flags retorna si uninit ya se ha ejecutado. Se acota doble modificación de contadores al desmontar; no equivale a garantía de filtros de hardware ni permiso. Ensayar múltiples VLAN, cambios de flags y retirada, fallos y offload. GVRP/MVRP sin diferencia de bytes en selección, no prueba de ejecución.

Fuentes: `net/8021q/vlan_dev.c`, `include/linux/if_vlan.h`, `net/8021q/vlan_gvrp.c`, `net/8021q/vlan_mvrp.c`.

## Fuentes fijadas

| Ruta | Base | Destino |
|---|---|---|
| `include/linux/if_vlan.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/if_vlan.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/if_vlan.h) |
| `include/linux/netdevice.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/netdevice.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/netdevice.h) |
| `include/uapi/linux/if_link.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/if_link.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/if_link.h) |
| `include/uapi/linux/if_vlan.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/if_vlan.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/if_vlan.h) |
| `net/8021q/vlan.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/8021q/vlan.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/8021q/vlan.c) |
| `net/8021q/vlan.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/8021q/vlan.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/8021q/vlan.h) |
| `net/8021q/vlan_dev.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/8021q/vlan_dev.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/8021q/vlan_dev.c) |
| `net/8021q/vlan_gvrp.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/8021q/vlan_gvrp.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/8021q/vlan_gvrp.c) |
| `net/8021q/vlan_mvrp.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/8021q/vlan_mvrp.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/8021q/vlan_mvrp.c) |
| `net/8021q/vlan_netlink.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/8021q/vlan_netlink.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/8021q/vlan_netlink.c) |
| `net/8021q/vlanproc.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/8021q/vlanproc.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/8021q/vlanproc.c) |
| `tools/testing/selftests/drivers/net/bonding/bond_vlan_real_dev.sh` | Ausente según inventario | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/tools/testing/selftests/drivers/net/bonding/bond_vlan_real_dev.sh) |

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->

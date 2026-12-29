# Open vSwitch: retirada de vports VXLAN/Geneve y transición a NETDEV

> [Índice semántico](README.md) · [Manifiesto lote 039](lote-039.json) · [Cruce man-pages](man-pages-lote-039.md)

**Corte:** Linux 6.18.66 → 7.3.10. Completa el contraste legacy iniciado en L038-M (GRE no se vuelve a acreditar), sin repetir dirección local/GRO_HINT Geneve de L019-T. Cotejo estático focalizado; sin ejecución, certificación de compat ni validación de hardware.

## L039-N — Retirada de proveedores heredados VXLAN y Geneve

**Estado:** retirada-de-proveedor-confirmada-estaticamente.

Inventario net/openvswitch 28→25 entradas: desaparecen vport-vxlan.c y vport-geneve.c además del GRE acreditado L038-M. Base registraba OVS_VPORT_TYPE_VXLAN/GENEVE, exigía OPTIONS/DST_PORT u16, VXLAN admitía extensión GBP, creaba dispositivo collect_metadata con helpers vxlan_dev_create/geneve_dev_create_fb, levantaba enlace y adjuntaba; error limpiaba. Destino retira CONFIG_OPENVSWITCH_VXLAN/GENEVE y módulos; helpers exportados y prototipos desaparecen (vxlan_dev_create queda static con distinta firma), se conservan kind vxlan/geneve en rtnetlink. UAPI conserva IDs legacy como no soportados; vport lookup sin ops EAFNOSUPPORT sin autoload. Retirada de ruta de creación, no del protocolo; pendiente clientes, migración, perfiles y módulos externos.

Fuentes: `net/openvswitch/Kconfig`, `net/openvswitch/Makefile`, `net/openvswitch/vport-vxlan.c`, `net/openvswitch/vport-geneve.c`, `net/openvswitch/vport-gre.c`, `net/openvswitch/vport.c`, `include/uapi/linux/openvswitch.h`, `drivers/net/vxlan/vxlan_core.c`, `include/net/vxlan.h`, `drivers/net/geneve.c`, `include/net/geneve.h`.

## L039-O — OVS_VPORT_ATTR_OPTIONS: NEW, SET y observación GET

**Estado:** cambio-de-admision-y-observacion-confirmado-estaticamente.

Base NEW pasaba OPTIONS al proveedor y reiniciaba ante EAGAIN de autoload; destino omite campo parms.options, elimina reinicio, conserva política OPTIONS NLA_NESTED marcada unused. NEW de tipo NETDEV/INTERNAL no consume ese atributo válido (no afirmar rechazo uniforme); SET con OPTIONS devuelve EOPNOTSUPP antes de actualización upcall_pid tras lookup/tipo; fill_info ya no devuelve opciones y no reserva tamaño para ellas. Desaparecen callbacks get/set_options y owner en vport_ops. NEW/DEL/SET conservan GENL_UNS_ADMIN_PERM, GET/dump flags 0, sin certificar LSM. ovs_vport.yaml idéntico mantiene enum legacy y OPTIONS en NEW: discrepancia de alcance entre representación de schema y despacho efectivo; no presumir soporte de cliente a partir de schema. Pendiente herramientas, solicitudes antiguas, errores y observación.

Fuentes: `net/openvswitch/datapath.c`, `net/openvswitch/vport.c`, `net/openvswitch/vport.h`, `net/openvswitch/vport-netdev.h`, `include/uapi/linux/openvswitch.h`, `Documentation/netlink/specs/ovs_vport.yaml`, `net/netlink/genetlink.c`.

## L039-P — Migración cliente y separación de vida del dispositivo

**Estado:** cambio-de-flujo-de-control-documentado-estaticamente.

UAPI indica RTM_NEWLINK para kind vxlan/geneve/gretap, luego OVS_VPORT_TYPE_NETDEV y collect metadata si requerido; no reivindicar compatibilidad automática. El cliente de selftests ovs-dpctl.py elimina opciones legacy y la alternativa lwt; str_to_type de gre/vxlan/geneve retorna NETDEV, attach crea primero enlace mediante pyroute2 con configuración collect metadata y luego envia vport NEW. NETDEV ya existente, validaciones de nombre/alias, tipo y NETREG_REGISTERED bajo RTNL referidas a L038-M; se retira ovs_netdev_tunnel_destroy que borraba link creado por proveedor legacy. Config de pruebas elimina opciones OPENVSWITCH_{VXLAN,GRE,GENEVE} pero conserva proveedores de túnel. Crear/adjuntar son operaciones separadas y sus fallos/cleanup no equivalen a transacción. Pendiente herramienta externa, secuencia de autoridad, configuración, límites de MTU, borrado y pruebas.

Fuentes: `tools/testing/selftests/net/openvswitch/ovs-dpctl.py`, `tools/testing/selftests/net/openvswitch/config`, `tools/testing/selftests/net/config`, `net/openvswitch/vport-netdev.c`, `net/openvswitch/vport-netdev.h`, `net/openvswitch/vport.c`, `include/uapi/linux/openvswitch.h`, `drivers/net/geneve.c`, `drivers/net/vxlan/vxlan_core.c`, `net/core/rtnetlink.c`.

## L039-Q — Familia ovs_packet: especificación y rechazo de skb ilegible

**Estado:** incorporacion-documental-y-cambio-de-error-confirmados-estaticamente.

Se incorpora ovs_packet.yaml para familia versión 1 genetlink-legacy. EXECUTE (3) es única op de dispatcher, GENL_UNS_ADMIN_PERM; exige PACKET/KEY/ACTIONS (EINVAL), PACKET mínimo ETH_HLEN en política, KEY/ACTIONS nested en C pero binary en YAML por referencias entre specs no soportadas. MISS (1) y ACTION (2) son upcalls unicast a portid, no ops ni grupo multicast. No se genera nueva familia por añadir YAML. queue_userspace_packet después de dp_ifindex válido (ENODEV) comprueba skb_frags_readable, devuelve EFAULT si skb->unreadable antes de clone VLAN y copia/checksum; ovs_dp_upcall cuenta error n_lost tras actualización de upcall stats. No equivale a EFAULT de syscall de usuario ni prueba de integridad general. Reserve tipado de flow_key/dp y copia de clave UFID sin cambio de contrato probado. Pendiente distribución upcall, GSO, payload ilegible, cliente y ejecución; restantes acciones/flows no cotejados exhaustivamente.

Fuentes: `Documentation/netlink/specs/ovs_packet.yaml`, `Documentation/netlink/specs/ovs_datapath.yaml`, `Documentation/netlink/specs/ovs_flow.yaml`, `net/openvswitch/datapath.c`, `net/openvswitch/datapath.h`, `net/openvswitch/flow_netlink.c`, `include/uapi/linux/openvswitch.h`, `include/linux/skbuff.h`, `include/linux/slab.h`.

## Fuentes fijadas

| Ruta | Base | Destino |
|---|---|---|
| `Documentation/netlink/specs/ovs_datapath.yaml` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/Documentation/netlink/specs/ovs_datapath.yaml) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/Documentation/netlink/specs/ovs_datapath.yaml) |
| `Documentation/netlink/specs/ovs_flow.yaml` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/Documentation/netlink/specs/ovs_flow.yaml) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/Documentation/netlink/specs/ovs_flow.yaml) |
| `Documentation/netlink/specs/ovs_packet.yaml` | Ausente según inventario de directorio | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/Documentation/netlink/specs/ovs_packet.yaml) |
| `Documentation/netlink/specs/ovs_vport.yaml` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/Documentation/netlink/specs/ovs_vport.yaml) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/Documentation/netlink/specs/ovs_vport.yaml) |
| `drivers/net/geneve.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/net/geneve.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/net/geneve.c) |
| `drivers/net/vxlan/vxlan_core.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/net/vxlan/vxlan_core.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/net/vxlan/vxlan_core.c) |
| `include/linux/skbuff.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/skbuff.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/skbuff.h) |
| `include/linux/slab.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/slab.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/slab.h) |
| `include/net/geneve.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/net/geneve.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/net/geneve.h) |
| `include/net/vxlan.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/net/vxlan.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/net/vxlan.h) |
| `include/uapi/linux/openvswitch.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/openvswitch.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/openvswitch.h) |
| `net/core/rtnetlink.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/core/rtnetlink.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/core/rtnetlink.c) |
| `net/netlink/genetlink.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/netlink/genetlink.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/netlink/genetlink.c) |
| `net/openvswitch/Kconfig` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/openvswitch/Kconfig) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/openvswitch/Kconfig) |
| `net/openvswitch/Makefile` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/openvswitch/Makefile) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/openvswitch/Makefile) |
| `net/openvswitch/datapath.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/openvswitch/datapath.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/openvswitch/datapath.c) |
| `net/openvswitch/datapath.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/openvswitch/datapath.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/openvswitch/datapath.h) |
| `net/openvswitch/flow_netlink.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/openvswitch/flow_netlink.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/openvswitch/flow_netlink.c) |
| `net/openvswitch/vport-geneve.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/openvswitch/vport-geneve.c) | Ausente según inventario de directorio o consulta específica |
| `net/openvswitch/vport-gre.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/openvswitch/vport-gre.c) | Ausente según inventario de directorio o consulta específica |
| `net/openvswitch/vport-netdev.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/openvswitch/vport-netdev.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/openvswitch/vport-netdev.c) |
| `net/openvswitch/vport-netdev.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/openvswitch/vport-netdev.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/openvswitch/vport-netdev.h) |
| `net/openvswitch/vport-vxlan.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/openvswitch/vport-vxlan.c) | Ausente según inventario de directorio o consulta específica |
| `net/openvswitch/vport.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/openvswitch/vport.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/openvswitch/vport.c) |
| `net/openvswitch/vport.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/openvswitch/vport.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/openvswitch/vport.h) |
| `tools/testing/selftests/net/config` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/tools/testing/selftests/net/config) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/tools/testing/selftests/net/config) |
| `tools/testing/selftests/net/openvswitch/config` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/tools/testing/selftests/net/openvswitch/config) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/tools/testing/selftests/net/openvswitch/config) |
| `tools/testing/selftests/net/openvswitch/ovs-dpctl.py` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/tools/testing/selftests/net/openvswitch/ovs-dpctl.py) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/tools/testing/selftests/net/openvswitch/ovs-dpctl.py) |

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->

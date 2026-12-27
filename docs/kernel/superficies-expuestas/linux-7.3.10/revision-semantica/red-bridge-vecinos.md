# Bridge: STP, VLAN y propagación de vecinos

> [Índice semántico](README.md) · [Evidencia lote 019](lote-019.json)

**Alcance:** comparación estática de las dos revisiones fijadas; no se ha ejecutado ninguno de los kernels.

## L019-N — IFLA_BR_STP_MODE: elección del proveedor STP

Nuevo atributo u32 con AUTO=0 (por defecto), USER=1 y KERNEL=2. Base al habilitar STP intenta helper /sbin/bridge-stp solo en el namespace de red inicial, cae a STP kernel si no tiene éxito. Destino AUTO conserva esa elección; USER activa BR_USER_STP sin invocar helper incluso fuera del inicial (responsabilidad de disponer del daemon), KERNEL activa BR_KERNEL_STP sin invocarlo. Stop del helper solo cuando stp_helper_active. br_changelink rechaza cambio de modo distinto con EBUSY si STP está activo, salvo petición que incluya IFLA_BR_STP_STATE=0; mismo modo no es cambio, y rango se valida. El modo se muestra en fill_info. Distinguir modo seleccionado, STP habilitado y ejecución/estado de daemon; no asumir que USER significa daemon listo ni que cambio compuesto es atómico. La mutación por RTNL continúa sujeta a CAP_NET_ADMIN.


## L019-O — Reenvío de ARP gratuitos y NA no solicitados por puerto/VLAN

Nuevos IFLA_BRPORT_NEIGH_FORWARD_GRAT y BRIDGE_VLANDB_ENTRY_NEIGH_FORWARD_GRAT, valor de control u8. Por defecto desactivados: al suprimir vecinos, los ARP gratuitos/NA no solicitados siguen sujetos a supresión. En el camino de inundación que marca proxyarp_replied, destino permite la excepción para tráfico marcado grat_arp si el control está activo, pero no evita las guardas BR_PROXYARP o BR_PROXYARP_WIFI ni los filtros de egress, estado STP o VLAN. Con vid no cero y BR_NEIGH_VLAN_SUPPRESS usa el flag de VLAN (sin VLAN encontrada, falso), no el de puerto. Configuración de flag VLAN en una VLAN no de puerto devuelve EINVAL; la política de puerto limita a 0..1. El dump de rangos de VLAN evita reunir entradas con flags visibles distintos, incluyendo la nueva excepción. La capacidad de modificar política, la presencia de entrega y el aprendizaje FDB son hechos distintos.


## L019-P — Validación NS/NA antes del proxy ND

La ruta del bridge deja de limitarse a identificar ICMPv6 NS/NA y usa ndisc_check_ns_na antes de linealizar. La fuente nueva (ausente del listado de net/ipv6 de base) y su incorporación en Makefile validan versión 6, siguiente cabecera ICMPv6 directa, hop limit 255, longitud de carga, checksum, code=0, reglas de opciones (longitud no cero y dentro de carga), objetivo y restricciones DAD/NA multicast; devuelve EINVAL, ENOMSG o ENODATA internamente según el fallo concreto. El bridge no procesa como mensaje de vecino válido el que falla estas comprobaciones; no son errno devueltos al emisor por syscall. La longitud de opciones para construir respuesta se calcula de payload_len, evitando tratar relleno L2 como opción. No se concluye rechazo general en todas las rutas IPv6 ni equivalencia de implementación entre kernels.

**Ensayos y límites:** Ensayos aislados bridge en netns inicial/no inicial, cambio durante STP habilitado y con deshabilitación conjunta, resolución de daemon, puerto/VLAN y flags de proxy, tráfico NS/NA válido/inválido y con relleno. No ejecutar pruebas contra red real ni asumir offload.

## Fuentes fijadas

| Ruta | Base | Destino |
|---|---|---|
| `include/net/ndisc.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/net/ndisc.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/net/ndisc.h) |
| `include/uapi/linux/if_bridge.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/if_bridge.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/if_bridge.h) |
| `include/uapi/linux/if_link.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/if_link.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/if_link.h) |
| `net/bridge/br_arp_nd_proxy.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/bridge/br_arp_nd_proxy.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/bridge/br_arp_nd_proxy.c) |
| `net/bridge/br_forward.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/bridge/br_forward.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/bridge/br_forward.c) |
| `net/bridge/br_input.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/bridge/br_input.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/bridge/br_input.c) |
| `net/bridge/br_netlink.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/bridge/br_netlink.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/bridge/br_netlink.c) |
| `net/bridge/br_stp_if.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/bridge/br_stp_if.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/bridge/br_stp_if.c) |
| `net/bridge/br_vlan_options.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/bridge/br_vlan_options.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/bridge/br_vlan_options.c) |
| `net/ipv6/Makefile` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/ipv6/Makefile) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/ipv6/Makefile) |
| `net/ipv6/ndisc_snoop.c` | Ausencia contrastada en directorio | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/ipv6/ndisc_snoop.c) |

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->

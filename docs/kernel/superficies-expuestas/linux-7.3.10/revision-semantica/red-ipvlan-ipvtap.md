# IPVLAN/IPVTAP y TAP: datos, propiedad y retirada

> [Índice semántico](README.md) · [Manifiesto lote 041](lote-041.json) · [Cruce man-pages](man-pages-lote-041.md)

**Corte:** Linux 6.18.66 → 7.3.10. Cotejo estático focalizado; separar identidad UAPI, autoridad, observabilidad, implementación y pruebas. Sin ejecución ni certificación de compatibilidad; no duplicar acreditación de 019/020/039/040.

## L041-D — Búsqueda por dirección y distribución multicast

**Estado:** cambio-de-ruta-interna-y-entrega-local.

ipvlan_addr_lookup separa lookup4 por valor __be32 y lookup6, condicionada por CONFIG_IPV6; ARP lee dirección con get_unaligned en vez de memcpy a u32, y NS ICMPv6 sigue buscando el target para DAD. No atribuir nuevas familias ni cambio de significado de dirección. En L2 no multicast delega L3, multicast externo conserva RX_HANDLER_PASS para master, pero prueba límite antes de clonar y cuenta rx_dropped si no obtiene clon. El worker entrega copia de recepción mediante netif_receive_skb en vez de netif_rx; descarte de backlog y dispositivo no UP usa razones específicas. Pendientes scheduling, RPS, telemetría y comportamiento bajo saturación.

Fuentes: `drivers/net/ipvlan/ipvlan_core.c`, `drivers/net/ipvlan/ipvlan.h`.

## L041-E — Vida del puerto, referencias y cambio de modo

**Estado:** cambio-de-ciclo-de-vida-confirmado-estaticamente.

ipvl_port count pasa de int a refcount_t; init crea o adquiere bajo netdev_lock, guarda ipvlan->port y uninit mantiene referencia temporal al phy_dev durante put. ipvlan_port_get toma RCU y refcount_inc_not_zero; put destruye al último, desregistra rx handler, cancela trabajo antes de devolver referencia de dev y drena backlog. pnodes_lock protege cambios de modo/lista; el alta escribe flags compartidos después de que cambio de modo tenga éxito, antes de añadir pnode. No confundir esta reordenación con atomicidad total. Pendiente concurrencia entre alta/baja, migración, cambio fallido, L3S y referencias.

Fuentes: `drivers/net/ipvlan/ipvlan.h`, `drivers/net/ipvlan/ipvlan_main.c`, `drivers/net/ipvlan/ipvlan_core.c`.

## L041-F — Baja coordinada de IPVLAN e IPVTAP y callback de módulo

**Estado:** cambio-de-retirada-confirmado-estaticamente.

ipvlan_device_event omite PRECHANGEUPPER/CHANGEUPPER, adquiere referencia y mutex; en UNREGISTER marca dying, llama __ipvlan_link_delete o callback __ipvtap_dellink_ptr bajo CONFIG_IPVTAP. Baja usa unregister_netdevice_queue_net y libera mutex antes de unregister_netdevice_many para evitar notifiers anidados bajo pnodes_lock. ipvtap_dellink y ipvlan_link_delete comprueban dying bajo mutex, y el callback IPVTAP retira rx handler y colas; init/exit instala/limpia puntero. Símbolo interno ipvlan_link_delete GPL exportado se sustituye por __ipvlan_link_delete con firma net y EXPORT_SYMBOL, además del puntero; no nueva syscall. Carga modular, dependencias, namespace, lockdep y cierre concurrente con FDs pendientes.

Fuentes: `drivers/net/ipvlan/ipvlan.h`, `drivers/net/ipvlan/ipvlan_main.c`, `drivers/net/ipvlan/ipvtap.c`, `tools/testing/selftests/net/ipvtap_test.sh`.

## L041-G — TAP compartido: cierre de archivo y drenado final

**Estado:** cambio-de-vida-del-recurso-confirmado-estaticamente.

tap_release publica q->sock.file=NULL con WRITE_ONCE antes de tap_put_queue; tap_sock_destruct consume directamente skb del ring y luego ptr_ring_cleanup sin destructor, bajo premisa de último usuario declarada en código. No confundir TAP compartido por MACVTAP/IPVTAP con el driver TUN ni con nueva operación ioctl; include/uapi/linux/if_tun.h es referencia común ya 019. Pendiente probar FDs duplicados, cierre concurrente, colas, callbacks y consumo sin duplicar liberación; no afirmar seguridad global ni ABI de módulos.

Fuentes: `drivers/net/tap.c`, `drivers/net/macvtap.c`, `drivers/net/ipvlan/ipvtap.c`, `include/uapi/linux/if_tun.h`.

## Fuentes fijadas

| Ruta | Base | Destino |
|---|---|---|
| `drivers/net/ipvlan/ipvlan.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/net/ipvlan/ipvlan.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/net/ipvlan/ipvlan.h) |
| `drivers/net/ipvlan/ipvlan_core.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/net/ipvlan/ipvlan_core.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/net/ipvlan/ipvlan_core.c) |
| `drivers/net/ipvlan/ipvlan_main.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/net/ipvlan/ipvlan_main.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/net/ipvlan/ipvlan_main.c) |
| `drivers/net/ipvlan/ipvtap.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/net/ipvlan/ipvtap.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/net/ipvlan/ipvtap.c) |
| `drivers/net/macvtap.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/net/macvtap.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/net/macvtap.c) |
| `drivers/net/tap.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/net/tap.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/net/tap.c) |
| `include/uapi/linux/if_tun.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/if_tun.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/if_tun.h) |
| `tools/testing/selftests/net/ipvtap_test.sh` | Ausente según inventario | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/tools/testing/selftests/net/ipvtap_test.sh) |

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->

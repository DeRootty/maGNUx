# TIPC: medios, temporización y coherencia de proveedores

> [Índice semántico](README.md) · [Evidencia lote 025](lote-025.json) · [TIPC sockets](sockets-tipc.md)

**Alcance:** comparación estática de contratos seleccionados en las dos revisiones fijadas; sin ejecución de los kernels. Los símbolos internos se usan como evidencia de la frontera y no como API pública.

## L025-P — IPv6 deja de ser modular y se adapta medio UDP

IPV6 pasa de tristate a bool; TIPC elimina depends on IPV6 || IPV6=n. udp_media usa directamente ip6_dst_lookup_flow e ipv6_sock_mc_join en compilación IPV6 habilitada, sin ipv6_stub. El medio conserva socket interno mediante struct sock, setup/release del túnel adaptados; en fallo de enable tras crear socket ejecuta synchronize_rcu tras udp_tunnel_sock_release antes de liberar ub. En deshabilitación conserva synchronize_net. No implica que IPv6 esté siempre habilitado o que UDP media exista sin CONFIG_TIPC_MEDIA_UDP; no inferir equivalencia de errores, ausencia de carrera o disponibilidad de bearer sin pruebas.


## L025-Q — Purgas de colas en broadcast y túnel de failover

tipc_bcast_xmit purge ahora tanto pkts como localq al salir. En tipc_link_tnl_prepare, fallos al construir skb, fragmentar, incompatibilidad con TIPC_TUNNEL_ENHANCED y fallo de asignación pasan de return a out, donde se purga tnlq y se continúa el epílogo de FAILOVER_MSG. Implica cambio de drenado/referencias y recuperación interna; no se garantiza que mensajes en tránsito se entreguen ni que no haya reordenamiento, pérdida o repetición observada. Ensayar pares de distintas capacidades, fallos y entrega extremo a extremo.


## L025-R — Longitud de registro monitor antes de extraer cabecera

tipc_mon_rcv comprueba dlen >= dom_rec_len(...,0) antes de leer member_cnt, gen, ack_gen y len; base los leía antes de esa guarda. Conserva límite MAX_MON_DOMAIN y verificaciones de longitud coherente con miembros; descarta entrada demasiado corta sin necesidad de leer campos de la cabecera. state->probing se limpia antes de validar como anteriormente; no atribuir un ACK de aplicación ni un errno a la decisión del monitor. No se reproduce un fallo en ejecución.


## L025-S — Rekeying y error de RNG

tipc_aead_key_generate delega a crypto_stdrng_get_bytes en lugar de obtener/liberar crypto_default_rng a mano; propaga rc del helper, no garantizar equivalencia de errores del proveedor RNG. Programación de rekey: en vez de calcular minutos*60*1000 y msecs_to_jiffies, se calcula en u64 minutos*60*HZ y se acota a MAX_JIFFY_OFFSET, o cero si now. No convertir plazo de encolado en garantía de instante de cambio, distribución/confirmación de clave ni identidad de peers. Confirmar límites efectivos y configuración/arquitectura en ejecución.

**Ensayos y límites:** Ensayar activación y retirada del bearer UDP IPv4/IPv6, fallos de creación, transición failover, entrada de monitor corta y rekeying límites; distinguir resultados observados y estado de colas. El cribado de los 47 archivos directos no constituye revisión completa de todos los medios ni criptografía.

## Fuentes fijadas

| Ruta | Base | Destino |
|---|---|---|
| `include/uapi/linux/tipc_netlink.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/tipc_netlink.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/tipc_netlink.h) |
| `net/ipv6/Kconfig` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/ipv6/Kconfig) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/ipv6/Kconfig) |
| `net/tipc/Kconfig` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/tipc/Kconfig) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/tipc/Kconfig) |
| `net/tipc/bcast.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/tipc/bcast.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/tipc/bcast.c) |
| `net/tipc/crypto.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/tipc/crypto.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/tipc/crypto.c) |
| `net/tipc/link.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/tipc/link.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/tipc/link.c) |
| `net/tipc/monitor.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/tipc/monitor.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/tipc/monitor.c) |
| `net/tipc/netlink.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/tipc/netlink.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/tipc/netlink.c) |
| `net/tipc/udp_media.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/tipc/udp_media.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/tipc/udp_media.c) |

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->

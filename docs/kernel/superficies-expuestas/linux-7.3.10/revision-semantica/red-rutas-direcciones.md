# Direccionamiento IPv4/IPv6, reglas y retirada de rutas

> [Índice semántico](README.md) · [Evidencia lote 019](lote-019.json)

**Alcance:** comparación estática de las dos revisiones fijadas; no se ha ejecutado ninguno de los kernels.

## L019-I — IFLA_INET_CONF: validación y efectos IPv4

Base inet_validate_link_af validaba atributos anidados de configuración IPv4 mediante comprobaciones simples. Destino declara inet_devconf_policy y usa nla_parse: forwarding/proxy_arp y numerosos booleanos 0..1, rp_filter 0..2, arp_ignore 0..8, force_igmp_version 0..3, medium_id s32 mínimo -1 y MC_FORWARDING rechazado. No todos los valores de u32 antes admisibles representan valores válidos ahora; el error depende de política de rango (p. ej. ERANGE) o rechazo, y extack. En inet_set_link_af se conserva aplicación por atributo pero se invoca devinet_conf_post_set: cambios de rp_filter/proxy_arp/ignore_routes_with_linkdown y forwarding generan RTM_NEWNETCONF; al activar forwarding desactiva LRO; ciertos cambios implican rt_cache_flush, incluido forwarding, y route_localnet/accept_local cuando bajan a cero. La ruta sysctl reutiliza el helper para parte de estos efectos pero conserva seguimiento/propagación independiente y no convierte ambos mecanismos en transacción equivalente. El despacho de modificación requiere CAP_NET_ADMIN y la autoridad del destino; no prometer rollback de todo RTM_NEWLINK ante error posterior.


## L019-J — IFA_MC_USERS: contador de usuarios multicast IPv6

La cabecera añade IFA_MC_USERS u32. inet6_fill_ifmcaddr lo emite en RTM_GETMULTICAST junto con IFA_MULTICAST y cacheinfo, usando READ_ONCE(mca_users). mcast.c inicializa a 1 y lo ajusta al incrementar/decrementar usuarios del grupo; se lee un contador del objeto multicast, no una lista de identidades de procesos ni un censo global de sockets. No se afirma que se emita en toda familia o RTM_GETADDR ordinario; el proveedor IPv6 y la rama examinada lo delimitan. Base no lo serializa; ausencia del atributo en respuesta antigua no significa cero. Si no caben los atributos se cancela el mensaje con EMSGSIZE (resultado interno de construcción/dump).


## L019-K — RTA_DEL_REASON: notificación causal de IPv6, no parámetro

Se añade RTA_DEL_REASON u32 con valores UNSPEC=0, EXPIRED=1 y RA_WITHDRAWN=2. En destino la recogida de rutas IPv6 expiradas pasa EXPIRED a fib6_del, y determinados retiros con router advertisement de vida cero pasan RA_WITHDRAWN; el motivo se propaga a inet6_rt_del_notify y al constructor solo si no es UNSPEC. Otros caminos pasan UNSPEC; base no tiene atributo. Es notificación RTM_DELROUTE y no parámetro de solicitud. Verificación de comentario frente al código: rtm_ipv4_policy y rtm_ipv6_policy fijan strict_start_type=RTA_DPORT+1; la nueva posición cae por encima y no posee política de admisión, por lo que validate_nla activa validación estricta y rechaza el tipo NLA_UNSPEC con EINVAL. Los caminos get/dump con validación adicional también tienen listas de atributos admitidos; no extrapolar a parsers legacy de otros mensajes ni asegurar exactamente el mismo retorno ante entrada ya inválida. El consumidor debe interpretar ausencia igual que no especificado, aceptar futuros valores sin reinterpretar por familia, y construir su petición sin copiar literalmente la notificación. Ni toda baja IPv6 tiene motivo ni se encontró emisión IPv4 en estas fuentes. No usar causa recibida como prueba de ausencia de otros eventos.


## L019-L — NHA_DST_PORT: nexthop FDB con puerto UDP

NHA_DST_PORT se añade como be16 de mínimo 1 en la política. rtm_to_nh_config exige NHA_FDB y NHA_GATEWAY simultáneamente cuando se proporciona; si faltan, extack y EINVAL por la rama de error. Se guarda en nh_info solo al crear FDB y se devuelve si no es cero. nexthop_path_fdb_result entrega el puerto del camino; vxlan_fdb_nh_path_select lo transfiere al destino remoto y vxlan_xmit_one usa el puerto remoto o el configurado por defecto si es cero. Base no llevaba ese parámetro del objeto nexthop al camino. No confundir con NDA_PORT de una entrada FDB ni atribuirlo a nexthops IP ordinarios. Requiere proveedor VXLAN y objeto/agrupación válidos, capacidad de modificación RTNL; no se prueba hardware offload, tráfico ni tratamiento de otros túneles.


## L019-M — Dependencias de rutas: búsqueda IPv6 y supresión de prefijos

El nuevo caso de fib6_rule_suppress para lookup_ptr=fib6_table_lookup trata el resultado sin rt6: suprime por longitud del prefijo si no es una ruta RTF_REJECT. La rama previa para rt6 conserva comprobaciones de suppress_prefixlen y suppress_ifgroup y el put del resultado. No es una extensión global de suppress_ifgroup al nuevo camino. En fib6_nh_init, destino comprueba ipv6_mod_enabled y devuelve EAFNOSUPPORT con extack si no está habilitado; esto importa en nexthop de familia IPv6 aunque el código esté compilado, no significa que IPv6 esté siempre disponible por su número. En nexthop la eliminación acumula need_flush y llama fib_flush una vez en ramas de grupo/desregistro; no se concluye equivalencia temporal del caché. Los números FRA de fib_rules.h son idénticos por blob; pruebas de selección, configuración, sincronización y compatibilidad pendientes.

**Ensayos y límites:** Ensayar IFLA_INET_CONF con valores fuera/dentro de rango y captura RTM_NEWNETCONF, dos adhesiones multicast y salida de contador, bajas IPv6 manual/expiración/RA con receptor saturado, RTA_DEL_REASON en altas/bajas y GET estricto, FDB nexthop con/sin gateway/puerto y tráfico aislado, reglas IPv6 con rutas unicast/reject y configuración IPv6 deshabilitada. No son resultados observados.

## Fuentes fijadas

| Ruta | Base | Destino |
|---|---|---|
| `drivers/net/vxlan/vxlan_core.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/net/vxlan/vxlan_core.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/net/vxlan/vxlan_core.c) |
| `include/net/nexthop.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/net/nexthop.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/net/nexthop.h) |
| `include/uapi/linux/fib_rules.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/fib_rules.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/fib_rules.h) |
| `include/uapi/linux/if_addr.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/if_addr.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/if_addr.h) |
| `include/uapi/linux/if_link.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/if_link.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/if_link.h) |
| `include/uapi/linux/nexthop.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/nexthop.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/nexthop.h) |
| `include/uapi/linux/rtnetlink.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/rtnetlink.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/rtnetlink.h) |
| `lib/nlattr.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/lib/nlattr.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/lib/nlattr.c) |
| `net/core/fib_rules.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/core/fib_rules.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/core/fib_rules.c) |
| `net/core/rtnetlink.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/core/rtnetlink.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/core/rtnetlink.c) |
| `net/ipv4/devinet.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/ipv4/devinet.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/ipv4/devinet.c) |
| `net/ipv4/fib_frontend.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/ipv4/fib_frontend.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/ipv4/fib_frontend.c) |
| `net/ipv4/igmp.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/ipv4/igmp.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/ipv4/igmp.c) |
| `net/ipv4/nexthop.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/ipv4/nexthop.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/ipv4/nexthop.c) |
| `net/ipv6/addrconf.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/ipv6/addrconf.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/ipv6/addrconf.c) |
| `net/ipv6/fib6_rules.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/ipv6/fib6_rules.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/ipv6/fib6_rules.c) |
| `net/ipv6/ip6_fib.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/ipv6/ip6_fib.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/ipv6/ip6_fib.c) |
| `net/ipv6/mcast.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/ipv6/mcast.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/ipv6/mcast.c) |
| `net/ipv6/route.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/ipv6/route.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/ipv6/route.c) |
| `include/net/netlink.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/net/netlink.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/net/netlink.h) |
| `include/net/vxlan.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/net/vxlan.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/net/vxlan.h) |

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->

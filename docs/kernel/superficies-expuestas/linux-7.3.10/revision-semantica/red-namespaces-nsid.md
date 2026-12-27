# Red: identidad de namespace, NSID y autoridad

> [Índice semántico](README.md) · [Evidencia lote 019](lote-019.json) · [Lote 009: namespaces y handles](namespaces-visibilidad.md) · [Lote 018: Netlink](sockets-netlink.md)

**Alcance:** comparación estática de las dos revisiones fijadas; no se ha ejecutado ninguno de los kernels.

## L019-A — NSID relativo, asignación solicitada y colisiones

NETNSA_NSID (s32) identifica al peer respecto del namespace del socket, no un identificador global. RTM_NEWNSID exige NSID y referencia por PID o fd (preferencia PID si ambos); sin ellos EINVAL, referencias inválidas devuelven el error del resolvedor. En ambas revisiones una relación previa da EEXIST; una asignación explícita que colisiona transforma ENOSPC en EEXIST. La rama de asignación automática para un NSID negativo sigue usando idr_alloc(0,0). Para NSID no negativo, base calculaba reqid + 1 como extremo exclusivo; destino usa idr_alloc_u32 con mínimo y máximo inclusivo iguales al valor pedido, evitando esa suma en el límite INT_MAX. El helper idr_alloc de base interpreta extremo no positivo como INT_MAX inclusivo. Cambio de implementación del rango, no ampliación demostrada del dominio s32 ni prueba de un nuevo error observable en INT_MAX. El alta se protege por nsid_lock y la notificación de alta se emite tras asignar; RTM_NEWNSID es mutación sujeta a netlink_net_capable(CAP_NET_ADMIN). El fd de nsfs no se sustituye por NSID y la autoridad no deriva del número.


## L019-B — Retirada de peers y RTM_DELNSID

Base recorría los namespaces supervivientes por cada namespace eliminado, buscaba la relación y emitía RTM_DELNSID tras quitarla. Destino marca is_dying al retirar del árbol/lista RCU, recorre una vez por lote de limpieza los IDR de los supervivientes hasta el último capturado, elimina las entradas cuyo peer está muriendo, notifica por cada ID eliminado y destruye después los IDR de los que salen. Se conserva el tipo de notificación, cambia la secuencia/agrupación de la limpieza. Un observador no debe inferir orden total entre distintas bajas, ni que cada notificación entregue todos los eventos, ni que la recepción sea el instante de liberación de toda referencia. Distinguir relación relativa, vida del objeto y evidencia de retirada. No se repite el contrato de referencias activas y setns/nsfs del lote 009.


## L019-C — Consultar un enlace de otro namespace: permiso separado

rtnl_get_net_ns_capable resuelve IFLA_TARGET_NETNSID relativo al namespace del socket y requiere sk_ns_capable CAP_NET_ADMIN en el user namespace propietario del destino: EINVAL si no resuelve, EACCES si carece de autoridad. Ambos caminos, getlink individual y dump, conservan esa guarda antes de elegir el bloqueo de la respuesta en destino. Por eso RTEXT_FILTER_NAME_ONLY (ficha siguiente) no es un permiso nuevo ni una vía de enumeración universal. El get/dump local y el de destino no deben tratarse como la misma frontera; se mantienen políticas del socket, identidad y contexto. La interfaz NS_GET_* de nsfs y el contrato CLONE_NEWNET se remiten al lote 009.

**Ensayos y límites:** Ensayar NSID 0, INT_MAX y negativo automático, colisión, dos relaciones relativas, varios peers eliminados simultáneamente y lectura entre namespaces con/sin CAP_NET_ADMIN en el destino. Confirmar alcance de entrega y orden bajo congestión; no equivalencia de calendario.

## Fuentes fijadas

| Ruta | Base | Destino |
|---|---|---|
| `include/net/net_namespace.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/net/net_namespace.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/net/net_namespace.h) |
| `include/uapi/linux/if_link.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/if_link.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/if_link.h) |
| `include/uapi/linux/net_namespace.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/net_namespace.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/net_namespace.h) |
| `lib/idr.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/lib/idr.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/lib/idr.c) |
| `net/core/net_namespace.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/core/net_namespace.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/core/net_namespace.c) |
| `net/core/rtnetlink.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/core/rtnetlink.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/core/rtnetlink.c) |

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->

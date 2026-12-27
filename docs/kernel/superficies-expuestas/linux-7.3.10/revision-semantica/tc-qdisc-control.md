# Control de tráfico: consulta, notificación y cambio de qdisc

> [Índice semántico](README.md) · [Evidencia lote 023](lote-023.json)

**Alcance:** comparación estática de contratos seleccionados en las dos revisiones fijadas; sin ejecución de los kernels. Los símbolos internos se usan como evidencia de la frontera y no como API pública.

## L023-A — Filtro por interfaz y handle en volcado RTM_GETQDISC

En base tc_dump_qdisc recorría los dispositivos de la red sin utilizar tcm_ifindex y tc_qdisc_dump_ignore no filtraba por tcm_handle. En destino tcm_ifindex distinto de cero fija el cursor de ifindex y el bucle termina si no coincide el dispositivo; tcm_handle distinto de cero exige coincidencia exacta del handle en la raíz y en las qdisc recorridas. Cero conserva el criterio de comodín. Se conservan exclusión de builtin y de invisible salvo TCA_DUMP_INVISIBLE en el caso previsto. No confundir dump multipart con la consulta individual tc_get_qdisc, ni extender el filtro a volcado de clases o notificaciones (paso NULL al filtro). La enumeración por ifindex y cursor de qdisc reanuda el volcado, no crea una instantánea transaccional; una interfaz ausente puede dar un conjunto vacío según camino, no se presupone ENODEV.


## L023-B — Tamaño de mensajes y propagación de errores de clase

tc_fill_qdisc y tc_fill_tclass retornan -EMSGSIZE al deshacer el mensaje por fallo de serialización; antes retornaban -1. tclass_notify, tclass_get_notify y tclass_del_notify ahora propagan el código retornado por tc_fill_tclass, antes lo sustituían por -EINVAL. Cuando hace falta notificación de borrado, su construcción precede a cops->delete: un error de construcción impide llegar al borrado. No extrapolar a todos los emisores qdisc ni identificar el código interno con cada errno final en socket Netlink, donde intervienen multipart, buffer y ACK. Un mensaje serializado no demuestra entrega al suscriptor ni una instantánea consistente.


## L023-C — Diagnóstico extack de injerto offload

qdisc_offload_graft_helper cambia NL_SET_ERR_MSG a NL_SET_ERR_MSG_WEAK cuando falla el injerto y alguna de las qdisc estaba offloaded. Permite conservar el mensaje previo específico del proveedor en lugar de sustituirlo por el genérico de fallo de offload. No añade capacidad de offload ni convierte la advertencia en prueba de que el dispositivo implementó la operación. La evaluación depende de ndo_setup_tc, hardware, driver y extack suministrado.


## L023-D — Desactivación temporal sin reiniciar todas las colas

dev_deactivate_many/dev_deactivate incorporan reset_needed. La parada temporal para injerto raíz, determinados cambios de hijos mq/mqprio/taprio y cambio de tx_queue_len usa false; el cierre del dispositivo sigue usando true. transition_one_qdisc vuelve a agendar la cola TX si queda backlog al reactivar (si corresponde watchdog). El cambio evita el reset general de qdisc que continúan instaladas, no promete conservar paquetes en la disciplina reemplazada, descartes por nuevo límite o transmisión exitosa. Distinguir suspensión, cambio de referencia, purga, cierre y reanudación; todos tienen observables distintos.

**Ensayos y límites:** Ensayar con dos interfaces y varios handles, valores cero/no existentes, root/ingress/invisible, alta y baja concurrentes, clases grandes y buffer pequeño, ACK/dump y suscripción, injerto con error específico de driver, backlog de otra cola durante injerto/cambio de longitud y cierre. No ejecutado.

## Fuentes fijadas

| Ruta | Base | Destino |
|---|---|---|
| `include/uapi/linux/pkt_sched.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/pkt_sched.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/pkt_sched.h) |
| `include/uapi/linux/rtnetlink.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/rtnetlink.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/rtnetlink.h) |
| `net/core/dev.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/core/dev.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/core/dev.c) |
| `net/core/dev.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/core/dev.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/core/dev.h) |
| `net/core/gen_stats.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/core/gen_stats.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/core/gen_stats.c) |
| `net/core/rtnetlink.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/core/rtnetlink.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/core/rtnetlink.c) |
| `net/netlink/af_netlink.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/netlink/af_netlink.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/netlink/af_netlink.c) |
| `net/sched/sch_api.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/sched/sch_api.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/sched/sch_api.c) |
| `net/sched/sch_generic.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/sched/sch_generic.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/sched/sch_generic.c) |
| `net/sched/sch_mq.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/sched/sch_mq.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/sched/sch_mq.c) |
| `net/sched/sch_mqprio.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/sched/sch_mqprio.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/sched/sch_mqprio.c) |
| `net/sched/sch_taprio.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/sched/sch_taprio.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/sched/sch_taprio.c) |

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->

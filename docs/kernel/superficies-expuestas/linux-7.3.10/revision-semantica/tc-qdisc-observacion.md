# Control de tráfico: descartes, contabilidad y cola diferida

> [Índice semántico](README.md) · [Evidencia lote 023](lote-023.json) · [Control RTNL](tc-qdisc-control.md)

**Alcance:** comparación estática de contratos seleccionados en las dos revisiones fijadas; sin ejecución de los kernels. Los símbolos internos se usan como evidencia de la frontera y no como API pública.

## L023-E — Evento qdisc:qdisc_drop y nuevo espacio de motivos

El diff pareado añade el tracepoint qdisc_drop con ifindex (0 si dev nulo), kind, handle, parent, reason y campos de puntero qdisc/txq/skbaddr. Se retiran motivos específicos del enum central como QDISC_OVERLIMIT, QDISC_CONGESTED, CAKE_FLOOD, FQ_BAND_LIMIT/HORIZON_LIMIT/FLOW_LIMIT y DUALPI2_STEP_DROP; el proveedor destino define en el subsistema qdisc GENERIC, OVERLIMIT, CONGESTED, MAXFLOWS, FLOOD_PROTECTION, BAND_LIMIT, HORIZON_LIMIT, FLOW_LIMIT y L4S_STEP_NON_ECN. La evidencia de incorporación del evento es la comparación directa de qdisc.h; el nuevo contenido de dropreason-qdisc.h se verificó en destino, su consulta base 404 por sí sola no acredita ausencia. __tcf_kfree_skb_list reconoce el subsistema, emite el evento y llama a kfree_skb_reason con SKB_DROP_REASON_QDISC_DROP genérico; motivos de clasificador siguen otra rama. No correlacionar por números de enum entre revisiones ni interpretar punteros como identidades públicas estables.


## L023-F — Descarte durante dequeue y atribución diferida

TCQ_F_DEQUEUE_DROPS marca disciplinas que pueden descartar desde dequeue. qdisc_dequeue_drop registra el motivo y encadena al to_free de la raíz si ésta soporta el flag; si no, libera mediante kfree_skb_reason en el camino alternativo. qdisc_run_end extrae la lista cuando corresponde para liberar fuera de la sección de ejecución, y el procesador de lista emite el evento del contrato E. En consecuencia el instante/identidad de traza de liberación no necesariamente coincide con el instante/cola hija que decidió descartar. No afirmar que todo descarte produce exactamente dos eventos ni que suscriptores observan todos los eventos; dependen de rama, configuración, permisos y pérdidas de traza.


## L023-G — Validación GSO de longitud/segmentos y resultado de transmisión

Base qdisc_pkt_len_init estimaba longitud con cabeceras por segmento, sin devolver motivo. Destino qdisc_pkt_len_segs_init devuelve SKB_DROP_REASON_SKB_BAD_GSO cuando fallan las guardas nuevas: cabecera TCP no accesible/offset negativo o longitud TCP inferior al mínimo; UDP L4 sin cabecera accesible; GSO_DODGY con payload no positivo, segmentos sobre GSO_MAX_SEGS o longitud estimada sobre QDISC_PKT_LEN_MAX. En el camino de salida __dev_queue_xmit comprueba ese motivo, incrementa descartes TX, libera skb y devuelve -EINVAL. En ingress la llamada observada no comprueba su retorno: no extender esa conclusión a toda entrada. El contador bstats utiliza longitud estimada y pkt_segs almacenados en qdisc_skb_cb (u16), no consulta allí gso_segs en vivo; las ramas de segmentación de netem/CAKE/TBF inicializan el valor correspondiente. En GSO_DODGY permitido se actualiza shinfo->gso_segs. Diferenciar bytes estimados en cable, segmentos y número de skb en qlen. No demostrar equivalencia de un send exitoso con emisión ni prometer validación de todos los tipos GSO.


## L023-H — Encolado diferido por contención y sysctl qdisc_max_burst

El nuevo camino __dev_xmit_skb para qdisc con lock agrupa skb en defer_list: si ya había productor encargado de procesar la lista se puede retornar NET_XMIT_SUCCESS tras insertarlo, antes del enqueue real. El contador compara con net_hotdata.qdisc_max_burst y al excederlo devuelve NET_XMIT_DROP y libera con SKB_DROP_REASON_QDISC_BURST_DROP. Se añade net.core.qdisc_max_burst (int, 0644, proc_dointvec) en la tabla comparada; no se ha cotejado valor inicial ni toda la autoridad sysctl. La propia implementación documenta carrera entre extraer lista y reiniciar contador, por lo que el valor no es una cota estricta de longitud ni tasa. No extrapolar al camino NOLOCK ni equiparar éxito del enqueue diferido con aceptación final por el scheduler o entrega remota.

**Ensayos y límites:** Ensayar trazas por causa en ambas versiones, correlación root/hijo y pérdida de eventos, formatos tracefs, GSO válido y rechazado, contadores TX y comparación bytes/segmentos/qlen; contención controlada, sysctl y ráfagas (incluida la carrera). El retorno interno no se identifica con errno de cualquier syscall.

## Fuentes fijadas

| Ruta | Base | Destino |
|---|---|---|
| `include/linux/skbuff.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/skbuff.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/skbuff.h) |
| `include/net/dropreason-core.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/net/dropreason-core.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/net/dropreason-core.h) |
| `include/net/dropreason-qdisc.h` | No recuperado (HTTP 404; no prueba de ausencia) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/net/dropreason-qdisc.h) |
| `include/net/dropreason.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/net/dropreason.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/net/dropreason.h) |
| `include/net/sch_generic.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/net/sch_generic.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/net/sch_generic.h) |
| `include/trace/events/qdisc.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/trace/events/qdisc.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/trace/events/qdisc.h) |
| `net/core/dev.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/core/dev.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/core/dev.c) |
| `net/core/sysctl_net_core.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/core/sysctl_net_core.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/core/sysctl_net_core.c) |
| `net/sched/sch_cake.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/sched/sch_cake.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/sched/sch_cake.c) |
| `net/sched/sch_dualpi2.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/sched/sch_dualpi2.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/sched/sch_dualpi2.c) |
| `net/sched/sch_generic.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/sched/sch_generic.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/sched/sch_generic.c) |
| `net/sched/sch_netem.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/sched/sch_netem.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/sched/sch_netem.c) |
| `net/sched/sch_tbf.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/sched/sch_tbf.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/sched/sch_tbf.c) |

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->

# Netem, FQ y DualPI2: emulación, tiempo y medición

> [Índice semántico](README.md) · [Evidencia lote 023](lote-023.json) · [Observación de qdisc](tc-qdisc-observacion.md)

**Alcance:** comparación estática de contratos seleccionados en las dos revisiones fijadas; sin ejecución de los kernels. Los símbolos internos se usan como evidencia de la frontera y no como API pública.

## L023-M — Nueva representación tc_netem_xstats

Se añade struct tc_netem_xstats de siete __u64 (56 bytes por composición), en orden delayed, dropped, corrupted, duplicated, reordered, ecn_marked, allocation_errors. netem_dump_stats los copia con gnet_stats_copy_app: atributo TCA_STATS_APP en contenedor de stats y XSTATS cuando habilitada compatibilidad. Base netem_qdisc_ops no tenía dump_stats. Cada contador se lee READ_ONCE; no es una instantánea consistente del conjunto ni acredita un formato específico de texto de iproute2. Los clientes deben comprobar kind y longitud antes de interpretar el payload; no equiparar ausencia de extensión a valor cero.


## L023-N — Contadores de eventos netem y corrección de ECN

delayed aumenta al encolar por tfifo con delay no cero; reordered al tomar camino de reordenado, corrupted al invertir bit de skb no vacío, duplicated al seleccionar duplicación (antes de clonar), dropped al seleccionar pérdida que no se convierte en marca ECN. Un ECN set_ce exitoso ya no incrementa qdisc_qstats_drop como hacía base, sino ecn_marked. allocation_errors aumenta también por fallos de segmentación, unshare, linearize o checksum_help, no solo por agotamiento de memoria. Una duplicación seleccionada no asegura generación ni entrega de copia, un evento de pérdida puede coexistir con duplicación y no equivale por sí mismo a todos los descartes de cola. Son eventos de emulación, no recuento causal completo de paquetes recibidos.


## L023-O — Corrupción sobre skb completo y errores netem por extack

En la rama de corrupción el nuevo proveedor lineariza skb y, si checksum parcial, intenta completar checksum antes de alterar un bit; el offset se elige sobre skb->len, no solo skb_headlen como en base. Si linearize/checksum_help falla se descarta y se contabiliza allocation_errors; la segmentación GSO y unshare tienen sus propias ramas de error. Para tamaños incorrectos GI/GE, modelo de pérdida desconocido o longitud de atributos inválida conserva EINVAL pero sustituye pr_info por mensajes extack, algunos asociados al atributo. También elimina mensajes informativos genéricos de cambio fallido y versión de módulo. No se garantiza entrega de extack ni igualdad de distribuciones medidas en una VM.


## L023-P — Normalización de timestamps en FQ y ajuste de horizonte

Base utilizaba skb->tstamp directamente para comparar horizonte y definir time_to_send. Destino fq_skb_tstamp_to_mono conserva MONOTONIC, resta offset a TAI y trata como realtime los valores sin esa marca que superan NSEC_PER_SEC * TIME_UPTIME_SEC_MAX. Para el caso pequeño sin marca emite aviso rate-limited e interpreta como MONOTONIC (compatibilidad con productores BPF antiguos). La comparación de horizonte se hace en tiempo monotónico; si cap en vez de drop, convierte fecha límite al dominio de skb. Un timestamp antiguo o cero no se equipara a una garantía de envío en plazo. La heurística para fecha sin marca y cambios de reloj deben probarse; no extender a todos los qdisc o APIs de timestamp.


## L023-Q — Reajuste del temporizador FQ y cabeza de DualPI2

En FQ, después de insertar skb con timestamp más temprano que flow->time_next_packet, si flujo throttled y flow_max_rate == ~0UL, fq_flow_adjust_timer actualiza su posición de árbol delayed o lo saca de throttled y actualiza el indicador de próximo flujo cuando corresponde. No se aplica esa rama si el límite de ritmo por flujo está activo. En DualPI2, después de reducir límite y retirar skb, destino recomputa c_head_ts y l_head_ts con las cabezas resultantes. Ambas revisiones contienen DualPI2: no se clasifica como nueva disciplina. Estos cambios conciernen a decisión temporal y estadísticas, no acreditan deadlines ni latencia L4S real.

**Ensayos y límites:** Ensayar muestras de netem puro y mezclado con ECN, duplicación y errores de recursos, skb fragmentados/GSO, estructura y estadísticas genéricas/extendidas; FQ con relojes monotónico, realtime, TAI y timestamps heredados, horizon cap/drop, flujo con y sin rate limit; DualPI2 limit shrink y cabezas vacías. Sin ejecución ni calibración estadística.

## Fuentes fijadas

| Ruta | Base | Destino |
|---|---|---|
| `include/linux/skbuff.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/skbuff.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/skbuff.h) |
| `include/uapi/linux/gen_stats.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/gen_stats.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/gen_stats.h) |
| `include/uapi/linux/pkt_sched.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/pkt_sched.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/pkt_sched.h) |
| `net/core/gen_stats.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/core/gen_stats.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/core/gen_stats.c) |
| `net/sched/sch_api.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/sched/sch_api.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/sched/sch_api.c) |
| `net/sched/sch_dualpi2.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/sched/sch_dualpi2.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/sched/sch_dualpi2.c) |
| `net/sched/sch_fq.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/sched/sch_fq.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/sched/sch_fq.c) |
| `net/sched/sch_netem.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/sched/sch_netem.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/sched/sch_netem.c) |

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->

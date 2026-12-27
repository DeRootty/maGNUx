# CAKE y qdisc multicolas

> [Índice semántico](README.md) · [Evidencia lote 023](lote-023.json) · [Control RTNL](tc-qdisc-control.md)

**Alcance:** comparación estática de contratos seleccionados en las dos revisiones fijadas; sin ejecución de los kernels. Los símbolos internos se usan como evidencia de la frontera y no como API pública.

## L023-I — Registro de cake_mq y requisitos de topología

En base se registra cake; destino también registra kind cake_mq y alias de módulo, usando mq_init_common para crear una qdisc CAKE por cola TX y compartir la configuración raíz. mq_init_common exige parent TC_H_ROOT y dispositivo multiqueue (EOPNOTSUPP si no), y asignación exitosa de los hijos (ENOMEM si falla). Kconfig y Makefile se mantienen idénticos por blob en la selección; el nuevo kind se incorpora en el proveedor CAKE existente, no es un syscall ni una garantía de que toda configuración lo tenga disponible. No inferir creación en equipo real sin soporte, privilegios y módulos.


## L023-J — Configuración común, injerto y autorate

cake_mq_change actualiza la configuración raíz y recorre los hijos para reconfigurarlos; cake_mq_graft devuelve EOPNOTSUPP al reemplazar hijos y cake_change devuelve EOPNOTSUPP al intentar reconfigurar un CAKE cuya configuración es compartida. Los mensajes extack distinguen esos rechazos. TCA_CAKE_AUTORATE distinto de cero se rechaza EOPNOTSUPP en configuración compartida, no en todo CAKE. La configuración raíz no constituye compromiso transaccional sobre la transmisión concurrente de todas las colas. No generalizar a otros kind mq ni a offload.


## L023-K — Reparto de tasa y atributo ACTIVE_QUEUES

En CAKE con configuración compartida y rate_ns no cero, al dequeuing y transcurrido sync_time (inicializado en 200 microsegundos), cuenta la cola propia y otras con qlen o last_active posterior al chequeo anterior; divide rate_bps por ese número si mayor de uno, reconfigura tasa local y guarda active_queues. Se añade TCA_CAKE_STATS_ACTIVE_QUEUES al final del enum de estadísticas antes de su máximo: u32 emitido en cake_dump_stats, inicializado a cero también en CAKE no compartida, no prueba de inactividad. Describe última estimación local, no número instantáneo global ni garantía de reparto equitativo, tasa o latencia. El dump de la raíz cake_mq agrega estadísticas genéricas de sus colas y devuelve opciones comunes; no confundirlo con la estadística específica de un hijo.


## L023-L — Agregación de estadísticas de MQ y MQPRIO por cola

mq_dump_common y mqprio_dump agregan contadores temporales bajo RCU, usando gnet_stats_add_basic con lectura concurrente y qdisc_qlen_lockless, en lugar de adquirir secuencialmente los locks de cada hijo y sumar directamente al root. Actualizan bstats del root bajo lock y qstats mediante WRITE_ONCE. En mqprio_dump_class_stats se usa copia local de tc_to_txq.combined y qlen local (más qstats.qlen), en vez de acumular dentro de la qlen de la qdisc que se está consultando. Distintas colas se observan en momentos distintos; ni la nueva ni la antigua lectura constituyen snapshot global. No inferir atomicidad, consistencia de contadores hardware ni igualdad a suma medida por suscriptor.

**Ensayos y límites:** Ensayar cake y cake_mq en dispositivo mono/multi TX, creación/destrucción, configuración padre e hijo, autorate, doble carga asincrónica con muestras de ACTIVE_QUEUES, rate cero y limitado, agregados MQ/MQPRIO por clase y cola incluyendo cambios concurrentes. Sin evaluación de rendimiento.

## Fuentes fijadas

| Ruta | Base | Destino |
|---|---|---|
| `include/linux/netdevice.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/netdevice.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/netdevice.h) |
| `include/net/sch_generic.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/net/sch_generic.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/net/sch_generic.h) |
| `include/uapi/linux/pkt_sched.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/pkt_sched.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/pkt_sched.h) |
| `net/core/gen_stats.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/core/gen_stats.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/core/gen_stats.c) |
| `net/sched/Kconfig` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/sched/Kconfig) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/sched/Kconfig) |
| `net/sched/Makefile` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/sched/Makefile) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/sched/Makefile) |
| `net/sched/sch_cake.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/sched/sch_cake.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/sched/sch_cake.c) |
| `net/sched/sch_mq.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/sched/sch_mq.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/sched/sch_mq.c) |
| `net/sched/sch_mqprio.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/sched/sch_mqprio.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/sched/sch_mqprio.c) |

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->

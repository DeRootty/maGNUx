# RDS: establecimiento multipath, TCP y orden de transferencia

> [Índice semántico](README.md) · [Evidencia lote 026](lote-026.json) · [RDS control](sockets-rds-control.md)

**Alcance:** comparación estática focalizada de las dos revisiones fijadas; no se ejecutaron los kernels. Los símbolos internos son evidencia de la frontera, no API pública.

## L026-L — Negociación sin espera y activación coordinada de rutas

Base calcula hash para varios caminos aún sin negociación y, en ciertos envíos bloqueantes, espera c_npaths o usa la ruta cero al no poder esperar. Destino usa ruta cero hasta conocer capacidad del peer, inicia reconexión/probe cuando corresponde y elimina esa espera específica. En recepción de negociación con ampliación a más caminos captura cp_next_tx_seq de ruta cero bajo su lock; antes de transmitir por otras rutas comprueba que la cola de retransmisión y la pendiente de cero hayan alcanzado ese umbral. Registra reintentos mprds_catchup_tx0_retries en RDS_INFO_COUNTERS. Esto cambia planificación y cantidad de registros observables (no su layout UAPI), no demuestra ausencia universal de reordenamiento, entrega ni plazo de negociación.


## L026-M — Identificación de ruta TCP y conexión aceptada retenida

La negociación anuncia capacidad de identificar camino por puerto TCP de origen (RDS_EXTHDR_SPORT_IDX); con esa capacidad se usa la correspondencia puerto/ruta, sin ella se examinan caminos disponibles como antes. El iniciador reserva puertos del rango local por grupos y puede agotar intentos de bind; el cambio afecta a la ruta de conexión interna, no crea opciones de aplicación ni un errno universal de sendmsg. Si el aceptador no encuentra slot, preserva el socket TCP aceptado en el estado por netns, retorna ENOBUFS internamente y reintenta cuando se anuncia disponibilidad; la base cerraba la conexión rechazada. Puede preservar datos ya reconocidos por TCP. No equiparar ACK de TCP, slot de transporte y entrega al consumidor RDS. Ensayar pares antiguos/nuevos, rangos restringidos, cambios de camino y teardown.


## L026-N — Trabajo ordenado por camino y fallback de recursos

Destino asigna workqueue ordenada por camino, con fallback a rds_wq si no puede crearla; ajusta número de caminos al transporte finalmente seleccionado y destruye las colas privadas en liberación. Reintento, conexión, recepción y congestión pasan a encolarse en cp_wq en rutas examinadas. Orden local no equivale a exclusión global, latencia o garantía de CPU; el fallback impide exigir una cola privada siempre. Probar presión de recursos, cambio de transporte loopback, cancelación y salida bajo carga y concurrencia.


## L026-O — Cierre interno TCP y drenado de recepción

Al apagar transporte TCP, destino usa SHUT_WR, intenta procesar recepción pendiente y espera estados compatibles con cierre de la otra dirección y cola vacía en rondas acotadas (hasta 50 esperas de 100 ms), antes de retirar callbacks. Actualiza último ACK y retira elementos ya reconocidos. La base apagaba ambas direcciones sin ese drenado. El camino contempla que se agote la espera; el número de rondas no es una cota estricta de latencia de sistema ni garantía de entrega RDS. Ensayar cierre y reconexión bajo tráfico, pérdida, temporización y peer no cooperativo.


## L026-P — Límite de recepción y selección de copia TCP

El límite de envío RDS_MAX_MSG_SIZE de 1 MiB ya existía; destino lo comprueba también contra longitud anunciada en recepción TCP antes de acumular el mensaje, inicia caída del camino y drena/descarta el resto mientras se apaga. Cambia la conducta ante entrada fuera del contrato, sin deducir un errno concreto del socket remoto. Se alterna copia y clonación de skb según fragmentos legibles y relación tamaño/truesize; fragmentos no legibles se clonan. El cambio limita retención en rutas seleccionadas, no certifica el consumo máximo de memoria total ni una garantía exacta de copia cero o latencia.

**Ensayos y límites:** Comprobar negociación con dos versiones, fan-out y ruta cero, reintentos bajo presión, retención temporal, conexión por netns, orden y cierre, además de contadores y entrega extremo a extremo. No confundir éxito en transporte con consumo de aplicación.

## Fuentes fijadas

| Ruta | Base | Destino |
|---|---|---|
| `net/rds/cong.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/rds/cong.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/rds/cong.c) |
| `net/rds/connection.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/rds/connection.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/rds/connection.c) |
| `net/rds/ib_recv.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/rds/ib_recv.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/rds/ib_recv.c) |
| `net/rds/ib_send.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/rds/ib_send.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/rds/ib_send.c) |
| `net/rds/rds.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/rds/rds.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/rds/rds.h) |
| `net/rds/recv.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/rds/recv.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/rds/recv.c) |
| `net/rds/send.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/rds/send.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/rds/send.c) |
| `net/rds/stats.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/rds/stats.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/rds/stats.c) |
| `net/rds/tcp.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/rds/tcp.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/rds/tcp.c) |
| `net/rds/tcp.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/rds/tcp.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/rds/tcp.h) |
| `net/rds/tcp_connect.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/rds/tcp_connect.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/rds/tcp_connect.c) |
| `net/rds/tcp_listen.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/rds/tcp_listen.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/rds/tcp_listen.c) |
| `net/rds/tcp_recv.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/rds/tcp_recv.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/rds/tcp_recv.c) |
| `net/rds/tcp_send.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/rds/tcp_send.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/rds/tcp_send.c) |
| `net/rds/threads.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/rds/threads.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/rds/threads.c) |

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->

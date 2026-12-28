# MPTCP: flujo de datos, splice y presión de memoria

> [Índice semántico](README.md) · [Evidencia lote 027](lote-027.json) · [Gestión MPTCP](sockets-mptcp-gestion.md)

**Alcance:** comparación estática focalizada de las dos revisiones fijadas; no se ejecutaron los kernels. Los símbolos internos son evidencia de la frontera, no API pública.

## L027-M — Nueva ruta de lectura mediante splice

Base carece de los hooks propios read_sock y splice_read; destino los registra para IPv4 e IPv6. La ruta socket a pipe rechaza posición no cero con ESPIPE, lectura de listener o socket no conectado según estado con ENOTCONN, y falta de datos sin tiempo de espera con EAGAIN si no procede devolver EOF o error. Cuando ya hubo transferencia, prevalece el número positivo de bytes transferidos. La lectura avanza por bytes consumidos, preserva desplazamiento de remanentes y ajusta espacio/limpieza de recepción. No se afirma zero-copy extremo a extremo, soporte de todos los flags ni equivalencia con read ante cierre, señales y contención del pipe.


## L027-N — Backlog MPTCP y política de presión de memoria

Destino introduce cola backlog para datos cuando el socket MPTCP tiene propietario de usuario. El límite calculado emplea rcvbuf más la mitad de rcvbuf y 64 KiB, acotado a UINT_MAX; la condición compara backlog_len existente con el límite y tiene excepción de fallback. No es un límite duro de todas las asignaciones. Se agrupan buffers contiguos de mismo subflujo y, bajo presión, puede podarse la cola fuera de orden; la ruta de fallback puede descartar ciertos datos en opciones con ACK programado, sin equiparar ACK puro, FIN, RST o segmentos ya reconocidos. Nuevos contadores RcvPruned, OFOPruned y BacklogDrop ayudan a observar resultados, no demuestran entrega ni cuantifican por sí solos bytes perdidos.


## L027-O — Ajuste de buffer, RTT y ventana anunciada

Se ajusta rcvspace a muestras de distintos subflujos y el RTT menor, con estimación suavizada de proporciones de escalado. El ajuste de SO_RCVBUF recurre a tcp_set_rcvbuf en subflujo. Se cambia la actualización de ventana a partir de la cabecera TCP recibida (escalada salvo SYN) frente a snd_wnd. El arranque del RTO emplea sysctls y acotaciones; es evidencia de control adaptativo, no de una cota temporal o rendimiento garantizado. Verificar pérdida, heterogeneidad de rutas, sincronización y sysctls.


## L027-P — MSG_EOR y retransmisión

Destino conserva MSG_EOR entre flags admitidos internamente, marca último fragmento de datos y evita fusionar sobre el límite marcado; al enviar la última parte se marca el skb TCP. No convierte SOCK_STREAM en SOCK_SEQPACKET. Se amplía la retransmisión para iterar fragmentos, reevaluar ACK y contabilizar bytes_retrans. No se deduce atomicidad de mensajes, garantía de retransmisión exhaustiva, entrega remota ni latencia acotada; comprobar transferencias parciales, EOR y concurrencia.

**Ensayos y límites:** Ensayar splice en ambos sentidos por separado, retorno corto/pipe lleno/EOF/timeout, integridad de datos, presión, retransmisión, EOR y fallback; no se ejecutaron ensayos.

## Fuentes fijadas

| Ruta | Base | Destino |
|---|---|---|
| `net/ipv4/tcp.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/ipv4/tcp.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/ipv4/tcp.c) |
| `net/mptcp/mib.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/mptcp/mib.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/mptcp/mib.c) |
| `net/mptcp/mib.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/mptcp/mib.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/mptcp/mib.h) |
| `net/mptcp/options.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/mptcp/options.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/mptcp/options.c) |
| `net/mptcp/protocol.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/mptcp/protocol.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/mptcp/protocol.c) |
| `net/mptcp/protocol.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/mptcp/protocol.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/mptcp/protocol.h) |
| `net/mptcp/sockopt.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/mptcp/sockopt.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/mptcp/sockopt.c) |
| `net/mptcp/subflow.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/mptcp/subflow.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/mptcp/subflow.c) |
| `net/socket.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/socket.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/socket.c) |
| `tools/testing/selftests/net/mptcp/mptcp_connect.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/tools/testing/selftests/net/mptcp/mptcp_connect.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/tools/testing/selftests/net/mptcp/mptcp_connect.c) |
| `tools/testing/selftests/net/mptcp/mptcp_connect.sh` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/tools/testing/selftests/net/mptcp/mptcp_connect.sh) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/tools/testing/selftests/net/mptcp/mptcp_connect.sh) |
| `tools/testing/selftests/net/mptcp/mptcp_connect_splice.sh` | No figura en el inventario directo de esta revisión | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/tools/testing/selftests/net/mptcp/mptcp_connect_splice.sh) |

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->

# TCP: representación de información, buffers y contabilidad

> [Índice semántico](README.md) · [Evidencia lote 018](lote-018.json)

## L018-L — TCP_INFO: redistribución ABI de la cola de tcp_info

El selector TCP_INFO conserva el camino de tcp_get_info y recorte a min(len, sizeof(info)); la longitud no basta para distinguir la nueva representación. En base, detrás de tcpi_received_ce_bytes se sitúan dos __u16: tcpi_accecn_fail_mode y tcpi_accecn_opt_seen. Destino los reemplaza por un grupo de __u32 bitfields: tcpi_ecn_mode:2, tcpi_accecn_opt_seen:2, tcpi_accecn_fail_mode:4 y tcpi_options2:24. Se añaden valores de modo ECN (disabled, RFC3168, ACCECN, pending) que tcp_get_info asigna según estado; tcpi_options2 queda sin asignación explícita en la ruta puesta a cero. No se presupone que consumidores con cabecera base interpreten los bits de destino.

**Sondeo reproducible de compilación local**, no ejecución del kernel: GCC 14.2.0 x86-64, compilación separada incluyendo el linux/tcp.h exacto de cada fuente, dependencias de tipos del host. sizeof(struct tcp_info)=280 y el final de tcpi_received_ce_bytes está a offset 276 en ambas. Al poner fail_mode=5, opt_seen=2, y en destino ecn_mode=3, los cuatro bytes a partir de 276 son respectivamente 05 00 02 00 y 5b 00 00 00 (endianness del host). Demuestra colisión de tamaño y diferencia de codificación en ese perfil; no certifica ILP32, x32, otras arquitecturas ni datos negociados reales. En el manifiesto se conserva el programa mínimo y salida.

## L018-M — SO_RCVBUF/SO_RCVBUFFORCE: efecto en ventana TCP

__sock_set_rcvbuf conserva duplicación limitada del valor, mínimo del buffer y bloqueo del usuario; SO_RCVBUF usa límite sysctl_rmem_max y SO_RCVBUFFORCE exige CAP_NET_ADMIN mediante sockopt_capable. En destino, después de escribir sk_rcvbuf, si hay socket y callback set_rcvbuf lo invoca con ese valor efectivo. inet_stream_ops e inet6_stream_ops lo enlazan a tcp_set_rcvbuf, que calcula tcp_win_from_space y llama a tcp_set_window_clamp, incluido ajuste de umbral si se reduce el límite. Por tanto la misma opción y tamaño pueden modificar además la ventana de recepción bajo el protocolo TCP; la llamada no convierte errores internos de tcp_set_window_clamp en retorno del setsockopt (callback void). No atribuir el mismo efecto a UDP ni a sockets cuyo callback no existe. No prometer igualdad de latencia, rendimiento o ventana publicitada real.

## L018-N — Contabilidad de memoria y aceptación: política por namespace

Se introduce net/core/bypass_prot_mem (0..1, modo 0644 en tabla por netns, puntero ajustado al duplicar tabla). sk_alloc fija sk_bypass_prot_mem a partir del valor del namespace en la creación; al reservar/contabilizar/reclamar memoria las guardas nuevas eluden la contabilidad global del protocolo cuando ese flag está activo, sin eliminar las comprobaciones y cargos memcg de las rutas examinadas. No se presume cambio retroactivo para sockets vivos, ni ausencia de otros límites. En destino __inet_accept, si mem_cgroup_sockets_enabled, asocia memcg al nuevo socket y __sk_charge contabiliza forward_alloc y rmem más el objeto de caché; el comentario delimita que todavía no se ha aceptado y no necesita sk_wmem_queued. El momento de contabilización puede depender de configuración y perfil, no se postula autorización automática ni nueva syscall.

## L018-O — Bind IP: deshacer reserva ante rechazo BPF y notificación de escritura

En rechazo de BPF_CGROUP_RUN_PROG_INET4_POST_BIND después de seleccionar puerto, base borra inet_saddr/inet_rcv_saddr antes de put_port; destino llama primero a put_port. En IPv6 se invierte análogamente el orden de restauración ipv6only y reset_saddr frente a put_port. El rechazo sigue siendo rechazo; no se confunde el error con una prueba de ausencia de recursos transitorios. En sock_def_write_space_wfree se pasa wmem_alloc al helper __sock_writeable para la decisión de despertar en lugar de releer sock_writeable; se mantiene propósito de exigir progreso de escritor. Son cambios de orden y concurrencia, no garantías de atomicidad de bind, ni cota temporal de notificación. UDP cambia también colas/estadísticas y contabilidad (observación de ruta, no cierre exhaustivo de recepción UDP).

**Ensayos y límites:** Validar binarios de cabecera antigua/nueva con getsockopt TCP_INFO, layouts compat, ECN negociado, RCVBUF/FORCE y ventana observada, cgroups/netns, memoria en accept y reserva, rechazo post-bind BPF y puertos, poll/epoll con escritores y colas UDP. El sondeo local es de estructura compilada, no ejecución de 6.18.66/7.3.10.

## Fuentes fijadas

| Ruta | Base | Destino |
|---|---|---|
| `include/linux/net.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/net.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/net.h) |
| `include/net/netns/core.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/net/netns/core.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/net/netns/core.h) |
| `include/net/sock.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/net/sock.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/net/sock.h) |
| `include/net/tcp.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/net/tcp.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/net/tcp.h) |
| `include/uapi/asm-generic/socket.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/asm-generic/socket.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/asm-generic/socket.h) |
| `include/uapi/linux/tcp.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/tcp.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/tcp.h) |
| `net/core/sock.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/core/sock.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/core/sock.c) |
| `net/core/sysctl_net_core.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/core/sysctl_net_core.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/core/sysctl_net_core.c) |
| `net/ipv4/af_inet.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/ipv4/af_inet.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/ipv4/af_inet.c) |
| `net/ipv4/tcp.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/ipv4/tcp.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/ipv4/tcp.c) |
| `net/ipv4/tcp_input.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/ipv4/tcp_input.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/ipv4/tcp_input.c) |
| `net/ipv4/tcp_output.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/ipv4/tcp_output.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/ipv4/tcp_output.c) |
| `net/ipv4/udp.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/ipv4/udp.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/ipv4/udp.c) |
| `net/ipv6/af_inet6.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/ipv6/af_inet6.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/ipv6/af_inet6.c) |
| `net/ipv6/udp.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/ipv6/udp.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/ipv6/udp.c) |

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->

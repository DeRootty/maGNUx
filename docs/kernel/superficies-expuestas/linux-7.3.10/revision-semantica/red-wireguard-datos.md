# WireGuard: ciclo de datos, sockets, RCU y pruebas

> [Índice semántico](README.md) · [Manifiesto lote 038](lote-038.json) · [Cruce man-pages](man-pages-lote-038.md)

**Corte:** Linux 6.18.66 → 7.3.10. Deltas del proveedor WireGuard, no certificación criptográfica ni equivalencia de tiempos. Cotejo estático focalizado; sin ejecución, certificación de compat ni validación de hardware.

## L038-F — AllowedIPs: retirada individual mediante kfree_rcu

**Estado:** cambio-de-liberacion-confirmado-estaticamente.

allowedips.c conserva trie, inserción, búsqueda y reserva de nodos en node_cache. La retirada individual de nodo y padre condensado pasa de call_rcu con callback node_free_rcu y kmem_cache_free a kfree_rcu(node/parent,rcu). Liberación de raíz completa conserva root_free_rcu y kmem_cache_free, así como creación/destrucción del cache. Ajuste del mecanismo de liberación diferida, no cambio observado de CIDR o regla de búsqueda; pendiente compatibilidad del allocator, RCU, vida de peer, teardown y ensayos concurrentes.

Fuentes: `drivers/net/wireguard/allowedips.c`, `drivers/net/wireguard/allowedips.h`, `drivers/net/wireguard/peer.c`, `drivers/net/wireguard/selftest/allowedips.c`, `include/linux/slab.h`.

## L038-G — Noise y cookies: adaptación a interfaz BLAKE2s

**Estado:** adaptacion-interna-confirmada-estaticamente.

cookie.c y noise.c cambian blake2s_state por blake2s_ctx y el orden de argumentos de blake2s a clave/longitud, mensaje/longitud, salida/longitud; conservan longitudes en llamadas visibles, secuencia de HMAC, mezcla de hash y construcción de cookie según familia/dirección/puerto. keypair_create adopta kzalloc_obj; peerlookup usa kvmalloc_obj y ratelimiter kvzalloc_objs preservando ramas de fallo. messages.h, noise.h, peer.c, send.c y timers.c idénticos. No implica identidad criptográfica de bibliotecas o vectores, ni nuevo algoritmo; verificación de proveedor y pruebas criptográficas pendientes.

Fuentes: `drivers/net/wireguard/cookie.c`, `drivers/net/wireguard/noise.c`, `drivers/net/wireguard/noise.h`, `drivers/net/wireguard/messages.h`, `drivers/net/wireguard/peerlookup.c`, `drivers/net/wireguard/ratelimiter.c`, `drivers/net/wireguard/peer.c`, `drivers/net/wireguard/send.c`, `drivers/net/wireguard/timers.c`, `include/linux/slab.h`.

## L038-H — Socket UDP, ruta IPv6 y longitud de recepción

**Estado:** adaptacion-de-proveedor-con-equivalencia-localizada.

socket.c cambia ipv6_stub->ipv6_dst_lookup_flow por ip6_dst_lookup_flow y los helpers de setup/release reciben struct sock directamente; conserva creación IPv4, IPv6 si habilitado, mismo puerto y reintento EADDRINUSE en puerto dinámico, limpieza del socket IPv4 si falla IPv6. receive.c usa udp_get_len_short: helper retorna ntohs(uh->len), conserva verificación de mínimo cabecera y máximo bytes disponibles, no adopta udp_get_len con longitud GSO extendida. Distinguir sockets del kernel de syscalls de sockets del usuario; pendiente vida del socket, netns, pérdida, endpoint roaming, recursos, versión IPv6 y autoridad efectiva.

Fuentes: `drivers/net/wireguard/socket.c`, `drivers/net/wireguard/socket.h`, `drivers/net/wireguard/receive.c`, `drivers/net/wireguard/send.c`, `include/linux/udp.h`, `include/net/udp_tunnel.h`, `include/net/ipv6.h`, `net/ipv4/udp_tunnel_core.c`, `net/ipv6/ip6_udp_tunnel.c`.

## L038-I — Pruebas del proveedor y configuración

**Estado:** equivalencia-de-pruebas-localizada-sin-ejecucion.

netns.sh y qemu/Makefile idénticos; selftest/allowedips y counter modifican asignaciones tipadas (y espacio en comparación CIDR 129), ratelimiter idéntico. qemu/kernel.config cambia PROC_SYSCTL a SYSCTL y representa dos opciones panic mediante 1 en vez de y; no garantiza que arranque o pasen los ensayos. device.c, main.c, queueing.c/h y timers.h idénticos; las fuentes de pruebas son evidencia de intención, no ejecución. Pendiente herramientas wg/ip, kernel configurado, namespaces, fallos de memoria, handshake, RCU, datos y compat.

Fuentes: `drivers/net/wireguard/selftest/allowedips.c`, `drivers/net/wireguard/selftest/counter.c`, `drivers/net/wireguard/selftest/ratelimiter.c`, `tools/testing/selftests/wireguard/netns.sh`, `tools/testing/selftests/wireguard/qemu/Makefile`, `tools/testing/selftests/wireguard/qemu/kernel.config`, `drivers/net/wireguard/device.c`, `drivers/net/wireguard/main.c`, `drivers/net/wireguard/queueing.c`, `drivers/net/wireguard/queueing.h`, `drivers/net/wireguard/timers.h`.

## Fuentes fijadas

| Ruta | Base | Destino |
|---|---|---|
| `drivers/net/wireguard/allowedips.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/net/wireguard/allowedips.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/net/wireguard/allowedips.c) |
| `drivers/net/wireguard/allowedips.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/net/wireguard/allowedips.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/net/wireguard/allowedips.h) |
| `drivers/net/wireguard/cookie.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/net/wireguard/cookie.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/net/wireguard/cookie.c) |
| `drivers/net/wireguard/device.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/net/wireguard/device.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/net/wireguard/device.c) |
| `drivers/net/wireguard/main.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/net/wireguard/main.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/net/wireguard/main.c) |
| `drivers/net/wireguard/messages.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/net/wireguard/messages.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/net/wireguard/messages.h) |
| `drivers/net/wireguard/noise.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/net/wireguard/noise.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/net/wireguard/noise.c) |
| `drivers/net/wireguard/noise.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/net/wireguard/noise.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/net/wireguard/noise.h) |
| `drivers/net/wireguard/peer.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/net/wireguard/peer.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/net/wireguard/peer.c) |
| `drivers/net/wireguard/peerlookup.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/net/wireguard/peerlookup.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/net/wireguard/peerlookup.c) |
| `drivers/net/wireguard/queueing.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/net/wireguard/queueing.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/net/wireguard/queueing.c) |
| `drivers/net/wireguard/queueing.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/net/wireguard/queueing.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/net/wireguard/queueing.h) |
| `drivers/net/wireguard/ratelimiter.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/net/wireguard/ratelimiter.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/net/wireguard/ratelimiter.c) |
| `drivers/net/wireguard/receive.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/net/wireguard/receive.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/net/wireguard/receive.c) |
| `drivers/net/wireguard/selftest/allowedips.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/net/wireguard/selftest/allowedips.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/net/wireguard/selftest/allowedips.c) |
| `drivers/net/wireguard/selftest/counter.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/net/wireguard/selftest/counter.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/net/wireguard/selftest/counter.c) |
| `drivers/net/wireguard/selftest/ratelimiter.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/net/wireguard/selftest/ratelimiter.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/net/wireguard/selftest/ratelimiter.c) |
| `drivers/net/wireguard/send.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/net/wireguard/send.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/net/wireguard/send.c) |
| `drivers/net/wireguard/socket.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/net/wireguard/socket.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/net/wireguard/socket.c) |
| `drivers/net/wireguard/socket.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/net/wireguard/socket.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/net/wireguard/socket.h) |
| `drivers/net/wireguard/timers.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/net/wireguard/timers.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/net/wireguard/timers.c) |
| `drivers/net/wireguard/timers.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/net/wireguard/timers.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/net/wireguard/timers.h) |
| `include/linux/slab.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/slab.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/slab.h) |
| `include/linux/udp.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/udp.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/udp.h) |
| `include/net/ipv6.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/net/ipv6.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/net/ipv6.h) |
| `include/net/udp_tunnel.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/net/udp_tunnel.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/net/udp_tunnel.h) |
| `net/ipv4/udp_tunnel_core.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/ipv4/udp_tunnel_core.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/ipv4/udp_tunnel_core.c) |
| `net/ipv6/ip6_udp_tunnel.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/ipv6/ip6_udp_tunnel.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/ipv6/ip6_udp_tunnel.c) |
| `tools/testing/selftests/wireguard/netns.sh` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/tools/testing/selftests/wireguard/netns.sh) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/tools/testing/selftests/wireguard/netns.sh) |
| `tools/testing/selftests/wireguard/qemu/Makefile` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/tools/testing/selftests/wireguard/qemu/Makefile) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/tools/testing/selftests/wireguard/qemu/Makefile) |
| `tools/testing/selftests/wireguard/qemu/kernel.config` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/tools/testing/selftests/wireguard/qemu/kernel.config) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/tools/testing/selftests/wireguard/qemu/kernel.config) |

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->

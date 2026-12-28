# SCTP: asociación, bind, accept y peeloff

> [Índice semántico](README.md) · [Evidencia lote 027](lote-027.json) · [Autenticación SCTP](sockets-sctp-auth.md)

**Alcance:** comparación estática focalizada de las dos revisiones fijadas; no se ejecutaron los kernels. Los símbolos internos son evidencia de la frontera, no API pública.

## L027-D — Conservación de un bind previo al fallar la incorporación de dirección

En destino se distingue si sp->bind_hash ya estaba presente antes de obtener el puerto. Si se produce error en la incorporación de dirección, se libera el puerto solo cuando no existía vinculación previa. Base lo liberaba incondicionalmente en esa ruta. No se garantiza el resultado de bindx completo, ni ausencia de otros fallos durante la transacción; probar varias direcciones, puerto preasignado y fallos concurrentes.


## L027-E — Referencia de asociación durante sendmsg y migración

Destino mantiene referencia de nueva asociación durante la operación de envío que puede soltar el lock; al fallar, salvo ESRCH, la libera si sigue perteneciendo al socket inicial, y suelta la referencia retenida. Esto distingue fallo local de asociación migrada mediante peeloff. Al actualizar parámetros de peer se conserva el transporte no activo si corresponde a la misma dirección de peer; no se certifica que ese transporte esté activo ni que el mensaje se entregue.


## L027-F — Clonación común del socket en accept y peeloff

Base crea y copia sockets por rutas distintas; destino unifica la clonación mediante sk_clone, restablece listas multicast, opciones IP, referencias, auto_asconf y pd_lobby, crea endpoint y migra la asociación; ejecuta security_sctp_sk_clone tras migrar. En IPv6 se ajusta pinet6 a la estructura propia y se limpia inet_opt en la copia. Peeloff usa sock_create_lite, clonación y __inet_accept con graft. No afirmar herencia íntegra de todas las opciones, identidad LSM efectiva ni contabilización equivalente; probar opciones, credenciales, contabilidad, error de alloc y rutas v4/v6.


## L027-G — Disponibilidad de IPv6 y alcance de continuidad

CONFIG_IPV6 pasa de tristate a bool y SCTP elimina la dependencia de la alternativa IPv6 modular. La cabecera UAPI y diag.c mantienen hashes en la selección, pero no por ello son idénticas las rutas de adquisición/migración o disponibilidad. La tabla de operaciones de scheduler cambia a const; no se infiere que todos los algoritmos de scheduling, temporización o prioridad sean equivalentes. No se comprobó compilación de configuraciones ni módulos.

**Ensayos y límites:** Matriz SOCK_STREAM/SOCK_SEQPACKET, bindx, accept y peeloff, opciones antes/después, credenciales y cierre concurrente. Mantener revisión del SCTP restante y compat.

## Fuentes fijadas

| Ruta | Base | Destino |
|---|---|---|
| `include/net/sctp/sctp.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/net/sctp/sctp.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/net/sctp/sctp.h) |
| `include/net/sctp/stream_sched.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/net/sctp/stream_sched.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/net/sctp/stream_sched.h) |
| `include/net/sctp/structs.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/net/sctp/structs.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/net/sctp/structs.h) |
| `include/uapi/linux/sctp.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/sctp.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/sctp.h) |
| `net/core/sock.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/core/sock.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/core/sock.c) |
| `net/ipv4/af_inet.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/ipv4/af_inet.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/ipv4/af_inet.c) |
| `net/ipv6/Kconfig` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/ipv6/Kconfig) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/ipv6/Kconfig) |
| `net/sctp/Kconfig` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/sctp/Kconfig) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/sctp/Kconfig) |
| `net/sctp/associola.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/sctp/associola.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/sctp/associola.c) |
| `net/sctp/diag.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/sctp/diag.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/sctp/diag.c) |
| `net/sctp/ipv6.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/sctp/ipv6.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/sctp/ipv6.c) |
| `net/sctp/protocol.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/sctp/protocol.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/sctp/protocol.c) |
| `net/sctp/sm_make_chunk.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/sctp/sm_make_chunk.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/sctp/sm_make_chunk.c) |
| `net/sctp/socket.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/sctp/socket.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/sctp/socket.c) |
| `net/sctp/stream_sched.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/sctp/stream_sched.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/sctp/stream_sched.c) |

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->

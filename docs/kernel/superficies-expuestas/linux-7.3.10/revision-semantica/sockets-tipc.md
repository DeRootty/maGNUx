# TIPC: transferencia, grupos, plano de control y diagnóstico

> [Índice semántico](README.md) · [Evidencia lote 025](lote-025.json) · [Lote 018: sockets](sockets-familias-ip.md) · [Lote 018: Netlink](sockets-netlink.md)

**Alcance:** comparación estática de contratos seleccionados en las dos revisiones fijadas; sin ejecución de los kernels. Los símbolos internos se usan como evidencia de la frontera y no como API pública.

## L025-L — Cabeceras públicas y controles netlink conservados

Cuatro cabeceras públicas y documentación tipc.rst idénticas por hash. netlink.c y netlink_compat.c cambian principalmente asignaciones tipadas; las operaciones seleccionadas mantienen GENL_UNS_ADMIN_PERM allí donde ya se declaraba. diag.c idéntico. No implica que todos los mensajes sean equivalentes: distinguir comando de administración, compat histórico, namespace y consulta. No hay identificador de operación añadido en estas cuatro cabeceras; no hay certificado de permisos efectivamente observados ni cobertura de todas las políticas.


## L025-M — SYN a rango de servicios y rechazo de SYN en connectionless

__tipc_sendmsg para socket orientado a conexión en estado TIPC_OPEN y sin publicación rechaza TIPC_SERVICE_RANGE con EINVAL antes de activar SYN. Antes podía alcanzar tipc_sendmcast; no se elimina multicast de connectionless ni camino de grupos, que se despacha antes. En recepción tipc_sk_filter_rcv recalcula tipo de cada skb de inputq, rechaza SYN NAMED/DIRECT en socket connectionless asignando TIPC_ERR_NO_PORT y revierte/responde cuando permite tipc_msg_reverse. No traducir sin más un código de protocolo a errno local o remoto; depende de ruta y flags. Se mantiene la comprobación de estados y saturación de cola.


## L025-N — Join fallido, leave y recuperación de escritura

Si tipc_group_create falla tras cerrar group_is_open o falla publicación posterior, restaura group_is_open=true y llama sk_write_space antes de retornar error; al abandonar grupo, fija true y llama sk_write_space tras retirar publicación. Antes no estaban estas restauraciones/avisos en dichos caminos. Cambia la posibilidad de despertar poll/write bloqueados; no garantiza que el FD sea escribible por todas las causas ni que otro proceso observe una transición exacta. La notificación de miembro saliente que devuelve crédito ya figura en base y no se contabiliza como cambio.


## L025-O — getsockopt TIPC y compatibilidad IPPROTO_TCP

Cambio de callback a getsockopt_iter con sockopt_t, conserva para STREAM el caso IPPROTO_TCP devolviendo len 0; demás niveles salvo SOL_TIPC ENOPROTOOPT. Opciones seleccionadas conservan u32, mínimo sizeof(value) EINVAL y fallo de copia EFAULT. Se actualiza optlen a tamaño real; no demostrar precedencia de error ni comportamiento de memoria usuario/compat sin verificar el proveedor común. sockops usa sockaddr_unsized en bind/connect; layout de sockaddr_tipc no cambia por hash.

**Ensayos y límites:** Ensayar STREAM/SEQPACKET y DGRAM/RDM por clase de dirección, SYN y datos, join/leave con fallo controlado y poll bloqueado; operaciones GENL, compat, diagnóstico, credenciales y netns. No se ejecutó ni se declara cerrado plano completo.

## Fuentes fijadas

| Ruta | Base | Destino |
|---|---|---|
| `Documentation/networking/tipc.rst` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/Documentation/networking/tipc.rst) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/Documentation/networking/tipc.rst) |
| `include/uapi/linux/tipc.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/tipc.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/tipc.h) |
| `include/uapi/linux/tipc_config.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/tipc_config.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/tipc_config.h) |
| `include/uapi/linux/tipc_netlink.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/tipc_netlink.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/tipc_netlink.h) |
| `include/uapi/linux/tipc_sockets_diag.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/tipc_sockets_diag.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/tipc_sockets_diag.h) |
| `net/tipc/diag.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/tipc/diag.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/tipc/diag.c) |
| `net/tipc/group.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/tipc/group.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/tipc/group.c) |
| `net/tipc/msg.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/tipc/msg.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/tipc/msg.h) |
| `net/tipc/netlink.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/tipc/netlink.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/tipc/netlink.c) |
| `net/tipc/netlink_compat.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/tipc/netlink_compat.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/tipc/netlink_compat.c) |
| `net/tipc/socket.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/tipc/socket.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/tipc/socket.c) |

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->

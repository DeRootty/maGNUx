# Sockets: despacho, copia de opciones y descriptores

> [Índice semántico](README.md) · [Evidencia lote 018](lote-018.json) · [URING_CMD](io-uring-cmd-consumidores.md)

## L018-A — connect, accept4 y nombres local/par

En ambas revisiones el adaptador de descriptor verifica EBADF/ENOTSOCK antes del contrato de familia. En destino connect_socket reúne el hook security_socket_connect y callback connect; __sys_connect_file conserva la combinación de flags del archivo y llamada. El tipo interno sockaddr_unsized sustituye a sockaddr en callbacks de bind/connect, no al tipo de usuario de la syscall. do_getsockname unifica getsockname y getpeername con selector local 0/par 1, hook específico y getname de la familia; conserva devolución del tamaño real aunque la dirección se trunque y EFAULT en la copia. La variante socketcall también pasa el selector. El helper FD_ADD de include/linux/file.h es idéntico por blob; __sys_accept4 pasa a usarlo conservando validación de flags, reserva/publicación y limpieza del fd. No equiparar estas equivalencias de adaptador con el efecto o permiso de cada protocolo. El selector GETSOCKNAME de URING_CMD ya se estudió en el [lote 014](io-uring-cmd-consumidores.md); la convergencia de helper no implica identidad de despacho por descriptor ni de contexto de ejecución.

## L018-B — GETSOCKOPT por iteradores: orden de copia y cambio de ruta

En base do_sock_getsockopt utiliza sk_getsockopt en SOL_SOCKET o el callback de protocolo con punteros de usuario; rechaza las variantes kernel de sockptr en ese callback. En destino hay una rama getsockopt_iter antes del callback antiguo: lee optlen, rechaza longitud negativa con EINVAL, admite kvec o ubuf y crea iteradores distintos de origen/destino que referencian los mismos datos. La longitud se devuelve incluso si el callback falla; si falla su escritura, retorna EFAULT antes del hook BPF posterior. Se conserva el hook LSM inicial, el tratamiento SOL_SOCKET y el hook BPF posterior no compat en el camino que lo alcanza. Netlink, PACKET y CAN RAW implementan la rama nueva; no todos los protocolos lo hacen. El callback PACKET_HDRLEN consume el valor de entrada mediante iter_in; NETLINK_LIST_MEMBERSHIPS copia palabras u32 según capacidad y devuelve el tamaño completo alineado, no transforma lista parcial en lista completa. En CAN_RAW_FILTER y CAN_RAW_XL_VCID_OPTS el retorno ERANGE con tamaño necesario ya existía: cambia su transporte, no se introduce esa convención. Para opciones escalares cuya antigua ruta escribía longitud primero, cambia el orden (datos antes de optlen); un fallo de optlen puede llegar después de la copia o del efecto. PACKET_STATISTICS reinicia estadísticas antes de copiar tanto en base como en destino, de modo que EFAULT no prueba ausencia de efectos. Los errores observados pueden depender de hooks, punteros y nivel: no se afirma igualdad universal ni acceso general desde io_uring.

## L018-C — SO_PEERPIDFD: longitud mínima y publicación

El ordinal 77 de SO_PEERPIDFD se conserva. Base recorta una longitud superior a sizeof(pidfd), pero acepta una inferior y, si las copias tienen éxito, instala el fd aun entregando solo parte (o cero bytes) de su número. Destino rechaza cualquier longitud menor que sizeof(pidfd), cuyo tipo es int, con EINVAL antes de obtener peer_pid o reservar descriptor y fija el tamaño de salida a sizeof(pidfd). ENODATA si no hay peer pid, PIDFD_STALE solo para AF_UNIX en la rama examinada, y limpieza en caso de EFAULT antes de fd_install se conservan. Es una corrección visible de admisión y precedencia: un buffer demasiado corto ya no puede provocar por esa ruta la instalación de un descriptor no identificable. No se presupone que todo socket tenga identidad de peer válida.

## L018-D — Timestamping SCM: representación intermedia

La generación de SCM timestamping guarda en destino ktime_t hasta la frontera de put_cmsg_scm_timestamping64/old, que convierte a timespec64; en base convertía al poblar el arreglo. Se mantienen los tres slots, la selección por flags de timestamps software/hardware y la condición de no emitir si ambos son cero, con la conversión al formato antiguo/nuevo del mensaje. La estructura interna no es la UAPI. El acceso a usuario de put_cmsg se reorganiza con scoped_user_write_access_size; conserva la devolución EFAULT en error de escritura y el avance del cursor solo tras la copia. No se certifica precisión temporal, compat de timestamps ni rutas de hardware/PHC.

**Ensayos y límites:** Probar fd inválido/no socket, accept flags y copias parciales, nombres de varias familias, buffers de optlen solo lectura o inaccesibles, CAN ERANGE, PACKET_HDRLEN y estadísticas, peer real sin/con longitud 0, 1, sizeof(int), mayor y fallos de copia; timestamps OLD/NEW y compat; sin afirmar equivalencia total ni ejecutar en máquina de producción.

## Fuentes fijadas

| Ruta | Base | Destino |
|---|---|---|
| `include/linux/file.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/file.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/file.h) |
| `include/linux/ktime.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/ktime.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/ktime.h) |
| `include/linux/net.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/net.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/net.h) |
| `include/linux/socket.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/socket.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/socket.h) |
| `include/linux/uaccess.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/uaccess.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/uaccess.h) |
| `include/uapi/asm-generic/socket.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/asm-generic/socket.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/asm-generic/socket.h) |
| `include/uapi/linux/can/raw.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/can/raw.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/can/raw.h) |
| `include/uapi/linux/if_packet.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/if_packet.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/if_packet.h) |
| `include/uapi/linux/netlink.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/netlink.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/netlink.h) |
| `net/can/raw.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/can/raw.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/can/raw.c) |
| `net/core/scm.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/core/scm.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/core/scm.c) |
| `net/core/sock.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/core/sock.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/core/sock.c) |
| `net/netlink/af_netlink.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/netlink/af_netlink.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/netlink/af_netlink.c) |
| `net/packet/af_packet.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/packet/af_packet.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/packet/af_packet.c) |
| `net/socket.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/socket.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/socket.c) |

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->

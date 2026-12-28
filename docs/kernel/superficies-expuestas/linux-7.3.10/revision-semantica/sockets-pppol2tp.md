# PPPoL2TP: headroom y opciones de socket

> [Índice semántico](README.md) · [Manifiesto lote 035](lote-035.json) · [Cruce man-pages](man-pages-lote-035.md)

**Corte:** Linux 6.18.66 → 7.3.10. Contrato de PPP sobre L2TP dentro de AF_PPPOX; cabecera UAPI if_pppol2tp.h idéntica. Cotejo estático focalizado; sin ejecución, certificación de compat, autoridad efectiva ni hardware.

## L035-N — Reserva de cabecera y cambio de secuenciación

**Estado:** cambio-semantico-confirmado-en-codigo.

pppol2tp_connect establece chan.hdrlen a PPPOL2TP_L2TP_HDR_SIZE_SEQ (10) desde el inicio, frente a NOSEQ (6) en base. PPPOL2TP_SO_SENDSEQ conserva escritura READ/WRITE_ONCE de send_seq según val (escritura en setsockopt); se elimina actualización dinámica de chan.hdrlen 6/10. PPP genérico eleva hard_header_len al hdrlen al conectar canal, por lo que la reserva máxima desde registro evita depender de si secuenciación se activa después; no confundir reserva con tamaño real del paquete ni declarar eliminación total de fallos. Pendiente ciclo canales/dispositivo, cambio tardío, secuencias/MTU y offloads, carreras y ensayos.

Fuentes: `net/l2tp/l2tp_ppp.c`, `net/l2tp/l2tp_core.c`, `drivers/net/ppp/ppp_generic.c`, `include/linux/ppp_channel.h`, `include/uapi/linux/if_pppol2tp.h`.

## L035-O — SOL_PPPOL2TP getsockopt: túnel o sesión y copia-out

**Estado:** cambio-semantico-localizado.

Se mantiene nivel SOL_PPPOL2TP (inválido EINVAL), límite sizeof(int), ENOTCONN sin sk_user_data, EBADF sin sesión y distinción sesión_id y peer_session_id cero para túnel. Las funciones internas de lectura y l2tp_session_put seleccionadas conservan contrato local. Base lee optlen y escribe longitud antes de copiar valor; destino callback getsockopt_iter usa sockopt_t, copia valor con copy_to_iter, y dispatcher escribe optlen aun ante fallo de callback. Cambia precedencia para punteros inválidos o solapados, puede sobrescribirse errno por EFAULT y ruta admite iterator kernel; LSM/BPF y compat sujetos a despacho general previamente acreditado. Pendiente pruebas de errores parciales/longitud, túnel/sesión, autoridad, BPF/LSM, compat y ejecución.

Fuentes: `net/l2tp/l2tp_ppp.c`, `include/uapi/linux/if_pppol2tp.h`, `include/linux/net.h`, `net/socket.c`, `include/linux/if_pppox.h`.

## Fuentes fijadas

| Ruta | Base | Destino |
|---|---|---|
| `drivers/net/ppp/ppp_generic.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/net/ppp/ppp_generic.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/net/ppp/ppp_generic.c) |
| `include/linux/if_pppox.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/if_pppox.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/if_pppox.h) |
| `include/linux/net.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/net.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/net.h) |
| `include/linux/ppp_channel.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/ppp_channel.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/ppp_channel.h) |
| `include/uapi/linux/if_pppol2tp.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/if_pppol2tp.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/if_pppol2tp.h) |
| `net/l2tp/l2tp_core.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/l2tp/l2tp_core.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/l2tp/l2tp_core.c) |
| `net/l2tp/l2tp_ppp.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/l2tp/l2tp_ppp.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/l2tp/l2tp_ppp.c) |
| `net/socket.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/socket.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/socket.c) |

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->

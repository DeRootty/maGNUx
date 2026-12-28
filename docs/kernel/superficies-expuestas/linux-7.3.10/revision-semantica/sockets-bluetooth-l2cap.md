# L2CAP: recepción, créditos y concurrencia

> [Índice semántico](README.md) · [Manifiesto lote 029](lote-029.json) · [Cruce man-pages](man-pages-lote-029.md)

**Corte:** Linux 6.18.66 → 7.3.10, cotejo estático focalizado. L029-E–H; rutas seleccionadas del proveedor, no equivalencia de toda la máquina de estados ni del wire protocol. No se han ejecutado kernel, pruebas ni hardware.

## L029-E — Recepción con BT_DEFER_SETUP y desconexión concurrente

**Estado:** cambio-de-sincronizacion-y-retorno-confirmado.

Anteriormente recvmsg ejecutaba las respuestas diferidas bajo lock del socket, con acceso directo al canal. Destino separa l2cap_sock_defer, revalida BT_CONNECT2 y BT_SK_DEFER_SETUP tras tomar la pareja de bloqueos mediante l2cap_chan_lock_conn; si ya no hay conexión retorna ENOTCONN, si gestiona la transición retorna 1 internamente y recvmsg retorna 0 sin recibir datos. LE y ECRED pasan a BT_CONNECTED, el resto a BT_CONFIG. No confundir retorno 0 con EOF general. **Pendiente:** carreras con desconexión, aceptación diferida, MSG_ERRQUEUE y tipos de canal, eventos y retorno en bloqueo/no bloqueo.

Fuentes: `net/bluetooth/l2cap_sock.c`, `net/bluetooth/l2cap_core.c`, `include/net/bluetooth/l2cap.h`.

## L029-F — Disponibilidad de recepción y crédito mínimo para una SDU

**Estado:** cambio-de-umbral-confirmado.

La estimación de memoria disponible resta overhead de sk_buff. Base publica saldo ajustado si overhead < avail. Destino lo publica solo si saldo >= imtu + L2CAP_SDULEN_SIZE; si hay espacio positivo pero no cumple el umbral publica -1. El cálculo l2cap_le_rx_credits interpreta -1 como imtu/mps+1, 0 si mps es cero, y en el caso conocido resta longitud SDU en curso y redondea créditos. Esto cambia cuándo se concede crédito suficiente para una SDU completa, no modifica el tamaño UAPI de SO_RCVBUF ni garantiza que no se pierdan datos. **Pendiente:** buffers mínimos, fragmentación, presión de memoria y progreso frente a pares LE/ECRED.

Fuentes: `net/bluetooth/l2cap_sock.c`, `net/bluetooth/l2cap_core.c`, `include/net/bluetooth/l2cap.h`.

## L029-G — Identificadores de señalización y créditos LE

**Estado:** cambio-de-seleccion-de-identidad-confirmado.

En base el envío de L2CAP_LE_CREDITS usa l2cap_get_ident(conn). En destino usa L2CAP_IDENT_LE_CREDITS=255, reservado para mensajes sin respuesta y separado de los identificadores de peticiones en l2cap_get_ident. El nuevo asignador y reserva son decisiones del protocolo proveedor, no un número de syscall ni de opción de socket. **Pendiente:** wrap, pedidos simultáneos, respuesta de pares antiguos y compatibilidad real; no certificar todos los IDs de señalización.

Fuentes: `net/bluetooth/l2cap_core.c`, `include/net/bluetooth/l2cap.h`.

## L029-H — Cierre de canal y pareja canal/conexión

**Estado:** cambio-de-vida-util-y-sincronizacion-confirmado.

Destino incorpora l2cap_chan_lock_conn: toma referencia de la conexión, adquiere su mutex antes del canal, vuelve a comprobar el enlace y reintenta si cambió; desbloqueo pareado y liberación de referencia. Se usa también en l2cap_chan_close_unlocked y en la publicación de disponibilidad tras recvmsg. Cambia duración/orden del acceso, no el contrato de ownership visible a aplicaciones por sí solo; puede afectar carreras de cierre/recepción. **Pendiente:** estrés de shutdown/close/reconexión, callbacks y lockdep; no afirmar corrección global de sincronización.

Fuentes: `net/bluetooth/l2cap_core.c`, `net/bluetooth/l2cap_sock.c`, `include/net/bluetooth/l2cap.h`.

## Fuentes fijadas

| Ruta | Base | Destino |
|---|---|---|
| `include/net/bluetooth/l2cap.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/net/bluetooth/l2cap.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/net/bluetooth/l2cap.h) |
| `net/bluetooth/l2cap_core.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/bluetooth/l2cap_core.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/bluetooth/l2cap_core.c) |
| `net/bluetooth/l2cap_sock.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/bluetooth/l2cap_sock.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/bluetooth/l2cap_sock.c) |

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->

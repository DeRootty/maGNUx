# PPP: disciplinas de línea asíncrona y síncrona

> [Índice semántico](README.md) · [Manifiesto lote 037](lote-037.json) · [Cruce man-pages](man-pages-lote-037.md)

**Corte:** Linux 6.18.66 → 7.3.10. Análisis de los proveedores PPP sobre TTY; despacho TTY y PPP genérico reutilizados como referencias, no nueva acreditación de sus fuentes. Cotejo estático focalizado; sin ejecución, certificación de compat ni validación de hardware.

## L037-M — Admisión TIOCSETD, registro y vida de canal

**Estado:** equivalencia-localizada-con-adaptacion-de-asignacion.

CONFIG_PPP_ASYNC/PPP_SYNC_TTY y objetos se conservan; N_PPP=3 y N_SYNC_PPP=14, registro por tty_register_ldisc. TIOCSETD copia int, tty_check_change y tty_set_ldisc valida estado/driver, restaura disciplina si falla open. Autoload de ldisc ausente exige CAP_SYS_MODULE o tty_ldisc_autoload permitido; no confundir con CAP_NET_ADMIN del /dev/ppp. Constificación de tabla TTY y reserva tipada referidas a cotejos previos. Ambas disciplinas requieren tty->ops->write, reservan estado (kzalloc_obj, ENOMEM), inicializan colas/tasklet, registran canal con MTU PPP_MRU y velocidad; síncrona hdrlen=2. Close anula disc_data, mata tasklet, desregistra y libera. Pendiente apertura, LSM, perf, hangup y concurrencia.

Fuentes: `drivers/net/ppp/Kconfig`, `drivers/net/ppp/Makefile`, `drivers/net/ppp/ppp_async.c`, `drivers/net/ppp/ppp_synctty.c`, `drivers/net/ppp/ppp_generic.c`, `drivers/tty/tty_io.c`, `drivers/tty/tty_ldisc.c`, `include/linux/tty_ldisc.h`, `include/linux/tty.h`, `include/uapi/linux/tty.h`, `include/linux/ppp_channel.h`, `include/linux/slab.h`.

## L037-N — TTY frente a canal PPP: ioctl y datos

**Estado:** equivalencia-estatica-localizada.

En ambas disciplinas read/write directos TTY retornan EAGAIN; datos con /dev/ppp. TTY ioctl con disc_data ausente ENXIO; PPPIOCGCHAN/UNIT copian int, FIONREAD devuelve cero, TCFLSH vacía salida si TCIOFLUSH/TCOFLUSH antes de helper, restantes a tty_mode_ioctl. Canal PPP ioctl distingue flags/SC_RCV_BITS, mapas ACCM y MRU: copia u32/array, fuerza bits de escape en mapa extendido, MRU mayor U16_MAX EINVAL, menor PPP_MRU se eleva; operación no reconocida ENOTTY. UAPI if_ppp.h es inclusión de ppp-ioctl.h, ambas idénticas. Compat TTY intenta compat_ioctl y en ENOIOCTLCMD deriva a ioctl con compat_ptr (no asumir equivalencia de todos los comandos); pendiente roles, fds, autoridad y copyout/flush.

Fuentes: `drivers/net/ppp/ppp_async.c`, `drivers/net/ppp/ppp_synctty.c`, `drivers/net/ppp/ppp_generic.c`, `drivers/tty/tty_io.c`, `include/uapi/linux/if_ppp.h`, `include/uapi/linux/ppp-ioctl.h`, `include/uapi/linux/ppp_defs.h`, `Documentation/networking/ppp_generic.rst`.

## L037-O — PPP asíncrono: framing, entrega y notificación de error

**Estado:** adaptacion-de-proveedor-confirmada-estaticamente.

ppp_async_input procesa bytes, escapes, flags de error TTY y FCS; cola de recepción y tasklet separan reconstrucción de entrega. En ppp_async_process si skb->cb[0], llama ppp_input_error(&chan) en vez de ppp_input_error(&chan, 0), luego ppp_input. Es adaptación al cambio previo L035 del proveedor genérico, no un nuevo errno ni cambio de UAPI. Elimina bytes_sent/bytes_rcvd del estado interno sin referencias de uso en el archivo; no afirmar eliminación de estadísticas de usuario. Resto de cambios solo reserva tipada. Pendiente framing, MRU, errores, scheduling, cola y HW serial.

Fuentes: `drivers/net/ppp/ppp_async.c`, `include/linux/ppp_channel.h`, `drivers/net/ppp/ppp_generic.c`, `include/uapi/linux/ppp_defs.h`, `include/uapi/linux/ppp-ioctl.h`.

## L037-P — PPP síncrono: framing y error de longitud cero

**Estado:** adaptacion-de-proveedor-confirmada-estaticamente.

ppp_sync_input trata cada llamada como trama completa y no aplica decodificación octeto a octeto del proveedor asíncrono. Tasklet reconoce skb de longitud cero como marcador de error, llama ppp_input_error(&chan) sin segundo parámetro y libera skb; otros se entregan con ppp_input. Se quitan bytes_sent/bytes_rcvd internos, sin uso en archivo, y cambia reserva tipada. No asumir que equivalen semánticamente los framing sync/async ni que error local tenga visibilidad inmediata a user space. Pendiente driver TTY, orden, colas, modo síncrono, flags y ensayos.

Fuentes: `drivers/net/ppp/ppp_synctty.c`, `drivers/net/ppp/ppp_generic.c`, `include/linux/ppp_channel.h`, `include/uapi/linux/ppp_defs.h`, `include/uapi/linux/ppp-ioctl.h`.

## Fuentes fijadas

| Ruta | Base | Destino |
|---|---|---|
| `Documentation/networking/ppp_generic.rst` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/Documentation/networking/ppp_generic.rst) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/Documentation/networking/ppp_generic.rst) |
| `drivers/net/ppp/Kconfig` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/net/ppp/Kconfig) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/net/ppp/Kconfig) |
| `drivers/net/ppp/Makefile` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/net/ppp/Makefile) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/net/ppp/Makefile) |
| `drivers/net/ppp/ppp_async.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/net/ppp/ppp_async.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/net/ppp/ppp_async.c) |
| `drivers/net/ppp/ppp_generic.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/net/ppp/ppp_generic.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/net/ppp/ppp_generic.c) |
| `drivers/net/ppp/ppp_synctty.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/net/ppp/ppp_synctty.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/net/ppp/ppp_synctty.c) |
| `drivers/tty/tty_io.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/tty/tty_io.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/tty/tty_io.c) |
| `drivers/tty/tty_ldisc.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/tty/tty_ldisc.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/tty/tty_ldisc.c) |
| `include/linux/ppp_channel.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/ppp_channel.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/ppp_channel.h) |
| `include/linux/slab.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/slab.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/slab.h) |
| `include/linux/tty.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/tty.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/tty.h) |
| `include/linux/tty_ldisc.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/tty_ldisc.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/tty_ldisc.h) |
| `include/uapi/linux/if_ppp.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/if_ppp.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/if_ppp.h) |
| `include/uapi/linux/ppp-ioctl.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/ppp-ioctl.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/ppp-ioctl.h) |
| `include/uapi/linux/ppp_defs.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/ppp_defs.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/ppp_defs.h) |
| `include/uapi/linux/tty.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/tty.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/tty.h) |

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->

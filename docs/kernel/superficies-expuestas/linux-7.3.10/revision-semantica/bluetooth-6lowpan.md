# Bluetooth 6LoWPAN: recepción, cierre y control

> [Índice semántico](README.md) · [Manifiesto lote 031](lote-031.json) · [Cruce man-pages](man-pages-lote-031.md)

**Corte:** Linux 6.18.66 → 7.3.10. Contratos nuevos del proveedor net/bluetooth/6lowpan.c; se usan las fuentes L2CAP del lote 029 exclusivamente como dependencia del nuevo contexto. Sin ejecución; conservar revisión humana, compatibilidad y pruebas.

## L031-H — Recepción Bluetooth: descarte y propiedad del skb

**Estado:** cambio-de-propiedad-confirmado.

En recv_pkt, los fallos de interfaz no activa, tipo/longitud, copia, descompresión o entrega conducen a drop. Base incrementa rx_dropped sin liberar skb allí; destino añade kfree_skb(skb). Las ramas de éxito ya entregaban una copia a netif_rx y consumían local_skb y skb. skb_share_check puede sustituir el puntero o dar NULL; no confundir el skb original con el local. En la ruta drop se conserva el contador, no equivale a garantía de entrega. Pendiente inyección de fallo de copia/clone/share_check, descompresión, referencias y contadores por interfaz.

Fuentes: `net/bluetooth/6lowpan.c`, `net/6lowpan/iphc.c`, `include/net/6lowpan.h`.

## L031-I — Callback L2CAP: retorno de propiedad frente a entrega IPv6

**Estado:** cambio-de-retorno-y-propiedad-confirmado.

Base chan_recv_cb retorna ENOENT si falta peer o dispositivo; si recv_pkt falla convierte el error a EAGAIN y lo devuelve. Destino libera skb localmente cuando no hay peer/dispositivo y retorna cero; con interfaz existente invoca recv_pkt, registra fallo si lo hubo y retorna siempre cero. En los caminos L2CAP adquiridos el retorno de recv controla liberación y en l2cap_ecred_recv un negativo con rx_avail distinto de -1 provoca petición de desconexión antes de devolver error; con cero se sigue por actualización de créditos. Se evita delegar liberación de un buffer ya consumido. No significa que un datagrama descartado haya llegado a IPv6 ni prueba ausencia de doble liberación global. Pendiente matriz de recepción directa y reensamblada, pérdida de peer, errores y crédito observado.

Fuentes: `net/bluetooth/6lowpan.c`, `net/bluetooth/l2cap_core.c`, `include/net/bluetooth/l2cap.h`.

## L031-J — Cierre de canal: orden de bloqueos y referencia

**Estado:** cambio-de-sincronizacion-confirmado.

Base bt_6lowpan_disconnect y cierres de canales de pares/listener toman exclusivamente chan->lock y llaman l2cap_chan_close. Destino los sustituye por l2cap_chan_close_unlocked. Su implementación obtiene una referencia de conn bajo chan->lock, suelta chan, adquiere conn->lock si existe, vuelve a tomar chan->lock y reintenta si conn cambió; cierra y libera ambos según corresponda. Se mantiene copia de canales antes de cerrar para no hacerlo desde RCU y el put del canal; no proclamar ausencia de bloqueo ni cierre instantáneo. get_l2cap_conn añade lockdep_assert_held sobre hcon->hdev->lock tras lookup ya protegido por hci_dev_lock antes de hold_unless_zero. Pendiente lockdep, RCU, cierre concurrente y error de negociación.

Fuentes: `net/bluetooth/6lowpan.c`, `net/bluetooth/l2cap_core.c`, `include/net/bluetooth/l2cap.h`.

## L031-K — Control debugfs y apagado de listener

**Estado:** cambio-de-limpieza-y-observacion-confirmado.

Los nombres 6lowpan_enable y 6lowpan_control y modo 0644 permanecen en debugfs, con escritura de enable y solicitudes connect/disconnect. Se conserva cierre del listener previo bajo set_lock al conectar; al desactivar/listen nuevamente se sustituye el helper como en L031-J. Al salir del módulo se elimina debugfs, se cierra/put listen_chan y destino añade asignación NULL antes de disconnect_devices. El write puede devolver count tras aceptación de la petición, no prueba de enlace establecido; no se cambia aquí el texto de comandos ni la comprobación de copia. Pendiente autoridad efectiva de debugfs, montaje, carreras con unload y lectura de estado; no equiparar debugfs con ABI estable ni declarar seguridad de la superficie.

Fuentes: `net/bluetooth/6lowpan.c`, `net/bluetooth/l2cap_core.c`, `net/bluetooth/Kconfig`, `net/bluetooth/Makefile`.

## Fuentes fijadas

| Ruta | Base | Destino |
|---|---|---|
| `include/net/6lowpan.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/net/6lowpan.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/net/6lowpan.h) |
| `include/net/bluetooth/l2cap.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/net/bluetooth/l2cap.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/net/bluetooth/l2cap.h) |
| `net/6lowpan/iphc.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/6lowpan/iphc.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/6lowpan/iphc.c) |
| `net/bluetooth/6lowpan.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/bluetooth/6lowpan.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/bluetooth/6lowpan.c) |
| `net/bluetooth/Kconfig` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/bluetooth/Kconfig) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/bluetooth/Kconfig) |
| `net/bluetooth/Makefile` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/bluetooth/Makefile) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/bluetooth/Makefile) |
| `net/bluetooth/l2cap_core.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/bluetooth/l2cap_core.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/bluetooth/l2cap_core.c) |

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->

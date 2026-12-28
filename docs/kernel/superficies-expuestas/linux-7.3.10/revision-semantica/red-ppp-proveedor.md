# PPP genérico: ciclo de vida, errores de entrada y consumidores

> [Índice semántico](README.md) · [Manifiesto lote 035](lote-035.json) · [Cruce man-pages](man-pages-lote-035.md)

**Corte:** Linux 6.18.66 → 7.3.10. Cribado focalizado de ppp_generic.c, ppp_channel.h y cabeceras públicas de control; no exhaustividad en multilink, compresión, TTY, ATM, drivers ni todos los ioctls. Cotejo estático focalizado; sin ejecución, certificación de compat, autoridad efectiva ni hardware.

## L035-S — Desregistro de canal, locks, indicación de error y contrato interno de proveedor

**Estado:** cambio-semantico-en-proveedor-localizado.

ppp_unregister_channel ahora desvincula primero el canal de la unidad y sincroniza lectores mediante ppp_disconnect_channel, luego toma mutex chan_sem (antes rwsem) y downl para limpiar chan; TX y multilink eliminan comprobaciones de chan nulo en rutas que ahora esperan canal vinculado válido, no prueba de ausencia de carreras, incluida conexión concurrente en ventana entre desvinculación y limpieza. ppp_release_interface/channel centralizan decremento refcount; el segundo difiere liberación con call_rcu como base, añade mutex_destroy. ppp_dev_name ahora exige RCU de llamador (header e implementación), en vez de tomar RCU local; ppp_input_error pierde argumento code (header actualizado al prototipo nuevo), deja de asignar skb vacío en GFP_ATOMIC y llama ppp_receive_error bajo ppp_recv_lock si hay unidad: incremento rx_errors y slhc_toss si VJ. Base solo ejecutaba ruta de error si pudo asignar skb artificial, destino elimina esa dependencia; no certificar todos los efectos ni API de módulos externos. Poll usa skb_queue_empty_lockless en lugar de skb_peek; ppp->dev se sustituye por netdev_from_priv; cabeceras ppp-ioctl.h e if_ppp.h idénticas. Pendiente consumidores de exports, _bridge, RCU, ioctl paralelo, compat, poll, multilink, errores y ensayos, PPPoATM/TTY/compresión fuera del alcance exhaustivo.

Fuentes: `drivers/net/ppp/ppp_generic.c`, `include/linux/ppp_channel.h`, `include/uapi/linux/ppp-ioctl.h`, `include/uapi/linux/if_ppp.h`, `Documentation/networking/ppp_generic.rst`, `drivers/net/ppp/Kconfig`.

## Fuentes fijadas

| Ruta | Base | Destino |
|---|---|---|
| `Documentation/networking/ppp_generic.rst` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/Documentation/networking/ppp_generic.rst) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/Documentation/networking/ppp_generic.rst) |
| `drivers/net/ppp/Kconfig` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/net/ppp/Kconfig) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/net/ppp/Kconfig) |
| `drivers/net/ppp/ppp_generic.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/net/ppp/ppp_generic.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/net/ppp/ppp_generic.c) |
| `include/linux/ppp_channel.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/ppp_channel.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/ppp_channel.h) |
| `include/uapi/linux/if_ppp.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/if_ppp.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/if_ppp.h) |
| `include/uapi/linux/ppp-ioctl.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/ppp-ioctl.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/ppp-ioctl.h) |

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->

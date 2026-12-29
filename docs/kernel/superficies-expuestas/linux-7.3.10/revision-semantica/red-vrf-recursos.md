# VRF: rutas de redirección y ciclo de vida

> [Índice semántico](README.md) · [Manifiesto lote 041](lote-041.json) · [Cruce man-pages](man-pages-lote-041.md)

**Corte:** Linux 6.18.66 → 7.3.10. Cotejo estático focalizado; separar identidad UAPI, autoridad, observabilidad, implementación y pruebas. Sin ejecución ni certificación de compatibilidad; no duplicar acreditación de 019/020/039/040.

## L041-P — Referencias dst IPv4/IPv6 durante redirección y baja

**Estado:** cambio-de-vida-de-recurso-confirmado-estaticamente.

net_vrf rth y rt6 dejan anotación __rcu; redirección toma puntero directo y dst_hold, entrega a skb tras skb_dst_drop, en vez de leer RCU, comprobar nulo y vrf_tx_error. Se crean en ndo_init antes de éxito, se liberan en ndo_uninit; fallo rt6 libera rth. Release ya no publica NULL ni espera synchronize_rcu local ni reasigna directamente a loopback, llama dst_dev_put y dst_release. l3mdev_l3_out extiende RCU a obtener dispositivo por skb_dst_dev_rcu antes de leer relación master. Esto no demuestra vida segura del proveedor dst ni invalida RCU global; no afirmar resultado de carrera o errno user space. Pendientes configuración IPV6, error de alloc, salida concurrente y baja/migración de VRF, proveedor dst y hardware. vrf_init_module ahora retorna fallo de notifier.

Fuentes: `drivers/net/vrf.c`, `include/net/l3mdev.h`, `Documentation/networking/vrf.rst`, `include/uapi/linux/if_link.h`.

## Fuentes fijadas

| Ruta | Base | Destino |
|---|---|---|
| `Documentation/networking/vrf.rst` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/Documentation/networking/vrf.rst) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/Documentation/networking/vrf.rst) |
| `drivers/net/vrf.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/net/vrf.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/net/vrf.c) |
| `include/net/l3mdev.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/net/l3mdev.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/net/l3mdev.h) |
| `include/uapi/linux/if_link.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/if_link.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/if_link.h) |

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->

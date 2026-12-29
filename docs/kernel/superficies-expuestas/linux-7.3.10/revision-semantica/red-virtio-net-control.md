# virtio-net y failover: progreso, observación y reconocimiento de capacidades

> [Índice semántico](README.md) · [Manifiesto lote 043](lote-043.json) · [Cruce man-pages](man-pages-lote-043.md)

**Corte:** Linux 6.18.66 → 7.3.10. Cotejo estático focalizado; separar identidad UAPI, autoridad, observabilidad, implementación y pruebas. Sin ejecución ni certificación de compatibilidad; no duplicar acreditación de 019/020/038–041.

## L043-J — Refill sin delayed work y notificación AF_XDP bidireccional

**Estado:** cambio-de-programacion-y-continuidad-confirmado.

Se retira delayed_work refill y su bloqueo/cancelación; tras try_fill_recv GFP_ATOMIC fallido el poll devuelve budget para solicitar nuevo poll NAPI, conservando contador de paquetes real antes de sustituir retorno. En XSK, si no hay buffers y uses_need_wakeup, se marca RX need_wakeup y retorna 0 para desprogramar NAPI en vez de -ENOMEM; si se obtienen buffers limpia flag. virtnet_xsk_wakeup ahora despacha XDP_WAKEUP_TX y RX independientes y preserva -ENETDOWN/-EINVAL; retirada pool admite qid < max_queue_pairs aunque quede por encima del activo. Probar agotamiento sostenido, CPU, sincronización, wakeup, cambio de número de colas, cierre y recuperación; no afirmar progreso ilimitado.

Fuentes: `drivers/net/virtio_net.c`, `include/uapi/linux/virtio_net.h`.

## L043-K — Observabilidad TX y negociación previa de GRO HW

**Estado:** cambio-de-observacion-y-capacidad-confirmado.

virtnet_tx_wake_queue comprueba cola parada antes de incrementar wake y reactivarla, tanto callback no-NAPI como polling con umbral de descriptores. Pausa TX incrementa stop. guest_offloads_capable se construye antes de registrar netdev, GRO_HW figura en hw_features solo con control guest offloads y capacidad según GUEST_OFFLOAD_GRO_HW_MASK. Identidad de feature no basta para que sea disponible en instancia, ni los contadores significan entrega. Header virtio_net.h idéntico; no inferir nuevas features o retocar ABI por cambio de preparación. Contrastar ethtool, XDP, offloads, perfiles, errores y readout de estadísticas.

Fuentes: `drivers/net/virtio_net.c`, `include/uapi/linux/virtio_net.h`, `include/uapi/linux/virtio_config.h`, `tools/testing/selftests/drivers/net/virtio_net/basic_features.sh`.

## L043-L — Failover: operador no nulo y registro notificadores

**Estado:** cambio-de-admision-interna-confirmado.

failover_register rechaza dev->type distinto de ARPHRD_ETHER o ops nulo mediante ERR_PTR(-EINVAL); desaparecen comprobaciones fops nulo individuales y se conservan comprobaciones de callbacks opcionales. failover_init propaga retorno register_netdevice_notifier en vez de ignorarlo. net_failover retira init/exit vacíos, no mecanismo de conmutación. Cabeceras failover y documentación invariantes; no evidencia de cambio de ABI ni garantía de continuidad durante migración. Contrastar RTNL, referencias, perfiles, reglas de primario/standby, estado carrier y fallos de registro.

Fuentes: `drivers/net/net_failover.c`, `net/core/failover.c`, `include/net/failover.h`, `include/net/net_failover.h`, `Documentation/networking/failover.rst`, `Documentation/networking/net_failover.rst`, `drivers/net/virtio_net.c`.

## Fuentes fijadas

| Ruta | Base | Destino |
|---|---|---|
| `Documentation/networking/failover.rst` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/Documentation/networking/failover.rst) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/Documentation/networking/failover.rst) |
| `Documentation/networking/net_failover.rst` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/Documentation/networking/net_failover.rst) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/Documentation/networking/net_failover.rst) |
| `drivers/net/net_failover.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/net/net_failover.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/net/net_failover.c) |
| `drivers/net/virtio_net.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/net/virtio_net.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/net/virtio_net.c) |
| `include/net/failover.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/net/failover.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/net/failover.h) |
| `include/net/net_failover.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/net/net_failover.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/net/net_failover.h) |
| `include/uapi/linux/virtio_config.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/virtio_config.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/virtio_config.h) |
| `include/uapi/linux/virtio_net.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/virtio_net.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/virtio_net.h) |
| `net/core/failover.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/core/failover.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/core/failover.c) |
| `tools/testing/selftests/drivers/net/virtio_net/basic_features.sh` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/tools/testing/selftests/drivers/net/virtio_net/basic_features.sh) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/tools/testing/selftests/drivers/net/virtio_net/basic_features.sh) |

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->

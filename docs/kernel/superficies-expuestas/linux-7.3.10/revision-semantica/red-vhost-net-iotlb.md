# vhost-net/vhost: flujo, IOTLB y límites de rings

> [Índice semántico](README.md) · [Manifiesto lote 043](lote-043.json) · [Cruce man-pages](man-pages-lote-043.md)

**Corte:** Linux 6.18.66 → 7.3.10. Cotejo estático focalizado; separar identidad UAPI, autoridad, observabilidad, implementación y pruebas. Sin ejecución ni certificación de compatibilidad; no duplicar acreditación de 019/020/038–041.

## L043-O — Observación de disponibilidad y despertar de backend TUN

**Estado:** cambio-de-flujo-confirmado.

vhost_net_buf_produce recibe sock, obtiene file, consume lote bajo rx_ring->consumer_lock con __ptr_ring_consume_batched y si hay elementos llama tun_wake_queue(file, tail) antes de soltar lock. peek_head_len fallback sin callback peek_len devuelve !skb_queue_empty en vez de skb_queue_empty. El significado de disponibilidad y despertar cambia, sin atribuir rendimiento ni compatibilidad de cada backend. Verificar TUN/TAP, locks, bloqueo, latencia, reactivación y perfiles con/sin rx_ring; no recotejar mérito general del tap del 041.

Fuentes: `drivers/vhost/net.c`, `drivers/vhost/vhost.h`, `include/uapi/linux/vhost.h`, `tools/virtio/vhost_net_test.c`.

## L043-P — IOTLB: mensaje pendiente único por virtqueue y retirada

**Estado:** cambio-de-protocolo-y-recursos-confirmado.

vhost_iotlb_miss protege con dev->iotlb_lock un puntero por VQ, mantiene primer miss y descarta nuevo nodo si ya existe; si nuevo lo añade read_list y despierta poll EPOLLIN/EPOLLRDNORM. vhost_free_msg_locked limpia puntero si corresponde y libera nodo en vaciado, resolución y lectura parcial. Un miss no equivale a autorización de mapa; ausencia de nuevo mensaje no indica resolución. INVALIDATE sin IOTLB -EFAULT, con size=0 -EINVAL antes de reset meta; no certificar todos los intervalos ni todas las carreras. Contrastar read/poll, lectura parcial, UPDATE/INVALIDATE, reset, owner, contención, compat, errores e independencia de colas.

Fuentes: `drivers/vhost/vhost.c`, `drivers/vhost/vhost.h`, `drivers/vhost/iotlb.c`, `include/linux/vhost_iotlb.h`, `include/uapi/linux/vhost.h`, `include/uapi/linux/vhost_types.h`.

## L043-Q — Used ring: límites de entradas y acceso a memoria de usuario

**Estado:** cambio-de-validacion-confirmado.

vhost_add_used_n rechaza count>vq->num (-EINVAL) antes del despacho; rutina in-order suma nheads y rechaza total superior a tamaño durante recorrido, no afirma transacción/rollback de escrituras anteriores. vhost_{get,put}_user cambia __get_user/__put_user a get_user/put_user, con y sin traducción IOTLB; diferencia en chequeo de acceso, preservar EFAULT y límites de arquitectura. Contrastar descriptores incompletos, wrapping, propietario, notificación error, fallos parciales e IOMMU; no declarar validación exhaustiva del ring ni seguridad.

Fuentes: `drivers/vhost/vhost.c`, `drivers/vhost/vhost.h`, `include/uapi/linux/virtio_ring.h`, `include/uapi/linux/vhost_types.h`.

## L043-R — Representación de feature bits y compatibilidad de cabeceras

**Estado:** cambio-de-representacion-y-pruebas-localizado.

vhost_net_bits lista identificadores comunes y específicos (incluidos bits GSO UDP túnel) y DEFINE_VHOST_FEATURES_ARRAY reconstruye vector de u64 por índice con virtio_features_chk_bit, en lugar de máscaras explícitas. UAPI virtio_ring.h retira include stdint.h del encabezado user y cambia cast uintptr_t a unsigned long en vring_init; no inventar un cambio de layout, probar compilación de consumidores, tipos y ABI compat. vdpa.h, vhost.h, vhost_types.h y virtio_net.h UAPI idénticos; las pruebas virtio_net del directorio seleccionado son invariantes, vhost_net_test elimina opción larga duplicada batch; sin ejecución. No acreditar todo transporte/features de otros dispositivos.

Fuentes: `drivers/vhost/net.c`, `drivers/vhost/vhost.h`, `include/uapi/linux/vhost.h`, `include/uapi/linux/vhost_types.h`, `include/uapi/linux/vdpa.h`, `include/uapi/linux/virtio_ring.h`, `include/uapi/linux/virtio_net.h`, `tools/virtio/vhost_net_test.c`, `tools/testing/selftests/drivers/net/virtio_net/basic_features.sh`.

## Fuentes fijadas

| Ruta | Base | Destino |
|---|---|---|
| `drivers/vhost/iotlb.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/vhost/iotlb.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/vhost/iotlb.c) |
| `drivers/vhost/net.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/vhost/net.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/vhost/net.c) |
| `drivers/vhost/vhost.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/vhost/vhost.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/vhost/vhost.c) |
| `drivers/vhost/vhost.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/vhost/vhost.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/vhost/vhost.h) |
| `include/linux/vhost_iotlb.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/vhost_iotlb.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/vhost_iotlb.h) |
| `include/uapi/linux/vdpa.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/vdpa.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/vdpa.h) |
| `include/uapi/linux/vhost.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/vhost.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/vhost.h) |
| `include/uapi/linux/vhost_types.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/vhost_types.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/vhost_types.h) |
| `include/uapi/linux/virtio_net.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/virtio_net.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/virtio_net.h) |
| `include/uapi/linux/virtio_ring.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/virtio_ring.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/virtio_ring.h) |
| `tools/testing/selftests/drivers/net/virtio_net/basic_features.sh` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/tools/testing/selftests/drivers/net/virtio_net/basic_features.sh) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/tools/testing/selftests/drivers/net/virtio_net/basic_features.sh) |
| `tools/virtio/vhost_net_test.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/tools/virtio/vhost_net_test.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/tools/virtio/vhost_net_test.c) |

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->

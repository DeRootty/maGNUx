# AF_PACKET y CAN RAW: entrega, opciones y admisión de tramas

> [Índice semántico](README.md) · [Evidencia lote 018](lote-018.json)

## L018-S — TPACKET_V3 y protocolo de transmisión

La cabecera if_packet.h es idéntica por blob. En TPACKET_V3, la retirada de bloque espera a la copia skb_copy_bits en base tomando write_lock aun bajo lock de cola; en destino prb_wait_for_copy_bits usa write_trylock con CONFIG_PREEMPT_RT, y en caso de no adquirirlo el temporizador rearma y la vía de despacho puede devolver NULL sin retirar el bloque. Fuera de PREEMPT_RT conserva la espera por lock. El tratamiento de virtio_net_hdr en recepción valida en temporal antes de obtener frame/slot, en vez de escribir y deshacer marcas tras fallo; mantiene contabilización de descarte. En TX, ETH_P_ALL se deja sin protocolo inicial en las dos vías examinadas para que packet_parse_headers infiera en SOCK_RAW cuando skb->protocol es cero; se reorganiza parseo frente a virtio_net_hdr. La lectura PACKET_STATISTICS permanece con efecto de reinicio (L018-B). No se certifica byte a byte la interfaz de rings ni el orden de eventos con tráfico real.

## L018-T — CAN RAW: admisión por capacidad y read-only

Si se seleccionó dispositivo válido, antes raw_sendmsg reservaba skb y validaba CAN clásico sin comprobar capacidad específica del dispositivo; FD/XL requerían flags del socket y se inferían por MTU. En destino deniega con EACCES cuando can_cap_enabled(dev, CAN_CAP_RO) antes de reservar/copiar trama; valida CC/FD/XL por capacidades CAN_CAP_CC/FD/XL junto a flags pertinentes. raw_check_txframe devuelve 0 y la ruta convierte en EINVAL las tramas no admitidas. La extensión can_skb_ext contiene identidad UID de skb y puede fallar su asignación con ENOMEM; se compara UID en la deduplicación del receptor en vez del antiguo contador privado; no se declara incorporación de include/net/can.h por un 404 de base sin árbol de ese directorio. conf_lock sustituye el lock genérico para serializar bind, cambio de filtros y notificador de dispositivo. El retorno CAN_RAW_FILTER ERANGE y copia de longitud se enlazan a L018-B. Se conservan las cabeceras públicas de CAN/can_raw por blob, no todos los protocolos CAN ni garantías temporales. No ejecutar tráfico en hardware real; ensayos con vcan/entorno aislado.

**Ensayos y límites:** Comparar TPACKET_V1/V2/V3, PREEMPT_RT y no RT, buffers, drops e indicadores de estado bajo copias en curso, PACKET_STATISTICS con punteros fallidos, dispositivos CAN virtuales con capacidades/permisos adecuados, tamaños de filtros, concurrencia de bind y retirada de dispositivo; sin ensayos destructivos ni interfaces de producción.

## Fuentes fijadas

| Ruta | Base | Destino |
|---|---|---|
| `include/linux/can/dev.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/can/dev.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/can/dev.h) |
| `include/linux/can/skb.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/can/skb.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/can/skb.h) |
| `include/net/can.h` | No recuperado | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/net/can.h) |
| `include/uapi/linux/can.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/can.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/can.h) |
| `include/uapi/linux/can/raw.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/can/raw.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/can/raw.h) |
| `include/uapi/linux/if_packet.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/if_packet.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/if_packet.h) |
| `net/can/af_can.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/can/af_can.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/can/af_can.c) |
| `net/can/raw.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/can/raw.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/can/raw.c) |
| `net/packet/af_packet.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/packet/af_packet.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/packet/af_packet.c) |

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->

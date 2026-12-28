# 6LoWPAN común e IEEE 802.15.4: identidad, longitud y reensamblado

> [Índice semántico](README.md) · [Manifiesto lote 031](lote-031.json) · [Cruce man-pages](man-pages-lote-031.md)

**Corte:** Linux 6.18.66 → 7.3.10. Inventarios completos directos de net/6lowpan y net/ieee802154/6lowpan; selección focalizada de blobs. No recontar contratos de IEEE 802.15.4 del 028; cabeceras UDP de 018/021 solo dependencia del cálculo local. Sin ejecución; conservar revisión humana, compatibilidad y pruebas.

## L031-L — Identificación de interfaz y notificación IPv6

**Estado:** cambio-de-admision-confirmado.

Base lowpan_event admite cualquier net_device cuyo type sea ARPHRD_6LOWPAN antes de acceder a estado privado; destino exige lowpan_is_dev: mismo tipo y que ndisc_ops sea exactamente &lowpan_ndisc_ops. lowpan_register_netdevice configura ese puntero, lltype y tabla de contexto al registrar. Para dispositivos aceptados se conserva lógica de NETDEV_UP/CHANGE (generar dirección link-local para IEEE802154 si short address válido) y DOWN (limpiar flags de contexto activo). Con tipo coincidente pero otro proveedor se retorna NOTIFY_DONE sin esas acciones. Pendiente netdevices reales y virtuales, direcciones/notificaciones y contexto; no afirmar cobertura de todas las rutas que acceden a dataroom privado.

Fuentes: `net/6lowpan/6lowpan_i.h`, `net/6lowpan/core.c`, `include/net/6lowpan.h`, `Documentation/networking/6lowpan.rst`, `net/ieee802154/6lowpan/core.c`.

## L031-M — NHC UDP: reconstrucción de longitud corta

**Estado:** equivalencia-localizada-con-diagnostico-adicional.

udp_uncompress sigue deduciendo longitud de d_size menos cabecera IPv6 cuando IEEE802154 fragmentado señala tamaño total; en otro caso skb->len más sizeof(udphdr). Base escribe htons directamente; destino usa udp_set_len_short, que advierte mediante DEBUG_NET_WARN_ON_ONCE si len alcanza GRO_LEGACY_MAX_SIZE, y aun así escribe htons(len); udp_get_len_short devuelve ntohs para diagnóstico. No usa el helper largo que pone longitud cero para datagramas grandes. No se altera aquí el rechazo EINVAL de compresión de checksum omitido o lectura fallida, ni la copia final de cabecera. La UAPI UDP adquirida en 018 conserva los números (comentarios sobre UDPLITE), no se reabre ese contrato. Pendiente longitud extrema, d_size menor a cabecera, advertencia según configuración y entrega UDP; no afirmar validación adicional efectiva ni compatibilidad de jumbogramas.

Fuentes: `net/6lowpan/nhc_udp.c`, `net/6lowpan/nhc.h`, `include/linux/udp.h`, `include/net/udp.h`, `include/uapi/linux/udp.h`.

## L031-N — Fragmentos IEEE802154: cotas antes de insertar

**Estado:** cambio-de-validacion-confirmado.

lowpan_frag_queue calculaba offset (d_offset desplazado 3) y end (d_size) y procedía a decidir si era último fragmento. Destino rechaza antes de actualizar LAST_IN, q.len o insertar si skb->len es cero, offset excede end, o longitud excede end-offset. El cortocircuito evita calcular la diferencia para offset fuera de rango; el error libera skb y devuelve -1 como la salida err preexistente. lowpan_frag_rcv sigue comprobando cabecera y d_size no superior a IPV6_MIN_MTU; la inserción está protegida por spin_lock de la cola. No garantiza reensamblado exitoso de todo fragmento aceptado, ni ausencia de otros solapamientos: pendiente límites, fragmentos duplicados/desordenados, contador de memoria, tiempo de expiración y pruebas de recepción con hardware.

Fuentes: `net/ieee802154/6lowpan/reassembly.c`, `net/ieee802154/6lowpan/core.c`, `include/net/6lowpan.h`.

## Fuentes fijadas

| Ruta | Base | Destino |
|---|---|---|
| `Documentation/networking/6lowpan.rst` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/Documentation/networking/6lowpan.rst) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/Documentation/networking/6lowpan.rst) |
| `include/linux/udp.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/udp.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/udp.h) |
| `include/net/6lowpan.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/net/6lowpan.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/net/6lowpan.h) |
| `include/net/udp.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/net/udp.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/net/udp.h) |
| `include/uapi/linux/udp.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/udp.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/udp.h) |
| `net/6lowpan/6lowpan_i.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/6lowpan/6lowpan_i.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/6lowpan/6lowpan_i.h) |
| `net/6lowpan/core.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/6lowpan/core.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/6lowpan/core.c) |
| `net/6lowpan/nhc.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/6lowpan/nhc.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/6lowpan/nhc.h) |
| `net/6lowpan/nhc_udp.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/6lowpan/nhc_udp.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/6lowpan/nhc_udp.c) |
| `net/ieee802154/6lowpan/core.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/ieee802154/6lowpan/core.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/ieee802154/6lowpan/core.c) |
| `net/ieee802154/6lowpan/reassembly.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/ieee802154/6lowpan/reassembly.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/ieee802154/6lowpan/reassembly.c) |

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->

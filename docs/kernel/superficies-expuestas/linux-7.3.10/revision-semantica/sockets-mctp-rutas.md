# MCTP: identidad de origen, entrada nula y fragmentación

> [Índice semántico](README.md) · [Manifiesto lote 032](lote-032.json) · [Cruce man-pages](man-pages-lote-032.md)

**Corte:** Linux 6.18.66 → 7.3.10. Cotejo de recorrido de paquetes y pruebas KUnit como código, no ejecución. Cotejo estático focalizado; sin ejecución, certificación de compat ni validación de hardware.

## L032-P — EID origen capturado al resolver destino

**Estado:** cambio-de-admision-y-direccion-confirmado.

Base mctp_local_output leía primer EID de dispositivo y devolvía EHOSTUNREACH si no había direcciones. Destino mctp_dev_saddr captura primer EID o MCTP_ADDR_NULL bajo lock, fija dst->saddr al resolver ruta directa final o destino de dirección extendida. Admite origen nulo en ruta directa/extendida; tras salto gateway (profundidad distinta de cero) lo rechaza con EHOSTUNREACH. La asignación nueva de tag y cabecera usan el origen capturado; lookup del tag preasignado no se redefine. KUnit añade comprobaciones de salida directa/extendida sin EID y rechazo vía gateway. No garantiza entrega por cable. Pendiente cambio concurrente de EID, gateway múltiple, tags e interoperabilidad.

Fuentes: `net/mctp/route.c`, `net/mctp/device.c`, `include/net/mctp.h`, `include/net/mctpdevice.h`, `net/mctp/test/route-test.c`, `net/mctp/test/utils.c`, `net/mctp/test/utils.h`.

## L032-Q — Referencia viva de dispositivo al capturar EID

**Estado:** cambio-de-ciclo-de-vida-confirmado.

Para ruta directa, destino refcount_inc_not_zero del mdev precede a la lectura de addrs; si no se consigue referencia se abandona búsqueda (valor por defecto EHOSTUNREACH). mctp_dst_from_route adquiere referencia para destino no nulo; se suelta la temporal. __mctp_dev_get también comprueba ref no cero; mctp_dev_put libera addrs al llegar a cero y difiere el objeto por RCU. En base captura del EID era posterior en salida, no afirmar que ocurría bajo el mismo lock. La referencia protege vida del objeto, no garantiza permanencia de la dirección capturada. Pendiente retirada concurrente, rutas, RCU, cambio de EID y pruebas.

Fuentes: `net/mctp/route.c`, `net/mctp/device.c`, `include/net/mctpdevice.h`, `include/net/mctp.h`.

## L032-R — Entrada de destino nulo desde PACKET_HOST

**Estado:** cambio-de-admision-confirmado.

Si falla búsqueda de ruta normal y destino es nulo en PACKET_HOST, base buscaba ruta directa RTN_LOCAL en interfaz de entrada; destino mctp_dst_input_null adquiere mdev vivo de dev, lee mtu y proporciona callback mctp_dst_input sin requerir ruta local. mctp_pkttype_receive libera referencias y retorna NET_RX_SUCCESS tras invocar callback aunque este retorne error; entrega sigue condicionada a validación, bind y claves. KUnit incorpora recepción sobre interfaz sin ruta local y socket wildcard con destino nulo PACKET_HOST. No prueba admisión indiscriminada ni ejecución real de la prueba. Pendiente PACKET_OTHERHOST, rutas, tags, ext y hardware.

Fuentes: `net/mctp/route.c`, `net/mctp/device.c`, `net/mctp/test/route-test.c`, `net/mctp/test/sock-test.c`, `net/mctp/test/utils.c`.

## L032-S — Fragmentación y umbral MTU

**Estado:** cambio-de-tratamiento-de-paquete-confirmado.

Base mctp_local_output añadía cabecera y comparaba skb->len + sizeof(mctp_hdr) con MTU (contabilizando otra vez la cabecera para decidir camino directo); si no cabía según esa decisión, llamaba a mctp_do_fragment_route. Destino usa el helper para todos los casos: valida MTU mínima de cabecera más un byte, envía skb original con flags SOM/EOM/tag si len <= MTU; si fragmenta, mantiene secuencia y tag y copia extensiones. Primer error de salida detiene el bucle, pudiendo haber emitido fragmentos anteriores, y consume skb; fallo de asignación de clave también consume. No confundir retorno del camino con entrega ni cambios de coste con garantía temporal. Pendiente límites MTU incluido exactamente MTU, errores parciales y ejecución KUnit.

Fuentes: `net/mctp/route.c`, `include/net/mctp.h`, `net/mctp/test/route-test.c`, `net/mctp/test/utils.c`, `net/mctp/test/utils.h`.

## Fuentes fijadas

| Ruta | Base | Destino |
|---|---|---|
| `include/net/mctp.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/net/mctp.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/net/mctp.h) |
| `include/net/mctpdevice.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/net/mctpdevice.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/net/mctpdevice.h) |
| `net/mctp/device.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/mctp/device.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/mctp/device.c) |
| `net/mctp/route.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/mctp/route.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/mctp/route.c) |
| `net/mctp/test/route-test.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/mctp/test/route-test.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/mctp/test/route-test.c) |
| `net/mctp/test/sock-test.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/mctp/test/sock-test.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/mctp/test/sock-test.c) |
| `net/mctp/test/utils.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/mctp/test/utils.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/mctp/test/utils.c) |
| `net/mctp/test/utils.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/mctp/test/utils.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/mctp/test/utils.h) |

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->

# IEEE 802.15.4: autoridad, identidad, seguridad y vida útil

> [Índice semántico](README.md) · [Evidencia lote 028](lote-028.json) · [Despacho común, lote 018](sockets-despacho.md)

**Alcance:** comparación estática del socket, control nl802154 y proveedores mac802154 seleccionados; no se ejecutan kernels ni hardware. af_ieee802154.h, ieee802154_netdev.h y ieee802154.rst conservan hash; nl802154.h cambia comentarios, no las declaraciones en el diff leído. No equivalencia integral del subsistema, otros drivers ni 6LoWPAN.

## L028-J — IEEE 802.15.4: autoridad en SIOCSIFADDR

Destino añade, al comienzo de ieee802154_dev_ioctl, comprobación ns_capable(sock_net(sk)->user_ns, CAP_NET_ADMIN) únicamente para SIOCSIFADDR; rechaza con -EPERM antes de copiar ifreq, cargar interfaz o resolver nombre. Base carecía de esa comprobación en la ruta específica. El proveedor mac802154_wpan_ioctl mantiene comprobación de interfaz activa (-EBUSY), familia/tipo y direcciones inválidas (-EINVAL), actualización PAN/short_addr y LLSEC. SIOCGIFADDR no recibe la nueva comprobación. No afirmar que toda ruta alternativa de configuración careciera de autoridad ni que se eliminen LSM/privilegios previos. Ensayar descriptor de otro netns, capacidad en el user namespace propietario, ifreq inválido y lectura/escritura.

## L028-K — IEEE 802.15.4: filtro de dump por ifindex

En nl802154_dump_wpan_phy_parse, si se aporta NL802154_ATTR_IFINDEX, base consultaba el ifindex en init_net; destino lo resuelve en sock_net(skb->sk). Si no se localiza dispositivo la ruta conserva -ENODEV; si tiene ieee802154_ptr fija índice de PHY. El bucle del dump ya filtraba rdev por namespace del socket en ambos cortes. Es alineación de ámbito de resolución del identificador y enumeración, no prueba de acceso autorizado a cada operación NL802154. Comparar dos namespaces, ifindices coincidentes y ausentes, dump filtrado y sin filtros.

## L028-L — IEEE 802.15.4: propagación de error en cambio de netns

cfg802154_switch_netns mueve dispositivos y renombra PHY; en error recorre en sentido inverso los ya movidos. Base reutilizaba err para el resultado de cada restitución y podía devolver éxito si la última restitución tenía éxito a pesar del fallo inicial. Destino declara un err local dentro del bucle de restitución, preservando el error exterior. nl802154_wpan_phy_netns lo devuelve tras put_net. Esto acredita la diferencia de retorno de la operación, no rollback atómico ni restauración total: las restituciones pueden fallar, hay advertencias y se reestablece netns_immutable por interfaz del bucle. Ensayar fallos en distintos pasos y observar estado real y notificaciones después del retorno.

## L028-M — IEEE 802.15.4: consulta de opciones DGRAM y longitud negativa

WPAN_WANTACK, WPAN_WANTLQI, WPAN_SECURITY y WPAN_SECURITY_LEVEL conservan selección de valores. Base convertía len a unsigned en min_t, incluso para longitud negativa, y escribía optlen antes del valor. Destino mantiene wrapper __user de proto (sock_common_getsockopt), comprueba SOL_IEEE802154, usa sockopt_init_user (len negativa -EINVAL), y copia min(sizeof(int), optlen) con iterador antes de escribir optlen en éxito. No es el mismo camino de escritura en error que LLC/RxRPC: el wrapper aquí retorna si falla el cuerpo, sin publicar la longitud. Probar longitudes de 0 a sizeof(int) y mayores, negativa, direcciones inválidas/solo lectura, compat y diferencia entre override de seguridad y estado real de emisión.

## L028-N — mac802154: coherencia de cabecera y política de seguridad de emisión

En las dos funciones de creación de cabecera destino pone a cero la estructura completa en lugar de solo fc. En ieee802154_header_create elimina la asignación anticipada de fc.security_enabled a cb->secen; mac802154_set_header_security es quien lo fija si política habilitada, sin override de desactivación, con out_level distinto de cero y nivel válido. En base un cb->secen antiguo podía persistir aun cuando la función retornaba 0 sin activar seguridad; por ejemplo WPAN_SECURITY_DEFAULT borra el override sin borrar secen. Destino evita esa incoherencia local; no asegura confidencialidad, autenticación, ni transmisión. Ensayar DEFAULT tras ON/OFF, política desactivada, niveles y bytes de cabecera, proveedores RAW/DGRAM.

## L028-O — mac802154: recepción de cabecera con nivel NONE

Si el frame indica security_enabled y la versión no es cero, destino añade rechazo -EINVAL para sec.level == IEEE802154_SCF_SECLEVEL_NONE antes de buscar clave y dispositivo, actualizar contador o descifrar; las tramas sin security_enabled siguen retornando 0 de esta función. La recepción subif llama a llsec_decrypt, y ante retorno no cero descarta antes de incrementar sus estadísticas rx_packets/rx_bytes. No convertir -EINVAL interno en errno de recvmsg ni asumir que el monitor observa lo mismo (su vía es separada). Ensayar frames con seguridad coherente/incoherente, niveles, contadores y observación de drop.

## L028-P — mac802154: propiedad de recepción diferida y retirada

En las ramas BEACON/MAC_CMD la copia skb recibida por subif se transfiere a mac_pkt sin skb_get adicional; el worker o flush libera skb y referencia netdev. Se elimina una adquisición extra de referencia en esa ruta; la contabilidad final bajo carreras requiere prueba. Durante unregister_hw se añade cancel_delayed_work_sync(&local->scan_work) después de retirar interfaces y liberar RTNL, antes de destruir las colas. Ensayar adquisición/cancelación de scan, recepción concurrente, eliminación de interfaz y recursos; no da garantías de ausencia de fugas en todos los drivers.

## L028-Q — mac802154: beacon bajo RTNL y cancelación

Base incrementaba secuencia antes de asignar skb y comprobar beacon_req, y obtenía la interfaz de la solicitud bajo RCU, luego enviaba vía ieee802154_mlme_tx. Destino asigna primero, toma RTNL, verifica solicitud existente, coincidencia wpan_dev y estados running de subif y netdev, retorna -ECANCELED y libera si falla; incrementa secuencia tras estas comprobaciones y transmite con ieee802154_mlme_tx_locked. El worker mantiene su tratamiento de error y reprogramación según intervalo. No afirmar que la cancelación sea notificación de usuario o garantía temporal; probar parada, reemplazo de solicitud y sincronización de envío.

## L028-R — mac802154: identidad y contabilidad de asociaciones

Tras respuesta de asociación exitosa se busca al posible hijo previo usando dirección extendida; base usaba child->mode que podía ser SHORT tras asignar short_addr; cfg802154_pan_device_is_matching rechaza búsqueda SHORT. Destino fija EXTENDED_ADDRESSING, elimina y libera el registro existente y solo incrementa nchildren si no existía. Base incrementaba siempre y no liberaba exchild en ese camino. La comprobación previa de capacidad max_associations sigue antes de este reemplazo: no se promete admisión de retransmisión si la tabla ya está llena. Probar retransmisiones, short/extended, cupo en límite y contabilidad durante alta/baja.

**Pendientes:** L028-J–R, incluyendo matriz de autoridad y namespaces, comportamiento de proveedores, errores/efectos parciales, netlink/compat, validación de seguridad, asociación y carrera de retirada, hardware, drivers y 6LoWPAN; no se acredita cumplimiento ni rendimiento.

## Fuentes fijadas

| Ruta | Base | Destino |
|---|---|---|
| `Documentation/networking/ieee802154.rst` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/Documentation/networking/ieee802154.rst) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/Documentation/networking/ieee802154.rst) |
| `include/linux/net.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/net.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/net.h) |
| `include/net/af_ieee802154.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/net/af_ieee802154.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/net/af_ieee802154.h) |
| `include/net/nl802154.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/net/nl802154.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/net/nl802154.h) |
| `net/ieee802154/core.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/ieee802154/core.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/ieee802154/core.c) |
| `net/ieee802154/nl802154.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/ieee802154/nl802154.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/ieee802154/nl802154.c) |
| `net/ieee802154/pan.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/ieee802154/pan.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/ieee802154/pan.c) |
| `net/ieee802154/socket.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/ieee802154/socket.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/ieee802154/socket.c) |
| `net/mac802154/iface.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/mac802154/iface.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/mac802154/iface.c) |
| `net/mac802154/llsec.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/mac802154/llsec.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/mac802154/llsec.c) |
| `net/mac802154/main.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/mac802154/main.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/mac802154/main.c) |
| `net/mac802154/rx.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/mac802154/rx.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/mac802154/rx.c) |
| `net/mac802154/scan.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/mac802154/scan.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/mac802154/scan.c) |
| `net/mac802154/tx.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/mac802154/tx.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/mac802154/tx.c) |
| `net/socket.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/socket.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/socket.c) |

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->

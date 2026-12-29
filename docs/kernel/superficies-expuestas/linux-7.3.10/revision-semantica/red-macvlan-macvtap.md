# MACVLAN/MACVTAP: autoridad, distribución y observación

> [Índice semántico](README.md) · [Manifiesto lote 041](lote-041.json) · [Cruce man-pages](man-pages-lote-041.md)

**Corte:** Linux 6.18.66 → 7.3.10. Cotejo estático focalizado; separar identidad UAPI, autoridad, observabilidad, implementación y pruebas. Sin ejecución ni certificación de compatibilidad; no duplicar acreditación de 019/020/039/040.

## L041-A — Autoridad sobre recursos compartidos y dispositivo inferior

**Estado:** cambio-de-admision-confirmado-estaticamente.

macvlan_validate añade -EPERM y extack vinculado a IFLA_MACVLAN_BC_QUEUE_LEN si el valor supera MACVLAN_DEFAULT_BC_QUEUE_LEN y falta capable(CAP_NET_ADMIN), que el mensaje identifica en el user namespace inicial. macvlan_common_newlink, al resolver un lowerdev que es otra macvlan, comprueba rtnl_dev_link_net_capable(dev, dev_net(lowerdev)); devuelve -EPERM si falta autoridad. macvlan_changelink hace la comprobación sobre el lowerdev para BC_QUEUE_LEN o BC_CUTOFF antes de mutar parámetros. No equivale a prohibir toda creación cross-netns; distinguir autoridad inicial, namespace del dispositivo real y autoridad de rtnetlink ya 019. MACVTAP comparte macvlan_common_newlink, validar su ruta y configuración. Ensayar pares user/netns, extack y rechazo sin mutación; no asignar competencia maGNUx.

Fuentes: `drivers/net/macvlan.c`, `drivers/net/macvtap.c`, `include/uapi/linux/if_link.h`.

## L041-B — Multicast con MAC de origen compartida y cola de difusión

**Estado:** cambio-de-entrega-y-recursos-confirmado-estaticamente.

macvlan_multicast_rx conserva caso sin origen localizado y caso VEPA; en el restante caso localizado ya no excluye src->dev y difunde a VEPA y BRIDGE en vez de solo VEPA: la MAC de origen compartida (p.ej. virtual) no permite distinguir vuelta local de trama externa. El filtro multicast y el tratamiento del modo siguen aplicándose; no garantiza entrega universal ni ausencia de duplicados. macvlan_broadcast_enqueue verifica longitud de cola sin lock antes de clonar, mantiene control de cola posterior y precisa razón de descarte MACVLAN_BROADCAST_BACKLOG al liberar el clon; sigue contando rx_dropped. Probar límite, saturación, modo y suscripción multicast; no inferir rendimiento ni errno de red a partir de descarte interno.

Fuentes: `drivers/net/macvlan.c`, `tools/testing/selftests/net/macvlan_mcast_shared_mac.sh`.

## L041-C — Observación de estado y lista de direcciones bajo RCU

**Estado:** cambio-de-observacion-concurrente-confirmado-estaticamente.

En macvlan_fill_info se adquiere RCU explícitamente y se leen modo, flags, longitud solicitada y cutoff con READ_ONCE; las escrituras relevantes usan WRITE_ONCE. MACADDR_COUNT se reserva y se completa con el total efectivamente serializado, en vez de copiar un contador que puede variar; el nest vacío se cancela y nla_nest_end_safe puede fallar. El helper devuelve número o -EMSGSIZE, y el error de construcción libera RCU y retorna -EMSGSIZE. No es snapshot transaccional de todos los parámetros ni garantía de entrega del dump. El registro del notifier aborta init si falla; comprobar ciclo y rollback de módulo. Pendientes carreras de modificación/dump y límites de mensaje.

Fuentes: `drivers/net/macvlan.c`, `include/uapi/linux/if_link.h`.

## Fuentes fijadas

| Ruta | Base | Destino |
|---|---|---|
| `drivers/net/macvlan.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/net/macvlan.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/net/macvlan.c) |
| `drivers/net/macvtap.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/net/macvtap.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/net/macvtap.c) |
| `include/uapi/linux/if_link.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/if_link.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/if_link.h) |
| `tools/testing/selftests/net/macvlan_mcast_shared_mac.sh` | Ausente según inventario | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/tools/testing/selftests/net/macvlan_mcast_shared_mac.sh) |

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->

# HSR/PRP: RedBox, admisión y observación

> [Índice semántico](README.md) · [Manifiesto lote 042](lote-042.json) · [Cruce man-pages](man-pages-lote-042.md)

**Corte:** Linux 6.18.66 → 7.3.10. Cotejo estático focalizado; separar identidad UAPI, autoridad, observabilidad, implementación y pruebas. Sin ejecución ni certificación de compatibilidad; no duplicar acreditación de 019/020/038–041.

## L042-I — Admisión PRP con interlink y tratamiento de índice inválido

**Estado:** ampliacion-de-contrato-de-admision-confirmada.

hsr_newlink exige que un IFLA_HSR_INTERLINK suministrado resuelva dispositivo en link_net, si no -EINVAL y extack Interlink does not exist. Conserva exclusión de interlink igual a esclavos; elimina rechazo específico de PRP con interlink y pasa PRP_V1 a finalize. En finalize publica redbox y MAC del interlink antes de añadir puertos y activar RX, para dimensionar estado por puerto. Amplía combinación admisible de atributos existentes, no número nuevo ni éxito incondicional. Pendientes namespace, privilegios, topologías, alias/índices, fallos de alta y compatibilidad iproute2.

Fuentes: `net/hsr/hsr_netlink.c`, `net/hsr/hsr_device.c`, `net/hsr/hsr_framereg.c`, `include/uapi/linux/if_link.h`, `include/uapi/linux/hsr_netlink.h`.

## L042-J — Proxy-announce, clasificación y aislamiento de segmentos PRP

**Estado:** cambio-de-distribucion-y-protocolo-confirmado.

send_prp_supervision_frame usa MAC anunciada addr en payload y, si RedBox por INTERLINK, agrega TLV RedBox-MAC tipo 30 y EOT longitud cero antes de padding. hsr_get_node admite supervisión PRP sin tag frontal (no exige hsr_ethhdr en ese caso); SAN se identifica si no hay RCT fuera del master, en lugar de la antigua evaluación RCT/LSDU para inicialización. prp_drop_frame evita supervisión hacia interlink y tránsito directo LAN A/B; unicast conocido en node_db no sale hacia SAN, y SAN conocido en proxy_node_db no vuelve a LAN. Clasificación se hace una vez para PRP RedBox unicast; HSR conserva política diferenciada de prp_is_lan_dup. No afirmar aislamiento de seguridad, autenticación ni conformidad IEC; pendientes frames anómalos, SAN/DANP, multicast, offload, proxies y topologías.

Fuentes: `net/hsr/hsr_device.c`, `net/hsr/hsr_forward.c`, `net/hsr/hsr_framereg.c`, `net/hsr/hsr_framereg.h`, `tools/testing/selftests/net/hsr/hsr_prp_redbox.sh`.

## L042-K — Dump de atributos, estado de nodo y restauración MAC

**Estado:** cambio-de-observacion-y-retirada-confirmado.

hsr_fill_info añade IFLA_HSR_INTERLINK cuando existe el puerto y emite IFLA_HSR_VERSION si no PRP; ambos atributos previos. hsr_get_node_data inicializa if1_seq/if2_seq a cero; PRP conserva cero en destino, HSR obtiene mayor bit marcado por puerto opuesto en último bloque insertado (no el último paquete temporal necesariamente); la base leía seq_out opuesto. Si puerto AddrB ya no existe devuelve ifindex -1 en lugar de desreferenciar NULL. En hsr_del_port se restaura MAC original y notifica NETDEV_CHANGEADDR solo al esclavo B PRP; antes restauraba en la rama general de baja. No confundir dump con contador de paquetes ni cero con ausencia concluyente de tráfico. Pendientes clientes, notificaciones, hot unplug, migración y concurrencia.

Fuentes: `net/hsr/hsr_netlink.c`, `net/hsr/hsr_framereg.c`, `net/hsr/hsr_slave.c`, `include/uapi/linux/if_link.h`, `include/uapi/linux/hsr_netlink.h`.

## Fuentes fijadas

| Ruta | Base | Destino |
|---|---|---|
| `include/uapi/linux/hsr_netlink.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/hsr_netlink.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/hsr_netlink.h) |
| `include/uapi/linux/if_link.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/if_link.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/if_link.h) |
| `net/hsr/hsr_device.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/hsr/hsr_device.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/hsr/hsr_device.c) |
| `net/hsr/hsr_forward.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/hsr/hsr_forward.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/hsr/hsr_forward.c) |
| `net/hsr/hsr_framereg.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/hsr/hsr_framereg.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/hsr/hsr_framereg.c) |
| `net/hsr/hsr_framereg.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/hsr/hsr_framereg.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/hsr/hsr_framereg.h) |
| `net/hsr/hsr_netlink.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/hsr/hsr_netlink.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/hsr/hsr_netlink.c) |
| `net/hsr/hsr_slave.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/hsr/hsr_slave.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/hsr/hsr_slave.c) |
| `tools/testing/selftests/net/hsr/hsr_prp_redbox.sh` | Ausente según inventario | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/tools/testing/selftests/net/hsr/hsr_prp_redbox.sh) |

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->

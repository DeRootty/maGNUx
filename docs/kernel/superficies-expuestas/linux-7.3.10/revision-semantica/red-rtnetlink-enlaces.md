# Rtnetlink: inventario de enlaces, consultas y eventos

> [Índice semántico](README.md) · [Evidencia lote 019](lote-019.json)

**Alcance:** comparación estática de las dos revisiones fijadas; no se ha ejecutado ninguno de los kernels.

## L019-D — RTEXT_FILTER_NAME_ONLY: respuesta reducida y consistencia

Se añade el bit 1<<8 en RTEXT_FILTER_NAME_ONLY, transportado por IFLA_EXT_MASK. RTM_GETLINK individual y dump usan una respuesta compuesta por ifinfomsg (incluye ifindex, tipo y flags), IFLA_IFNAME e IFLA_PROP_LIST con nombres alternativos; se omiten los atributos posteriores, incluso IFLA_TARGET_NETNSID, MTU y estadísticas, porque se abandona el constructor antes de ellos. No es una lista de strings ni un volcado completo. El dump usa RCU en vez de RTNL, conserva filtros master/kind y secuencia dev_base_seq; el individual toma referencia del dispositivo y reintenta bajo RTNL si el buffer calculado queda pequeño por crecimiento de nombres alternativos. EINVAL si no hay índice ni nombre, ENODEV si no existe; la ruta completa sincroniza carrier bajo RTNL, la reducida no pasa por esa sincronización normal. No inferir una foto atómica de todo el namespace. Base carece del efecto del nuevo bit, por lo que un cliente debe aceptar una respuesta completa de un kernel anterior y verificar presencia de campos, no tratar ausencia como valor cero.


## L019-E — Límite de lista SR-IOV y omisión real de estadísticas

Para RTEXT_FILTER_VF, el tamaño y serialización de IFLA_VFINFO_LIST pasan a limitar las entradas a 128, o 256 con RTEXT_FILTER_SKIP_STATS. IFLA_NUM_VF conserva el número real del dispositivo; no equivale al número de registros retornados. Motivación estructural: nla_len del atributo contenedor es u16. Se conserva la condición de proveedor y dispositivo padre, sin declarar disponibilidad de SR-IOV en un equipo concreto. Adicionalmente el filtro SKIP_STATS evita el cálculo y emisión de IFLA_STATS/IFLA_STATS64 en la respuesta general, no solo el conjunto de estadísticas de VF. Un consumidor no puede usar la longitud de lista como inventario exhaustivo, rellenar ausentes con cero ni considerar pérdida de las VF restantes.


## L019-F — Publicación de interfaz: retraso de KOBJ_ADD

En base netdev_register_kobject podía anunciar el kobject por la ruta normal antes de acabar el registro de dispositivo y sus notifiers. Destino activa supresión de uevent antes de device_add y añade netdev_uevent_add tras el éxito de NETDEV_REGISTER; vuelve a habilitar uevent y emite KOBJ_ADD antes del RTM_NEWLINK de registro cuando éste se emite por esa rama. Reduce la ventana en la que userspace recibe alta sin dispositivo completamente registrado por esta ruta. No se identifica KOBJ_ADD con RTM_NEWLINK: hay ramas de inicialización rtnl que postergan el mensaje de enlace, otros productores y pérdida de mensajes. No promete orden global de uevents, device renames, hotplug y netlink. El desregistro por namespace y cambios de lock/RCU son dependencias internas que pueden afectar concurrencia; no se declaran nueva ABI de locks.


## L019-G — Consulta por ioctl SIOCGHWTSTAMP/SIOCSHWTSTAMP

Los números de ioctl de sockios.h no cambian. Base devolvía a dev_eth_ioctl (camino legacy) si faltaba ndo_hwtstamp_get/set y propagaba ese fallback a los helpers lower. Destino elimina esos fallbacks, comprueba presencia (ENODEV) y selecciona proveedor hwtstamp PHY o netdev con guardas explícitas; EOPNOTSUPP si falta callback requerido. En el caso PHY con see_all_hwtstamp_requests también exige callback get para guardar configuración anterior y set para notificar; no certificar todos los drivers convertidos ni que el mismo error vaya a producirse por cada hardware. Mantener separación entre autorización del ioctl, existencia del proveedor y su resultado. El lote 020 debe contrastar API ethtool/timestamping específica, no deducirla de la desaparición del fallback.


## L019-H — Reselección de cola TX y configuración local

Aparece net/core/txq_reselection_ms en tabla duplicada por namespace, modo 0644, handler ms_jiffies y valor inicial 1000 ms en net_defaults. Para sk_tx_queue_get de sockets completos, si el valor es distinto de cero y el timestamp de mapping más el intervalo está vencido, devuelve -1 internamente y el selector puede escoger cola de nuevo; cero desactiva esta comprobación temporal. Socket ausente o mapping inválido dan -1 como caso distinto; los sockets no completos conservan mapping. No es un plazo de envío, garantía de afinidad o latencia; permiso de escribir sysctl depende de montaje/user namespace y política. qdisc_max_burst y RPS se cribaron como dependencias, sin cerrar sus contratos específicos.

**Ensayos y límites:** Ensayar GETLINK reducido/completo, SKIP_STATS con/sin hardware VF, altnames y retirada concurrentes; capturar subsistemas de uevent y Netlink por separado, timestamping con proveedores concretos y sysctl por dos netns. No certificar equipos ni disponibilidad de opciones a partir de cabecera.

## Fuentes fijadas

| Ruta | Base | Destino |
|---|---|---|
| `include/linux/netdevice.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/netdevice.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/netdevice.h) |
| `include/uapi/linux/if_link.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/if_link.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/if_link.h) |
| `include/uapi/linux/rtnetlink.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/rtnetlink.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/rtnetlink.h) |
| `include/uapi/linux/sockios.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/sockios.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/sockios.h) |
| `net/core/dev.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/core/dev.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/core/dev.c) |
| `net/core/dev_ioctl.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/core/dev_ioctl.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/core/dev_ioctl.c) |
| `net/core/net-sysfs.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/core/net-sysfs.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/core/net-sysfs.c) |
| `net/core/net_namespace.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/core/net_namespace.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/core/net_namespace.c) |
| `net/core/rtnetlink.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/core/rtnetlink.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/core/rtnetlink.c) |
| `net/core/sysctl_net_core.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/core/sysctl_net_core.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/core/sysctl_net_core.c) |

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->

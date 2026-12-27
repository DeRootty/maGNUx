# Ethtool: calidad PHY, colas, RSS y timestamping

> [Índice semántico](README.md) · [Evidencia lote 020](lote-020.json) · [Lote 019: enlaces y timestamping](red-rtnetlink-enlaces.md)

**Alcance:** comparación estática de las dos revisiones fijadas; no se ha ejecutado ninguno de los kernels.

## L020-A — MSE_GET: calidad de señal PHY

Operación y respuesta MSE_GET/MSE_GET_REPLY nuevas. Se selecciona un PHY mediante la cabecera de solicitud; sin PHY o callbacks necesarios EOPNOTSUPP, enlace caído ENETDOWN. Se devuelven capacidades y muestras según el proveedor: canales A–D soportados preferentemente por separado, o peor canal o medida global según capacidades. La ausencia de una medida no significa error cuadrático cero. GET no incorpora flag administrativo de Generic Netlink; conserva resolución del dispositivo y restricciones del contexto. No acredita la existencia de sensor, precisión, estabilidad temporal ni capacidad de calibración en todo equipo.


## L020-B — Coalescencia CQE y contadores de pausa

RX_CQE_FRAMES y RX_CQE_NSECS añaden ajustes u32 al contrato de coalescencia. GET/SET necesitan los callbacks correspondientes; falta de operación EOPNOTSUPP, parámetro no soportado según supported_coalesce_params EINVAL en SET. GET no emite necesariamente atributos cero no soportados; no interpretar omisiones como valor programado. SET sigue el control administrativo de la familia. En estadísticas de pausa se agrega TX_PAUSE_STORM_EVENTS, opcional y dependiente del proveedor que rellene el contador; no es una política automática de mitigación. No afirmar que una operación exitosa garantice temporización del hardware ni que todos los contadores estén disponibles.


## L020-C — RSS: dominio del hash y persistencia de tabla solicitada

HFUNC pasa de mínimo 1 sin máximo específico a una política explícita 1..255 de NLA_U32 en SET y CREATE de Netlink; se convierte a u8 sin truncamiento de una petición fuera de ese dominio. INPUT_XFRM se actualiza también con helper u8 desde u32. Se conserva el tamaño de indirection table solicitado por usuario en la configuración RSS (por defecto o contexto) y se borra al resetearla, ajustando el seguimiento que antes difería entre ioctl y Netlink. Los dominios de política y de algoritmos realmente admitidos no son iguales: el driver y callbacks siguen decidiendo. No convertir el tamaño solicitado en garantía de retención de mapeos físicos al alterar canales. SET administrativo; verificar valores límite y resize en ambos mecanismos.


## L020-D — Reducción de canales y colas ocupadas

El chequeo previo de ocupación AF_XDP en un único intervalo se reemplaza por comprobaciones RX y TX independientes al reducir canales, tanto en el ioctl como en Netlink. netdev_queue_busy contempla para RX los vínculos AF_XDP, cesión de cola y proveedor de memoria; para TX AF_XDP. Una cola que se pretende retirar ocupada causa EINVAL; no confundir con EBUSY de una petición de creación/cesión. Mantener la separación entre identidad de cola y su disponibilidad. La prueba de índices de canales combinados y separados exige dispositivo concreto; no se concluye atomicidad entre todas las operaciones de reconfiguración.


## L020-E — TSCONFIG: cardinalidad de bitsets y selección de proveedor

Para los bitsets TX/RX de TSCONFIG, el chequeo local ffs!=fls anterior podía no rechazar el conjunto vacío (se obtenía -1, sujeto a validación posterior); ahora hweight32!=1 rechaza explícitamente conjunto vacío o múltiple por EINVAL y señala el atributo. No deducir que base aceptara finalmente la configuración vacía. Las guardas de GET y SET permiten seleccionar proveedor PHY cuando corresponde, incluso sin el ndo correspondiente del netdev; la ruta del proveedor NETDEV sigue dependiendo de su operación. SET usa GENL_UNS_ADMIN_PERM, GET no tiene esa marca. Se mantienen restricciones y disponibilidad del proveedor; no confundir configuración de sello temporal con timestamp de transmisión realmente producido. net_tstamp.h idéntico por hash; no extender a todos los caminos ioctl sin prueba.


## L020-F — Estadísticas legacy y velocidades nuevas: comentario frente a ABI

Los comentarios de ethtool_gstrings.len y ethtool_stats.n_stats hacen explícita la entrada opcional. En ambos cortes el ioctl comprueba el valor no cero frente al recuento real y, si difiere, devuelve recuento cero sin datos; cero solicita el recuento real y el solicitante sigue necesitando buffer suficiente y permisos. Es documentación de una conducta ya presente, no implementación nueva del valor cero. Se incorporan valores nominales de modos de enlace 1.6T y su velocidad; que exista una enumeración o tabla de velocidad no prueba que exista NIC, PHY o driver capaz de negociarlos.


## L020-G — Secuenciación de notificaciones Ethtool

El destino asigna la secuencia incremental en el tramo protegido por mutex de broadcast y serializa el envío multicast de notificaciones de la familia; antes se asignaba al construir el mensaje. La secuencia es de publicación de esa familia, no reloj ni identificador de operación global entre familias o namespaces; puede haber huecos, pérdida y vuelta del contador. Unicast, respuesta y efecto del driver son hechos distintos. No prometer entrega completa ni ordenar eventos de RTNL por este contador.

**Ensayos y límites:** Ensayar MSE sin PHY/link/callbacks y con cada capacidad, coalescencia y estadísticas en NIC real, RSS 0/1/255/256 y tamaños de tablas, reducción de canales ocupados, timestamping con proveedores PHY y NETDEV, bitsets vacíos/múltiples, buffers legacy, notificaciones concurrentes y pérdida. Ensayos no ejecutados.

## Fuentes fijadas

| Ruta | Base | Destino |
|---|---|---|
| `Documentation/netlink/specs/ethtool.yaml` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/Documentation/netlink/specs/ethtool.yaml) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/Documentation/netlink/specs/ethtool.yaml) |
| `include/linux/ethtool.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/ethtool.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/ethtool.h) |
| `include/linux/phy.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/phy.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/phy.h) |
| `include/net/netdev_queues.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/net/netdev_queues.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/net/netdev_queues.h) |
| `include/uapi/linux/ethtool.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/ethtool.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/ethtool.h) |
| `include/uapi/linux/ethtool_netlink_generated.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/ethtool_netlink_generated.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/ethtool_netlink_generated.h) |
| `include/uapi/linux/net_tstamp.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/net_tstamp.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/net_tstamp.h) |
| `net/core/dev_ioctl.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/core/dev_ioctl.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/core/dev_ioctl.c) |
| `net/core/netdev_queues.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/core/netdev_queues.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/core/netdev_queues.c) |
| `net/core/timestamping.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/core/timestamping.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/core/timestamping.c) |
| `net/ethtool/Makefile` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/ethtool/Makefile) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/ethtool/Makefile) |
| `net/ethtool/channels.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/ethtool/channels.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/ethtool/channels.c) |
| `net/ethtool/coalesce.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/ethtool/coalesce.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/ethtool/coalesce.c) |
| `net/ethtool/common.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/ethtool/common.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/ethtool/common.c) |
| `net/ethtool/ioctl.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/ethtool/ioctl.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/ethtool/ioctl.c) |
| `net/ethtool/mse.c` | Ausencia contrastada en directorio | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/ethtool/mse.c) |
| `net/ethtool/netlink.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/ethtool/netlink.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/ethtool/netlink.c) |
| `net/ethtool/netlink.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/ethtool/netlink.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/ethtool/netlink.h) |
| `net/ethtool/pause.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/ethtool/pause.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/ethtool/pause.c) |
| `net/ethtool/rss.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/ethtool/rss.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/ethtool/rss.c) |
| `net/ethtool/ts.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/ethtool/ts.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/ethtool/ts.h) |
| `net/ethtool/tsconfig.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/ethtool/tsconfig.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/ethtool/tsconfig.c) |
| `net/ethtool/tsinfo.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/ethtool/tsinfo.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/ethtool/tsinfo.c) |

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->

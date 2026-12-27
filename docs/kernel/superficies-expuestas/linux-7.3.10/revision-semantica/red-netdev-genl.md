# Netdev Generic Netlink: cesión de colas, memoria y NAPI

> [Índice semántico](README.md) · [Evidencia lote 020](lote-020.json) · [Lote 019: NSID](red-namespaces-nsid.md)

**Alcance:** comparación estática de las dos revisiones fijadas; no se ha ejecutado ninguno de los kernels.

## L020-M — QUEUE_CREATE: cesión RX física a dispositivo virtual

Nueva operación administrativa GENL_ADMIN_PERM, comprobada con netlink_capable CAP_NET_ADMIN (user namespace inicial). QUEUE_LEASE anidado exige ifindex físico, ID y tipo RX; NSID opcional no negativo con guarda adicional capable(CAP_NET_ADMIN). NSID solicitado no resoluble ENONET (si se omite se usa el namespace del socket), dispositivo ausente ENODEV, inelegibilidad EINVAL, índice fuera de rango ERANGE, cola ocupada por AF_XDP, lease o proveedor de memoria EBUSY. Las cesiones de un dispositivo virtual se restringen a un único dispositivo físico (mezcla EOPNOTSUPP); necesita ndo_queue_create. Retorna ID de cola una vez materializada la cesión; error posterior de respuesta no demuestra que se deshiciera el efecto. Hay referencias y limpieza específicas del vínculo. No se afirma compatibilidad con cualquier NIC, transferencia de propiedad del namespace ni capacidad universal de crear colas.


## L020-N — QUEUE_GET: observación de cesión e identidad relativa

GET/dump de colas muestra vínculo de la física a virtual mediante tipo, ID, ifindex y NSID relativo si cruzan namespaces; el camino puede asignar NSID al consultar (peernet2id_alloc). La información de proveedor de memoria de la virtual se obtiene a partir de la cola física cedida. GET y dump no tienen flag administrativo propio, pero la búsqueda está acotada al namespace de socket y sus referencias. No confundir información de la cola con permiso de usarla; ausencia de atributo no certifica disponibilidad ni prueba falta de vínculo fuera del ámbito interrogado.


## L020-O — BIND_RX: tamaño de página DMA-BUF

NETDEV_A_DMABUF_RX_PAGE_SIZE u32, rango PAGE_SIZE..U32_MAX y potencia de dos (si no EINVAL), por defecto PAGE_SIZE. Tamaño de DMA-BUF y direcciones/longitudes DMA de scatterlist deben cumplir alineación. Tamaño distinto requiere soporte del campo QCFG_RX_PAGE_SIZE; falta de soporte EOPNOTSUPP. Nueva ruta de configuración de cola combina defaults del driver y override de proveedor de memoria y valida la configuración. BIND_RX conserva GENL_UNS_ADMIN_PERM (capacidad en namespace propietario del netns); si física cedida a virtual, la petición sobre física se rechaza EBUSY, la dirección de vinculación importa. Se requieren fd y memoria utilizables. No acreditar zero-copy, IOMMU o disponibilidad por la mera cabecera.


## L020-P — BIND_TX: proveedor físico detrás de virtual

BIND_TX no exige flag administrativo de familia en ninguno de los cortes. Destino selecciona dispositivo con NETMEM_TX_DMA directamente, o en NETMEM_TX_NO_DMA busca el físico de la cesión; incapacidad de seleccionar proveedor EOPNOTSUPP. Conserva comprobaciones fd, mapeo DMA, vinculación y límites del destino/socket, y ajusta referencias y liberación al desasociar. La operación no concede por ello control RX, acceso a otro socket ni privilegios generales del dispositivo. No garantizar transmisión, aislamiento efectivo de hardware ni ausencia de copias.


## L020-Q — NAPI threaded busy poll y filtros page-pool

NAPI_THREADED_BUSY_POLL = 2 amplía 0..1 a 0..2; napi_set_threaded gestiona kthread y flags, con posible transición en la siguiente ronda de procesamiento. NAPI_SET usa GENL_ADMIN_PERM, GET reporta modo. No es una cota temporal de respuesta. Los dump de PAGE_POOL_GET y PAGE_POOL_STATS_GET admiten filtro IFINDEX (1..S32_MAX, anidado bajo info en stats); GET individual por ID no se reemplaza. Sin coincidencias, volcado sin registros; ausencia de estadísticas puede depender de configuración CONFIG_PAGE_POOL/CONFIG_PAGE_POOL_STATS. Consultas sin flag administrativo propio; no confundir filtro de lectura con modificación del pool.

**Ensayos y límites:** Ensayar cesión sin/con admin y user namespaces, NSID inválido, cola ocupada, creación y desconexión concurrente, error de entrega de respuesta tras creación, tamaños y alineaciones de DMA-BUF, BIND_TX virtual y físico con sockets propios, modos NAPI y filtros page-pool. Hardware, aislamiento DMA y concurrencia no probados.

## Fuentes fijadas

| Ruta | Base | Destino |
|---|---|---|
| `Documentation/netlink/specs/netdev.yaml` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/Documentation/netlink/specs/netdev.yaml) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/Documentation/netlink/specs/netdev.yaml) |
| `include/net/netdev_rx_queue.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/net/netdev_rx_queue.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/net/netdev_rx_queue.h) |
| `include/uapi/linux/netdev.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/netdev.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/netdev.h) |
| `net/core/Makefile` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/core/Makefile) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/core/Makefile) |
| `net/core/dev.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/core/dev.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/core/dev.c) |
| `net/core/dev_api.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/core/dev_api.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/core/dev_api.c) |
| `net/core/devmem.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/core/devmem.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/core/devmem.c) |
| `net/core/netdev-genl-gen.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/core/netdev-genl-gen.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/core/netdev-genl-gen.c) |
| `net/core/netdev-genl.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/core/netdev-genl.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/core/netdev-genl.c) |
| `net/core/netdev_config.c` | Ausencia contrastada en directorio | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/core/netdev_config.c) |
| `net/core/netdev_queues.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/core/netdev_queues.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/core/netdev_queues.c) |
| `net/core/netdev_rx_queue.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/core/netdev_rx_queue.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/core/netdev_rx_queue.c) |
| `net/core/page_pool_user.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/core/page_pool_user.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/core/page_pool_user.c) |
| `net/netlink/genetlink.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/netlink/genetlink.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/netlink/genetlink.c) |

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->

# AF_XDP: autoridad, colas, memoria compartida y transmisión

> [Índice semántico](README.md) · [Evidencia lote 022](lote-022.json) · [Lote 020: Netdev Generic Netlink](red-netdev-genl.md) · [Lote 008: helpers](bpf-helpers.md)

**Alcance:** comparación estática de contratos seleccionados en las dos revisiones fijadas; sin ejecución de los kernels. Los símbolos internos se usan como evidencia de la frontera y no como API pública.

## L022-P — Socket y cabeceras públicas AF_XDP

if_xdp.h, xdp_diag.h y af_xdp.rst son idénticos por hash. xsk_create conserva ns_capable(net->user_ns,CAP_NET_RAW), SOCK_RAW y protocolo 0, con EPERM, ESOCKTNOSUPPORT y EPROTONOSUPPORT en guardas respectivas. No se deduce equivalencia de bind, transmisión o drivers a partir de ello. xsk_diag_fill amplía su parámetro interno sk_ino de int a u64, pero sigue escribiéndolo a xdiag_ino u32. Por tanto no acredita identidad de inode completa de 64 bits en ese mensaje; no confundir cookie/descriptor con número de inode presentado.


## L022-Q — Colas cedidas y resolución del pool AF_XDP

xsk_reg_pool_at_qid antes registraba en colas reales RX/TX de dev solicitado tras comprobar rango. Ahora __xsk_reg_pool_at_qid comprueba pool existente EBUSY, y si RX está cedida solo el leasee puede resolver la cola física referenciada (no leasee EBUSY); toma lock del dispositivo físico para registro. La retirada hace la misma resolución para limpiar. xsk_dev_queue_valid acepta tanto dev/queue index exactos como el par físico de la cesión; antes xsk_rcv_check exigía coincidencia directa o EINVAL. Sigue exigiendo socket enlazado, tamaño/SG y demás guardas. Un vínculo lógico no concede automáticamente acceso a cualquier cola física; disponibilidad depende de administración de leases y driver. Conectar con el lote 020 sin duplicar la interfaz de control de cesión; aquí se contrasta su consumidor XSK.


## L022-R — UMEM compartida: admisión temprana de FQ/CQ y pin parcial

En bind con XDP_SHARED_UMEM y dispositivo o queue_id diferente del socket origen, base comprobaba existencia FQ/CQ en xp_assign_dev_shared después de crear pool; destino exige xsk_validate_queues antes de crear pool, EINVAL si falta alguna. Para misma combinación dev/qid sigue rechazando FQ/CQ propias y reutiliza pool referenciado. Se conservan restricciones sobre flags adicionales y origen ya enlazado. En xdp_umem_pin_pages, el fallo parcial de pin devuelve ENOMEM (o error negativo de pin); destino desancla explícitamente npgs obtenidas sin reducir umem->npgs, conservando el número de páginas solicitado para contabilidad posterior. No se declara nueva política de memlock ni ausencia de doble contabilidad sin pruebas de pin parcial y liberación.


## L022-S — TX con checksum solicitado y restricciones del dispositivo

xp_assign_dev añade EOPNOTSUPP si pool->tx_sw_csum y el dispositivo indica IFF_TX_SKB_NO_LINEAR, antes de registrar pool. En metadata de TX conserva chequeo de checksum dentro del descriptor y añade hr+csum_start < U16_MAX (EINVAL si supera/iguala). xsk_skb_csum conserva cálculo software cuando se solicita y CHECKSUM_PARTIAL; si no, clasifica Ethernet y VLAN de IP4/IP6 y TCP/UDP con posición de checksum concordante para completar protocol y offsets de cabeceras del skb. Para formatos no reconocidos sale sin modificar esa representación, no constituye rechazo general de otros protocolos ni garantiza checksum generado en hardware. Disponibilidad zero-copy depende de features, driver, scatter/gather, MTU y DMA; fallback a copy permitido si no se fuerza zero-copy en las ramas existentes.


## L022-T — Completions TX y anchura de dirección en kernels nativos de 32 bits

La dirección de descriptor XDP es u64 en UAPI. Base guardaba una dirección TX singular en destructor_arg mediante conversión a uintptr_t y bit de marca. Destino usa esa representación solo si CONFIG_64BIT; en kernel nativo de 32 bits asigna xsk_addrs para conservar u64, pudiendo dar ENOMEM. El camino de completar/consumir el skb distingue dirección marcada frente a estructura, ya no usa únicamente num_descs>1; preserva el dato necesario para la CQ. También retira fallback descriptor-a-descriptor para UMEM compartida sin SG y lo integra en el camino batch que reserva espacio de completion. Errores EOVERFLOW de primer descriptor cancelan reserva de CQ e incrementan invalid_descs; errores de creación sin skb acumulado liberan el nuevo skb según ruta. No se acredita que toda completion signifique paquete entregado ni el comportamiento de compat/x32 (CONFIG_64BIT del kernel no es ancho de puntero del proceso).

**Ensayos y límites:** Ensayar socket por user/net namespace; bind compartido misma/distinta cola, FQ/CQ ausente; leases y pool ocupado; pin parcial y contabilidad; TX software/zero-copy con flags y metadatos válidos/incorrectos, CQ saturada, SG, fallo de asignación, 32 bits nativo frente a x86-64/compat. Ninguno de estos ensayos está ejecutado.

## Fuentes fijadas

| Ruta | Base | Destino |
|---|---|---|
| `Documentation/networking/af_xdp.rst` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/Documentation/networking/af_xdp.rst) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/Documentation/networking/af_xdp.rst) |
| `include/linux/netdevice.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/netdevice.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/netdevice.h) |
| `include/net/xdp_sock.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/net/xdp_sock.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/net/xdp_sock.h) |
| `include/uapi/linux/if_xdp.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/if_xdp.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/if_xdp.h) |
| `include/uapi/linux/xdp_diag.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/xdp_diag.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/xdp_diag.h) |
| `net/core/netdev_rx_queue.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/core/netdev_rx_queue.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/core/netdev_rx_queue.c) |
| `net/xdp/xdp_umem.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/xdp/xdp_umem.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/xdp/xdp_umem.c) |
| `net/xdp/xsk.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/xdp/xsk.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/xdp/xsk.c) |
| `net/xdp/xsk_buff_pool.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/xdp/xsk_buff_pool.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/xdp/xsk_buff_pool.c) |
| `net/xdp/xsk_diag.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/xdp/xsk_diag.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/xdp/xsk_diag.c) |
| `net/xdp/xsk_queue.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/xdp/xsk_queue.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/xdp/xsk_queue.h) |

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->

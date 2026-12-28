# SMC: capacidad, asignación y selección de proveedor

> [Índice semántico](README.md) · [Manifiesto lote 032](lote-032.json) · [Cruce man-pages](man-pages-lote-032.md)

**Corte:** Linux 6.18.66 → 7.3.10. SMC-R, PNET e ISM. Cotejo estático focalizado; sin ejecución, certificación de compat ni validación de hardware.

## L032-H — Límites de WR configurables y captura en grupo de enlaces

**Estado:** ampliacion-de-control-confirmada.

Los nuevos sysctl smcr_max_send_wr y smcr_max_recv_wr (0644, proc_dointvec_minmax, 2–2048, valores iniciales 16 y 48) se capturan mediante READ_ONCE al inicializar el grupo en smc_llc_lgr_init y se copian al enlace; sin CONFIG_SYSCTL se usan los valores por defecto. smc_ib_create_queue_pair solicita 3 veces los WR de envío del grupo y los WR de recepción del grupo; smc_wr_remember_qp_attr acota los recuentos locales por los atributos efectivamente consultados del QP y las asignaciones/bitmaps se dimensionan por dichos recuentos. El número configurable no garantiza recursos del HCA, no es tamaño de socket buffer ni demuestra redimensionamiento de grupos existentes. Pendiente perfil, privilegios, cambio en caliente, hardware y límites efectivos.

Fuentes: `net/smc/smc_sysctl.c`, `net/smc/smc_sysctl.h`, `net/smc/smc_core.h`, `net/smc/smc_core.c`, `net/smc/smc_llc.c`, `net/smc/smc_ib.c`, `net/smc/smc_wr.c`, `Documentation/networking/smc-sysctl.rst`, `include/net/netns/smc.h`.

## L032-I — Reintento por ENOMEM y separación QP/buffers

**Estado:** cambio-de-recuperacion-confirmado-con-reserva-documental.

Base asignaba memoria del enlace antes de PD/QP. Destino prepara PD, crea QP y asigna memoria; solo el -ENOMEM de la asignación reduce a la mitad ambos recuentos del enlace y reintenta si ambos siguen al menos en 16/48; un valor inicial inferior puede funcionar, pero no cumple el umbral de reintento. Error al crear QP aborta. En cada intento smc_ib_create_queue_pair sigue consultando los recuentos del grupo, no los reducidos del enlace: no deducir reducción de la petición de QP a partir de la reducción de buffers. La documentación describe la reducción y arrays de WR de 48 bytes; el buffer de recepción V2 puede medir 8192 si no se comparte, y kcalloc usa wr_rx_buflen. Pendiente contraste textual preciso de descripción y unidades, fault injection, atributos del driver y coexistencia V1/V2.

Fuentes: `net/smc/smc_core.c`, `net/smc/smc_core.h`, `net/smc/smc_ib.c`, `net/smc/smc_wr.c`, `Documentation/networking/smc-sysctl.rst`.

## L032-J — Tope previo para buffers físicamente contiguos

**Estado:** cambio-de-dimensionamiento-confirmado.

En __smc_buf_create, destino limita la mitad de sk_rcvbuf/sk_sndbuf mediante min(bufsize, PAGE_SIZE << MAX_PAGE_ORDER) antes de comprimir la talla, solo cuando no es SMCD y el grupo usa SMCR_PHYS_CONT_BUFS; base entraba directamente en la compresión. Después conserva el recorrido descendente de tallas y reutilización/asignación. No altera por sí solo el valor configurado de SO_RCVBUF o SO_SNDBUF ni garantiza talla de slot efectiva. Pendiente perfil de página, contiguo frente a virtual/mixto, presión de memoria y negociación de talla.

Fuentes: `net/smc/smc_core.c`, `net/smc/smc_core.h`, `net/smc/smc_sysctl.c`.

## L032-K — PNET y acceso por namespace del dispositivo RDMA

**Estado:** cambio-de-seleccion-confirmado.

En smc_pnet_find_ib y otros recorridos de dispositivos IB, destino filtra rdma_dev_access_netns; este predicado permite acceso en modo compartido y exige igualdad del namespace del dispositivo en modo exclusivo. smc_pnetid_by_table_ib rechaza con ENOENT si el dispositivo no es accesible desde init_net. En netlink PNET, ADD/DEL/FLUSH conservan GENL_ADMIN_PERM, GET no tiene ese flag explícito; la parte IB del añadido sigue limitada a init_net, y se puede registrar entrada en tabla sin dispositivo físico presente. No atribuir el filtro al camino SMCD ni identificar visibilidad de PNET con autorización para abrir conexión. Pendiente namespaces, credenciales, hotplug y hardware RDMA.

Fuentes: `net/smc/smc_pnet.c`, `net/smc/smc_core.c`, `drivers/infiniband/core/device.c`, `include/rdma/ib_verbs.h`.

## L032-L — ISM: asignación de objeto y lista variable

**Estado:** equivalencia-localizada-y-cambio-de-representacion.

SMCD pasa de struct con puntero conn y segunda asignación de tabla a miembro flexible conn[]; smc_ism.c usa kzalloc_flex(*smcd, conn, max_dmbs), liberación única si falla workqueue y al retirar dispositivo. La ayuda de slab calcula talla del objeto flexible; el cambio reduce asignaciones separadas sin acreditar equivalencia de todos los proveedores DIBS. Cambios de asignación tipada localizados en recepción no incorporan operaciones de usuario por sí mismos. No inferir ABI binaria del objeto interno ni seguridad de callback/vida útil. Pendiente tamaño/desbordamiento, error de workqueue, desconexión concurrente, proveedores y hardware.

Fuentes: `include/net/smc.h`, `net/smc/smc_ism.c`, `include/linux/slab.h`, `include/linux/dibs.h`, `net/smc/smc_rx.c`.

## Fuentes fijadas

| Ruta | Base | Destino |
|---|---|---|
| `Documentation/networking/smc-sysctl.rst` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/Documentation/networking/smc-sysctl.rst) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/Documentation/networking/smc-sysctl.rst) |
| `drivers/infiniband/core/device.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/infiniband/core/device.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/infiniband/core/device.c) |
| `include/linux/dibs.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/dibs.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/dibs.h) |
| `include/linux/slab.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/slab.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/slab.h) |
| `include/net/netns/smc.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/net/netns/smc.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/net/netns/smc.h) |
| `include/net/smc.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/net/smc.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/net/smc.h) |
| `include/rdma/ib_verbs.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/rdma/ib_verbs.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/rdma/ib_verbs.h) |
| `net/smc/smc_core.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/smc/smc_core.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/smc/smc_core.c) |
| `net/smc/smc_core.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/smc/smc_core.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/smc/smc_core.h) |
| `net/smc/smc_ib.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/smc/smc_ib.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/smc/smc_ib.c) |
| `net/smc/smc_ism.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/smc/smc_ism.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/smc/smc_ism.c) |
| `net/smc/smc_llc.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/smc/smc_llc.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/smc/smc_llc.c) |
| `net/smc/smc_pnet.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/smc/smc_pnet.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/smc/smc_pnet.c) |
| `net/smc/smc_rx.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/smc/smc_rx.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/smc/smc_rx.c) |
| `net/smc/smc_sysctl.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/smc/smc_sysctl.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/smc/smc_sysctl.c) |
| `net/smc/smc_sysctl.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/smc/smc_sysctl.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/smc/smc_sysctl.h) |
| `net/smc/smc_wr.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/smc/smc_wr.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/smc/smc_wr.c) |

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->

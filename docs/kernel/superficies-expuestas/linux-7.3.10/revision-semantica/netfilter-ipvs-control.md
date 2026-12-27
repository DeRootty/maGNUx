# IPVS: autoridad, capacidad, tablas redimensionables y observación

> [Índice semántico](README.md) · [Evidencia lote 024](lote-024.json) · [IPVS: transmisión y sincronización](netfilter-ipvs-datapath.md)

**Alcance:** comparación estática de contratos seleccionados en las dos revisiones fijadas; sin ejecución de los kernels. Los símbolos internos se usan como evidencia de la frontera y no como API pública.

## L024-F — UAPI estable y nueva organización de tablas por namespace

ip_vs.h UAPI es idéntico por hash: se conservan opción de socket IP_VS_SO_*, comandos/atributos Generic Netlink y representación pública. Los handlers de socket conservan ns_capable(sock_net(sk)->user_ns,CAP_NET_ADMIN); operaciones GENL observadas conservan GENL_ADMIN_PERM. Base mantenía conn_tab global y tablas fijas globales de servicios por dirección/puerto y fwmark. Destino usa svc_table y conn_tab redimensionables por netns, mutex propio de servicios; se crean de forma perezosa cuando se añade primer servicio, pueden fallar ENOMEM. El backup puede asignar conn_tab antes de tener servicios (contrato N). Las identidades de servicio siguen separadas por familia y clave: el cambio de representación no legitima consultar o mutar otro namespace ni equivale a todas las comprobaciones de permiso. No confundir IPVS con la tabla de conntrack.


## L024-G — Control conn_max de conexiones y autoridad diferenciada

Se añade net.ipv4.vs.conn_max con límite blando visible y límite duro interno: init_net arranca con límite de plataforma, otros netns heredan el blando de init_net como ambos límites al crearse. proc_do_conn_max comprueba capable(CAP_NET_ADMIN): ese administrador puede ajustar ambos hasta IP_VS_CONN_MAX (2^30 en kernel 64 bits, 2^24 en kernel 32 bits); quien pueda escribir pero no tenga esa capacidad global solo el blando hasta duro. Valores negativos o superiores al permitido EINVAL. No interpretar esta guarda como concesión del permiso de escritura. Sin CONFIG_SYSCTL, sysctl_conn_max devuelve constante de plataforma. ip_vs_conn_new reserva count por cmpxchg, devuelve NULL si count >= max, y revierte contador ante fallo de alloc. No purga automáticamente existentes al reducir límite; cuenta también plantillas/objetos que no equivalen a sesiones útiles entregadas. El límite se aplica a la decisión de admisión con valor leído, no demuestra cota instantánea ante cambios concurrentes. El fallo interno puede producir rechazo/descarte en proveedor sin errno de la app; conntrack mantiene límites aparte.


## L024-H — conn_lfactor y svc_lfactor: capacidad dinámica y discrepancia de alcance documental

Nuevos net.ipv4.vs.conn_lfactor y svc_lfactor: int -8..8, fuera EINVAL, escriben valor y disparan trabajo de resize si tabla/estado lo permite. En unpriv la tabla sysctl marca ambos 0444. ip_vs_rht_desired_size parte del mínimo para tabla nueva (conexiones 2^8, servicios 2^4), calcula carga por potencias de dos/shift, limita techo (conexiones conn_tab_bits, servicios 2^20) y aplica histéresis de reducción. conn_tab_bits deja de describir un tamaño de tabla fija: ahora techo, acotado por plataforma/memoria en inicialización. No garantizar realización inmediata ni éxito de resize (alloc puede fallar). El documento ipvs-sysctl.rst de destino indica sin calificador Default -4 (conn_lfactor) y -3 (svc_lfactor). El código fija esos valores en init_net, pero para otro netns -2 y -2 respectivamente; ip_vs_conn_default_load_factor resta una unidad por doble hashing NAT. Registrar discrepancia de alcance L024-H entre texto y código, no alterar fuente ni traducción. No prometer tasa/coste de colisión exacto.


## L024-I — Significado de tamaño de tabla y recorrido de servicios

IP_VS_SO_GET_VERSION, GET_INFO.size, IPVS_CMD_GET_INFO/CONN_TAB_SIZE y cabecera de /proc/net/ip_vs publicaban ip_vs_conn_tab_size global en base. Destino publica get_conn_tab_size(ipvs), tamaño de la tabla corriente del namespace o 0 si no asignada. No es límite conn_max, máxima carga ni número de conexiones. GET_INFO.num_services conserva cifra IPv4; no sumar IPv6 desde ese campo. GET_SERVICES legado mantiene filtro de IPv4 y ahora serializa con service_mutex y svc_resize_sem; dump GENL de servicios usa cursor cb->args[0], semáforo de resize de lectura y RCU, evitando duplicación causada por movimiento mientras dura esa llamada. No promete snapshot entre mensajes multipart ni orden histórico fwmark después de dirección. Un valor cero ya no prueba ausencia de soporte IPVS.


## L024-J — Nuevo /proc/net/ip_vs_status y significado de sus histogramas

Con CONFIG_PROC_FS se registra ip_vs_status por netns, modo 0440. Emite recuentos, tamaño/bits/load factor de tablas de conexiones/servicios (0 sin tabla), distribución de buckets y estadísticas de threads estimadores. Recuento de nodos de bucket se satura en índice 7 (len-7 significa siete o más), no recuento individual de conexiones; NAT puede tener dos nodos. Porcentajes empty usan total de buckets y len-N usan no vacíos (denominador mínimo 1). Reintenta recorrido de conexiones ante cambios de generación hasta límite de cinco; puede omitir histograma; en servicios puede abortar al cambiar generación. No convertir salida en snapshot atómico ni confundirla con cuota, throughput o latencia. Lectura depende de procfs y permiso.

**Ensayos y límites:** Ensayar init_net y netns con userns, opciones legado y Generic Netlink, conn_max 0/límite/descenso con entradas existentes, límites duros y CONFIG_SYSCTL, lfactor fuera de rango y defaults (L024-H), crecimiento/reducción y fallo de asignación, dump multipart y lectura ip_vs_status en concurrencia. No realizado.

## Fuentes fijadas

| Ruta | Base | Destino |
|---|---|---|
| `Documentation/networking/ipvs-sysctl.rst` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/Documentation/networking/ipvs-sysctl.rst) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/Documentation/networking/ipvs-sysctl.rst) |
| `include/net/ip_vs.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/net/ip_vs.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/net/ip_vs.h) |
| `include/uapi/linux/ip_vs.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/ip_vs.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/ip_vs.h) |
| `net/netfilter/ipvs/ip_vs_conn.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/netfilter/ipvs/ip_vs_conn.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/netfilter/ipvs/ip_vs_conn.c) |
| `net/netfilter/ipvs/ip_vs_core.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/netfilter/ipvs/ip_vs_core.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/netfilter/ipvs/ip_vs_core.c) |
| `net/netfilter/ipvs/ip_vs_ctl.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/netfilter/ipvs/ip_vs_ctl.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/netfilter/ipvs/ip_vs_ctl.c) |
| `net/netfilter/ipvs/ip_vs_est.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/netfilter/ipvs/ip_vs_est.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/netfilter/ipvs/ip_vs_est.c) |

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->

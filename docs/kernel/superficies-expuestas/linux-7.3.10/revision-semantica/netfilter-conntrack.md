# Conntrack: límites, identidad, expectativas y protocolos

> [Índice semántico](README.md) · [Evidencia lote 021](lote-021.json) · [Lote 018: protocolos IP](sockets-familias-ip.md) · [Lote 020: diagnóstico](red-sock-diag.md)

**Alcance:** comparación estática de las dos revisiones fijadas; no se ha ejecutado ninguno de los kernels.

## L021-H — nf_conntrack_max ya no admite cero

Los dos ctl_table de nf_conntrack_max pasan de mínimo SYSCTL_ZERO a SYSCTL_ONE y máximo INT_MAX inalterado con proc_dointvec_minmax. En base cero permitía omitir el chequeo de límite en __nf_conntrack_alloc; destino elimina esa excepción y llama a early_drop si count supera max. No se deduce que reducir el límite elimine instantáneamente todas las conexiones existentes ni que se descarte toda conexión al superar max: early_drop puede liberar espacio y la cuenta es per-net frente a máximo configurado. Si no puede liberar, falla nueva asignación; no equiparar error interno con errno de cualquier syscall. La escritura depende de ámbito de sysctl, permisos y namespace. Distinguir límite configurado y cantidad realmente observada.


## L021-I — Master: máxima profundidad y EMLINK

nf_ct_master_acceptable recorre punteros master y rechaza cuando alcanza ocho enlaces hacia ancestros (NF_CT_MAX_EXPECT_CHAIN_LEN=8). ctnetlink_find_get_master devuelve ENOENT si no existe el objeto en zona/namespace consultados; EMLINK si existe pero excede el criterio, liberando referencia. Se usa al crear conntrack explícito con CTA_TUPLE_MASTER y al crear expectativa Netlink. nf_ct_expect_alloc también devuelve NULL si master incumple criterio; los callers pueden traducirlo a ENOMEM/NF_DROP u otro resultado, no universalizar EMLINK. Un master aceptable con siete enlaces puede dar lugar a hijo con ocho enlaces, que no puede ser master de otro. No afirmar que objetos preexistentes desaparezcan; límites de profundidad, identidad tuple/zone y autorización son distintos.


## L021-J — Expectativas: conteo por clase y valores cero

La política de helpers registrados normaliza max_expected=0 a NF_CT_EXPECT_MAX_CNT=255 y comprueba cada clase válida; NFCTH_POLICY_EXPECT_MAX de userspace aplica igual normalización al alta y update, y límites de clase y familia se validan antes. Sin helper asociado, __nf_ct_expect_check usa política de respaldo max_expected=255; con helper se intenta evict_oldest_expect al alcanzar el máximo. Base condicionaba expulsión a máximo no cero y helper presente. No interpretar cero como ilimitado en destino ni como número de expectativas permitido cero. El máximo no garantiza aceptación: colisiones, flags, master_help ausente ESHUTDOWN y límite global de expectativas siguen aplicándose. La bandera interna DEAD se rechaza EINVAL. No elevar 255 a capacidad garantizada de todo sistema.


## L021-K — Expectativas: tuple master, máscara de eventos y estructura adjunta

Expectativas nuevas conservan copia de master_tuple original y event_mask de ecache del master en init/asignación explícita. CTA_EXPECT_MASTER y familia/protocolo de la representación NAT usan esa copia; notificación usa exp->event_mask en vez de volver a obtener ecache de master. No cambia layout UAPI CTA_EXPECT_MASTER, pero la evidencia se vincula a los datos capturados al crear, no necesariamente a consulta viva posterior; sin ecache la máscara queda cero en objeto recién inicializado. En ctnetlink_glue_attach_expect (ruta de adjunto) ahora exige CTA_EXPECT_TUPLE y MASK antes del parser, EINVAL si falta uno; no afirmar nueva exigencia para todas las rutas que ya verificaban esos atributos. Eliminar/notificar no prueba que exista todavía master ni entrega garantizada.


## L021-L — Visibilidad proc, UDP y UDP-Lite

El iterador proc de conntrack añade filtro !nf_ct_is_confirmed tras adquirir referencia: entradas no confirmadas se omiten, no todas las conexiones en curso son visibles. UDP ordinario: udp_validate_len usa udp_get_len; campo UDP len distinto de cero sigue siendo longitud, cero con skb_is_gso usa skb->len-dataoff (BIG TCP), cero sin GSO sigue inválido. Se comprueba mínimo cabecera y máximo bytes disponibles, además de guardas de checksum. La excepción GSO no valida datagramas arbitrarios de longitud cero en el cable ni sustituye las comprobaciones de recepción UDP. UDP-Lite: se retira CONFIG_NF_CT_PROTO_UDPLITE y proveedor de tuple/timeout/chequeo de checksum y estados específicos, también nombre/puertos en proc y admisión de IPPROTO_UDPLITE en nft_ct_expect (EOPNOTSUPP). Un número de protocolo conservado o seguimiento genérico residual no garantiza soporte específico ni socket funcional (lotes 018/020).

**Ensayos y límites:** Ensayar sysctl 0/1/límite y descenso con flujos activos, cadenas master de 7/8 enlaces y zonas, expectativas por clase/colisión/expiración, eventos tras retirada, proc durante confirmación, UDP len cero GSO y no GSO, proveedores UDP-Lite. Las pruebas no están realizadas.

## Fuentes fijadas

| Ruta | Base | Destino |
|---|---|---|
| `include/linux/udp.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/udp.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/udp.h) |
| `include/net/netfilter/nf_conntrack_expect.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/net/netfilter/nf_conntrack_expect.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/net/netfilter/nf_conntrack_expect.h) |
| `include/net/netfilter/nf_conntrack_helper.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/net/netfilter/nf_conntrack_helper.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/net/netfilter/nf_conntrack_helper.h) |
| `net/netfilter/Kconfig` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/netfilter/Kconfig) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/netfilter/Kconfig) |
| `net/netfilter/nf_conntrack_core.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/netfilter/nf_conntrack_core.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/netfilter/nf_conntrack_core.c) |
| `net/netfilter/nf_conntrack_ecache.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/netfilter/nf_conntrack_ecache.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/netfilter/nf_conntrack_ecache.c) |
| `net/netfilter/nf_conntrack_expect.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/netfilter/nf_conntrack_expect.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/netfilter/nf_conntrack_expect.c) |
| `net/netfilter/nf_conntrack_helper.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/netfilter/nf_conntrack_helper.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/netfilter/nf_conntrack_helper.c) |
| `net/netfilter/nf_conntrack_netlink.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/netfilter/nf_conntrack_netlink.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/netfilter/nf_conntrack_netlink.c) |
| `net/netfilter/nf_conntrack_proto.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/netfilter/nf_conntrack_proto.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/netfilter/nf_conntrack_proto.c) |
| `net/netfilter/nf_conntrack_proto_udp.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/netfilter/nf_conntrack_proto_udp.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/netfilter/nf_conntrack_proto_udp.c) |
| `net/netfilter/nf_conntrack_standalone.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/netfilter/nf_conntrack_standalone.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/netfilter/nf_conntrack_standalone.c) |
| `net/netfilter/nfnetlink_cthelper.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/netfilter/nfnetlink_cthelper.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/netfilter/nfnetlink_cthelper.c) |
| `net/netfilter/nft_ct.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/netfilter/nft_ct.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/netfilter/nft_ct.c) |

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->

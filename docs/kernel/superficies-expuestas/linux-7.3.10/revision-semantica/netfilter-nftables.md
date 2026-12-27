# Netfilter y nftables: validación, transacciones y reglas

> [Índice semántico](README.md) · [Evidencia lote 021](lote-021.json)

**Alcance:** comparación estática de las dos revisiones fijadas; no se ha ejecutado ninguno de los kernels.

## L021-A — Autoridad para NETLINK_NETFILTER y continuidad UAPI

El receptor nfnetlink_rcv verifica cabecera/longitud y netlink_net_capable(CAP_NET_ADMIN) antes de despachar tanto batch como mensaje individual; falta de capacidad EPERM. La consulta de tablas, conntrack y notificaciones no debe confundirse con autorización para mutar ni con acceso a todos los namespaces. La cabecera nfnetlink.h y las otras cabeceras públicas de este lote, salvo nf_tables.h, son idénticas por hash. En nf_tables.h el delta es documentación y NFT_REG32_MAX bajo __KERNEL__, no un número de comando ni atributo nuevo, según comparación del archivo completo. El listado de include/uapi/linux/netfilter señala una única entrada modificada (nf_tables.h); esto no acredita que toda UAPI de red sea idéntica (otras rutas y subdirectorios fuera de alcance). Batches, proveedores, configuración y validación efectiva siguen siendo condicionantes.


## L021-B — Flags BE32 y bits reservados en mensajes nftables

Las políticas de NFTA_TABLE_FLAGS, CHAIN_FLAGS, SET_FLAGS, SET_ELEM_FLAGS y FLOWTABLE_FLAGS pasan de NLA_U32 a NLA_POLICY_MASK(NLA_BE32, máscara de flags permitidos). Igual criterio en las políticas seleccionadas RULE_COMPAT_FLAGS, LOG_FLAGS, EXTHDR_FLAGS, CONNLIMIT_FLAGS y SYNPROXY_FLAGS. validate_nla lee en orden de red y devuelve EINVAL con extack de bit reservado si se excede la máscara. El código anterior ya convertía BE32 y comprobaba varias máscaras más tarde (ej. TABLE_FLAGS al crear/actualizar, EOPNOTSUPP); por tanto no son flags nuevos ni se presupone que todo bit reservado antes produjera efecto. Cambian admisión temprana y, en rutas concretas, error observable. Las combinaciones, autoridad, proveedor, tipo y demás restricciones siguen aplicándose; máscara válida no es autorización automática. Las cabeceras públicas mantienen números.


## L021-C — Registros de expresiones y dirección CT

DREG/SREG de CT, META y EXTHDR pasan de política NLA_U32 a NLA_POLICY_MAX(NLA_BE32, NFT_REG32_MAX=NFT_REG32_15). No cambia el encoding numérico de registros antiguos ni sus alias de 32 bits. nft_parse_register ya validaba valores de las dos familias de registros; el máximo de política no valida por sí solo huecos, longitud, inicialización o clase de destino. CT_DIRECTION pasa a máximo U8 IP_CT_DIR_REPLY (1); las ramas GET y SET ya comprobaban ORIGINAL/REPLY al usar dirección, y siguen existiendo claves que prohíben ese atributo. El error puede producirse antes (política de rango ERANGE para máximo, frente a EINVAL de ciertas comprobaciones antiguas); no generalizar retorno a peticiones que incumplen varias guardas.


## L021-D — Commit de conjuntos y publicación de generación

La cola set_update_list pasa a persistir en nftables_pernet durante el batch. Al añadir transacciones de elementos con backend que tiene ops->commit se agenda el conjunto, antes incluso de colapsar transacciones. Antes: tras hacer visible nueva generación, se retiraban y notificaban elementos, y al final se hacía commit de conjuntos. Destino: nft_set_commit_update recorre transacciones, marca conjuntos retirados dead, retira elementos de backends con commit sin notificación, ejecuta callbacks de conjuntos vivos y solo después publica reglas de nueva generación. Al procesar transacción de retirada se notifica sin repetir remove para esos backends; para los demás se mantiene retiro con aviso. DESTROYSETELEM que encuentra elementos usa transacción interna DELSETELEM. Abort usa lista per-net, extrae bound y ejecuta callbacks pertinentes antes de synchronize_rcu. Este es orden localizado de commit, no garantía probada de atomicidad global, ausencia de ventana entre conjuntos y reglas, ni confirmación de entrega multicast. Validar mapas, intervalos/PIPAPO y caminos abortados con captura de generación y tráfico.


## L021-E — Transición DORMANT y deshabilitación de hooks

En nf_tables_updtable el paso activo→DORMANT marca __NFT_TABLE_F_WAS_AWAKEN; despertar habilita hooks y marca WAS_DORMANT, y cambios de propietario pueden marcar WAS_ORPHAN. Se conservan restricciones para combinar cambios repetidos en misma transacción, OWNER/PERSIST y errores de registrar hooks. En commit, base deshabilitaba al ver flag DORMANT; destino exige WAS_AWAKEN, distinguendo transición real de actualización de otros atributos de tabla ya dormida. La actualización de ownership no implica desregistrar de nuevo los hooks. Cambia la condición de un efecto de commit, no los valores UAPI DORMANT ni la autoridad. No afirmar comportamiento exacto ante fallo de driver, rollback y observación simultánea no ensayados.


## L021-F — Compatibilidad xtables bajo evaluación de cadenas

nft_table_validate conserva en contexto la tabla actual; nft_match_validate y nft_target_validate construyen parámetros al validar basechain y llaman xt_check_hooks_match/target, que invocan callback check_hooks si existe. El camino de init espera destructores antes de preparar parámetros de check. Se mantiene la comprobación de máscara de hooks y dependencia de tabla; la comprobación adicional permite al proveedor rechazar contextos de uso al validar caminos de cadena, no promete que un match/target legacy sea compatible en cualquier familia o tabla. No se cierra iptables legacy, conjunto de extensiones xt_* ni sus ioctl/setsockopt por este contraste. Se conservan dependencias CONFIG_NFT_COMPAT y presencia de proveedor.


## L021-G — Expresión SCTP, SYNPROXY y aviso de DCCP

SCTP exthdr añade guarda pkt->fragoff: la rama que consulta presencia devuelve falso, la extracción da NFT_BREAK en ese caso; no equivale por sí mismo a NF_DROP. SYNPROXY IPv4/IPv6 limita manejo del SYN inicial a syn sin ack/fin/rst, y ACK a ack sin fin/rst/syn; los demás no entran en esas ramas (no asumir que el resto de reglas acepta o descarta). La política WSCALE tiene máximo TCP_MAX_WSCALE, flags máscara de opciones; callbacks continúan condicionados a familia y configuración. DCCP option matching emite un aviso de deprecación y planificación de retirada en 2027 al seleccionar operación bajo CONFIG_NFT_EXTHDR_DCCP; no es retirada ejecutada en este corte ni garantía del calendario futuro. Las constantes UAPI se conservan.

**Ensayos y límites:** Ensayar autoridad con dos netns y user namespaces, atributos reservados y errores/extack, registros válidos e inválidos y dirección, batch de conjuntos con backend commit y abort, cambios DORMANT/OWNER/PERSIST, compat y saltos de cadenas, fragmentos SCTP y combinaciones SYN/ACK. No se han ejecutado kernels ni tráfico.

## Fuentes fijadas

| Ruta | Base | Destino |
|---|---|---|
| `include/net/netfilter/nf_tables.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/net/netfilter/nf_tables.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/net/netfilter/nf_tables.h) |
| `include/uapi/linux/netfilter.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/netfilter.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/netfilter.h) |
| `include/uapi/linux/netfilter/nf_tables.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/netfilter/nf_tables.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/netfilter/nf_tables.h) |
| `include/uapi/linux/netfilter/nfnetlink.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/netfilter/nfnetlink.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/netfilter/nfnetlink.h) |
| `lib/nlattr.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/lib/nlattr.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/lib/nlattr.c) |
| `net/netfilter/Kconfig` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/netfilter/Kconfig) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/netfilter/Kconfig) |
| `net/netfilter/core.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/netfilter/core.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/netfilter/core.c) |
| `net/netfilter/nf_tables_api.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/netfilter/nf_tables_api.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/netfilter/nf_tables_api.c) |
| `net/netfilter/nfnetlink.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/netfilter/nfnetlink.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/netfilter/nfnetlink.c) |
| `net/netfilter/nft_compat.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/netfilter/nft_compat.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/netfilter/nft_compat.c) |
| `net/netfilter/nft_connlimit.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/netfilter/nft_connlimit.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/netfilter/nft_connlimit.c) |
| `net/netfilter/nft_ct.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/netfilter/nft_ct.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/netfilter/nft_ct.c) |
| `net/netfilter/nft_exthdr.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/netfilter/nft_exthdr.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/netfilter/nft_exthdr.c) |
| `net/netfilter/nft_log.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/netfilter/nft_log.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/netfilter/nft_log.c) |
| `net/netfilter/nft_meta.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/netfilter/nft_meta.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/netfilter/nft_meta.c) |
| `net/netfilter/nft_set_pipapo.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/netfilter/nft_set_pipapo.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/netfilter/nft_set_pipapo.c) |
| `net/netfilter/nft_set_pipapo_avx2.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/netfilter/nft_set_pipapo_avx2.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/netfilter/nft_set_pipapo_avx2.c) |
| `net/netfilter/nft_set_rbtree.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/netfilter/nft_set_rbtree.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/netfilter/nft_set_rbtree.c) |
| `net/netfilter/nft_synproxy.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/netfilter/nft_synproxy.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/netfilter/nft_synproxy.c) |
| `net/netfilter/x_tables.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/netfilter/x_tables.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/netfilter/x_tables.c) |

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->

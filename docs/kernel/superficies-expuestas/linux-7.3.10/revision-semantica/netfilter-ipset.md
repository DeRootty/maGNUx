# ipset: administración, prefijos, volcado y destrucción

> [Índice semántico](README.md) · [Evidencia lote 024](lote-024.json) · [Lote 021: Netfilter](netfilter-nftables.md)

**Alcance:** comparación estática de contratos seleccionados en las dos revisiones fijadas; sin ejecución de los kernels. Los símbolos internos se usan como evidencia de la frontera y no como API pública.

## L024-A — Continuidad de UAPI y límite de revisión al crear conjunto

Las cuatro cabeceras públicas de ipset permanecen idénticas por hash (incluyendo comandos, errores y protocolo). En IPSET_CMD_CREATE la política IPSET_ATTR_REVISION pasa de NLA_U8 a NLA_POLICY_MAX(NLA_U8,IPSET_REVISION_MAX), constante interna 9. Por encima del máximo se rechaza en la política (ERANGE en el validador para rango). El valor 9 o inferior no garantiza que exista tipo, revisión o familia concreta: sigue resolución de proveedor y validación de datos. No convertir la política en una nueva revisión de cada set ni extrapolar a todos los atributos. El SO_IP_SET conserva en el camino de getsockopt la comprobación ns_capable del user namespace de la red; el camino NFNETLINK mantiene la frontera general L021-A.


## L024-B — Retirada de conjunto y destrucción por trabajo asíncrono

En destroy de un conjunto por nombre se conserva comprobación de ref/ref_netlink (IPSET_ERR_BUSY), inexistencia ENOENT salvo flag EXIST, retirada de la lista, cancelación de GC y espera rcu_barrier cuando el tipo lo requiere. Base liberaba variante, módulo y conjunto desde callback call_rcu; destino inicializa rwork y encola queue_rcu_work en workqueue ordenada ipset_destroy_wq. El retorno satisfactorio de destroy acredita retirada de nombre/índice en ese camino, no que todos los recursos se hayan liberado al recibir ACK. La destrucción masiva conserva camino separado; no generalizar las ramas al cierre de netns o a carrera de reutilización de nombre/ID. El módulo ahora debe asignar workqueue y libera ésta en cleanup; ENOMEM si no puede crearla.


## L024-C — Referencia de volcado antes de serializar cabecera

ip_set_dump obtiene el ref_netlink del set como antes; ahora invoca variant->uref(start=true) antes de variant->head, incluso para LIST_HEADER, en lugar de hacerlo después y solo para listing completo. En hash, uref toma referencia a la tabla y la guarda en cb->args[IPSET_CB_PRIVATE]; la liberación usa el flag resizing y la referencia. Además se pone set=NULL al saltar tipos por orden DUMP_ALL/DUMP_LAST, evitando operar sobre el último puntero saltado en esa rama. No es una instantánea del conjunto: head sigue consultando tabla mediante RCU y el listado conserva cursor, puede coexistir actualización/resize. No equiparar referencias de set y tabla ni garantizar correlación de todos los contadores de la respuesta.


## L024-D — Prefijos CIDR: representación y reintento de búsqueda

Los antiguos arrays de contabilidad de prefijos, con CIDR+1 para representar /0, pasan a arrays rnets por dimensión que almacenan cidr real (8 bits) y count (24 bits). Inserción de nuevo prefijo crea reemplazo RCU; eliminación desplaza bajo seqcount y rellena huecos finales; lookup por prefijo recorre entradas no vacías en orden descendente y reintenta si cambia seqcount, para tipos de una/dos dimensiones. Se actualizan consumidores INIT_CIDR y macros de representación. Se trata de estructura interna, no se cambian números UAPI; no garantizar simultaneidad de prefijos y elementos durante inserción/expiración ni identificar el tamaño de contador con máximo de elementos de todos los tipos. Los casos /0, host, prefijos solapados y nomatch requieren pruebas por tipo y familia.


## L024-E — Incertidumbre: errores de actualización de contabilidad CIDR y resize/GC

mtype_add_cidr en destino retorna EOVERFLOW si count ya es (2^24)-1 para ese prefijo o ENOMEM si no puede crear array ampliado. En mtype_add, rama copy_data, se incrementa contador de región, se llama a mtype_add_cidr por dimensión sin comprobar retorno y luego se copia elemento. La observación del código (no fallo ejecutado) justifica registrar L024-E: investigar coherencia de IPSET_CMD_ADD/TEST/LIST y bookkeeping ante fallo de asignación o saturación. No afirmar que cliente recibe dichos errno, ni que siempre se produzca incoherencia funcional. En GC periódico, nuevo lock del GC y flag resizing impiden ejecutar mtype_gc_do sobre tabla marcada en ese camino; no sustituir examen de GC inline en add, reproducción de cambios concurrentes y referencias. El usuario debe poder distinguir elemento instalado de metadatos de búsqueda y recuperación; pendiente prueba dirigida.

**Ensayos y límites:** Ensayar CREATE con revisión límite/desconocida, SO_IP_SET y NFNETLINK por namespace, delete con referencias y reutilización, dumps LIST_HEADER/SETNAME/multipart y resize concurrente, IPv4/IPv6 con prefijos, escenarios GC y fallos de recurso controlados. L024-E exige revisión específica de implementación y prueba antes de cualquier garantía.

## Fuentes fijadas

| Ruta | Base | Destino |
|---|---|---|
| `include/linux/netfilter/ipset/ip_set.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/netfilter/ipset/ip_set.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/netfilter/ipset/ip_set.h) |
| `include/uapi/linux/netfilter/ipset/ip_set.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/netfilter/ipset/ip_set.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/netfilter/ipset/ip_set.h) |
| `include/uapi/linux/netfilter/ipset/ip_set_bitmap.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/netfilter/ipset/ip_set_bitmap.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/netfilter/ipset/ip_set_bitmap.h) |
| `include/uapi/linux/netfilter/ipset/ip_set_hash.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/netfilter/ipset/ip_set_hash.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/netfilter/ipset/ip_set_hash.h) |
| `include/uapi/linux/netfilter/ipset/ip_set_list.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/netfilter/ipset/ip_set_list.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/netfilter/ipset/ip_set_list.h) |
| `lib/nlattr.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/lib/nlattr.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/lib/nlattr.c) |
| `net/netfilter/ipset/ip_set_core.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/netfilter/ipset/ip_set_core.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/netfilter/ipset/ip_set_core.c) |
| `net/netfilter/ipset/ip_set_hash_gen.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/netfilter/ipset/ip_set_hash_gen.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/netfilter/ipset/ip_set_hash_gen.h) |
| `net/netfilter/ipset/ip_set_hash_ipportnet.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/netfilter/ipset/ip_set_hash_ipportnet.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/netfilter/ipset/ip_set_hash_ipportnet.c) |
| `net/netfilter/ipset/ip_set_hash_net.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/netfilter/ipset/ip_set_hash_net.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/netfilter/ipset/ip_set_hash_net.c) |
| `net/netfilter/ipset/ip_set_hash_netiface.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/netfilter/ipset/ip_set_hash_netiface.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/netfilter/ipset/ip_set_hash_netiface.c) |
| `net/netfilter/ipset/ip_set_hash_netnet.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/netfilter/ipset/ip_set_hash_netnet.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/netfilter/ipset/ip_set_hash_netnet.c) |
| `net/netfilter/ipset/ip_set_hash_netport.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/netfilter/ipset/ip_set_hash_netport.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/netfilter/ipset/ip_set_hash_netport.c) |
| `net/netfilter/ipset/ip_set_hash_netportnet.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/netfilter/ipset/ip_set_hash_netportnet.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/netfilter/ipset/ip_set_hash_netportnet.c) |
| `net/netfilter/ipset/ip_set_list_set.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/netfilter/ipset/ip_set_list_set.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/netfilter/ipset/ip_set_list_set.c) |

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->

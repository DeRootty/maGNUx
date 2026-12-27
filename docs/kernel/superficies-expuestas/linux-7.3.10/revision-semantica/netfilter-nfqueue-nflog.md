# NFQUEUE y NFLOG: configuración, evidencia y ciclo de vida

> [Índice semántico](README.md) · [Evidencia lote 021](lote-021.json)

**Alcance:** comparación estática de las dos revisiones fijadas; no se ha ejecutado ninguno de los kernels.

## L021-R — Rango de flags de NFQUEUE y NFLOG

NFQA_CFG_FLAGS pasa a NLA_POLICY_MASK(NLA_BE32, NFQA_CFG_F_MAX-1); antes comprobaba flags>=MAX y devolvía EOPNOTSUPP en handler. Nuevo rechazo del bit reservado EINVAL con extack en política. NFQA_CFG_MASK sigue siendo U32 y necesario cuando FLAGS presente; el límite de FLAGS no es nuevo límite aplicado a MASK. NFULA_CFG_FLAGS pasa a máscara BE16 SEQ|SEQ_GLOBAL|CONNTRACK: en base solo se comprobaban dependencias del flag CONNTRACK en esa ruta, destino rechaza reservados. Permisos CAP_NET_ADMIN de NETLINK_NETFILTER y peer_portid de instancia en ambos cortes, soporte y autoload de conntrack/SECMARK cuando corresponde; falta EOPNOTSUPP y posible EAGAIN si aparece proveedor tras carga. No asumir validez del portid de otro socket ni capacidad de lectura/escritura por número de grupo.


## L021-S — Identidad de credenciales en tres superficies

Nft META SKUID/SKGID, NFQA_UID/GID y NFULA_UID/GID cambian lectura de sk_socket/file bajo sk_callback_lock por READ_ONCE y acceso RCU a file->f_cred. Se conserva origen fsuid/fsgid del fichero del socket, no credenciales actuales del proceso que observa. La conversión sigue siendo distinta: META usa user namespace de sock_net(sk) y exige mismo netns del paquete; NFQUEUE usa init_user_ns; NFLOG usa peer_user_ns de instancia. Si file desaparece, META retorna false y no produce el valor normal; los otros omiten atributos cuando no hay file/fullsock. No convertir ausencia en UID cero, ni tratar igualdad numérica entre tres dominios como igualdad de identidades. Configuración de flags y alcance de captura permanecen; no se ha probado cierre concurrente.


## L021-T — Contexto de seguridad y cabecera de enlace

NFQA_SECCTX requiere flag de configuración, llamada con entskb->sk presente, CONFIG_NETWORK_SECMARK y secmark resoluble por LSM; destino elimina exigencia adicional sk_fullsock y el lock de callback en helper, pero no la guarda de socket en llamador ni la conversión de seguridad. Emitir solo si longitud positiva, no prometer etiqueta en todo paquete. Para NFQA_L2HDR y NFULA_L2HDR se usa skb_mac_header_len en dimensionado, serialización y comprobación de longitud al aceptar reemplazo L2 de NFQUEUE; el helper conserva cálculo network_header-mac_header en ambos, añade consistencia de uso y guardas. No se acredita cambio de representación L2 en paquetes válidos normales; verificar bridge, VLAN, GSO y metadatos de cabecera. La observación de credencial o etiqueta no es delegación de privilegios.


## L021-U — Reinyección IPv6 y limpieza de instancias de cola

Para AF_INET6, nf_reroute llama helper nf_ip6_reroute directamente en vez de nf_ipv6_ops opcional. En LOCAL_OUT compara origen, destino y marca de paquete con valores guardados; si cambian llama nf_ip6_route_me_harder. No se deduce reroute para cualquier hook ni envío garantizado si la ruta falla; se preserva el mecanismo de veredicto y reinyectar condicionado al resultado. net_exit_batch de NFQUEUE añade rcu_barrier y flush_workqueue de limpieza, espera callbacks que encolan trabajo antes de terminar el batch de retirada del namespace. No es sincronización de entrega al proceso ni plazo fijo. Confirmación Netlink de veredicto, efecto sobre skb y recepción final son hechos distintos.

**Ensayos y límites:** Ensayar flags/máscaras y errores de peer distinto, credenciales con namespaces y socket en cierre, secmark/fullsock no disponible, bridge y longitud L2, veredicto LOCAL_OUT IPv6 con ruta válida/inválida y namespaces desmontados con colas. No resultados runtime.

## Fuentes fijadas

| Ruta | Base | Destino |
|---|---|---|
| `include/linux/netfilter_ipv6.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/netfilter_ipv6.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/netfilter_ipv6.h) |
| `include/linux/skbuff.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/skbuff.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/skbuff.h) |
| `include/uapi/linux/netfilter/nfnetlink_log.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/netfilter/nfnetlink_log.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/netfilter/nfnetlink_log.h) |
| `include/uapi/linux/netfilter/nfnetlink_queue.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/netfilter/nfnetlink_queue.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/netfilter/nfnetlink_queue.h) |
| `lib/nlattr.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/lib/nlattr.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/lib/nlattr.c) |
| `net/netfilter/nfnetlink.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/netfilter/nfnetlink.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/netfilter/nfnetlink.c) |
| `net/netfilter/nfnetlink_log.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/netfilter/nfnetlink_log.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/netfilter/nfnetlink_log.c) |
| `net/netfilter/nfnetlink_queue.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/netfilter/nfnetlink_queue.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/netfilter/nfnetlink_queue.c) |
| `net/netfilter/nft_meta.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/netfilter/nft_meta.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/netfilter/nft_meta.c) |

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->

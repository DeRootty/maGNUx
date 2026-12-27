# xtables: compatibilidad, hooks y extensiones de filtrado

> [Índice semántico](README.md) · [Evidencia lote 024](lote-024.json) · [Lote 021: Netfilter y nftables](netfilter-nftables.md)

**Alcance:** comparación estática de contratos seleccionados en las dos revisiones fijadas; sin ejecución de los kernels. Los símbolos internos se usan como evidencia de la frontera y no como API pública.

## L024-Q — Compatibilidad de sockopt xtables y capacidad global

Los handlers GET/SET de iptables, ip6tables, arptables y ebtables conservan ns_capable del user namespace de red y añaden xt_compat_check. Con CONFIG_NETFILTER_XTABLES_COMPAT, si in_compat_syscall es falso acepta; si verdadero emite aviso una vez de compat 32 bits en namespaces y exige además capable(CAP_NET_ADMIN), EPERM si no. No es prohibición de todos los procesos en red no inicial ni retirada de toda compatibilidad: importa la capacidad en init_user_ns, la ruta de syscall y configuración. Sin esta opción el helper devuelve true; no acredita existencia de traducción compat sin soporte. No se cambia representación de x_tables.h pública ni se extiende automáticamente la guarda a nftables Netlink. Kconfig destino deja documentado ip(6),ebtables (contrato R).


## L024-R — Retirada del traductor explícito ARP compat

arp_tables elimina sus structs/funciones de traducción compat de replace, get_entries, offsets y corrección de saltos, además de callback compat del target estándar. Destino usa do_replace/get_entries nativos tras la guarda xt_compat_check; base seleccionaba traductor si in_compat_syscall y configuración. Kconfig ya no incluye arptables entre binarios traducidos. Cabecera UAPI ARP es idéntica por hash. No afirmar que todo binario de 32 bits falla con un mismo errno: diferencias de tamaño/alineación y opciones pueden alterar el resultado. No confundir kernel nativo 32 bits con proceso compat, ni x32 sin comprobar cómo lo clasifica arquitectura. Pendiente matriz nativo x86-64, i386, x32, compat y permisos.


## L024-S — SET map y TCPMSS: validación por hooks del destino

L021-F registró nuevo mecanismo xt_check_hooks. En extensiones concretas destino mueve check de map-set de SET rev3 a check_hooks: requiere tabla mangle cuando map index válido, y prioridad/cola solo hooks FORWARD/OUTPUT/POSTROUTING. TCPMSS separa la guarda CLAMP_PMTU para esos mismos hooks del checkentry de SYN (éste conserva excepción nft_compat). IPv4 e IPv6 registran check_hooks correspondiente. Reglas ya existían, diferencia: se comprueban también en la validación de cadenas base nft_compat con contexto y máscara finales. No son capacidades nuevas, no duplicar L021-F ni afirmar que cualquier regla compat sea válida por superar el check. Persisten referencias/índices ipset y validación restante.


## L024-T — TPROXY y hashlimit ante fragmento no inicial

TPROXY IPv4 v0/v1 añade NF_DROP si par->fragoff; IPv6 pide el offset a ipv6_find_hdr y añade descarte si no cero (o error previo). hashlimit_init_dst comprueba IP_OFFSET/IPv6 IP6_OFFSET cuando necesita puertos DPT/SPT; fragmento no inicial retorna -1 y hashlimit_mt_common llega a hotdrop=true, en vez de intentar interpretar puertos ausentes. Si solo hash de direcciones, esas ramas salen antes de la guarda. No confundir con fragmento inicial, DF o todo tráfico fragmentado: depende del hook y reensamblaje previo. Son veredictos de filtrado, no errno de instalar reglas.


## L024-U — IDLETIMER: restricción de namespace y expiraciones

Los dos checkentry de IDLETIMER añaden rechazo EOPNOTSUPP si par->net distinto de init_net, independientemente de otros permisos. Base mantenía lista y sysfs compartidos sin esa guarda. Conserva rechazo de send_nl_msg en rev1, validación de timeout/label/timer_type. En rama ALARM utiliza helper alarm_start_timer relativo y, si no encola, agenda work; cambia ciertos diagnósticos de debug a info rate-limited. La notificación de expiración sigue asíncrona; no prometer precisión temporal, no atribuir rechazo a todo uso de timer ni asumir existencia de interfaz cuando módulo no está habilitado.


## L024-V — OWNER: observación de credenciales durante cierre

owner_mt conserva familia de flags, comparación de namespace y uso de fsuid/fsgid de file->f_cred; cambia lectura de sk_socket y socket->file de lock de callback a READ_ONCE y camino RCU, con comprobación de NULL. Si no hay archivo aplica máscara de UID/GID invertida como antes; no toma credenciales actuales del proceso emisor. El comentario del proveedor afirma que socket/file/cred se liberan por RCU; no acreditar ausencia de carreras en todos los llamadores, ni interpretar socket como identidad humana estable. Contrastar cierre concurrente, UID/GID y groups en user namespaces; no confundir con control de permisos de administración.

**Ensayos y límites:** Ensayar compat en kernels y usuarios diferentes, comandos GET/SET, ARP traducción y tamaños, compat nftables con hook válido/inválido, SET map y CLAMP_PMTU, fragmentos iniciales/no iniciales con defrag configurado, IDLETIMER init_net/otro netns y ALARM, OWNER durante cierre. Pendientes otras extensiones y proveedores no revisados.

## Fuentes fijadas

| Ruta | Base | Destino |
|---|---|---|
| `include/linux/netfilter/x_tables.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/netfilter/x_tables.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/netfilter/x_tables.h) |
| `include/uapi/linux/netfilter/x_tables.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/netfilter/x_tables.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/netfilter/x_tables.h) |
| `include/uapi/linux/netfilter/xt_IDLETIMER.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/netfilter/xt_IDLETIMER.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/netfilter/xt_IDLETIMER.h) |
| `include/uapi/linux/netfilter/xt_TCPMSS.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/netfilter/xt_TCPMSS.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/netfilter/xt_TCPMSS.h) |
| `include/uapi/linux/netfilter/xt_TPROXY.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/netfilter/xt_TPROXY.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/netfilter/xt_TPROXY.h) |
| `include/uapi/linux/netfilter/xt_hashlimit.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/netfilter/xt_hashlimit.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/netfilter/xt_hashlimit.h) |
| `include/uapi/linux/netfilter/xt_owner.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/netfilter/xt_owner.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/netfilter/xt_owner.h) |
| `include/uapi/linux/netfilter/xt_set.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/netfilter/xt_set.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/netfilter/xt_set.h) |
| `include/uapi/linux/netfilter_arp/arp_tables.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/netfilter_arp/arp_tables.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/netfilter_arp/arp_tables.h) |
| `net/bridge/netfilter/ebtables.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/bridge/netfilter/ebtables.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/bridge/netfilter/ebtables.c) |
| `net/ipv4/netfilter/arp_tables.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/ipv4/netfilter/arp_tables.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/ipv4/netfilter/arp_tables.c) |
| `net/ipv4/netfilter/ip_tables.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/ipv4/netfilter/ip_tables.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/ipv4/netfilter/ip_tables.c) |
| `net/ipv6/netfilter/ip6_tables.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/ipv6/netfilter/ip6_tables.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/ipv6/netfilter/ip6_tables.c) |
| `net/netfilter/Kconfig` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/netfilter/Kconfig) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/netfilter/Kconfig) |
| `net/netfilter/nft_compat.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/netfilter/nft_compat.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/netfilter/nft_compat.c) |
| `net/netfilter/x_tables.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/netfilter/x_tables.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/netfilter/x_tables.c) |
| `net/netfilter/xt_IDLETIMER.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/netfilter/xt_IDLETIMER.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/netfilter/xt_IDLETIMER.c) |
| `net/netfilter/xt_TCPMSS.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/netfilter/xt_TCPMSS.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/netfilter/xt_TCPMSS.c) |
| `net/netfilter/xt_TPROXY.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/netfilter/xt_TPROXY.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/netfilter/xt_TPROXY.c) |
| `net/netfilter/xt_hashlimit.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/netfilter/xt_hashlimit.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/netfilter/xt_hashlimit.c) |
| `net/netfilter/xt_owner.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/netfilter/xt_owner.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/netfilter/xt_owner.c) |
| `net/netfilter/xt_set.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/netfilter/xt_set.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/netfilter/xt_set.c) |

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->

# NFNETLINK: extensiones de contabilidad, hooks, OSF y timeout

> [Índice semántico](README.md) · [Evidencia lote 024](lote-024.json) · [Lote 021: Conntrack](netfilter-conntrack.md) · [Lote 018: familias IP](sockets-familias-ip.md)

**Alcance:** comparación estática de contratos seleccionados en las dos revisiones fijadas; sin ejecución de los kernels. Los símbolos internos se usan como evidencia de la frontera y no como API pública.

## L024-W — NFACCT_FLAGS en orden de red y máscara de cuotas

La política NFACCT_FLAGS cambia de NLA_U32 a NLA_POLICY_MASK(NLA_BE32,NFACCT_F_QUOTA) (QUOTA_PKTS y QUOTA_BYTES). Base ya convertía BE32 y rechazaba bits ajenos EOPNOTSUPP al crear objeto; destino valida antes, bits reservados EINVAL con extack en lib/nlattr.c. Ambas cuotas simultáneas y falta de NFACCT_QUOTA cuando requerido siguen inválidas por lógica de proveedor. OVERQUOTA sigue siendo estado que puede salir en respuesta, no flag de escritura autorizado. No garantizar que todo cambio inválido produzca ahora EINVAL si hay otros fallos previos; no confundir contabilidad, evaluación de cuota, descarte y autoridad.


## L024-X — Número de hook NFNETLINK y tamaño de huella OSF

NFNLA_HOOK_HOOKNUM pasa NLA_U32→NLA_POLICY_MAX(NLA_BE32,255); el callback dump ya comprobaba >255 devolviendo EINVAL. Ahora el parser de rango puede rechazar antes con ERANGE; familia, hook e interfaz válidos siguen requeridos. OSF_ATTR_FINGER pasa de política con len mínimo a NLA_POLICY_EXACT_LEN(sizeof(struct nf_osf_user_finger)), que valida rango de longitud (ERANGE en esa rama); no confundir tamaño exacto con validez de número/opciones MSS, cadenas terminadas y flags o autoridad, cuyas guardas persisten. No cambia representación de las cabeceras UAPI ni se deduce cuál error observa un mensaje malformado con varias infracciones.


## L024-Y — CTTIMEOUT: proveedor UDP-Lite retirado y seguridad de copia

Ligado a L018-I/L021-L: nf_ct_l4proto_find ya no despacha IPPROTO_UDPLITE al proveedor específico; cttimeout_default_get elimina el case UDP-Lite y exige que l4proto->l4proto coincida con valor solicitado (EOPNOTSUPP si no). Antes, si estaba configurado el proveedor UDP-Lite, consultaba timeouts UDP. No generalizar a protocolo genérico ni a toda operación conntrack. Nombre del objeto ahora se copia por nla_strscpy a tamaño de destino en vez de strcpy (política existente de cadena). Conservar UAPI y distinguir identificador de protocolo, proveedor disponible y objeto administrable. No se duplica retirada de socket de los lotes anteriores.


## L024-Z — Cribado UAPI y configuración de instrumentación

En el inventario de cabeceras IPv6 netfilter, ip6t_srh.h es la única modificada; el delta directo es corrección de formato de comentarios kerneldoc y mayúsculas, no layout ni valor de macro. ip6t_srh.c idéntico por blob. En ipset/IPVS los Kconfig añaden opciones GCOV_PROFILE_IPSET/IPVS dependientes de GCOV_KERNEL y Makefiles las conectan a GCOV, para instrumentación de cobertura de esos proveedores. No acreditan una nueva operación de usuario o habilitación predeterminada de trazas ni ejecución de ensayos. Los restantes cambios de inicialización/asignación o estilo del cribado no se declaran equivalencia total.

**Ensayos y límites:** Ensayar mensajes NFACCT flags, máscara y cuotas, hooks 0/255/256 y familia, OSF con longitud exacta/corta/larga y atributos inválidos, cttimeout UDP/UDP-Lite con versiones/configuraciones apropiadas. No ejecutado; revisar módulos, permisos y política parser exacta.

## Fuentes fijadas

| Ruta | Base | Destino |
|---|---|---|
| `include/uapi/linux/ip_vs.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/ip_vs.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/ip_vs.h) |
| `include/uapi/linux/netfilter/nfnetlink_acct.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/netfilter/nfnetlink_acct.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/netfilter/nfnetlink_acct.h) |
| `include/uapi/linux/netfilter/nfnetlink_cttimeout.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/netfilter/nfnetlink_cttimeout.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/netfilter/nfnetlink_cttimeout.h) |
| `include/uapi/linux/netfilter/nfnetlink_hook.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/netfilter/nfnetlink_hook.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/netfilter/nfnetlink_hook.h) |
| `include/uapi/linux/netfilter/nfnetlink_osf.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/netfilter/nfnetlink_osf.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/netfilter/nfnetlink_osf.h) |
| `include/uapi/linux/netfilter_ipv6/ip6t_srh.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/netfilter_ipv6/ip6t_srh.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/netfilter_ipv6/ip6t_srh.h) |
| `lib/nlattr.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/lib/nlattr.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/lib/nlattr.c) |
| `net/ipv6/netfilter/ip6t_srh.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/ipv6/netfilter/ip6t_srh.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/ipv6/netfilter/ip6t_srh.c) |
| `net/netfilter/ipset/Kconfig` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/netfilter/ipset/Kconfig) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/netfilter/ipset/Kconfig) |
| `net/netfilter/ipset/Makefile` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/netfilter/ipset/Makefile) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/netfilter/ipset/Makefile) |
| `net/netfilter/ipvs/Kconfig` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/netfilter/ipvs/Kconfig) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/netfilter/ipvs/Kconfig) |
| `net/netfilter/ipvs/Makefile` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/netfilter/ipvs/Makefile) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/netfilter/ipvs/Makefile) |
| `net/netfilter/nf_conntrack_proto.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/netfilter/nf_conntrack_proto.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/netfilter/nf_conntrack_proto.c) |
| `net/netfilter/nfnetlink_acct.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/netfilter/nfnetlink_acct.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/netfilter/nfnetlink_acct.c) |
| `net/netfilter/nfnetlink_cttimeout.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/netfilter/nfnetlink_cttimeout.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/netfilter/nfnetlink_cttimeout.c) |
| `net/netfilter/nfnetlink_hook.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/netfilter/nfnetlink_hook.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/netfilter/nfnetlink_hook.c) |
| `net/netfilter/nfnetlink_osf.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/netfilter/nfnetlink_osf.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/netfilter/nfnetlink_osf.c) |

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->

# Conntrack: helpers, objetos nft y ciclo de vida

> [Índice semántico](README.md) · [Evidencia lote 021](lote-021.json)

**Alcance:** comparación estática de las dos revisiones fijadas; no se ha ejecutado ninguno de los kernels.

## L021-M — Identidad de helpers por nombre/protocolo y parámetros retirados

El registro pasa de tuple (incluido puerto) a nfproto/l4proto y nombre; hash usa nombre + protocolo, conserva compatibilidad de familia UNSPEC/búsqueda. Se retira la segunda comprobación de colisión por tuple propia de antiguos helpers no userspace; el registro mantiene rechazo de nombre/familia/protocolo duplicado según sus guardas. FTP elimina module_param_array(ports) y registros ftp-<puerto> por familias/puertos, registra un ftp UNSPEC/TCP. SIP elimina ports y registra sip UNSPEC por TCP y UDP. No asegurar retirada de todos los parámetros de todos los módulos: loose de FTP y otros de SIP permanecen. La configuración de asignación explícita por reglas y tipo todavía es necesaria según el flujo; documentar esta migración para clientes y configuraciones de carga, no renombrar automáticamente un helper existente ni alterar la base semilla. CTHELPER usa nuevo dominio BE16 máximo NFPROTO_IPV6 para familia, no equivale a que todos los valores inferiores sean proveedores válidos.


## L021-N — Retirar helper userspace y liberar referencias

NFNL_MSG_CTHELPER_DEL elimina la antigua condición refcount_dec_if_one que devolvía EBUSY si había referencias. Destino desregistra coincidencia, retira de la lista, anula helper->help con RCU y elimina expectativas ligadas; el objeto helper se libera diferidamente cuando ct_refcnt llega a cero. Las conexiones pueden conservar referencia al objeto desactivado; nf_conntrack_proto comprueba callback vivo al procesar paquetes. Ctnetlink solo llama callbacks de serialización de datos privados si help sigue presente; no prometer que el nombre observado signifique proveedor activo. GET/NEW/DEL exigen además capable(CAP_NET_ADMIN) en user namespace inicial, no solo el permiso general de NFNETLINK en el del netns. Resultado éxito de DEL significa retirada de registro, no eliminación de todas las conexiones ni finalización inmediata de RCU; no asumir que nueva instancia con igual nombre sea el mismo objeto.


## L021-O — CTA_HELP_NAME vacío deja de desvincular helper existente

En base ctnetlink_change_helper trataba nombre vacío especialmente para una conexión sin master: quitaba expectativas y ponía help->helper=NULL devolviendo éxito. Destino retira esa rama: busca helper por nombre/familia/protocolo, si no hay coincidencia EOPNOTSUPP. Si coincide y ya está asignado, permite actualización privada cuando callback vivo; si hay otro EBUSY, si no hay extensión EOPNOTSUPP. Para una conexión hija se conserva EBUSY salvo coincidencia de nombre (no-op). No confundir con desregistrar helper CThelper (contrato anterior); son objetos y acciones distintos. No afirmar que no haya mecanismo de desasignación en otros caminos internos.


## L021-P — Objeto ct expectation: tamaño, proveedor y NAT

NFTA_CT_EXPECT_SIZE permanece requerido U8. En destino cero se normaliza a 255, dump expone el tamaño almacenado y se reserva helper privado por objeto con max_expected=priv->size. Antes helper estático compartido usaba máximo fijo 255 (el tamaño solicitado no determinaba esa política de expulsión). Se toma referencia al asignar a conntrack no confirmado y sin extensión previa; al destruir objeto se anula callback y difiere liberación. En ct_expect_help, si CONFIG_NF_NAT y master tiene IPS_NAT_MASK, se guardan puerto/dirección y se vincula expectfn nft_ct_nat_follow_master, que busca proveedor nat-follow-master y solo llama si existe. No inferir garantía de establecer flujo relacionado ni NAT exitosa por crear el objeto: conexión, expectativa, proveedor y tráfico deben satisfacer guardas separadas.


## L021-Q — GRE/PPTP: pares de keymap y retirada de relacionados

Con CONFIG_NF_CT_PROTO_GRE y proveedor PPTP, la instalación de keymaps orig/reply pasa de llamadas individuales a reservar ambos y validarlos bajo keymap_lock: no pisa pares distintos, duplicado idéntico es éxito, dying/falta de datos/fallo de asignación rechazan. Se insertan ambos bajo lock; lectores RCU y fallos anteriores/posteriores exigen prueba para afirmar consistencia global. La retirada de siblings/expectaciones se centraliza en camino GRE: busca en zona/namespace, mata conexión GRE o cancela expectativa y libera referencias. No es un contrato de protocolo nuevo ni garantiza continuidad tras retirar master. No se reproducen paquetes ni se han ejecutado túneles.

**Ensayos y límites:** Ensayar configuración legacy ports, lookup por familia, mismo nombre reinstalado, referencias activas y callback desactivado, nombre vacío, helpers Netlink con capacidad de netns versus inicial, tamaños 0/1/255, NAT con/sin proveedor, y retirada GRE/PPTP concurrente. Sin observación de módulo real.

## Fuentes fijadas

| Ruta | Base | Destino |
|---|---|---|
| `include/net/netfilter/nf_conntrack_expect.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/net/netfilter/nf_conntrack_expect.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/net/netfilter/nf_conntrack_expect.h) |
| `include/net/netfilter/nf_conntrack_helper.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/net/netfilter/nf_conntrack_helper.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/net/netfilter/nf_conntrack_helper.h) |
| `net/netfilter/nf_conntrack_core.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/netfilter/nf_conntrack_core.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/netfilter/nf_conntrack_core.c) |
| `net/netfilter/nf_conntrack_expect.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/netfilter/nf_conntrack_expect.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/netfilter/nf_conntrack_expect.c) |
| `net/netfilter/nf_conntrack_ftp.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/netfilter/nf_conntrack_ftp.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/netfilter/nf_conntrack_ftp.c) |
| `net/netfilter/nf_conntrack_helper.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/netfilter/nf_conntrack_helper.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/netfilter/nf_conntrack_helper.c) |
| `net/netfilter/nf_conntrack_netlink.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/netfilter/nf_conntrack_netlink.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/netfilter/nf_conntrack_netlink.c) |
| `net/netfilter/nf_conntrack_pptp.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/netfilter/nf_conntrack_pptp.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/netfilter/nf_conntrack_pptp.c) |
| `net/netfilter/nf_conntrack_proto.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/netfilter/nf_conntrack_proto.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/netfilter/nf_conntrack_proto.c) |
| `net/netfilter/nf_conntrack_proto_gre.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/netfilter/nf_conntrack_proto_gre.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/netfilter/nf_conntrack_proto_gre.c) |
| `net/netfilter/nf_conntrack_sip.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/netfilter/nf_conntrack_sip.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/netfilter/nf_conntrack_sip.c) |
| `net/netfilter/nf_nat_core.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/netfilter/nf_nat_core.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/netfilter/nf_nat_core.c) |
| `net/netfilter/nfnetlink_cthelper.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/netfilter/nfnetlink_cthelper.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/netfilter/nfnetlink_cthelper.c) |
| `net/netfilter/nft_ct.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/netfilter/nft_ct.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/netfilter/nft_ct.c) |

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->

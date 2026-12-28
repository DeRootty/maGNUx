# CAIF: retirada de socket, control y tipo de enlace

> [Índice semántico](README.md) · [Manifiesto lote 034](lote-034.json) · [Cruce man-pages](man-pages-lote-034.md)

**Corte:** Linux 6.18.66 → 7.3.10. Inventario de proveedor antiguo completo (19 archivos net/caif, más cabeceras internas/UAPI seleccionadas), sin prueba de ejecución. Cotejo estático focalizado; sin ejecución, certificación de compat ni validación de hardware.

## L034-H — Construcción, registro y admisión CAIF

**Estado:** retirada-de-proveedor-confirmada-en-arbol.

Base CONFIG_CAIF construía caif.o y caif_socket.o, CONFIG_CAIF_NETDEV y CONFIG_CAIF_USB sus componentes respectivos; menú seleccionaba CRC_CCITT. caif_sktinit_module registra PF_CAIF, alias AF_CAIF; caif_create comprueba CAP_SYS_ADMIN o CAP_NET_ADMIN, admite SOCK_SEQPACKET/STREAM y protocolo en [0, CAIFPROTO_MAX), crea socket en net recibido y prioriza canales. No tiene restricción explícita init_net en caif_create, distinta de AppleTalk. Destino retira fuente de menú, entrada de construcción y net/caif completo; las 19 fuentes antiguas se acreditan. Pendiente capacidad efectiva, disponibilidad y perfil, namespace, módulo y ensayos.

Fuentes: `net/caif/Kconfig`, `net/caif/Makefile`, `net/caif/caif_socket.c`, `net/Kconfig`, `net/Makefile`, `include/uapi/linux/caif/caif_socket.h`, `include/linux/socket.h`.

## L034-I — Conexión, selección de portadora y confirmación

**Estado:** retirada-de-frontera-especifica-confirmada.

Base caif_connect comprueba longitud mínima/familia, trata estado previo y exige sockaddr_caif exacto para nueva petición. Ajusta prioridad al rango CAIF, toma ifindex de sk_bound_dev_if, llama caif_connect_client que selecciona enlace por ifindex o preferencia. Con referencia RCU consulta dispositivo y MTU, calcula maxframe excluyendo head/tailroom; retorna ENODEV en condiciones indicadas. El camino no bloqueante retorna EINPROGRESS si no confirmado, espera puede producir ERESTARTSYS/ETIMEDOUT/ECONNREFUSED; callback INIT_RSP marca conectado y flujo activo. No deducir rollback uniforme de cada error ni éxito físico del estado inicial. Destino elimina proveedor y sockaddr_caif de header UAPI seleccionado. Pendiente balance de refs, estados, timeout y errores, compat y modems.

Fuentes: `net/caif/caif_socket.c`, `net/caif/cfcnfg.c`, `include/net/caif/cfcnfg.h`, `include/uapi/linux/caif/caif_socket.h`.

## L034-J — Flujo, retorno de envío/recepción y poll

**Estado:** retirada-de-frontera-especifica-confirmada.

Base SEQPACKET rechaza MSG_OOB y destino explícito, espera flujo y espacio, requiere conexión y comprueba maxframe salvo CAIFPROTO_RFM. STREAM trocea por maxframe/sndbuf y tamaño de asignación, permite retorno parcial si hubo bytes enviados antes de error. Recepción seqpacket marca MSG_TRUNC y, si el flag de entrada está presente, retorna longitud de skb frente a copiada; poll separa errores, shutdown, cola RX y escritura cuando flujo está activo. El control de flujo lo modifican indicaciones del módem, no es certificado de entrega; no evaluar materialización ni retransmisión completa. Destino elimina esos callbacks. Pendiente flujo/colas, fragmentación, propiedad, copyout y errores, hardware.

Fuentes: `net/caif/caif_socket.c`, `net/caif/cfpkt_skbuff.c`, `net/caif/cfsrvl.c`, `include/net/caif/cfsrvl.h`, `include/uapi/linux/caif/caif_socket.h`.

## L034-K — Opciones CAIF y frontera de operaciones

**Estado:** retirada-con-diferencia-documental-localizada.

Base setsockopt CAIF solo admite estado SS_UNCONNECTED, CAIFSO_LINK_SELECT exige nivel SOL_CAIF, longitud mínima int y copia a selector; CAIFSO_REQ_PARAM exige CAIFPROTO_UTIL, limita longitud al array y copia, retorna EINVAL en fallos indicados. UAPI documenta también CAIFSO_RSP_PARAM; las dos proto_ops seleccionadas no ofrecen getsockopt específico para esa consulta, no inferir materialización del enum ni errno universal de despacho. Bind/listen/accept/shutdown se remiten a sock_no_*; no exponerlos como operaciones implementadas CAIF solo por existencia de syscall genérica. Destino pierde caif_socket.h y ops. Pendiente correspondencia manual/UAPI, validación de selector, longitud, precedencias, compat/política.

Fuentes: `net/caif/caif_socket.c`, `include/uapi/linux/caif/caif_socket.h`, `net/socket.c`.

## L034-L — Proveedor de enlace, namespaces y capas CAIF

**Estado:** retirada-de-proveedor-confirmada-en-arbol.

Base caif_device_init registra pernet_operations, notifier y receptor ETH_P_CAIF; caif_connect_client y cfcnfg_add_phy_layer son exports consumidores, configurador selecciona enlace y establece canales. Construcción incluye paquetes, control cfctrl, mux, framing y servicio, y capas (datagrama/utility/RFM/otros). Se conservan las huellas de los 19 archivos y las diez cabeceras de include/net/caif antiguas; desaparición de ambas rutas corroborada por padre y 404 específico. No afirmar revisión exhaustiva de protocolo, garantía de flujo ni eliminación de toda red de modem. Pendiente ciclo netns, tramas, referencias, seguridad, transporte real y revisión humana.

Fuentes: `net/caif/caif_dev.c`, `net/caif/cfcnfg.c`, `net/caif/cfctrl.c`, `net/caif/cfmuxl.c`, `net/caif/cffrml.c`, `net/caif/Makefile`, `include/net/caif/caif_dev.h`, `include/net/caif/caif_layer.h`, `include/net/caif/cfcnfg.h`.

## L034-M — Tipo de enlace rtnetlink caif y parámetros

**Estado:** retirada-de-registro-y-control-confirmada.

Base CONFIG_CAIF_NETDEV registra rtnl_link_ops kind caif y alias de carga; política IFLA_CAIF_IPV4_CONNID/U32, IPV6_CONNID/U32, LOOPBACK/U8 de if_caif.h. Newlink registra dispositivo y, si connid indefinido, usa ifindex y protocolo loopback; changelink aplica parámetros y notifica estado. En destino chnl_net.c, su entrada de construcción y if_caif.h faltan. Rtnl_newlink obtiene tipo y puede solicitar módulo; para alta NLM_F_CREATE sin ops, tras comprobaciones previas, ruta devuelve EOPNOTSUPP con extack Unknown device type. No afirmar ese error para cualquier mensaje, ni que AF_CAIF y kind caif sean el mismo registro. Pendiente credenciales, atributos, namespaces, caso modificación, módulo externo y ejecución.

Fuentes: `net/caif/chnl_net.c`, `net/caif/Makefile`, `include/uapi/linux/caif/if_caif.h`, `net/core/rtnetlink.c`, `include/uapi/linux/if_link.h`, `include/uapi/linux/rtnetlink.h`.

## Fuentes fijadas

| Ruta | Base | Destino |
|---|---|---|
| `include/linux/socket.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/socket.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/socket.h) |
| `include/net/caif/caif_dev.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/net/caif/caif_dev.h) | Ausente según inventario de directorio o consulta específica |
| `include/net/caif/caif_layer.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/net/caif/caif_layer.h) | Ausente según inventario de directorio o consulta específica |
| `include/net/caif/cfcnfg.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/net/caif/cfcnfg.h) | Ausente según inventario de directorio o consulta específica |
| `include/net/caif/cfsrvl.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/net/caif/cfsrvl.h) | Ausente según inventario de directorio o consulta específica |
| `include/uapi/linux/caif/caif_socket.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/caif/caif_socket.h) | Ausente según inventario de directorio o consulta específica |
| `include/uapi/linux/caif/if_caif.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/caif/if_caif.h) | Ausente según inventario de directorio o consulta específica |
| `include/uapi/linux/if_link.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/if_link.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/if_link.h) |
| `include/uapi/linux/rtnetlink.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/rtnetlink.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/rtnetlink.h) |
| `net/Kconfig` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/Kconfig) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/Kconfig) |
| `net/Makefile` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/Makefile) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/Makefile) |
| `net/caif/Kconfig` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/caif/Kconfig) | Ausente según inventario de directorio o consulta específica |
| `net/caif/Makefile` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/caif/Makefile) | Ausente según inventario de directorio o consulta específica |
| `net/caif/caif_dev.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/caif/caif_dev.c) | Ausente según inventario de directorio o consulta específica |
| `net/caif/caif_socket.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/caif/caif_socket.c) | Ausente según inventario de directorio o consulta específica |
| `net/caif/cfcnfg.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/caif/cfcnfg.c) | Ausente según inventario de directorio o consulta específica |
| `net/caif/cfctrl.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/caif/cfctrl.c) | Ausente según inventario de directorio o consulta específica |
| `net/caif/cffrml.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/caif/cffrml.c) | Ausente según inventario de directorio o consulta específica |
| `net/caif/cfmuxl.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/caif/cfmuxl.c) | Ausente según inventario de directorio o consulta específica |
| `net/caif/cfpkt_skbuff.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/caif/cfpkt_skbuff.c) | Ausente según inventario de directorio o consulta específica |
| `net/caif/cfsrvl.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/caif/cfsrvl.c) | Ausente según inventario de directorio o consulta específica |
| `net/caif/chnl_net.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/caif/chnl_net.c) | Ausente según inventario de directorio o consulta específica |
| `net/core/rtnetlink.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/core/rtnetlink.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/core/rtnetlink.c) |
| `net/socket.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/socket.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/socket.c) |

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->

# ATM SVC: retirada de señalización, dirección y sesión

> [Índice semántico](README.md) · [Manifiesto lote 036](lote-036.json) · [Cruce man-pages](man-pages-lote-036.md)

**Corte:** Linux 6.18.66 → 7.3.10. Inventario completo de net/atm y cabeceras públicas ATM/SONET; ausencia de proveedor, no desaparición de todos sus nombres. Cotejo estático focalizado; sin ejecución, certificación de compat ni validación de hardware.

## L036-F — Retirada del registro AF_ATMSVC

**Estado:** retirada-de-proveedor-confirmada-en-arbol.

Base common.c inicializaba atmpvc_init y atmsvc_init, con rollback y alias PF_ATMSVC; svc.c registraba familia PF_ATMSVC, con creación restringida a init_net. Destino conserva PVC y retira llamada, rollback, alias, svc.c, signaling.c/h y addr.c/h, así como sus objetos Makefile. AF_ATMSVC=20, nombre PF_ATMSVC y sockaddr_atmsvc siguen presentes; no equivalen a registro operativo. Pendiente perfil, módulos externos, error observado en socket y pruebas.

Fuentes: `net/atm/common.c`, `net/atm/Makefile`, `net/atm/svc.c`, `net/atm/signaling.c`, `net/atm/signaling.h`, `net/atm/addr.c`, `net/atm/addr.h`, `include/linux/socket.h`, `include/uapi/linux/atm.h`, `net/socket.c`.

## L036-G — Connect, escucha y aceptación SVC

**Estado:** retirada-de-frontera-especifica-confirmada.

Base svc_connect verifica longitud, estado, familia y QoS, encola as_connect al demonio; O_NONBLOCK inicia SS_CONNECTING y EINPROGRESS; reintento en espera EALREADY; pérdida de demonio EUNATCH; interrupción y cancelación tienen protocolo específico. svc_listen registra petición as_listen, controla SESSION y LISTEN y backlog; svc_accept crea nuevo VCC y consume indicaciones. No se conserva ninguno de estos caminos en proveedor PVC, que no ofrece listen/accept. Pendiente transición de aplicaciones antiguas, estado, rollback y compat históricos.

Fuentes: `net/atm/svc.c`, `net/atm/signaling.c`, `net/atm/pvc.c`, `include/uapi/linux/atm.h`, `include/uapi/linux/atmsvc.h`.

## L036-H — Canal de control ATMSIGD_CTRL y compat

**Estado:** retirada-de-frontera-especifica-confirmada.

Base vcc_ioctl ATMSIGD_CTRL comprueba CAP_NET_ADMIN y CAP_SYS_RAWIO, explícitamente rechaza compat 32 bits con EINVAL si CONFIG_COMPAT; sigd_attach conecta el socket al canal de señalización. signaling.c procesa mensajes as_okay/as_error/as_indicate/as_close/as_modify, entre otros, con referencias a VCC; desaparecen ese canal, su despacho y atmsvc.h. No concluir vulnerabilidad ni ausencia de mediación genérica. Pendiente autoridad efectiva histórica, vida de referencia, compat y ejecución.

Fuentes: `net/atm/ioctl.c`, `net/atm/signaling.c`, `net/atm/signaling.h`, `include/uapi/linux/atmsvc.h`, `net/socket.c`.

## L036-I — SAP, multipunto y registro local/LECS

**Estado:** retirada-de-operaciones-y-uapi-confirmada.

Base svc_setsockopt interpreta SO_ATMSAP (nivel/tamaño/copia) y SO_MULTIPOINT (int 0/1); svc_ioctl ATM_ADDPARTY/DROPPARTY requiere SESSION, copia sockaddr/int y compat normaliza COMPAT_ATM_ADDPARTY. Base resources.c administra listas local/LECS con ATM_GETADDR/RSTADDR/ADDADDR/DELADDR y GET/ADD/DELLECSADDR; mutaciones CAP_NET_ADMIN y comprobaciones en addr.c (duplicados EEXIST, ausencia ENOENT). Destino retira handlers, mapas compat de cuatro comandos locales y defines en atmdev.h, mientras atm.h conserva SO_ATMSAP, SO_MULTIPOINT y atmsap.h. No asegurar error idéntico para binarios antiguos: posible caída en despacho de driver. Pendiente herramientas, compat, privilegios y migración.

Fuentes: `net/atm/svc.c`, `net/atm/resources.c`, `net/atm/addr.c`, `net/atm/ioctl.c`, `include/uapi/linux/atmdev.h`, `include/uapi/linux/atm.h`, `include/uapi/linux/atmsap.h`.

## Fuentes fijadas

| Ruta | Base | Destino |
|---|---|---|
| `include/linux/socket.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/socket.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/socket.h) |
| `include/uapi/linux/atm.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/atm.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/atm.h) |
| `include/uapi/linux/atmdev.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/atmdev.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/atmdev.h) |
| `include/uapi/linux/atmsap.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/atmsap.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/atmsap.h) |
| `include/uapi/linux/atmsvc.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/atmsvc.h) | Ausente según inventario de directorio o consulta específica |
| `net/atm/Makefile` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/atm/Makefile) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/atm/Makefile) |
| `net/atm/addr.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/atm/addr.c) | Ausente según inventario de directorio o consulta específica |
| `net/atm/addr.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/atm/addr.h) | Ausente según inventario de directorio o consulta específica |
| `net/atm/common.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/atm/common.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/atm/common.c) |
| `net/atm/ioctl.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/atm/ioctl.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/atm/ioctl.c) |
| `net/atm/pvc.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/atm/pvc.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/atm/pvc.c) |
| `net/atm/resources.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/atm/resources.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/atm/resources.c) |
| `net/atm/signaling.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/atm/signaling.c) | Ausente según inventario de directorio o consulta específica |
| `net/atm/signaling.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/atm/signaling.h) | Ausente según inventario de directorio o consulta específica |
| `net/atm/svc.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/atm/svc.c) | Ausente según inventario de directorio o consulta específica |
| `net/socket.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/socket.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/socket.c) |

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->

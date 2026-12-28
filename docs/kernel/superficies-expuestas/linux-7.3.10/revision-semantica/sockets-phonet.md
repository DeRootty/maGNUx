# AF_PHONET: datagrama, pipe, errores y representación administrativa

> [Índice semántico](README.md) · [Manifiesto lote 035](lote-035.json) · [Cruce man-pages](man-pages-lote-035.md)

**Corte:** Linux 6.18.66 → 7.3.10. Inventario completo de net/phonet e include/net/phonet; cabeceras públicas y documentación del proveedor seleccionadas. Cotejo estático focalizado; sin ejecución, certificación de compat, autoridad efectiva ni hardware.

## L035-E — Registro, admisión y bind/connect Phonet

**Estado:** equivalencia-estatica-localizada.

Kconfig/Makefile, phonet.h UAPI y protocolo de datagrama idénticos; pn_socket_create exige CAP_SYS_ADMIN, selecciona PN_PROTO_PHONET para DGRAM y PN_PROTO_PIPE para SEQPACKET si protocolo cero, solicita módulo si falta y comprueba tipo antes de sk_alloc(net,...). Bind/connect y pep_sock_connect cambian sockaddr a sockaddr_unsized sin cambiar validaciones locales seleccionadas. Bind valida tamaño/familia y dirección local, toma mutex de puertos y activa RX vía hash; autobind conserva regla de EINVAL solo si puerto ya no cero; connect hace autobind antes de validar dirección, retorna ENOBUFS si falla. Pendiente autoridad efectiva, netns, tamaños/precedencia, protocolos externos, compat y ejecución.

Fuentes: `net/phonet/Kconfig`, `net/phonet/Makefile`, `net/phonet/af_phonet.c`, `net/phonet/socket.c`, `net/phonet/pep.c`, `net/phonet/datagram.c`, `include/uapi/linux/phonet.h`, `include/linux/net.h`.

## L035-F — Respuesta de error y estabilidad de puntero a cabecera

**Estado:** cambio-semantico-en-proveedor-localizado.

can_respond exige tres bytes, obtiene pn_hdr y excluye PN_COMMGR. En base evaluaba primero PN_PREFIX con pskb_may_pull(skb,5), y después accedía a ph para PN_COMMGR; esa operación puede mover datos del skb. Destino hace exclusión PN_COMMGR antes del pull condicional y vuelve a obtener ph después como ya hacía la base. Se mantiene la exclusión de respuestas a errores e indicaciones y los tamaños; se evita el acceso intermedio a puntero anterior al pull. No diagnosticar explotación ni garantizar respuesta a cualquier trama. Pendiente tramas no lineales, truncadas, recursos, propiedad skb, efectos y ensayos.

Fuentes: `net/phonet/af_phonet.c`, `include/net/phonet/phonet.h`, `include/uapi/linux/phonet.h`, `Documentation/networking/phonet.rst`.

## L035-G — PNPIPE getsockopt transitorio y orden de copia

**Estado:** cambio-semantico-localizado.

pep_getsockopt conserva firma __user dentro de struct proto, y pn ops sigue sock_common_getsockopt; no afirmar migración directa a getsockopt_iter del socket. Destino invoca sockopt_init_user (EFAULT para lectura optlen fallida, EINVAL si negativo), luego do_pep_getsockopt y copy_to_iter; solo tras copia exitosa escribe longitud con put_user. Base leía len sin chequeo explícito de negativo, truncaba unsigned a sizeof(int) y escribía optlen antes del valor. Conserva opciones ENCAP, IFINDEX, HANDLE (inválido EINVAL), INITSTATE; nivel/otra opción ENOPROTOOPT, setsockopt ENCAP mutante exige CAP_NET_ADMIN y HANDLE depende de TCP_CLOSE. Pendiente casos negativo, fallo/solapamiento y copyout parcial, BPF/LSM, compat, estado y administración GPRS.

Fuentes: `net/phonet/pep.c`, `net/phonet/socket.c`, `net/phonet/pep-gprs.c`, `include/linux/net.h`, `include/uapi/linux/phonet.h`, `net/socket.c`.

## L035-H — Proc de sockets/recursos, anchura de inode y controles

**Estado:** cambio-de-representacion-localizado.

pn_sock_seq_show y pn_res_seq_show sustituyen %lu por %llu al imprimir sock_i_ino: el helper pasa de unsigned long a u64 entre versiones; cabecera textual y repres. decimal conservadas. En arquitecturas con long de 32 bits no presupone truncamiento al ancho antiguo; comprobar consumidor de las columnas (incluido parser de recursos), no garantía de valores distintos en una ejecución concreta. pn_dev cambia kmalloc a kmalloc_obj con GFP_ATOMIC, misma comprobación local; pn_netlink.c, sysctl.c, if_phonet.h y cabecera de Phonet son idénticos (controles de mutación netlink con CAP_NET_ADMIN local). No cerrar administración, límites de puerto, autoridad ni proveedores físicos con hashes idénticos. Pendiente parsers, arquitectura/compat, estado concurrente y HW.

Fuentes: `net/phonet/socket.c`, `include/net/sock.h`, `net/phonet/pn_dev.c`, `net/phonet/pn_netlink.c`, `net/phonet/sysctl.c`, `include/linux/slab.h`, `include/uapi/linux/if_phonet.h`.

## Fuentes fijadas

| Ruta | Base | Destino |
|---|---|---|
| `Documentation/networking/phonet.rst` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/Documentation/networking/phonet.rst) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/Documentation/networking/phonet.rst) |
| `include/linux/net.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/net.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/net.h) |
| `include/linux/slab.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/slab.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/slab.h) |
| `include/net/phonet/phonet.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/net/phonet/phonet.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/net/phonet/phonet.h) |
| `include/net/sock.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/net/sock.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/net/sock.h) |
| `include/uapi/linux/if_phonet.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/if_phonet.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/if_phonet.h) |
| `include/uapi/linux/phonet.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/phonet.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/phonet.h) |
| `net/phonet/Kconfig` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/phonet/Kconfig) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/phonet/Kconfig) |
| `net/phonet/Makefile` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/phonet/Makefile) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/phonet/Makefile) |
| `net/phonet/af_phonet.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/phonet/af_phonet.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/phonet/af_phonet.c) |
| `net/phonet/datagram.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/phonet/datagram.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/phonet/datagram.c) |
| `net/phonet/pep-gprs.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/phonet/pep-gprs.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/phonet/pep-gprs.c) |
| `net/phonet/pep.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/phonet/pep.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/phonet/pep.c) |
| `net/phonet/pn_dev.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/phonet/pn_dev.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/phonet/pn_dev.c) |
| `net/phonet/pn_netlink.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/phonet/pn_netlink.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/phonet/pn_netlink.c) |
| `net/phonet/socket.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/phonet/socket.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/phonet/socket.c) |
| `net/phonet/sysctl.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/phonet/sysctl.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/phonet/sysctl.c) |
| `net/socket.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/socket.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/socket.c) |

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->

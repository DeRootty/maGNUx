# MPTCP: gestión de caminos, opciones y diagnóstico

> [Índice semántico](README.md) · [Evidencia lote 027](lote-027.json) · [Lote 018: despacho y opciones](sockets-despacho.md)

**Alcance:** comparación estática focalizada de las dos revisiones fijadas; no se ejecutaron los kernels. Los símbolos internos son evidencia de la frontera, no API pública.

## L027-H — Límites independientes de endpoints y subflujos

El gestor de caminos en kernel aumenta la capacidad general de endpoints de 8 a MPTCP_PM_MAX_ADDR_ID (255) y el límite configurable de subflujos adicionales de 8 a 64. Conserva vectores locales de MPTCP_PM_ADDR_MAX=8 con comprobaciones de tamaño; no significa 255 direcciones por operación ni 64 conexiones efectivas en todo caso. El borrado masivo agrupa las eliminaciones en listas RM de capacidad acotada y restablece bitmap/contadores al terminar. Hay que contrastar admisión, IDs, límites, éxito parcial y notificaciones con namespaces separados y configuraciones de gestores.


## L027-I — Contador fullmesh en MPTCP_INFO y selección de caminos

mptcp_info reutiliza el primer byte de reserved[2] como mptcpi_endp_fullmesh_max y conserva un byte reserved; por declaración mantiene tamaño y desplazamientos subsecuentes, sin certificar ABI compilada/compat. El relleno por gestor kernel informa el contador de endpoints fullmesh del namespace, que se incrementa, decrece y actualiza al cambiar flags y se reinicia al vaciar. No es el número de subflujos activos ni un snapshot transaccional. En la selección se usa ese contador para elegir la ruta fullmesh, sin que ausencia de coincidencias fuerce la alternativa no fullmesh. Separar gestor de usuario y gestor kernel.


## L027-J — Coordinación de trabajo y confirmación de anuncios

Destino condiciona trabajo de establecimiento a estado plenamente establecido y acota el decremento de extra_subflows. En el tratamiento de ACK de ADD_ADDR se detiene el temporizador correspondiente antes de evaluar trabajo pendiente; no se equipara ACK del anuncio con disponibilidad de la ruta o recepción de datos. Probar interleavings de alta/baja, anuncios y desconexión; no se certifica ausencia de carreras.


## L027-K — Control de timestamps al acomodar ADD_ADDR IPv6

Se añade net.mptcp.add_addr_v6_port_drop_ts, por namespace, 0/1, valor inicial 1, modo 0644. Si el espacio de opciones disponible no basta y ya se habían previsto timestamps, la ruta de ADD_ADDR permite descontar su longitud alineada cuando está habilitado y cabe el anuncio; options.c comunica drop_ts. El documento advierte de interferencia posible de middleboxes. Se verifica la decisión MPTCP, no el escritor TCP final ni entrega, recepción o negociación efectiva. No inferir deshabilitación permanente de timestamps ni garantía de conexión.


## L027-L — Diagnóstico inet_diag y visibilidad de secuencias

La producción de INET_DIAG_INFO se traslada a idiag_get_aux, con reserva de atributo de tamaño mptcp_info y fallo interno EMSGSIZE si no cabe. inet_diag invoca el auxiliar cuando se solicita la extensión; net_admin se obtiene con netlink_net_capable(skb,CAP_NET_ADMIN). El auxiliar pone a cero write_seq, snd_una y rcv_nxt al carecer de esa capacidad. No confundir la exportación diagnóstica con getsockopt del descriptor propio. Recv-Q suma memoria de recepción y backlog, salvo la ruta listener que usa cola de accept; no representa necesariamente bytes de aplicación sin leer. Verificar autoridad efectiva, namespaces, offsets y diagnóstico de sockets propios/ajenos.

**Ensayos y límites:** Ensayar límites, gestores kernel/usuario, familias y flags, ACK, sysctl por namespace, captura de opciones y diagnóstico con/sin capacidad. El cotejo no ejecuta red ni certifica política LSM.

## Fuentes fijadas

| Ruta | Base | Destino |
|---|---|---|
| `Documentation/networking/mptcp-sysctl.rst` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/Documentation/networking/mptcp-sysctl.rst) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/Documentation/networking/mptcp-sysctl.rst) |
| `include/net/mptcp.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/net/mptcp.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/net/mptcp.h) |
| `include/uapi/linux/mptcp.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/mptcp.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/mptcp.h) |
| `include/uapi/linux/mptcp_pm.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/mptcp_pm.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/mptcp_pm.h) |
| `net/ipv4/inet_diag.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/ipv4/inet_diag.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/ipv4/inet_diag.c) |
| `net/mptcp/ctrl.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/mptcp/ctrl.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/mptcp/ctrl.c) |
| `net/mptcp/mptcp_diag.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/mptcp/mptcp_diag.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/mptcp/mptcp_diag.c) |
| `net/mptcp/options.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/mptcp/options.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/mptcp/options.c) |
| `net/mptcp/pm.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/mptcp/pm.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/mptcp/pm.c) |
| `net/mptcp/pm_kernel.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/mptcp/pm_kernel.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/mptcp/pm_kernel.c) |
| `net/mptcp/pm_netlink.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/mptcp/pm_netlink.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/mptcp/pm_netlink.c) |
| `net/mptcp/pm_userspace.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/mptcp/pm_userspace.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/mptcp/pm_userspace.c) |
| `net/mptcp/protocol.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/mptcp/protocol.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/mptcp/protocol.h) |
| `net/mptcp/sockopt.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/mptcp/sockopt.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/mptcp/sockopt.c) |
| `tools/testing/selftests/net/mptcp/diag.sh` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/tools/testing/selftests/net/mptcp/diag.sh) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/tools/testing/selftests/net/mptcp/diag.sh) |
| `tools/testing/selftests/net/mptcp/mptcp_sockopt.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/tools/testing/selftests/net/mptcp/mptcp_sockopt.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/tools/testing/selftests/net/mptcp/mptcp_sockopt.c) |
| `tools/testing/selftests/net/mptcp/pm_netlink.sh` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/tools/testing/selftests/net/mptcp/pm_netlink.sh) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/tools/testing/selftests/net/mptcp/pm_netlink.sh) |

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->

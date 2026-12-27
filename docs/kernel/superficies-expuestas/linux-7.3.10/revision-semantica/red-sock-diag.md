# Socket diagnostics: temporizadores, proveedores y orden de campos

> [Índice semántico](README.md) · [Evidencia lote 020](lote-020.json) · [Lote 018: familias IP](sockets-familias-ip.md)

**Alcance:** comparación estática de las dos revisiones fijadas; no se ha ejecutado ninguno de los kernels.

## L020-R — INET_DIAG: temporizador de ACK diferido

La enumeración IDIAG_TIMER amplía valores 0..4 con DELACK=5. Tras comprobar retransmisión/reordering/loss probe, zero-window y keepalive, se admite ACK diferido pendiente ICSK_ACK_TIMER con su temporizador; idiag_expires se expresa en milisegundos y idiag_retrans permanece cero en esa rama. No es un valor de setsockopt ni garantía del próximo paquete ACK. Los lectores deben admitir valores futuros. Contraste con sock_diag.7 de 6.21: la enumeración textual termina en 4; omisión del nuevo valor, no fallo de traducción demostrado.


## L020-S — UDP-Lite diag: retirada del proveedor y autoridad de destroy

Se retiran registro de handler UDP-Lite para dump/destroy y alias de carga en udp_diag; consulta exacta por protocolo sin handler termina ENOENT en inet_diag_cmd_exact. No deducir el mismo comportamiento de toda variante de dump ni de módulos externos. SOCK_DIAG_DESTROY conserva comprobación ns_capable del user namespace propietario de sock_net(sk), CAP_NET_ADMIN, y necesita callback de protocolo/configuración. Consultar no equivale a destruir. Enlazar la retirada del protocolo del lote 018, sin duplicar esa cobertura.


## L020-T — UNIX_DIAG_VFS: corrección de documentación, no cambio de ABI

En ambos cortes unix_diag_vfs contiene udiag_vfs_ino seguido de udiag_vfs_dev (u32); código rellena esos miembros, sujeto a presencia de dentry. La descripción de sock_diag.7 6.20 invierte los campos de su ejemplo; 6.21 corrige ese orden. No intercambiar bytes de respuesta según versión del manual. Es corrección del original complementario, no de una de las 501 fichas ni una mutación de layout. Ver contraste de hashes y términos en man-pages-lote-020.

**Ensayos y límites:** Ensayar temporizadores coexistentes y valor 5, consultas/destroy por protocolo disponible o ausente, credenciales y Unix sockets con/sin dentry. No se ha medido expiración ni construido un cliente binario.

## Fuentes fijadas

| Ruta | Base | Destino |
|---|---|---|
| `include/net/inet_connection_sock.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/net/inet_connection_sock.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/net/inet_connection_sock.h) |
| `include/uapi/linux/inet_diag.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/inet_diag.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/inet_diag.h) |
| `include/uapi/linux/sock_diag.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/sock_diag.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/sock_diag.h) |
| `include/uapi/linux/unix_diag.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/unix_diag.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/unix_diag.h) |
| `net/core/sock_diag.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/core/sock_diag.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/core/sock_diag.c) |
| `net/ipv4/inet_diag.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/ipv4/inet_diag.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/ipv4/inet_diag.c) |
| `net/ipv4/tcp_diag.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/ipv4/tcp_diag.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/ipv4/tcp_diag.c) |
| `net/ipv4/udp_diag.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/ipv4/udp_diag.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/ipv4/udp_diag.c) |
| `net/unix/diag.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/unix/diag.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/unix/diag.c) |

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->

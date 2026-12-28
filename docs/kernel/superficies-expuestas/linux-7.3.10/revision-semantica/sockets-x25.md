# X.25: ciclo de conexión, control y referencias

> [Índice semántico](README.md) · [Manifiesto lote 033](lote-033.json) · [Cruce man-pages](man-pages-lote-033.md)

**Corte:** Linux 6.18.66 → 7.3.10. AF_X25 no es ROSE; proveedor conservado. Cotejo estático focalizado; sin ejecución, certificación de compat ni validación de hardware.

## L033-G — Creación y dirección X.25

**Estado:** equivalencia-localizada-de-frontera.

AF_X25 conserva Kconfig/Makefile, UAPI y cabecera interna. x25_create permite init_net, SOCK_SEQPACKET y protocolo cero; otros namespaces retornan EAFNOSUPPORT, tipo distinto ESOCKTNOSUPPORT y protocolo no cero EINVAL. Bind conserva longitud exacta, familia y cadena terminada; exige dígitos en dirección no nula y socket SOCK_ZAPPED; connect conserva longitud/familia/terminación y exige bind previo. Cambio de tipo interno sockaddr_unsized no añade formato público. Pendiente compat, dirección nula, validación de usuario y disponibilidad LAPB/dispositivos.

Fuentes: `net/x25/Kconfig`, `net/x25/Makefile`, `net/x25/af_x25.c`, `include/net/x25.h`, `include/uapi/linux/x25.h`, `Documentation/networking/x25.rst`, `Documentation/networking/x25-iface.rst`.

## L033-H — Referencia de ruta en conexión no bloqueante

**Estado:** cambio-de-ciclo-de-vida-confirmado.

x25_get_route elige el prefijo coincidente más largo y toma referencia de la ruta. Tras iniciar solicitud de conexión, heartbeat y timer T21, base devolvía EINPROGRESS por O_NONBLOCK y saltaba directamente a out, sin x25_route_put. Destino salta a out_put_route: decrementa referencia y libera si corresponde; no pasa por out_put_neigh que en error libera vecino y restablece X25_STATE_0. Se conserva vecino necesario para conexión en curso, no cambia el EINPROGRESS ni garantiza establecimiento. Pendiente retirada concurrente de ruta/vecino, señal, cierre y repetición no bloqueante, balances de refs y prueba de fuga.

Fuentes: `net/x25/af_x25.c`, `net/x25/x25_route.c`, `include/net/x25.h`, `net/x25/x25_timer.c`.

## L033-I — Clonado de estado LSM del socket entrante

**Estado:** cambio-de-invocacion-de-seguridad-confirmado.

x25_make_new copia tipo, prioridad, protocolo, buffers, flags y estado inicial TCP_ESTABLISHED del nuevo socket; destino añade security_sk_clone(osk, sk) después de sock_copy_flags. El helper invoca hook sk_clone_security (void); si CONFIG_SECURITY deshabilitado es stub. Se usa al formar nuevo socket entrante, no se introduce nueva syscall ni se acredita política efectiva, aceptación ni identidad de cada LSM. Pendiente hooks activos, perfil LSM, labels, accept, rechazo y ensayos concurrentes.

Fuentes: `net/x25/af_x25.c`, `include/linux/security.h`, `security/security.c`, `include/net/x25.h`.

## L033-J — X25_QBITINCL: longitud y despacho

**Estado:** cambio-de-despacho-y-error-observable.

Getsockopt mantiene SOL_X25 con X25_QBITINCL, tamaño máximo sizeof(int) y test_bit X25_Q_BIT_FLAG como valor. Destino usa sockopt_t/iterador; base leía y escribía longitud dentro de proveedor antes de copiar valor. El genérico destino lee longitud y puede rechazar negativo antes de comprobar opción; después del callback escribe longitud incluso en error y puede devolver EFAULT tras copia. Setsockopt conserva longitud mínima de int y actualización del flag. Diferenciar flag de inclusión de Q-bit, formato de datagrama y entrega real; conservar precedencia condicionada por seguridad/BPF y compat. Pendiente matriz de errores, copia parcial, Q-bit y pruebas.

Fuentes: `net/x25/af_x25.c`, `include/uapi/linux/x25.h`, `net/socket.c`, `include/linux/net.h`.

## L033-K — Asignación tipada de rutas, vecinos y forwarding

**Estado:** equivalencia-localizada-de-asignacion.

En x25_forward.c, x25_link.c y x25_route.c el kmalloc(sizeof(...), GFP_ATOMIC) pasa a kmalloc_obj de los mismos tipos, con mismo selector de asignación y ramas de fallo observadas (ENOMEM en alta de ruta/forwarding, retorno sin vecino al fallar device_up). La ayuda de slab se contrasta con tamaños y flags. No acredita equivalencia de representante de dispositivo ni carrera de referencias, y no reabre contrato general de asignación previamente cotejado. Pendiente fallo de asignación, driver, retirada y concurrencia.

Fuentes: `net/x25/x25_forward.c`, `net/x25/x25_link.c`, `net/x25/x25_route.c`, `include/net/x25.h`, `include/linux/slab.h`.

## L033-L — Inodo mostrado por proc X.25

**Estado:** cambio-de-representacion-confirmado.

En listado proc x25/socket, seq_printf cambia el último campo de %ld con cero tipo long a %llu con cero u64; destino i_ino es u64 frente al tipo previo. Se conserva posición y origen SOCK_INODE cuando sk_socket existe, así como otros campos. No cambia por sí mismo el inodo del objeto ni acredita anchura/parseo de utilidades en cada arquitectura. Pendiente límites > LONG_MAX, inodo cero sin socket, herramientas de consumo y compat.

Fuentes: `net/x25/x25_proc.c`, `include/linux/fs.h`, `net/x25/af_x25.c`.

## L033-M — Controles y proc/sysctl de X.25 conservados

**Estado:** equivalencia-localizada-de-superficie.

Se conservan registro de familia PF_X25 y alias, notifier de dispositivo, /proc/net/x25/{route,socket,forward} y registro net/x25 en init_net. Los comandos de ioctl para SIOCADDRT/SIOCDELRT y SIOCX25SSUBSCRIP siguen requiriendo CAP_NET_ADMIN; consulta SIOCX25GSUBSCRIP conserva llamada al helper sin ese chequeo explícito, sin deducir autorización integral. El control de facilities/compat y ruta permanece localizado; x25_in/out, facilities, dev, timer, subr y sysctl tienen blobs idénticos. No confundir la retirada ROSE con ausencia de AF_X25 ni identidad de fuentes con validación integral. Pendiente subscripción, facilities, compat, LAPB, drivers y ejecución.

Fuentes: `net/x25/af_x25.c`, `net/x25/x25_proc.c`, `net/x25/sysctl_net_x25.c`, `net/x25/x25_facilities.c`, `net/x25/x25_dev.c`, `net/x25/x25_in.c`, `net/x25/x25_out.c`, `net/x25/x25_timer.c`, `net/x25/x25_subr.c`, `include/uapi/linux/x25.h`.

## Fuentes fijadas

| Ruta | Base | Destino |
|---|---|---|
| `Documentation/networking/x25-iface.rst` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/Documentation/networking/x25-iface.rst) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/Documentation/networking/x25-iface.rst) |
| `Documentation/networking/x25.rst` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/Documentation/networking/x25.rst) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/Documentation/networking/x25.rst) |
| `include/linux/fs.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/fs.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/fs.h) |
| `include/linux/net.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/net.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/net.h) |
| `include/linux/security.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/security.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/security.h) |
| `include/linux/slab.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/slab.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/slab.h) |
| `include/net/x25.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/net/x25.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/net/x25.h) |
| `include/uapi/linux/x25.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/x25.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/x25.h) |
| `net/socket.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/socket.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/socket.c) |
| `net/x25/Kconfig` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/x25/Kconfig) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/x25/Kconfig) |
| `net/x25/Makefile` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/x25/Makefile) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/x25/Makefile) |
| `net/x25/af_x25.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/x25/af_x25.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/x25/af_x25.c) |
| `net/x25/sysctl_net_x25.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/x25/sysctl_net_x25.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/x25/sysctl_net_x25.c) |
| `net/x25/x25_dev.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/x25/x25_dev.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/x25/x25_dev.c) |
| `net/x25/x25_facilities.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/x25/x25_facilities.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/x25/x25_facilities.c) |
| `net/x25/x25_forward.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/x25/x25_forward.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/x25/x25_forward.c) |
| `net/x25/x25_in.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/x25/x25_in.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/x25/x25_in.c) |
| `net/x25/x25_link.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/x25/x25_link.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/x25/x25_link.c) |
| `net/x25/x25_out.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/x25/x25_out.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/x25/x25_out.c) |
| `net/x25/x25_proc.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/x25/x25_proc.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/x25/x25_proc.c) |
| `net/x25/x25_route.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/x25/x25_route.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/x25/x25_route.c) |
| `net/x25/x25_subr.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/x25/x25_subr.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/x25/x25_subr.c) |
| `net/x25/x25_timer.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/x25/x25_timer.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/x25/x25_timer.c) |
| `security/security.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/security/security.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/security/security.c) |

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->

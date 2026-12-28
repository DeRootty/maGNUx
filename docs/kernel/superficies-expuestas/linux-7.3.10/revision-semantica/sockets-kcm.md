# KCM: multiplexación, asociación TCP y descriptores

> [Índice semántico](README.md) · [Manifiesto lote 033](lote-033.json) · [Cruce man-pages](man-pages-lote-033.md)

**Corte:** Linux 6.18.66 → 7.3.10. AF_KCM y consumidores TCP/TLS seleccionados. Cotejo estático focalizado; sin ejecución, certificación de compat ni validación de hardware.

## L033-A — Disponibilidad KCM y formato público

**Estado:** equivalencia-localizada-de-registro.

AF_KCM permanece bajo CONFIG_AF_KCM con dependencias y selección de BPF/stream parser; el cambio Kconfig es redacción. Makefile, cabeceras públicas e internas, y kcmproc.c son idénticos. kcm_create admite SOCK_DGRAM y SOCK_SEQPACKET con KCMPROTO_CONNECTED, crea mux por socket inicial; registro por familia y operaciones per-net se mantienen, como los proc kcm y kcm_stats sujetos a perfil. No implica que toda configuración tenga KCM ni que el BPF de separación de mensajes sea válido. Pendiente perfil, namespaces, métricas y ejecución.

Fuentes: `net/kcm/Kconfig`, `net/kcm/Makefile`, `net/kcm/kcmsock.c`, `net/kcm/kcmproc.c`, `include/uapi/linux/kcm.h`, `include/net/kcm.h`.

## L033-B — Admisión del transporte TCP

**Estado:** cambio-de-validacion-confirmado.

En SIOCKCMATTACH, kcm_attach_ioctl obtiene file/socket y BPF_PROG_TYPE_SOCKET_FILTER; mantiene ENOENT si no puede obtener socket y libera referencias en error. Base permitía familia AF_INET/AF_INET6 y sk_protocol IPPROTO_TCP sin verificar tipo. Destino sk_is_tcp exige también SOCK_STREAM, evitando admitir raw de protocolo TCP que carece de inet_connection_sock. TCP_LISTEN y TCP_CLOSE permanecen excluidos con EOPNOTSUPP. No equivale a exigir exclusivamente ESTABLISHED ni a comprobar entrega de mensajes o autoridad del BPF. Pendiente sockets raw/stream, estados y credenciales, validación de programa y errores.

Fuentes: `net/kcm/kcmsock.c`, `include/net/sock.h`, `include/uapi/linux/kcm.h`.

## L033-C — Exclusión KCM frente a ULP/TLS

**Estado:** cambio-de-admision-bidireccional-confirmado-para-TLS.

Destino rechaza KCM sobre transporte con inet_csk_has_ulp(csk), EOPNOTSUPP bajo lock; base no tenía esa comprobación. En el sentido inverso tls_init comprueba primero TCP_ESTABLISHED (ENOTCONN), luego tcp_kcm_attached(sk) (EBUSY) antes de asignar contexto. El helper devuelve el flag si CONFIG_AF_KCM habilitado, falso en otro caso. net/ipv4/tcp_ulp.c conserva despacho genérico: no incluye veto KCM universal y delega a init de cada ULP. kcm.rst documenta TCP stream sin ULP y prohibición TLS mientras asociado. No generalizar a otros ULP sin inspección ni a seguridad criptográfica. Pendiente orden KCM→TLS/TLS→KCM, flags, callbacks, concurrencia, módulo y otros ULP.

Fuentes: `net/kcm/kcmsock.c`, `include/net/inet_connection_sock.h`, `include/net/tcp.h`, `include/linux/tcp.h`, `net/ipv4/tcp_ulp.c`, `net/tls/tls_main.c`, `Documentation/networking/kcm.rst`.

## L033-D — Estado de asociación y propiedad de callbacks

**Estado:** cambio-de-estado-confirmado.

La familia rechaza sk_user_data ocupado con EALREADY bajo sk_callback_lock, inicializa stream parser y guarda callbacks previos. Destino establece tcp_sk(csk)->kcm_attached al instalar estado privado/callbacks y lo borra tras restaurarlos y detener stream parser durante kcm_unattach. Conserva sock_hold, referencia file/BPF y alta en mux; la retirada del indicador antecede a comprobación WARN_ON de rx_kcm y trabajos de limpieza restantes. Por ello un indicador falso no representa por sí solo finalización de todas las tareas ni disponibilidad inmediata universal. Pendiente asociación/cierre simultáneos, RCU, referencias, buffers en vuelo y observación TLS.

Fuentes: `net/kcm/kcmsock.c`, `include/linux/tcp.h`, `include/net/tcp.h`, `include/net/kcm.h`.

## L033-E — Clonado de socket y publicación del descriptor

**Estado:** equivalencia-localizada-de-secuencia-y-cleanup.

SIOCKCMCLONE cambia reserva manual get_unused_fd_flags(0), creación kcm_clone, copia de info y fd_install a FD_PREPARE, fd_prepare_fd, copia y fd_publish. La ayuda de file.h (ya acreditada) reserva fd antes de evaluar creación; destructor devuelve fd no publicado y hace fput de file válido; fd_publish instala y desarma cleanup. Se conserva flags 0, copia antes de publicación y nuevo socket que comparte mux. EFAULT de copia no autoriza asumir bytes intactos aunque no se publique fd. No repetir contrato genérico del 013; pendiente inyección de error, copyout parcial, cierre y concurrencia.

Fuentes: `net/kcm/kcmsock.c`, `include/linux/file.h`, `include/uapi/linux/kcm.h`.

## L033-F — KCM_RECV_DISABLE: longitud y efectos de copia

**Estado:** cambio-de-despacho-y-error-observable.

Setsockopt mantiene SOL_KCM, longitud mínima sizeof(int), normalización booleana y cambio bajo lock. Get mantiene opción KCM_RECV_DISABLE y acota longitud a sizeof(int), incluido cero; destino usa sockopt_t/iterador. En base proveedor escribía optlen antes del valor; destino fija opt->optlen, copia al iterador y despacho genérico escribe longitud incluso tras error del callback. Una longitud negativa se rechaza antes del proveedor y una salida inválida puede devolver EFAULT después de copiar bytes; no universalizar precedencia ante hook de seguridad, SOL_SOCKET o BPF cgroup no compat. Pendiente longitud negativa/corta/cero, punteros, compat y estado rx_disabled observado.

Fuentes: `net/kcm/kcmsock.c`, `include/uapi/linux/kcm.h`, `net/socket.c`, `include/linux/net.h`.

## Fuentes fijadas

| Ruta | Base | Destino |
|---|---|---|
| `Documentation/networking/kcm.rst` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/Documentation/networking/kcm.rst) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/Documentation/networking/kcm.rst) |
| `include/linux/file.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/file.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/file.h) |
| `include/linux/net.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/net.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/net.h) |
| `include/linux/tcp.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/tcp.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/tcp.h) |
| `include/net/inet_connection_sock.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/net/inet_connection_sock.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/net/inet_connection_sock.h) |
| `include/net/kcm.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/net/kcm.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/net/kcm.h) |
| `include/net/sock.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/net/sock.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/net/sock.h) |
| `include/net/tcp.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/net/tcp.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/net/tcp.h) |
| `include/uapi/linux/kcm.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/kcm.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/kcm.h) |
| `net/ipv4/tcp_ulp.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/ipv4/tcp_ulp.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/ipv4/tcp_ulp.c) |
| `net/kcm/Kconfig` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/kcm/Kconfig) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/kcm/Kconfig) |
| `net/kcm/Makefile` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/kcm/Makefile) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/kcm/Makefile) |
| `net/kcm/kcmproc.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/kcm/kcmproc.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/kcm/kcmproc.c) |
| `net/kcm/kcmsock.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/kcm/kcmsock.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/kcm/kcmsock.c) |
| `net/socket.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/socket.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/socket.c) |
| `net/tls/tls_main.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/tls/tls_main.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/tls/tls_main.c) |

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->

# AF_VSOCK: modos de red, identidad y selección de transporte

> [Índice semántico](README.md) · [Evidencia lote 025](lote-025.json) · [Lote 018: familias IP](sockets-familias-ip.md)

**Alcance:** comparación estática de contratos seleccionados en las dos revisiones fijadas; sin ejecución de los kernels. Los símbolos internos se usan como evidencia de la frontera y no como API pública.

## L025-A — UAPI estable y nueva política de aislamiento

Las cuatro cabeceras públicas de VSOCK/virtio/monitorización conservan hash. Base usaba tablas de sockets ligadas/conectadas sin filtro de modo de namespace y cursor de puertos estático. Destino incorpora estado netns_vsock, cursor por namespace y filtro vsock_net_check_mode: mismo namespace permitido; distintos, solo si ambos global. Un transporte sin contexto (NULL) actúa como global. Nuevo /proc/sys/net/vsock/ns_mode 0444 fija global/local desde creación, init_net siempre global; child_ns_mode 0644 inicial igual y determina futuros hijos. Primera escritura válida bloquea el valor, repetición igual admitida, diferente EBUSY, local→global EPERM, texto no reconocido EINVAL. No afecta al padre o hijos existentes. Estos controles aparecen descritos en net.rst de destino. La visibilidad de sysctl y escritura depende de configuración y credenciales; modo global no equivale a privilegio global. La guarda de puerto reservado capable(CAP_NET_BIND_SERVICE) conserva su alcance.


## L025-B — Colisiones de CID e identidad de /dev/vhost-vsock

vhost_vsock_open registra y retiene namespace de current al abrir; release lo libera. La búsqueda por CID para envío, SET_GUEST_CID, resolución de SEQPACKET y reset de huérfanos pasa a respetar modo y namespace. CID duplicado en un dominio compatible sigue EADDRINUSE; distinto namespace local puede reutilizar CID sin colisión con otros locales/globales. De igual modo bind distingue puertos en tablas por compatibilidad de modo, incluso comodín. Conserva reglas de CID reservado/validación del ioctl; no es una concesión automática de acceso al dispositivo. Referencia del FD y namespace registrado no deben confundirse con namespace actual de quien realiza el ioctl tras transferir el descriptor. Se propaga contexto al camino de recepción de vhost y al reset sin socket. Layout de vhost.h/vhost_types.h idéntico.


## L025-C — Selección H2G/G2H y evidencia de ruta observable

En STREAM/SEQPACKET, prioridad del transporte local y CID <= VMADDR_CID_HOST o flag TO_HOST permanecen; para otros CID, si H2G sirve el CID (o no implementa has_remote_cid), se elige H2G. Si H2G no lo sirve o no existe, el nuevo g2h_fallback (0644, 0/1, default 1 por namespace) permite G2H únicamente cuando éste implementa has_remote_cid y lo acepta; virtio G2H devuelve true, vhost H2G consulta CID compatible. Marca VMADDR_FLAG_TO_HOST en remote_addr, que getpeername copia cuando conectado. Sin fallback elegible vuelve a H2G, o ENODEV por ausencia de transporte. La base elegía G2H si H2G no estaba cargado sin esta condición. La descripción de net.rst simplifica los requisitos: la elección por CID no garantiza llegada, negociación, permiso ni que el proveedor afirme poder servir todos los CID realmente. En particular VMCI no implementa has_remote_cid. El valor 0 no elimina conexiones G2H explícitas ni loopback. Diferenciar selección prevista, ruta reflejada y entrega real.


## L025-D — Compatibilidad por transporte y SOCK_SEQPACKET local

virtio G2H fuerza recepción global (NULL) y niega STREAM/SEQPACKET local; Hyper-V y VMCI niegan STREAM local. VMCI niega bind de datagramas en local EOPNOTSUPP y dgram_allow devuelve false (camino común puede retornar EINVAL); recepción VMCI comprueba modo global. vhost STREAM permite local y SEQPACKET consulta capacidad del invitado por namespace. Loopback STREAM permite ambos y pasa namespace del socket; sin embargo loopback SEQPACKET en destino retorna vsock_net_mode_global (antes true), por lo que un connect local que seleccione ese proveedor es rechazado en assign_transport con ESOCKTNOSUPPORT. Conservar L025-D: probar matriz de tipos/modos y diferenciar alcance de la formulación general «local» en net.rst de funcionalidad por transporte. Un bind a CID_ANY no presupone todos los transportes, ni éxito de connect. Hyper-V elimina la comprobación explícita de versión VMBus anterior a WIN10 en init; no demostrar soporte de versiones viejas sin negociación y hardware.


## L025-E — Diagnóstico, identidad y capacidad de inicialización

diag.c permanece idéntico y filtra dumps por net_eq(sock_net(sk),net), no por vsock_net_check_mode. Alcance de diagnóstico no coincide necesariamente con alcanzabilidad global; tap/monitor también quedan sin modificaciones por hash, no se afirma cobertura exhaustiva de observación. L025-E: Kconfig de VSOCKETS no exige SYSCTL explícitamente; el stub register_net_sysctl_sz cuando CONFIG_SYSCTL=n devuelve NULL y la nueva inicialización pernet devuelve ENOMEM al no registrar la tabla, con propagación al init. Es un camino estático condicionado a que dicha combinación sea construible; pendiente resolver Kconfig global y probar módulo/built-in, namespace preexistente y creación concurrente al primer write child_ns_mode. No dar por demostrado fallo de ejecución ni escalada. Priorizar prueba de aislamiento global/local, incluyendo autorización efectiva y observabilidad.

**Ensayos y límites:** Ensayar ambos modos, creación de hijos antes/después, escritura repetida/diferente, namespaces y credenciales, CID/puerto solapados, apertura y transferencia de FD, ruta H2G/G2H con 0/1, loopback STREAM y SEQPACKET, transports VMCI/Hyper-V y diagnóstico. L025-D/E no cerrados por evidencia dinámica.

## Fuentes fijadas

| Ruta | Base | Destino |
|---|---|---|
| `Documentation/admin-guide/sysctl/net.rst` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/Documentation/admin-guide/sysctl/net.rst) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/Documentation/admin-guide/sysctl/net.rst) |
| `drivers/net/vsockmon.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/net/vsockmon.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/net/vsockmon.c) |
| `drivers/vhost/vsock.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/vhost/vsock.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/vhost/vsock.c) |
| `include/net/af_vsock.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/net/af_vsock.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/net/af_vsock.h) |
| `include/net/net_namespace.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/net/net_namespace.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/net/net_namespace.h) |
| `include/net/netns/vsock.h` | Ausente según inventario de directorio fijado; consulta 404 | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/net/netns/vsock.h) |
| `include/uapi/linux/vhost.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/vhost.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/vhost.h) |
| `include/uapi/linux/vhost_types.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/vhost_types.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/vhost_types.h) |
| `include/uapi/linux/virtio_vsock.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/virtio_vsock.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/virtio_vsock.h) |
| `include/uapi/linux/vm_sockets.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/vm_sockets.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/vm_sockets.h) |
| `include/uapi/linux/vm_sockets_diag.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/vm_sockets_diag.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/vm_sockets_diag.h) |
| `include/uapi/linux/vsockmon.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/vsockmon.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/vsockmon.h) |
| `net/vmw_vsock/Kconfig` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/vmw_vsock/Kconfig) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/vmw_vsock/Kconfig) |
| `net/vmw_vsock/af_vsock.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/vmw_vsock/af_vsock.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/vmw_vsock/af_vsock.c) |
| `net/vmw_vsock/af_vsock_tap.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/vmw_vsock/af_vsock_tap.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/vmw_vsock/af_vsock_tap.c) |
| `net/vmw_vsock/diag.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/vmw_vsock/diag.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/vmw_vsock/diag.c) |
| `net/vmw_vsock/hyperv_transport.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/vmw_vsock/hyperv_transport.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/vmw_vsock/hyperv_transport.c) |
| `net/vmw_vsock/virtio_transport.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/vmw_vsock/virtio_transport.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/vmw_vsock/virtio_transport.c) |
| `net/vmw_vsock/vmci_transport.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/vmw_vsock/vmci_transport.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/vmw_vsock/vmci_transport.c) |
| `net/vmw_vsock/vsock_loopback.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/vmw_vsock/vsock_loopback.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/vmw_vsock/vsock_loopback.c) |

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->

# AF_VSOCK: ciclo de conexión, transporte virtio, BPF y pruebas

> [Índice semántico](README.md) · [Evidencia lote 025](lote-025.json) · [Identidad y namespace](sockets-vsock-namespace.md) · [Lote 022: BPF](bpf-programas-observacion.md)

**Alcance:** comparación estática de contratos seleccionados en las dos revisiones fijadas; sin ejecución de los kernels. Los símbolos internos se usan como evidencia de la frontera y no como API pública.

## L025-F — Backlog, pending y accept

La contabilidad de backlog pasa al helper vsock_add_pending/enqueue_accept/remove_pending, eliminando incrementos/decrementos duplicados en transportes. Nuevo pending_to_accept traslada al aceptable conservando reserva y referencias de pending; accept decrementa al extraer y adjunta el socket. Se elimina el antiguo estado rejected y rama de limpieza asociada, no se deduce que desaparezcan todos los errores de accept. Sockets establecidos pero no entregados, conexiones pending y descriptores ya devueltos no son estados equivalentes. Validar bajo carga, nonblocking, cancelaciones y cierre de listener.


## L025-G — Connect concurrente y error temprano en vhost

vsock_connect_close solo deshace TCP_SYN_SENT y SS_CONNECTING al fallar, evitando imponer TCP_CLOSE/SS_UNCONNECTED sobre estado que cambió durante espera (reset tras conectar, otra hebra que escucha). vhost_transport_send_pkt descarta y retorna EHOSTUNREACH si el backend RX todavía no está habilitado (antes encolaba); CID inexistente ENODEV sigue. Es retorno de proveedor, no garantía de errno de cada syscall/estado. Separar ausencia de VM, RX no listo, timeout y rechazo de conexión.


## L025-H — Envío MSG_ZEROCOPY, iterador y contabilidad

El camino MSG_ZEROCOPY usa msg_ubuf cuando lo aporta el llamador interno; de lo contrario solo crea referencia de completion con SOCK_ZEROCOPY habilitado. Si no puede copiar por frags, marca el nuevo uarg como no zerocopy; no confundir petición, ejecución sin copia y confirmación de reutilización del buffer. Antes modificaba msg_flags al faltar SOCK_ZEROCOPY. Guarda estado del iterador por skb, lo restaura al fallar asignación/transmisión y devuelve crédito restante; no deshace los skb enviados con éxito. El selftest añadido verifica integridad tras coalescencia de un envío normal y otro MSG_ZEROCOPY y espera POLLERR. No reproducido ni inferir que el delta sea la única causa de todo fallo previo.


## L025-I — getsockopt por iterador y vhost features

getsockopt de STREAM/SEQPACKET usa sockopt_t y getsockopt_iter; conserva nivel AF_VSOCK, ENOPROTOOPT, longitud inferior al tamaño del valor EINVAL, longitud superior truncada al tamaño del valor y fallo de copia EFAULT en el proveedor. No concluir identidad de precedencia de fallo por punteros inválidos o compat de 32 bits sin el camino común. VHOST_GET_FEATURES conserva u64 y conjunto de bits explícitos de VHOST_FEATURES, ACCESS_PLATFORM y SEQPACKET; construcción ahora mediante array de índices y VHOST_FEATURES_U64(...,0). Cambio de representación interna, no se atribuye nuevo ioctl ni ancho público a este dispositivo. El evento virtio de dispositivo pasa a API de buffer de caché limpia, no nuevo requisito ABI de aplicación.


## L025-J — Recepción con sockmap/BPF y espera

vsock_bpf_recvmsg deriva len=0, MSG_OOB y MSG_ERRQUEUE directamente al recvmsg ordinario. La espera BPF comprueba error, estado distinto de establecido, shutdown local y remoto; bucle bajo lock que libera/toma lock al dormir, EAGAIN si sin tiempo y sock_intr_errno si señal. El predicado ya no usa ingress_skb, mantiene cola de socket e ingress_msg. No equiparar BPF agregado al transporte ni atribuir nuevas capacidades del verificador, ni todo retorno a EOF. Pendiente lectura/consumo, timeout, cierre remoto y señales en socket asociado a psock y sin asociación.


## L025-K — Ampliación de pruebas de regresión conservadas

Se agregan casos para setsockopt en aceptado, corrupción por coalescencia MSG_ZEROCOPY, límites de crédito TX, MSG_PEEK después de recv parcial y colapso de cola RX; también cambios de utilidades y esperas. Los casos de crédito/peek/collapse permiten exigir reproducibilidad, pero los mecanismos correspondientes ya figuran en la base recuperada; una prueba nueva no permite fechar el cambio de semántica. Se conservan 17 entradas directas en tools/testing/vsock, 4 modificadas. No se han ejecutado, no se presupone que pasen; registrar la matriz de transportes y condiciones de crédito antes de extrapolar.

**Ensayos y límites:** Ejecutar pruebas upstream seleccionadas, casos de backlog y connect concurrente, TX con fallo de recursos, RX no habilitado, sockopts/compat y BPF sockmap, con trazabilidad de retorno, dato/copias y completions. No ejecutar en equipo de usuario hasta disponer entorno de ensayo.

## Fuentes fijadas

| Ruta | Base | Destino |
|---|---|---|
| `drivers/vhost/vhost.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/vhost/vhost.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/vhost/vhost.h) |
| `drivers/vhost/vsock.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/vhost/vsock.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/vhost/vsock.c) |
| `include/linux/virtio_vsock.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/virtio_vsock.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/virtio_vsock.h) |
| `include/uapi/linux/vhost.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/vhost.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/vhost.h) |
| `include/uapi/linux/vm_sockets.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/vm_sockets.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/vm_sockets.h) |
| `net/vmw_vsock/af_vsock.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/vmw_vsock/af_vsock.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/vmw_vsock/af_vsock.c) |
| `net/vmw_vsock/hyperv_transport.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/vmw_vsock/hyperv_transport.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/vmw_vsock/hyperv_transport.c) |
| `net/vmw_vsock/virtio_transport_common.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/vmw_vsock/virtio_transport_common.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/vmw_vsock/virtio_transport_common.c) |
| `net/vmw_vsock/vmci_transport.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/vmw_vsock/vmci_transport.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/vmw_vsock/vmci_transport.c) |
| `net/vmw_vsock/vsock_bpf.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/vmw_vsock/vsock_bpf.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/vmw_vsock/vsock_bpf.c) |
| `tools/testing/vsock/util.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/tools/testing/vsock/util.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/tools/testing/vsock/util.c) |
| `tools/testing/vsock/vsock_test.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/tools/testing/vsock/vsock_test.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/tools/testing/vsock/vsock_test.c) |
| `tools/testing/vsock/vsock_test_zerocopy.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/tools/testing/vsock/vsock_test_zerocopy.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/tools/testing/vsock/vsock_test_zerocopy.c) |
| `tools/testing/vsock/vsock_test_zerocopy.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/tools/testing/vsock/vsock_test_zerocopy.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/tools/testing/vsock/vsock_test_zerocopy.h) |

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->

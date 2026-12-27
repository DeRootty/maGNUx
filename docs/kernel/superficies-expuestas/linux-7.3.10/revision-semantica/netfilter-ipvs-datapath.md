# IPVS: búsqueda, admisión de tráfico y sincronización

> [Índice semántico](README.md) · [Evidencia lote 024](lote-024.json) · [IPVS: administración](netfilter-ipvs-control.md)

**Alcance:** comparación estática de contratos seleccionados en las dos revisiones fijadas; sin ejecución de los kernels. Los símbolos internos se usan como evidencia de la frontera y no como API pública.

## L024-K — Claves y doble hashing de conexión NAT

En base la tabla global hash de conexiones utiliza una entrada. Destino da a ip_vs_conn nodos hn0/hn1, y usa dos claves para MASQ no template: entrada cliente→virtual y salida real→cliente; para las otras ramas comparte hash (ONE_PACKET no se inserta). Nuevo table_id/movimiento RCU y claves internas por tabla, revalidación de hash durante cambio de cport y de forwarding method. Proveedores de persistencia como SIP reciben la tabla en su callback de hash. El identificador de bucket/clave no es ABI ni identidad pública persistente; no basta con duplicar conteos para derivar sesiones o inferir que ambas direcciones han sido observadas. No se acredita ausencia de pérdida, duplicación o bucle bajo resize y NAT heterogéneo.


## L024-L — Puertos cero en programación TCP/UDP y creación saliente

Una vez localizado svc en los schedulers TCP y UDP destino comprueba puertos origen/destino cero y marca verdict NF_DROP con return 0; el anterior no tenía esas guardas en ese punto. TCP conserva salida sin programación para RST o paquete que no satisface SYN/sloppy. ip_vs_new_conn_out añade condición de puerto cliente no cero al crear conexión saliente genérica; no inferir que puerto 0 de un servicio wildcard o template sea inválido en su contrato de configuración. No es un rechazo de todo paquete IP con puerto cero/no servicio, ni un errno de socket general.


## L024-M — FTP de IPVS: protección de puertos de control y template CT

El helper de tráfico de control FTP destino comprueba en respuesta pasiva el puerto de datos distinto de cero y no incluido en ports configurados como control. En rama de comando activo verifica puerto de datos no cero y que cp->vport-1 no sea puerto de control; si falla retorna 0 del helper. La reescritura con conntrack se condiciona a ct existente y no nf_ct_is_template. El código de helper no equivale por sí mismo a entrega del paquete ni a un error en la configuración del servicio; no generalizar a otros protocolos de persistencia o a todo tráfico FTP. Validar únicamente en VM con flujos controlados.


## L024-N — Arranque de backup IPVS sin servicio y tabla de conexiones

start_sync_thread en estado IP_VS_STATE_BACKUP inicializa conn_tab por namespace bajo service_mutex si todavía no existe, aun si enable=0. Si falla asignación termina ENOMEM y libera referencia de módulo. Permite el nuevo diseño perezoso manteniendo el escenario backup que sincroniza conexiones sin servicios. No afirma que crear tabla arranque con éxito los sockets, threads o la sincronización de estado; otras validaciones/errores siguen presentes. Distinguir existencia de tabla, habilitación de director y evidencia de recepción.


## L024-O — Sincronización: coherencia de opciones, timeout mínimo y cport

En emisores v0 y v1 se toma flags y copia de opciones seq bajo cp->lock si se detecta IP_VS_CONN_F_SEQ_MASK, en vez de copiar opciones en vivo sin esa guarda. v1 serializa timeout max(1,timeout/HZ) en segundos, no cero por truncar timeout subsegundo; no altera formatos UAPI ni constituye garantía de expiración remota. En receptor se descarta template con cport no cero; conexión ordinaria con cport cero debe tener NO_CPORT, y con cport no cero no debe tenerlo. Al rechazar libera pe_data; en actualización existente/nueva mantiene lock para opciones/timeout y reintenta binding donde corresponde. Son cambios de aceptación de mensajes y consistencia local, no acreditan interoperabilidad mixta, entrega, replay o equivalencia con estado del director.


## L024-P — Cache de ruta de destino retirado

En rutas IPv4/IPv6, destino solo actualiza cache del real server si dispositivo no está bajando y dest->cflags incluye IP_VS_DEST_CF_AVAILABLE. Antes solo comprobaba estado del dispositivo. Servidor retirado y conservado en dest_trash puede aún estar referenciado por conexiones; no guardar nueva ruta allí distingue disponibilidad administrativa de vida útil de referencia. Se conserva camino alternativo sin cache, no se garantiza que todo tráfico de conexiones antiguas se corte ni que el servidor esté accesible. Otros cambios de túnel UDP/UDP length helper se dejan como cribado hasta revisar su definición.

**Ensayos y límites:** Ensayar NAT, DR, túnel, persistencia, NAT doble hash y cambio cport, servicios wildcard, TCP/UDP y puerto cero, FTP activo/pasivo con puerto no permitido, retiro de real server, backup sin servicio y v0/v1 mixtos (incluidas opciones seq, timeout y cport). Sin ejecución.

## Fuentes fijadas

| Ruta | Base | Destino |
|---|---|---|
| `include/net/ip_vs.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/net/ip_vs.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/net/ip_vs.h) |
| `net/netfilter/ipvs/ip_vs_app.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/netfilter/ipvs/ip_vs_app.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/netfilter/ipvs/ip_vs_app.c) |
| `net/netfilter/ipvs/ip_vs_conn.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/netfilter/ipvs/ip_vs_conn.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/netfilter/ipvs/ip_vs_conn.c) |
| `net/netfilter/ipvs/ip_vs_core.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/netfilter/ipvs/ip_vs_core.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/netfilter/ipvs/ip_vs_core.c) |
| `net/netfilter/ipvs/ip_vs_ctl.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/netfilter/ipvs/ip_vs_ctl.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/netfilter/ipvs/ip_vs_ctl.c) |
| `net/netfilter/ipvs/ip_vs_ftp.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/netfilter/ipvs/ip_vs_ftp.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/netfilter/ipvs/ip_vs_ftp.c) |
| `net/netfilter/ipvs/ip_vs_pe_sip.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/netfilter/ipvs/ip_vs_pe_sip.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/netfilter/ipvs/ip_vs_pe_sip.c) |
| `net/netfilter/ipvs/ip_vs_proto_tcp.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/netfilter/ipvs/ip_vs_proto_tcp.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/netfilter/ipvs/ip_vs_proto_tcp.c) |
| `net/netfilter/ipvs/ip_vs_proto_udp.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/netfilter/ipvs/ip_vs_proto_udp.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/netfilter/ipvs/ip_vs_proto_udp.c) |
| `net/netfilter/ipvs/ip_vs_sync.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/netfilter/ipvs/ip_vs_sync.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/netfilter/ipvs/ip_vs_sync.c) |
| `net/netfilter/ipvs/ip_vs_xmit.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/netfilter/ipvs/ip_vs_xmit.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/netfilter/ipvs/ip_vs_xmit.c) |

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->

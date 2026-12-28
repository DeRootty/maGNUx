# MPTCP: identidad de subflujos, cierre y pruebas

> [Índice semántico](README.md) · [Evidencia lote 027](lote-027.json) · [Datos MPTCP](sockets-mptcp-datos.md)

**Alcance:** comparación estática focalizada de las dos revisiones fijadas; no se ejecutaron los kernels. Los símbolos internos son evidencia de la frontera, no API pública.

## L027-Q — Secuencia de DATA_FIN y mapeo DSS

En fallback se calcula secuencia DATA_FIN desde map_seq + map_data_len en lugar de ack_seq del socket MPTCP; en el tratamiento del mapeo DSS se toma la secuencia del skb frente a copied_seq. Los nuevos contadores de diagnóstico de eventos MP_JOIN, resets y DSS no acreditan por sí mismos ocurrencia uno a uno de fallos o de paquetes. Contrastar EOF, datos pendientes, desorden y cambios de modo; no inferir interoperabilidad de todas las versiones.


## L027-R — Vida útil de namespace, contabilidad y cierre de sockets huérfanos

El hijo de subflujo adquiere referencia de namespace cuando procede, incluyendo el caso del listener interno del gestor kernel. Al injertar sockets se ajustan referencias y contabilidad cgroup/memcg, diferenciando los realmente aceptados de subflujos internos. La vida del socket huérfano incorpora contabilidad TCP y condiciones de permanencia mientras exista subflujo capaz de enviar, sin timeout ni OOM; se reajusta temporización al tramitar DATA_FIN. No prueba ausencia de fugas, identidad de cuota, cierre inmediato ni entrega tras close. Validar destrucción de namespace, aceptación, presión, temporización y contabilidad en configuraciones reales.


## L027-S — Evidencia de autoensayos y frontera de continuidad

El inventario directo de autoensayos pasa de 20 a 21; mptcp_connect_splice.sh aparece solo en destino y activa variante splice del ensayo de conexión, con métodos nuevos en mptcp_connect.c. Se modifican ensayos de JOIN, gestor y diagnóstico. Son evidencia del criterio esperado, no de resultados ejecutados. mptcp.rst y sched.c mantienen hash, lo que no demuestra equivalencia de transporte ni de aplicación. Se han cribado las 26 entradas directas net/mptcp; no se cierran los proveedores relacionados, BPF, TCP común ni todos los escenarios de red.

**Ensayos y límites:** Ejecutar autoensayos en entorno aislado con dos kernels fijados, namespaces, configuración y privilegios documentados. Registrar versiones, trazas, casos negativos y resultados reproducibles antes de revisión humana.

## Fuentes fijadas

| Ruta | Base | Destino |
|---|---|---|
| `Documentation/networking/mptcp.rst` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/Documentation/networking/mptcp.rst) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/Documentation/networking/mptcp.rst) |
| `net/core/sock.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/core/sock.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/core/sock.c) |
| `net/mptcp/mib.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/mptcp/mib.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/mptcp/mib.c) |
| `net/mptcp/mib.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/mptcp/mib.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/mptcp/mib.h) |
| `net/mptcp/pm_kernel.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/mptcp/pm_kernel.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/mptcp/pm_kernel.c) |
| `net/mptcp/protocol.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/mptcp/protocol.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/mptcp/protocol.c) |
| `net/mptcp/protocol.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/mptcp/protocol.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/mptcp/protocol.h) |
| `net/mptcp/sched.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/mptcp/sched.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/mptcp/sched.c) |
| `net/mptcp/subflow.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/mptcp/subflow.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/mptcp/subflow.c) |
| `tools/testing/selftests/net/mptcp/Makefile` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/tools/testing/selftests/net/mptcp/Makefile) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/tools/testing/selftests/net/mptcp/Makefile) |
| `tools/testing/selftests/net/mptcp/diag.sh` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/tools/testing/selftests/net/mptcp/diag.sh) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/tools/testing/selftests/net/mptcp/diag.sh) |
| `tools/testing/selftests/net/mptcp/mptcp_connect.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/tools/testing/selftests/net/mptcp/mptcp_connect.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/tools/testing/selftests/net/mptcp/mptcp_connect.c) |
| `tools/testing/selftests/net/mptcp/mptcp_connect.sh` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/tools/testing/selftests/net/mptcp/mptcp_connect.sh) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/tools/testing/selftests/net/mptcp/mptcp_connect.sh) |
| `tools/testing/selftests/net/mptcp/mptcp_connect_splice.sh` | No figura en el inventario directo de esta revisión | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/tools/testing/selftests/net/mptcp/mptcp_connect_splice.sh) |
| `tools/testing/selftests/net/mptcp/mptcp_join.sh` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/tools/testing/selftests/net/mptcp/mptcp_join.sh) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/tools/testing/selftests/net/mptcp/mptcp_join.sh) |
| `tools/testing/selftests/net/mptcp/mptcp_sockopt.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/tools/testing/selftests/net/mptcp/mptcp_sockopt.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/tools/testing/selftests/net/mptcp/mptcp_sockopt.c) |
| `tools/testing/selftests/net/mptcp/pm_netlink.sh` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/tools/testing/selftests/net/mptcp/pm_netlink.sh) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/tools/testing/selftests/net/mptcp/pm_netlink.sh) |

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->

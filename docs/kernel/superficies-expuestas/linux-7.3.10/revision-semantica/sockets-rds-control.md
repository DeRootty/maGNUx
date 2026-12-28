# RDS: ABI de opciones, diagnóstico y referencias

> [Índice semántico](README.md) · [Evidencia lote 026](lote-026.json) · [Lote 018: despacho](sockets-despacho.md)

**Alcance:** comparación estática focalizada de las dos revisiones fijadas; no se ejecutaron los kernels. Los símbolos internos son evidencia de la frontera, no API pública.

## L026-H — Opciones escalares y despachador iterado

La cabecera UAPI RDS permanece idéntica por hash. Destino migra getsockopt a getsockopt_iter/sockopt_t. RDS_RECVERR y SO_RDS_TRANSPORT conservan int, mínimo sizeof(int) con EINVAL, copia de valor con EFAULT y retorno 0 con longitud real al completar. SO_RDS_TRANSPORT conserva RDS_TRANS_NONE en socket no asociado. El nivel no reconocido en el proveedor produce ENOPROTOOPT. El despachador común construye iteradores, conserva la autorización security_socket_getsockopt y, en la vía iterada, escribe optlen incluso si el proveedor devuelve error. Un fallo de escritura puede cambiar el error final a EFAULT; cgroup BPF no compat puede intervenir. No certificar toda la precedencia de fallo, compat ni equivalencia de errores con punteros inválidos.


## L026-I — Consulta de tamaño de RDS_INFO y respaldo de páginas

La base usa dirección de usuario y pin_user_pages_fast, normaliza fijación incompleta o negativa a EAGAIN. Destino acepta solo iterador respaldado por usuario (no kvec; EOPNOTSUPP incluso antes de la sonda de longitud cero), extrae páginas con posición inicial y devuelve el error negativo de extracción, mientras una extracción parcial mantiene EAGAIN. La consulta de tamaño cero pasa al productor; si el total supera el búfer devuelve ENOSPC y longitud necesaria, en éxito retorna tamaño positivo de cada registro, no el total ni simplemente cero. El despachador escribe la longitud incluso con ENOSPC, salvo fallo de copia; preserva la finalidad de la sonda. Nodo de información no registrado: ENOPROTOOPT. Distinguir página fijada, bytes disponibles, longitud publicada y resultado. Cobertura de memoria inválida y compat pendiente; la prueba nueva de búfer desalineado no se ha ejecutado.


## L026-J — Registro y retirada de productores de información

Registro duplicado o retirada de función distinta pasa de BUG_ON a advertencia y retorno sin modificar el slot. En retirada correcta se publica NULL y se espera synchronize_srcu; lectura adquiere SRCU, obtiene función mediante READ_ONCE y protege su ejecución. Esto cambia coordinación de la observación con carga/retirada de proveedor, no un permiso nuevo ni una garantía de snapshot global atómico. La expectativa del tamaño de cada registro sigue comprobándose. Distinguir disponibilidad de una función, contenido de su muestra y momento de retirada; probar concurrencia con descarga de módulos y sockets.


## L026-K — Notificaciones de copia cero y vida del descriptor

La purga de cola de cookies de copia cero se mueve de rds_release al destructor del sock. Mensajes conservan referencia hasta encolar su cookie según código comentado; el cambio distingue cierre del descriptor de la última liberación del objeto. La purga no equivale a comunicar todas las notificaciones a la aplicación. Mantener ensayos de envío, retirada, cierre con referencias en vuelo, recuperación de notificaciones y contabilidad de páginas; no se acredita ausencia de fugas ni orden exacto de completions.

**Ensayos y límites:** Ensayar valor y longitud, sondas con crecimiento de muestra, búfer corto/multípágina, errores de memoria y permisos, compat y retiro concurrente, además de referencias de cero copia. La UAPI inalterada no demuestra equivalencia del despachador.

## Fuentes fijadas

| Ruta | Base | Destino |
|---|---|---|
| `include/linux/net.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/net.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/net.h) |
| `include/uapi/linux/rds.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/rds.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/rds.h) |
| `net/rds/af_rds.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/rds/af_rds.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/rds/af_rds.c) |
| `net/rds/info.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/rds/info.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/rds/info.c) |
| `net/rds/info.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/rds/info.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/rds/info.h) |
| `net/rds/message.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/rds/message.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/rds/message.c) |
| `net/rds/rds.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/rds/rds.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/rds/rds.h) |
| `net/rds/stats.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/rds/stats.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/rds/stats.c) |
| `net/socket.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/socket.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/socket.c) |
| `tools/testing/selftests/net/rds/getsockopt.c` | No figura en el inventario directo de esta revisión | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/tools/testing/selftests/net/rds/getsockopt.c) |

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->

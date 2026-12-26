# io_uring: recepción de red sin copia (ZCRX) y consultas de capacidades

> [Índice de revisión](README.md) · [Diferencial general](../README.md) · [Manifiesto de evidencia 004](lote-004.json)

Corte: 23-12-2026. Linux vanilla v6.18.66 → v7.3.10, commits fijados en el índice general. Revisión estática focalizada de UAPI e implementación; no prueba de ejecución ni certificación de toda la ABI. Los errores citados corresponden a rutas concretas, no a una lista exhaustiva ni necesariamente al orden de precedencia.

## 1. Traslado de cabecera y ABI

En la base, las declaraciones ZCRX se encuentran en linux/io_uring.h. En destino están en linux/io_uring/zcrx.h, que la cabecera principal incluye. IORING_ZCRX_AREA_SHIFT (48) e IORING_ZCRX_AREA_MASK se conservan; no son retiradas. La operación IORING_REGISTER_ZCRX_IFQ (=32) permanece.

| Tipo UAPI | Tamaño por campos (bytes) | Cambio |
|---|---:|---|
| io_uring_zcrx_rqe e io_uring_zcrx_cqe | 16 cada uno | Se mantienen los formatos básicos |
| io_uring_zcrx_offsets | 32 | Se mantiene |
| io_uring_zcrx_area_reg | 48 | Se mantiene |
| io_uring_zcrx_ifq_reg | 96 | Offset 68 antes reservado ahora rx_buf_len; offset 72 antes reservado ahora event_desc; quedan 16 bytes reservados |
| zcrx_ctrl | 72 | Nueva estructura de control |
| zcrx_event_desc / zcrx_stats | 96 / 16 | Descripción de eventos / estadísticas nuevas |

Tamaños deducidos del layout UAPI, pendientes de prueba sizeof/offsetof contra cabeceras compiladas. Con los campos antiguos reservados correctamente en cero se solicita el comportamiento por defecto de los campos nuevos; no es prueba de equivalencia de todos los dispositivos.

## 2. Registro y nuevos modos

REGISTER_ZCRX_IFQ mantiene nr_args=1, el control capable(CAP_NET_ADMIN), y los requisitos de anillo DEFER_TASKRUN y formato CQE32 o CQE_MIXED. El setup DEFER_TASKRUN exige SINGLE_ISSUER. Se valida el argumento, reservados e id inicial, y se ajusta la longitud de refill ring a potencia de dos sujeta a límites. En la vía con dispositivo, la búsqueda por índice de interfaz usa el namespace de red actual.

- Nuevos flags de registro: ZCRX_REG_IMPORT (bit 0) y ZCRX_REG_NODEV (bit 1). NODEV no utiliza una interfaz/cola hardware, exige índices cero y todos los datos se copian según la UAPI; las entradas de refill pueden requerir drenaje explícito.
- rx_buf_len permite solicitar buffers mayores que PAGE_SIZE (potencia de dos y restricciones de área, alineación, continuidad física y hardware). Cero pide el valor por defecto; se devuelve el tamaño efectivo. NODEV no admite tamaños no predeterminados en la ruta observada (EOPNOTSUPP). La documentación de red añade condiciones de tamaño de página RX.
- La operación RECV_ZC permanece y requiere multishot. El CQE adicional identifica área y offset de los datos; res expresa bytes. La presencia de RECV_ZC no garantiza que todos los datos hayan evitado copia.

## 3. Control de ZCRX

IORING_REGISTER_ZCRX_CTRL (=36) recibe un zcrx_ctrl, con nr_args=0 según el validador (no 1). Identifica un id ZCRX del anillo y despacha las siguientes operaciones. Reservados de cabecera no cero provocan EFAULT en la ruta observada, id inválido ENXIO y operación desconocida EOPNOTSUPP.

| Operación | Contrato |
|---|---|
| ZCRX_CTRL_FLUSH_RQ | Drena/refresca entradas del refill ring por lotes; reservados cero. Devuelve cero en éxito, no un contador ni una certificación de que toda entrada se consumió. |
| ZCRX_CTRL_EXPORT | Crea y retorna en la estructura un descriptor anónimo CLOEXEC que referencia el recurso ZCRX. No retorna el fd como resultado de la syscall (éxito 0). |
| ZCRX_CTRL_ARM_EVENT | Rearma un tipo de evento válido que haya sido disparado; no equivale a crear otra suscripción. |
| ZCRX_CTRL_ADD_AREA | Añade área al recurso; usa un io_uring_zcrx_area_reg. Respeta tamaño/condiciones de los buffers. Se comprueba el resultado de la operación, no se toma la copia de token a usuario como prueba suficiente de éxito. |

La importación por REGISTER_ZCRX_IFQ usa if_idx como fd exportado, no como índice de interfaz. No se vuelven a suministrar área/región originales; se asigna id local al anillo que importa, sobre un recurso compartido. Se mantiene CAP_NET_ADMIN en esa vía de registro. No afirmar que EXPORT/IMPORT constituyan copia independiente, autorización ilimitada o persistencia del recurso más allá de las referencias. Los límites de múltiples áreas y ciclo de vida se verificarán con pruebas.

## 4. Notificaciones y estadísticas

El registro permite indicar zcrx_event_desc con user_data, máscara de tipos y flags. Tipos disponibles: ZCRX_EVENT_ALLOC_FAIL y ZCRX_EVENT_COPY. El envío del evento tiene mecanismo de disparo único por tipo hasta su rearme; el CQE asocia user_data del descriptor y res del tipo. No se garantiza entrega si falla la asignación del CQE o termina la vida del anillo. Si se selecciona ZCRX_EVENT_DESC_FLAG_STATS, stats_offset señala el espacio de estadísticas del refill ring, comprobado por tamaño, alineación y solapamiento. Las estadísticas copy_count / copy_bytes acumulan las operaciones de fallback de copia y los bytes copiados, no todo el tráfico de recepción. Se requiere distinguir copia, entrega sin copia y falta de notificación en el diagnóstico.

## 5. Consultas de la UAPI

La operación existente IORING_REGISTER_QUERY se amplía; sin descriptor permite consultar metadatos de la interfaz.

| Query | Base | Destino |
|---|---|---|
| IO_URING_QUERY_OPCODES (=0) | Sí | Sí, con límites actualizados |
| IO_URING_QUERY_ZCRX (=1) | No | Metadatos de funciones, flags y operaciones ZCRX |
| IO_URING_QUERY_SCQ (=2) | No | Información de colas |
| IO_URING_QUERY_ZCRX_EVENT (=3) | No | Metadatos de eventos |

Los registros usan io_uring_query_hdr, con mecanismo de encadenamiento, tamaño y resultado por consulta. En la vía sin fd nr_args=0; se limitan tamaño y cantidad de consultas. Una consulta no soportada puede devolver EOPNOTSUPP en hdr.result aun con retorno exterior cero. Las constantes y tamaños publicados no prueban que el kernel configurado y su hardware soporten todas las operaciones; el fallback de registro ZCRX puede devolver EOPNOTSUPP.

## 6. Pruebas y alcance pendiente

Pruebas exigidas: layout de UAPI x86-64 y compat, consumidores compilados con cabeceras viejas; registro con y sin dispositivo y CAP_NET_ADMIN; tamaños PAGE_SIZE y superiores; devolución de buffers, CQE multishot, fallo de asignación, copia y estadísticas; exportación/importación y destrucción de referencias, alta de área y límites; consultas con tamaños variables y kernels sin soporte. Se consultaron las pruebas existentes C/Python de drivers/net/hw, no se ejecutaron. Este lote no certifica compatibilidad de cada driver ni latencia/rendimiento de cero copia.

## Fuentes primarias

- `include/uapi/linux/io_uring.h`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/io_uring.h) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/io_uring.h).
- `include/uapi/linux/io_uring/zcrx.h`: [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/io_uring/zcrx.h).
- `include/uapi/linux/io_uring/query.h`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/io_uring/query.h) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/io_uring/query.h).
- `io_uring/register.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/io_uring/register.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/io_uring/register.c).
- `io_uring/zcrx.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/io_uring/zcrx.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/io_uring/zcrx.c).
- `io_uring/net.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/io_uring/net.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/io_uring/net.c).
- `io_uring/query.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/io_uring/query.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/io_uring/query.c).
- `Documentation/networking/iou-zcrx.rst`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/Documentation/networking/iou-zcrx.rst) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/Documentation/networking/iou-zcrx.rst).
- `tools/testing/selftests/drivers/net/hw/iou-zcrx.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/tools/testing/selftests/drivers/net/hw/iou-zcrx.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/tools/testing/selftests/drivers/net/hw/iou-zcrx.c).
- `tools/testing/selftests/drivers/net/hw/iou-zcrx.py`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/tools/testing/selftests/drivers/net/hw/iou-zcrx.py) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/tools/testing/selftests/drivers/net/hw/iou-zcrx.py).

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->

# io_uring: cancelación, MSG_RING, IOPOLL y finalización

> [Índice semántico](README.md) · [Lote 004: formatos y operaciones](io-uring.md) · [Evidencia lote 011](lote-011.json)

**Corte:** vanilla 6.18.66 → 7.3.10, 23-12-2026. Cotejo estático de las dos revisiones fijadas; no prueba de ejecución. Los errores de operación se expresan como valores negativos de `cqe.res`; los de las syscalls de registro o mapeo se expresan como errno (la envoltura libc puede devolver -1).

## 1. Cancelación por código de operación

`IORING_OP_ASYNC_CANCEL` con IORING_ASYNC_CANCEL_OP usa sqe.len como selector opcode; IORING_ASYNC_CANCEL_ANY sigue siendo incompatible con ese selector.

- 6.18.66 leía len de 32 bits y lo asignaba directamente a cancel->opcode de 8 bits, sin validar ese campo contra IORING_OP_LAST.
- 7.3.10 conserva primero los 32 bits, exige op menor que IORING_OP_LAST y sólo después asigna. Un selector fuera del intervalo se rechaza con -EINVAL antes de intentar la cancelación en esa ruta. Puede cambiar la aceptación y la selección respecto del truncamiento previo; no se debe depender de él.

No confundir la cancelación vía SQE con IORING_REGISTER_SYNC_CANCEL y su estructura separada. No se afirma que toda cancelación se complete inmediatamente ni que siempre se encuentre una petición.

Cambios adicionales de sincronización (tctx_lock, protección de lista de timeout enlazado y rearmado de espera de DEFER_TASKRUN) son constatables; su efecto sobre latencia/progreso requiere pruebas concurrentes, sin garantía nueva de tiempo máximo.

## 2. MSG_RING y flags de CQE transmitidos

En IORING_MSG_RING_FLAGS_PASS, cuando se pasa IORING_CQE_F_32 y el anillo receptor no admite ni CQE32 ni CQE_MIXED, el nuevo `io_msg_ring_cqe_flags` devuelve -EINVAL. La base copiaba msg->cqe_flags sin ese filtro. Se aplica a los caminos de entrega directa y remota de datos MSG_RING. El receptor deshabilitado sigue dando EBADFD en la comprobación anterior. Se mantiene la necesidad de considerar espacio en CQ y el camino de entrega; no se deduce que retorno cero equivalga a consumo de mensaje por la tarea receptora.

La ruta de publicación remota deja de retornar EOWNERDEAD por una comprobación explícita de submitter_task nula en esa función y delega en el camino de task_work. El resultado efectivo durante salida de tareas se deja pendiente del cotejo de task_work; no se declara eliminación general de EOWNERDEAD.

## 3. URING_CMD en anillo IOPOLL

En 6.18.66, `io_uring_cmd` con IORING_SETUP_IOPOLL rechazaba con EOPNOTSUPP un archivo que implementaba uring_cmd pero no uring_cmd_iopoll. En 7.3.10, marca REQ_F_IOPOLL y pasa IO_URING_F_IOPOLL sólo si está configurado el anillo y el archivo implementa uring_cmd_iopoll. De lo contrario sigue la emisión normal de uring_cmd sin ese flag. Las comprobaciones previas y las decisiones del controlador permanecen: no se garantiza que una orden cualquiera sea aceptada.

Las operaciones ordinarias de lectura/escritura que pasan por la inicialización de kiocb IOPOLL siguen exigiendo IOCB_DIRECT y file->f_op->iopoll; si no, EOPNOTSUPP. No se generaliza la ampliación de URING_CMD a READ/WRITE. Los comandos realmente marcados IOPOLL no se agregan en el nuevo io_uring_cmd_mark_cancelable a la lista de comandos cancelables; eso no equivale a cambiar todos los contratos de cancelación de anillos IOPOLL. URING_CMD128 y selección de tamaño se tratan en [lote 004](io-uring.md).

## 4. Recolección IOPOLL y estado de finalizar

La recolección `io_do_iopoll` pasa de cortar un prefijo de peticiones completas a recorrer toda la lista, omitiendo las no terminadas y recogiendo las completas. Puede cambiar cuándo se publican las distintas CQE; no crea una promesa de orden global. En la recolección, los flags obtenidos al devolver buffers se combinan con los ya presentes (OR) en vez de sustituirlos, y el número de bytes entregado al consumo de buffer se acota a cero si el resultado es negativo (véase [recursos](io-uring-recursos.md)). No se transforma el código de error.

## 5. Identificación del anillo por descriptor

`io_uring_ctx_get_file` unifica la búsqueda en enter, register y clone_buffers. Casos cotejados: sin contexto de tarea o índice registrado fuera de rango EINVAL, slot vacío/descriptor inexistente EBADF, descriptor ordinario que no es io_uring EOPNOTSUPP; las comprobaciones previas de flags siguen siendo relevantes. La referencia de archivo de los slots registrados ya no se incrementa para register/clone; se conserva el uso de referencia para fd ordinario. Es refactor localizado del manejo de referencias, no una nueva autoridad de acceso ni equivalencia certificada en carreras de cierre.

## 6. Pruebas pendientes

Probar cancelación por selector inválido sin cancelar trabajo destinado a otra operación, selector válido y ANY; contrastar cancelación sincrónica separadamente. MSG_RING en anillos de CQE16, CQE32 y MIXED, receptores deshabilitados y rutas directas/remotas. URING_CMD en anillo IOPOLL con dispositivos de prueba que tengan o no callback de sondeo, I/O ordinaria directa/no directa; medir resultados y flags en terminaciones intercaladas, errores, timeout y cancelación. Comparar enter/register por fd ordinario e índice registrado. No ejecutadas.

## Continuación (lote 012)

[Task_work y vida del submitter](io-uring-task-work.md) amplía el cotejo del camino remoto de MSG_RING; permanecen pendientes los efectos de cierre. [Espera y CQE](io-uring-espera-tiempo.md) documenta el cambio adicional en el objetivo de espera IOPOLL y la reserva de espacio de CQE32.

## Fuentes fijadas

- `include/uapi/linux/io_uring.h`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/io_uring.h) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/io_uring.h).
- `io_uring/cancel.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/io_uring/cancel.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/io_uring/cancel.c).
- `io_uring/msg_ring.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/io_uring/msg_ring.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/io_uring/msg_ring.c).
- `io_uring/uring_cmd.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/io_uring/uring_cmd.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/io_uring/uring_cmd.c).
- `io_uring/rw.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/io_uring/rw.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/io_uring/rw.c).
- `io_uring/io_uring.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/io_uring/io_uring.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/io_uring/io_uring.c).
- `io_uring/register.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/io_uring/register.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/io_uring/register.c).
- `io_uring/rsrc.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/io_uring/rsrc.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/io_uring/rsrc.c).
- `include/linux/io_uring_types.h`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/io_uring_types.h) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/io_uring_types.h).

## Continuación: lote 014

[URING_CMD/NVMe](io-uring-cmd-nvme.md) contrasta el consumidor: administración no sondeada en IOPOLL, terminación directa sólo si batch y anillo propietario coinciden; otros casos conservan task_work. [ublk batch](ublk-batch.md) documenta entregas multishot y cancelación específica, no certificadas en ejecución.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->

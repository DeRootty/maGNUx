# URING_CMD y NVMe: tamaño, sondeo, terminación y diagnóstico

> [Índice semántico](README.md) · [Diferencial general](../README.md) · [Evidencia lote 014](lote-014.json)

**Corte: 2026-12-23.** Linux vanilla 6.18.66 → 7.3.10, commits fijados. Cotejo estático focalizado. Los retornos negativos de una operación URING_CMD se observan en cqe.res, no necesariamente en el retorno de io_uring_enter. No se han ejecutado pruebas ni se ha certificado compatibilidad, seguridad o rendimiento.

## L014-A — Dos niveles de protocolo

La SQE identifica el opcode de io_uring, el fd y cmd_op del consumidor; el mismo número parcial de cmd_op no identifica por sí mismo el contrato. Las estructuras UAPI de NVMe permanecen **idénticas por blob**. Se conservan NVME_URING_CMD_IO, IO_VEC, ADMIN y ADMIN_VEC (tipo 'N', ordinales 0x80 a 0x83, _IOWR con struct nvme_uring_cmd, 72 bytes deducidos del layout). No son nuevas syscalls ni invocaciones equivalentes a ioctl síncrono.

En ambos cortes `nvme_uring_cmd_checks()` exige IO_URING_F_SQE128 y IO_URING_F_CQE32; de faltar alguno, EOPNOTSUPP. 6.18.66 obtiene SQE128 de la configuración del anillo; 7.3.10 también de IORING_OP_URING_CMD128 en el anillo que admita ese formato, y copia 128 bytes de solicitud al diferirla. CQE32 o CQE_MIXED habilitan la salida ampliada; no confundir una SQE128 con una CQE32. La extensión del formato permite que SQE normales y ampliadas convivan bajo las reglas del [lote 004](io-uring.md). El nuevo helper tipado verifica el tamaño en compilación del kernel; no cambia el layout de nvme_uring_cmd.

El núcleo sigue comprobando existencia del callback y security_uring_cmd. La preparación mantiene rechazo de __pad1 no cero, flags ajenos a la máscara y FIXED + MULTISHOT; MULTISHOT debe corresponder a BUFFER_SELECT. El consumidor añade sus controles; no se puede asumir que admitir URING_CMD implica admitir comandos de otro fd.

## L014-B — NVMe: admisión IOPOLL

| Objeto | 6.18.66 con IOPOLL | 7.3.10 con IOPOLL |
|---|---|---|
| cdev de namespace, incluido head multipath donde existe | callback de sondeo; emisión IO/VEC con formato adecuado | conserva callback y usa marca de petición IOPOLL |
| cdev del controlador (ADMIN/ADMIN_VEC) | sin callback; núcleo rechaza EOPNOTSUPP | emisión ordinaria sin IO_URING_F_IOPOLL |
| otro consumidor URING_CMD sin callback de sondeo | rechazo del núcleo | emisión ordinaria; el consumidor puede rechazarla |

El cdev de controlador no adquiere callback de IOPOLL. Se elimina también el rechazo explícito IOPOLL de nvme_dev_uring_cmd; el cambio real es coexistencia de órdenes administrativas **no sondeadas** con un anillo IOPOLL, no soporte para sondear la cola admin. No se cambia la exigencia de SQE/CQE ampliadas ni se garantiza que un comando concreto esté autorizado.

La ruta nvme_uring_cmd_io mantiene flags del comando cero (EINVAL), validación de nsid (EINVAL) y nvme_cmd_allowed (EACCES). Los comandos de administración y de namespace se despachan por separado; clase de comando incorrecta devuelve ENOTTY. El control de comandos de fabricante, fabrics y particiones y de operaciones admin/namespace sigue pasando por la función de autorización. No presentar esta ampliación de admisión como bypass de CAP_SYS_ADMIN, control de modo de apertura ni LSM. No se ha revisado exhaustivamente la lista de efectos de cada controlador.

## L014-C — Finalización local y remota

En base, nvme_uring_cmd_end_io siempre delega la finalización con task_work lazy (incluido IOPOLL). En destino, la ruta de sondeo establece io_comp_batch.poll_ctx al contexto del anillo; si la petición es polled, hay batch y éste coincide con el contexto propietario, se desmapea el BIO y se llama a io_uring_cmd_done32 directamente. En otro caso conserva task_work, ahora usando token del executor e IO_URING_CMD_TASK_WORK_ISSUE_FLAGS. Esto distingue finalización local y remota al compartir cola del dispositivo; no acredita orden global de CQE ni latencia máxima.

En ambas versiones la CQE conserva resultado de 32 bits (status NVMe o error negativo del kernel, si cancelado EINTR) y resultado adicional de 64 bits convertido desde little endian. Un status positivo de NVMe no es un recuento de bytes transferidos. En 7.3.10 __io_uring_cmd_done elige marcado iopoll_completed por REQ_F_IOPOLL, no por el flag global del anillo: la administración no sondeada no debe esperar esa marca. Con CQE_MIXED usa IORING_CQE_F_32 para señalar el formato de la salida. Véanse [cancelación e IOPOLL](io-uring-cancelacion.md) y [espera](io-uring-espera-tiempo.md).

Una petición de passthrough asignada a namespace con head multipath incorpora REQ_NVME_MPATH. Sigue marcada REQ_FAILFAST_DRIVER por nvme_init_request; nvme_decide_disposition comprueba la condición de no reintento antes del failover. No se infiere que passthrough reintente automáticamente por otro camino. Se retiran avisos únicos de mapeo de búferes sin SGL en nvme_map_user_request; core añade un mensaje informativo al iniciar capacidades de controlador sin soporte SGL. El cambio de registro no elimina el control de metadatos: solicitar metadatos sin soporte de integridad del dispositivo continúa dando EINVAL en esa ruta.

## L014-D — Observabilidad NVMe fuera de URING_CMD

La fuente sysfs.c añade grupos `diag` en los arrays de atributos de namespace y controlador:

| Objeto | Nuevos atributos localizados |
|---|---|
| Namespace de ruta (no head multipath) | command_retries_count, command_error_count, multipath_failover_count cuando compilado multipath |
| Head multipath | io_requeue_no_usable_path_count, io_fail_no_available_path_count cuando compilado multipath |
| Controlador | command_error_count, reset_count, reconnect_count (este último sólo si ctrl->opts) |

Los contadores de error distinguen la cola de namespace de la admin: __nvme_end_req los incrementa cuando hay status y no RQF_QUIET, no cada evento de error de bloque ni cada ejecución fallida. En los atributos command_error_count de namespace y controlador, modo 0644, lectura decimal y store mediante kstrtoul base 0 (EINVAL si conversión falla); se permite fijar un valor, bajo permisos sysfs. El reconnect_count lee acc_reconnects + nr_reconnects; su store fija acc_reconnects, no necesariamente la suma visible. No confundir telemetría modificable con evidencia histórica inmutable. El mapa de rutas concretas depende del objeto creado; no se ha contrastado la documentación ABI específica de todos estos atributos.

## Pruebas pendientes

- Matriz SQE64/SQE128/MIXED y CQE16/32/MIXED, cdev controlador y namespace; verificar errores y CQE adicional en x86-64/compat.
- IOPOLL admin ordinario y namespace sondeado, dos anillos sobre la misma cola, cancelación, y status positivo NVMe.
- Multipath, ruta no disponible, política failfast; observar counters antes/después, errores con y sin RQF_QUIET, visibilidad head/ruta y permisos de escritura sysfs.
- Usar únicamente simulación o dispositivos descartables; no enviar comandos modificadores a SSD reales. No se han hecho estas pruebas.


## Fuentes primarias

- `include/uapi/linux/io_uring.h`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/io_uring.h) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/io_uring.h).
- `io_uring/uring_cmd.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/io_uring/uring_cmd.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/io_uring/uring_cmd.c).
- `include/linux/io_uring/cmd.h`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/io_uring/cmd.h) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/io_uring/cmd.h).
- `io_uring/opdef.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/io_uring/opdef.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/io_uring/opdef.c).
- `io_uring/rw.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/io_uring/rw.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/io_uring/rw.c).
- `include/linux/blk-mq.h`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/blk-mq.h) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/blk-mq.h).
- `block/blk-mq.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/block/blk-mq.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/block/blk-mq.c).
- `include/uapi/linux/nvme_ioctl.h`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/nvme_ioctl.h) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/nvme_ioctl.h).
- `drivers/nvme/host/ioctl.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/nvme/host/ioctl.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/nvme/host/ioctl.c).
- `drivers/nvme/host/core.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/nvme/host/core.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/nvme/host/core.c).
- `drivers/nvme/host/multipath.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/nvme/host/multipath.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/nvme/host/multipath.c).
- `drivers/nvme/host/nvme.h`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/nvme/host/nvme.h) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/nvme/host/nvme.h).
- `drivers/nvme/host/sysfs.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/nvme/host/sysfs.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/nvme/host/sysfs.c).
- `drivers/nvme/host/Kconfig`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/nvme/host/Kconfig) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/nvme/host/Kconfig).
- `include/linux/blk_types.h`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/blk_types.h) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/blk_types.h).

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->

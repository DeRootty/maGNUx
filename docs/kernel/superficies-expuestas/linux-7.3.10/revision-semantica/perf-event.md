# perf_event_open: callchains diferidas, atributos y metadatos

> [Índice de revisión](README.md) · [Diferencial general](../README.md) · [Evidencia lote 008](lote-008.json)

**Comparación:** Linux vanilla 6.18.66 → 7.3.10, commits `2c7bb1d0212c23234a9f85123eb7a36eecc76776` → `ea5adf2e9e933a41805de530979d773340ee0cc0`. Cotejo estático de contratos seleccionados; no prueba de ejecución, certificación de seguridad ni revisión exhaustiva de todas las arquitecturas. Las API internas se citan como evidencia y no se catalogan como API pública por sí solas.

## 1. Dos flags antes reservados

La estructura perf_event_attr conserva las versiones de tamaño declaradas en la cabecera; incorpora defer_callchain y defer_output en dos bits antes reservados (26 → 24 bits reservados). En la base, perf_copy_attr rechaza los bits reservados no cero con EINVAL. En destino reconoce los nuevos campos. No se cambia la firma de cinco argumentos ni se acredita compatibilidad del bitfield en todas las ABI. Se mantienen los requisitos de tamaño, seguridad, filtros y PMU.

- defer_callchain solicita captura aplazada de la cadena de espacio usuario. En la ruta de muestra se requieren cadena de usuario habilitada, tarea de usuario con mm, que no sea cross-task, CONFIG_UNWIND_USER y éxito de unwind_deferred_request. Si falla la solicitud, cookie 0 y se sigue la captura ordinaria posible. No es garantía de disponer de una cadena completa.
- defer_output solicita emitir el registro de cadena diferida en los eventos receptores. El callback itera eventos sideband; se comprueba defer_output antes de escribir. Son dos aspectos distintos del contrato, no sinónimos.
- La cadena inicial usa PERF_CONTEXT_USER_DEFERRED = (__u64)-640 seguido de un cookie cuando la captura se difiere. El consumidor debe correlacionar el registro posterior por cookie, no asumir que todos los frames vienen dentro de la misma muestra. No asumir correspondencia uno-a-uno ni disponibilidad de todos los registros si hay pérdidas, salida de tarea o restricciones.

## 2. Nuevo registro de ring buffer

PERF_RECORD_CALLCHAIN_DEFERRED = 22 (PERF_RECORD_MISC_USER).

| Dato | Formato |
|---|---|
| header | struct perf_event_header (type, misc, size) |
| cookie | u64 |
| nr | u64 |
| ips | nr entradas u64 |
| sample_id | trailer condicionado por sample_id_all / formato configurado |

La salida limita nr para no rebasar el tamaño de registro de u16 descontando cabecera y trailer. Si perf_output_begin falla no se escribe este registro. Requiere que el consumidor trate corrección de límites, pérdidas y recuento como evidencia separada; no confundir con [ring buffer BPF sobrescribible](bpf-mapas.md). El contenido de la cadena de usuario se obtiene antes de retornar a espacio usuario, no necesariamente en el instante de la muestra original.

## 3. PERF_SAMPLE_DATA_SRC

En union perf_mem_data_src se incorporan cinco bits mem_region a partir del bit 46, reduciendo los reservados de 18 a 13. El tipo sigue siendo u64. Se asigna a nivel numérico L0 el código 0x7 antes libre, y se añaden regiones NA, reservada, caché compartida/no compartida local y de otros agentes, IO, MMIO y MEM0..MEM7. Son códigos UAPI de salida, no un compromiso de que cada PMU reporte una región. La decodificación debe preservar valor desconocido o no disponible. Falta mapa de productores por PMU, hardware y arquitectura; no se atribuye soporte a la máquina Lenovo del autor.

## 4. Información de descriptor

Nueva show_fdinfo de perf_fops: al leer /proc/PID/fdinfo/FD para un fd perf, sujeto a las autorizaciones de procfs, aparecen perf_event_attr.type (original), pmu_type si existe PMU, y perf_event_attr.config/config1/config2/config3/config4 en hexadecimal. El acceso a atributos pasa por bloqueo del contexto y de hijos. No se trata de nuevas operaciones ioctl ni de permisos de lectura generales.

## 5. Ejecución, autorización y continuidad

perf_event_open sigue llamando a security_perf_event_open y conserva perf_allow_kernel para determinadas combinaciones de observación de kernel. La autoridad depende de CAP_PERFMON, perf_event_paranoid, política LSM, objetivo, controles de CPU y configuración. No se afirma que toda la ruta de autorización sea idéntica (véase [ptrace](ptrace.md)). En el cambio de publicación del evento, la lista del propietario se enlaza antes de soltar exec_update_lock; finalidad observada: corregir la carrera con perf_event_remove_on_exec. Es modificación de sincronización del ciclo de vida, con efecto potencial en remove_on_exec; prueba de concurrencia pendiente. Cambios de planificación y contabilidad de eventos para PMU invitada mediada quedan como candidatos pendientes de cotejo por hardware y tiempo habilitado/ejecutado.

## Pruebas pendientes

Intentar flags nuevos contra ambos kernels y revisar errores/configuración; colectar muestras diferidas con cookie y límites de registro, comparar con captura normal, distinguir ausencia de callback y pérdida de registros. Comprobar fdinfo con permisos diferentes, decodificar data_src en PMU que lo produzca. Contrastar exec concurrente y remove_on_exec. No se ha ejecutado perf ni validado un consumidor específico.

## Fuentes primarias fijadas

- [include/uapi/linux/perf_event.h (6.18.66)](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/perf_event.h) · [include/uapi/linux/perf_event.h (7.3.10)](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/perf_event.h)
- [kernel/events/core.c (6.18.66)](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/kernel/events/core.c) · [kernel/events/core.c (7.3.10)](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/kernel/events/core.c)
- [kernel/events/callchain.c (6.18.66)](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/kernel/events/callchain.c) · [kernel/events/callchain.c (7.3.10)](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/kernel/events/callchain.c)
- [kernel/unwind/deferred.c (6.18.66)](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/kernel/unwind/deferred.c) · [kernel/unwind/deferred.c (7.3.10)](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/kernel/unwind/deferred.c)
- [fs/proc/fd.c (6.18.66)](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/fs/proc/fd.c) · [fs/proc/fd.c (7.3.10)](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/proc/fd.c)

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->

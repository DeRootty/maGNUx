# io_uring: espera, relojes y espacio de finalización

> [Índice semántico](README.md) · [Lote 004](io-uring.md) · [Lote 011: cancelación y finalización](io-uring-cancelacion.md) · [Evidencia lote 012](lote-012.json)

**Corte:** Linux vanilla 6.18.66 → 7.3.10, 23-12-2026. Revisión estática focalizada de implementación y UAPI, no ejecución. Para operaciones SQE, los errores se expresan como resultados negativos de CQE donde corresponda; para las syscalls, como errno.

## 1. Espera ordinaria de CQE: plazo absoluto y namespace

En el destino, el cuerpo de io_cqring_wait se traslada desde io_uring.c a wait.c. No es una syscall nueva. Se distinguen dos mecanismos: la espera de CQE desde io_uring_enter y la SQE de timeout, que a su vez genera un resultado.

| Contrato | 6.18.66 | 7.3.10 |
|---|---|---|
| io_uring_enter, GETEVENTS, timespec relativa | Suma al instante inicial del reloj del anillo. | Conserva esa suma. |
| GETEVENTS, IORING_ENTER_ABS_TIMER y tiempo explícito | Convierte timespec a ktime y la usa directamente. | Antes de esperar, convierte el tiempo de namespace a tiempo de host mediante timens_ktime_to_host(ctx->clockid, ...). |
| IORING_REGISTER_CLOCK | Acepta CLOCK_MONOTONIC y CLOCK_BOOTTIME, reserva cero. | Misma función y selección de relojes en el camino cotejado. |
| IORING_OP_TIMEOUT / LINK_TIMEOUT, ABS | Usa ktime derivado de timespec sin conversión explícita del namespace. | io_parse_user_time convierte el tiempo absoluto según reloj elegido en los flags. |
| Actualización absoluta por TIMEOUT_REMOVE | Reinicia con tiempo absoluto obtenido del argumento. | Convierte el tiempo absoluto al encontrar el objeto y emplea el reloj de dicho timeout, no un reloj nuevo de la actualización. |

La función timens_ktime_to_host en include/linux/time_namespace.h consulta el namespace de tiempo de **current**; en el inicial retorna el valor sin modificación. El helper en kernel/time/namespace.c resta el desplazamiento del namespace para MONOTONIC o BOOTTIME (también BOOTTIME_ALARM en el helper general, no como nuevo flag de io_uring). Para REALTIME retorna el tiempo original. Un plazo absoluto anterior al desplazamiento se representa como ya vencido; el helper también satura el caso de desbordamiento especificado en el código. Con CONFIG_TIME_NS desactivado se conserva el valor. No atribuir el desplazamiento al creador del anillo sin verificar el contexto de la tarea en cada fase; preparación y actualización pueden ejecutarse en puntos distintos.

**Efecto observable:** con un namespace de tiempo no inicial, un mismo plazo absoluto expresado en su reloj puede corresponder a distinto instante efectivo frente a la base. No se altera por eso el número de syscall, ni todos los relojes, ni se promete precisión temporal exacta. La comparación de plazos relativos y de namespaces iniciales queda como control.

## 2. Interacción con flags y errores de temporizadores

El lote 004 documentó el nuevo IORING_TIMEOUT_IMMEDIATE_ARG: valor de nanosegundos en addr (TIMEOUT/LINK_TIMEOUT) o addr2 (actualización). Se confirma que el destino guarda ktime_t, rechaza valor inmediato convertido a ktime negativo (EINVAL), conserva lectura de timespec cuando no está el flag (EFAULT para copia fallida y EINVAL para componentes negativos). No se traslada ese flag a io_uring_enter: las estructuras getevents_arg/reg_wait siguen sus propias reglas.

En las dos revisiones, la preparación de TIMEOUT_REMOVE admite el selector de actualización de timeout enlazado, pero la emisión decide si cancela o actualiza comprobando concretamente IORING_TIMEOUT_UPDATE. Por tanto, en la implementación cotejada no basta deducir de IORING_LINK_TIMEOUT_UPDATE por sí solo que se tomará la rama de actualización: ésta exige además UPDATE. **Discrepancia de lectura preexistente**, no novedad de 7.3.10. Cotejar combinaciones con cabecera de liburing y pruebas de ambos kernels; no inferir resultados para otras versiones.

La retirada sin actualización no admite flags; en ambas versiones la actualización busca user_data, puede retornar ENOENT si no hay objeto y EALREADY si el temporizador no se puede cancelar en esa fase. La ruta de timeout normal multishot conserva la incompatibilidad con tiempo absoluto; la corrección de las carreras entre el timeout enlazado y su petición cambia el punto de retirada del enlace, bajo timeout_lock, y evita repetir la retirada cuando la expiración lo reclamó. No se establece un orden determinista entre expiración y terminación concurrentes.

## 3. Espera y retorno

El cotejo de io_get_ext_arg conserva tamaños, lectura de sigmask, min_wait_usec, opción IORING_REG_WAIT_TS y el offset de espera registrada. En wait.c, la ruta ordinaria GETEVENTS conserva el límite de min_events a capacidad CQ, validación de titular DEFER_TASKRUN (EEXIST), ejecución de task_work, tratamiento de señales y overflow, restauración de sigmask y retorno 0 si al salir hay entradas disponibles. IORING_ENTER_NO_IOWAIT conserva la decisión de marcar el estado de espera de E/S cuando hay peticiones. El código de espera mínima rearma el contador para una sola notificación al pasar a espera normal, consultando ahora la cola local nueva (véase [task_work](io-uring-task-work.md)). El temporizador de espera sigue devolviendo ETIME si vence y no queda resultado que convierta la salida en éxito. No equiparar ETIME de enter a la CQE de una operación TIMEOUT. Si enter también envió peticiones, el contador de envío puede prevalecer sobre el error de espera; leer CQ y resultado por separado.

En la ruta **IOPOLL** (sin SQPOLL), io_iopoll_check pasa de contar eventos producidos por el bucle de sondeo a contrastar el total pendiente de la CQ después de cada iteración. Antes, tras ejecutar trabajo local, una modificación de cached_cq_tail provocaba salida del bucle incluso con lista de IOPOLL no vacía; ahora sólo la lista vacía provoca esa salida en ese punto. Se conservan salida previa si ya hay CQE, señales, presión de planificación y lista vacía; min_complete no es garantía de recibir exactamente esa cantidad. La diferencia se conecta con el [IOPOLL por petición del lote 011](io-uring-cancelacion.md).

## 4. CQE32 fijo frente a CQE_MIXED

En io_cqe_cache_refill:

- 6.18.66 intenta insertar una CQE de relleno F_SKIP cuando solicita una entrada de 32 B y sólo queda un slot lógico antes de envolver, incluso antes de distinguir el modo fijo de 32 B. Además exige len >= cqe32 + 1 antes de multiplicar índices y longitud en modo CQE32.
- 7.3.10 inserta este relleno sólo en modo CQE_MIXED (donde una CQE larga ocupa dos slots de base). En CQE32 fijo basta un slot lógico libre antes de la conversión a unidades de 16 B; no hace falta el relleno de una CQE mixta. Es una corrección de reserva/publicación que puede cambiar la aparición de relleno, el espacio utilizable y el desbordamiento en ese borde.
- La ocupación para calcular espacio libre pasa a io_cqring_queued: diferencia con signo, limitada entre cero y capacidad. No usar la nueva defensa como contrato para escribir contadores fuera del protocolo del anillo, ni inferir una facultad de sobrescribir CQE.

Se conserva el propósito de no publicar por delante de CQE pendientes en overflow para no violar el orden de cadenas o de finalizaciones múltiples. Para pérdida de CQE se conserva la distinción entre overflow pendiente, contador cq_overflow y EBADR en la espera ordinaria. La ruta BPF se trata aparte: [bucle BPF](io-uring-bucle-bpf.md).

## 5. Pruebas pendientes

Comparar MONOTONIC/BOOTTIME y REALTIME donde admisible, tiempos absolutos/relativos y namespace inicial/no inicial, TIMEOUT/LINK_TIMEOUT, UPDATE, actualización enlazada y señales. Medir con tolerancias configuradas, no asumir latencia exacta. Probar CQE16, CQE32 fijo y MIXED, último slot, cola llena y desbordamiento, flags de relleno y orden de consumo. Probar IOPOLL con terminaciones ordinarias y sondeadas en el mismo anillo, min_complete y salida anticipada. Ninguna prueba ejecutada.

## Fuentes fijadas

- `include/uapi/linux/io_uring.h`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/io_uring.h) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/io_uring.h).
- `io_uring/io_uring.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/io_uring/io_uring.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/io_uring/io_uring.c).
- `io_uring/wait.c`: ausente en base · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/io_uring/wait.c).
- `io_uring/wait.h`: ausente en base · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/io_uring/wait.h).
- `io_uring/register.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/io_uring/register.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/io_uring/register.c).
- `io_uring/timeout.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/io_uring/timeout.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/io_uring/timeout.c).
- `io_uring/loop.c`: ausente en base · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/io_uring/loop.c).
- `include/linux/time_namespace.h`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/time_namespace.h) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/time_namespace.h).
- `kernel/time/namespace.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/kernel/time/namespace.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/kernel/time/namespace.c).

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->

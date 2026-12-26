# io_uring: task_work, despertar y ciclo de vida

> [Índice semántico](README.md) · [Lote 004](io-uring.md) · [Lote 011: cancelación y finalización](io-uring-cancelacion.md) · [Evidencia lote 012](lote-012.json)

**Corte:** Linux vanilla 6.18.66 → 7.3.10, 23-12-2026. Revisión estática focalizada de implementación y UAPI, no ejecución. Para operaciones SQE, los errores se expresan como resultados negativos de CQE donde corresponda; para las syscalls, como errno.

## 1. Nueva organización de colas

En 6.18.66, task_work ordinario y trabajo local de DEFER_TASKRUN utilizan listas llist, extraídas por lotes e invertidas para recuperar orden de cola; el trabajo no consumido se conserva por separado para continuar. SQPOLL usa su propia retry_list. En 7.3.10, las dos colas pasan a mpscq, FIFO de varios productores y un consumidor; el cursor de consumo está separado. Los elementos excedentes quedan en la cola y se retoman después. El código reside principalmente en tw.c/tw.h y mpscq.h, archivos nuevos.

No es una nueva interfaz FIFO expuesta ni implica que las SQE completen necesariamente en orden de envío. La base ya invertía cada lote para recuperar orden; el destino evita esa inversión y cambia límites de procesamiento/planificación. Un productor puede haber publicado el nuevo extremo sin enlazarlo todavía; el consumidor distingue pop nulo de cola vacía y cede CPU en las rutas cotejadas. Es un cambio de implementación relevante para progreso y orden temporal, no prueba de ausencia de carreras ni medición de rendimiento.

## 2. Notificación de trabajo local y espera

| Aspecto | 6.18.66 | 7.3.10 |
|---|---|---|
| DEFER_TASKRUN: armar espera | Establece cq_wait_nr y estado de tarea. | io_cq_wait_arm hace visible estado de espera antes de publicar cq_wait_nr y comprueba la cola con barrera. |
| Despertar diferido | Recuento acumulado de elementos, transportado en nr_tw; wake forzado representado por gran valor. | Contador regresivo de espera: adiciones lazy lo reducen; al llegar a cero despiertan; adición forzada reclama despertar por intercambio con -1. |
| Cola local pasa de vacía a ocupada | Señaliza SQ_TASKRUN (si se solicitó), eventfd/poll en su caso. | Se conserva intención de señalizar esa transición, a través del retorno de mpscq_push y los flags internos nuevos. |
| Reanudación al cumplir espera mínima | Comprueba work_llist. | Comprueba io_local_work_pending, con nueva cola unificada. |

La sincronización cambia cuándo y cuántas veces se intentan despertar las tareas; una notificación no representa necesariamente una CQE producida ni número exacto de resultados. La adición lazy sigue desactivada para las peticiones enlazadas; IORING_SQ_TASKRUN significa trabajo pendiente, no CQE lista. En el código de ejecución local se conserva EEXIST para el titular no autorizado; el caso ordinario se diferencia de SQPOLL.

**Corrección editorial verificada:** la cabecera UAPI corregía una frase contradictoria sobre IORING_SETUP_TASKRUN_FLAG: la base decía que no era compatible con COOP_TASKRUN; el destino dice que requiere COOP_TASKRUN o DEFER_TASKRUN. La comprobación de setup exigía uno de esos flags en ambas revisiones, y SQPOLL sigue siendo incompatible con esos modos. Aquí sí es corrección del comentario para concordar con implementación, no relajación del contrato.

## 3. Salida de tareas, anillos y fallback

- Antes, si task_work_add fallaba, se extraía trabajo de la tarea y se repartía entre listas de fallback de los anillos, atendidas mediante trabajo diferido. Ahora, el fallback ordinario se publica por contexto de tarea, mantiene una referencia a la tarea y drena su cola con tctx_task_work_run en modo de terminación cuando procede.
- Al retirar anillos DEFER_TASKRUN, io_cancel_local_task_work drena el trabajo local bajo uring_lock con cancel=true, en vez de trasladarlo a fallback por anillo. io_should_terminate_tw conserva las situaciones de salida de tarea, hilo de kernel y referencias de anillo muriendo. No fijar un errno universal de cancelación: depende de callback y estado de la petición.
- tctx instala nodos con nuevo tctx_lock; la creación de contexto que falla al asociar o configurar límites limpia el contexto nuevo e io-wq antes de retornar. La liberación separa contexto de trabajo y restricciones de tarea ([lote 004](io-uring-restricciones.md)). La implementación retiene la tarea submitter_task mediante referencia desde creación/habilitación hasta liberación del anillo en ambos cortes.

**Ampliación de evidencia de MSG_RING (lote 011):** el camino remoto utiliza io_req_task_work_add_remote para DEFER_TASKRUN y termina en la nueva cola local; no aparece aquí una restitución explícita de EOWNERDEAD por submitter nulo como la retirada en msg_ring.c. La referencia de submitter y la comprobación previa del anillo deshabilitado explican el nuevo contexto de vida del objeto, pero no acreditan que todos los mensajes se entreguen durante el cierre ni que EOWNERDEAD desaparezca de otras rutas. El cierre y los resultados pendientes deben verificarse con una prueba de concurrencia.

## 4. SQPOLL e io-wq

- SQPOLL conserva el límite de trabajo por pasada, pero lo pendiente queda en mpscq y no en un retry_list externo. Añade puntos de quiescencia RCU en el hilo y cobertura remota KCOV en SQPOLL e io-wq; la instrumentación es condicional, no nueva funcionalidad de las SQE.
- Creación de workers: el límite WORKER_INIT_LIMIT=3 se aplicaba tanto a EAGAIN como a errores de reinicio ERESTARTSYS/ERESTARTNOINTR/ERESTARTNOHAND. Ahora EAGAIN conserva el límite y los errores reiniciables no se limitan por ese contador, mientras no haya señal fatal. Cambia la política de recuperación interna de creación de worker; no exponer ERESTART* como errno de aplicación ni prometer éxito o tiempo acotado.
- Durante cierre de io-wq, se pasa de wait_for_completion sin ese diagnóstico a esperas por intervalos de la mitad de hung_task_timeout_secs (o MAX_SCHEDULE_TIMEOUT si resulta cero), con aviso y estado de los workers si se supera IO_URING_EXIT_WAIT_MAX (5 min) en una comprobación de expiración. No constituye timeout de cierre ni fuerza la terminación. Depende de configuración, privilegios de acceso al log y estado de ejecución.
- IORING_REGISTER_EVENTFD y EVENTFD_ASYNC conservan en eventfd.c el flujo de registro, señalización y liberación salvo cambios de asignación y flag interno HAS_EVFD. El uso del trabajo local y su despertar sí cambia en otro archivo; no se certifica equivalencia global de recuentos en carreras.

## 5. Pruebas pendientes

Medir notificación TASKRUN/eventfd/poll con COOP_TASKRUN y DEFER_TASKRUN, varios productores y titular único, espera mínima y señales. Casos de cierre de tarea, anillo compartido, cancelación, MSG_RING remoto y creación de workers bajo presión controlada. Verificar que todas las peticiones válidas terminen o se cancelen según su contrato, sin deducir orden global ni cotas de latencia. Ninguna prueba ejecutada.

## Fuentes fijadas

- `include/uapi/linux/io_uring.h`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/io_uring.h) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/io_uring.h).
- `include/linux/io_uring_types.h`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/io_uring_types.h) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/io_uring_types.h).
- `io_uring/io_uring.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/io_uring/io_uring.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/io_uring/io_uring.c).
- `io_uring/io_uring.h`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/io_uring/io_uring.h) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/io_uring/io_uring.h).
- `io_uring/tw.c`: ausente en base · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/io_uring/tw.c).
- `io_uring/tw.h`: ausente en base · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/io_uring/tw.h).
- `io_uring/wait.c`: ausente en base · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/io_uring/wait.c).
- `io_uring/wait.h`: ausente en base · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/io_uring/wait.h).
- `io_uring/mpscq.h`: ausente en base · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/io_uring/mpscq.h).
- `io_uring/sqpoll.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/io_uring/sqpoll.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/io_uring/sqpoll.c).
- `io_uring/io-wq.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/io_uring/io-wq.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/io_uring/io-wq.c).
- `io_uring/tctx.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/io_uring/tctx.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/io_uring/tctx.c).
- `io_uring/eventfd.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/io_uring/eventfd.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/io_uring/eventfd.c).
- `io_uring/cancel.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/io_uring/cancel.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/io_uring/cancel.c).
- `io_uring/register.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/io_uring/register.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/io_uring/register.c).
- `io_uring/msg_ring.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/io_uring/msg_ring.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/io_uring/msg_ring.c).

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->

# io_uring: poll, NAPI, futex y waitid

> [Índice semántico](README.md) · [Lote 004](io-uring.md) · [Lote 011: cancelación y finalización](io-uring-cancelacion.md) · [Evidencia lote 012](lote-012.json)

**Corte:** Linux vanilla 6.18.66 → 7.3.10, 23-12-2026. Revisión estática focalizada de implementación y UAPI, no ejecución. Para operaciones SQE, los errores se expresan como resultados negativos de CQE donde corresponda; para las syscalls, como errno.

## 1. POLL_ADD/POLL_REMOVE y sondeo del descriptor io_uring

Conviene separar las peticiones de poll sobre otro archivo (POLL_ADD/POLL_REMOVE) del uso del propio descriptor de io_uring con poll/epoll, y de IOPOLL/SQPOLL.

En las rutas de poll.c comparadas no aparece una nueva modalidad UAPI de POLL_ADD/POLL_REMOVE. La retirada de entradas de espera se unifica en io_poll_remove_waitq, que elimina el nodo y publica poll->head nulo con semántica release, incluidas retirada normal, POLLFREE y retirada anticipada de EPOLLONESHOT. En 6.18.66, POLLFREE ya utilizaba esa publicación, pero las otras rutas asignaban directamente. Al reconsultar vfs_poll utiliza una copia coherente local de apoll_events. Son cambios de sincronización/vida de la espera, con posible impacto en fiabilidad de cancelación o notificación bajo concurrencia. No se afirma que agreguen eventos ni alteren las máscaras UAPI.

Para poll sobre el descriptor del anillo, en io_uring_poll se registra primero el waiter mediante poll_wait y después se intenta activar la cola de poll perezosa. En la base ocurría en orden inverso. En ambos cortes el callback de activación despierta a los waiters; la habilitación de un anillo SINGLE_ISSUER deshabilitado puede intentar activación si existe waiter. Se conserva la condición de EPOLLOUT/EPOLLWRNORM cuando SQ no está llena y de EPOLLIN/EPOLLRDNORM cuando hay CQE o trabajo local/overflow pendiente. EPOLLIN no garantiza que ya haya CQE en memoria de usuario: puede indicar que se necesita entrar al kernel para procesar trabajo. La corrección de orden de activación tiene implicaciones de concurrencia, no una nueva máscara.

## 2. IORING_REGISTER_NAPI / IORING_UNREGISTER_NAPI

La estructura io_uring_napi y los modos DYNAMIC, STATIC, INACTIVE no son nuevas incorporaciones de este corte. Cambia el ciclo de vida de los identificadores NAPI utilizados para busy poll:

| Fase | 6.18.66 | 7.3.10 |
|---|---|---|
| Registro/reconfiguración | Libera lista, publica modo, ajusta duración/preferencia. | Publica INACTIVE, libera lista, ajusta duración/preferencia y finalmente publica el nuevo modo. |
| Alta de identificador nuevo | Validación de ID y duplicados. | Además comprueba bajo napi_lock que sigue activo el modo solicitado; EINVAL si cambió antes de insertar. El camino rápido para ID ya existente aún puede retornar EEXIST y actualizar su expiración. |
| Selección del algoritmo de sondeo | STATIC si coincide; demás valores caen en ruta dinámica. | STATIC o DYNAMIC expresos; otro modo retorna sin sondear identificadores. |
| Desregistro | Resetea duración, preferencia y modo; no vacía explícitamente lista en esa función. | Publica INACTIVE primero, resetea configuración y libera lista/tabla de ID mediante io_napi_free. |

Se conserva el máximo de 10000 microsegundos configurado para busy_poll_to; eso no es garantía de latencia ni de que el tiempo solicitado se use íntegro. Registro rechaza IOPOLL con EINVAL; sin CONFIG_NET_RX_BUSY_POLL los stubs retornan EOPNOTSUPP. Antes de operar, registro copia al usuario el estado previo; EFAULT en esa copia impide continuar, y posteriormente una operación inválida puede fallar aunque ya se copiara dicho estado. El desregistro puede devolver la duración/preferencia previas si se proporciona puntero. No se afirma que regrese un inventario de IDs. El cambio limita el uso de IDs en transición y retira estado al desregistrar; falta medir actividad concurrente de red y consumo.

## 3. IORING_OP_FUTEX_WAITV

Se mantiene la validación del vector: sqe.addr y sqe.len, longitud entre 1 y FUTEX_WAITV_MAX, ausencia de flags/máscara adicionales de la SQE y comprobación de los elementos por futex_parse_waitv. La implementación almacena la propiedad de finalización en un objeto junto al vector en 7.3.10, en vez de dentro del comando. También se asigna esta memoria con GFP_KERNEL_ACCOUNT donde antes el vector se asignaba con GFP_KERNEL. Puede cambiar la presión de contabilidad de memoria, sin fijar una cuota nueva en la UAPI.

Cambio observable potencial de selección del índice cuando existen más de un despertar o una cancelación en carrera: antes, si otro camino había reclamado la finalización, io_futex_wakev_fn retornaba sin marcar esa entrada como despertada. Ahora marca la entrada mediante __futex_wake_mark incluso cuando no obtiene la propiedad; no agenda una segunda finalización por esa rama. El helper de futex del kernel retira el nodo; futex_unqueue_multiple retorna el último índice que encuentra retirado por despertar de acuerdo con su recorrido, y io_futexv_complete lo comunica si procede. La implementación puede informar un índice distinto si varios elementos han despertado antes de la recolección. No se afirma un orden temporal del despertar ni un índice fijo en carreras; se preserva el contrato de un resultado de espera, no uno por elemento.

IORING_OP_FUTEX_WAKE conserva FLAGS_STRICT: solicitar despertar cero no debe despertar uno implícitamente. El nuevo parámetro interno NULL de futex_wake no equivale por sí mismo a otro argumento de SQE. El cotejo de todas las nuevas capacidades de la syscall futex y sus dependencias queda separado. CONFIG_FUTEX sigue condicionando las tres operaciones de io_uring.

## 4. IORING_OP_WAITID: control sin delta de archivo

io_uring/waitid.c tiene el mismo blob en ambas revisiones; poll.h también es idéntico. No se asigna a WAITID ninguna novedad de esos archivos. La semántica de waitid depende además del subsistema de procesos y de la terminación/recolección, así como del trabajo diferido/cancelación; los lotes de procesos y este lote ya identifican cambios indirectos. No se extrapola identidad del blob a identidad completa de la operación. La [ficha de procesos](procesos.md) conserva el cotejo de autoreap y las reglas de creación.

## 5. Pruebas pendientes

Poll de anillo antes y después de ENABLE_RINGS, eventos listos y trabajo pendiente sin CQE, POLL_ADD/MULTISHOT/REMOVE y cierre concurrente. NAPI en modos estático/dinámico, cambio y desregistro, estado devuelto y errores con configuración sin soporte. WAITV con un elemento, varios y despertar/cancelación concurrentes, comprobar un resultado, índice y progreso; WAKE con recuento 0; WAITID con estados de hijos y cancelación. No ejecutadas.

## Fuentes fijadas

- `include/uapi/linux/io_uring.h`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/io_uring.h) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/io_uring.h).
- `io_uring/io_uring.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/io_uring/io_uring.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/io_uring/io_uring.c).
- `io_uring/register.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/io_uring/register.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/io_uring/register.c).
- `io_uring/poll.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/io_uring/poll.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/io_uring/poll.c).
- `io_uring/poll.h`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/io_uring/poll.h) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/io_uring/poll.h).
- `io_uring/napi.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/io_uring/napi.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/io_uring/napi.c).
- `io_uring/napi.h`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/io_uring/napi.h) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/io_uring/napi.h).
- `io_uring/futex.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/io_uring/futex.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/io_uring/futex.c).
- `io_uring/waitid.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/io_uring/waitid.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/io_uring/waitid.c).
- `io_uring/opdef.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/io_uring/opdef.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/io_uring/opdef.c).
- `kernel/futex/waitwake.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/kernel/futex/waitwake.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/kernel/futex/waitwake.c).
- `include/linux/futex.h`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/futex.h) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/futex.h).

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->

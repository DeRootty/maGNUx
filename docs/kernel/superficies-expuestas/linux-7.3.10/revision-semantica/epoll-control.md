# epoll: creación, control y referencias

> [Índice semántico](README.md) · [Evidencia lote 016](lote-016.json) · [Espera y entrega](epoll-espera.md)

## L016-D — Identidad, creación y operaciones visibles

Las filas de epoll_create, epoll_create1, epoll_ctl, epoll_wait, epoll_pwait y epoll_pwait2 no cambian en las tablas x86 cotejadas. En x86-64 son respectivamente 213, 291, 233, 232, 281 y 441 (entradas common, también x32 con su bit ABI); i386: 254, 329, 255, 256, 319 y 441. No hay syscall nueva de epoll en este lote. `include/uapi/linux/eventpoll.h` conserva su blob; los eventos x86-64 usan el layout empaquetado de 12 bytes. No se certifica layout binario de todas las arquitecturas.

Creación conserva admisión y secuencia reserva del descriptor, archivo anónimo y publicación; en destino se encapsulan mediante FD_PREPARE/fd_publish. `epoll_ctl` conserva la copia del evento para ADD/MOD antes de resolver los descriptores. El nuevo helper `do_epoll_ctl_file` no es una nueva entrada ABI. El registro identifica el par (archivo abierto, número de descriptor), no exclusivamente el entero: duplicación y reutilización de fd requieren tratamiento separado.

## L016-E — Validación y anidamiento

Se mantienen las ramas estudiadas de EBADF para fd inválido, EPERM para archivo no sondeable, EINVAL por epoll no válido, autorreferencia u opciones exclusivas inválidas, EEXIST para ADD registrado y ENOENT para MOD/DEL ausente. EPOLLERR/EPOLLHUP se integran en la máscara de registro; EPOLLWAKEUP se limpia si no está habilitado/permitido (CONFIG_PM_SLEEP y CAP_BLOCK_SUSPEND), sin convertir ese caso en una denegación general.

El control de bucles y profundidad conserva EP_MAX_NESTS=4 como cota interna, las ramas ELOOP y EINVAL por exceso de caminos inversos. Los límites internos de caminos por índice se mantienen en {1000, 500, 100, 50, 10}, con índice 0 exento: no interpretarlos como límite total de descriptores. La lista y contadores temporales pasan a un contexto de llamada `ep_ctl_ctx`, con epnested_mutex todavía presente. El recorrido ahora toma referencia al archivo hoja mediante file_ref_get y omite hojas en destrucción; el vaciado libera esas referencias por fput.

## L016-F — Cierre concurrente y liberación

`ep_remove` deja de depender del marcador dying del epitem y utiliza `epi_fget`: si no obtiene referencia deja la retirada a la ruta de liberación del archivo. `ep_clear_and_put` conserva dos pasadas (desregistrar esperas y retirar elementos). La definición de file_ref.h es idéntica. La explicación del protocolo acquire/release de POLLFREE se amplía; no inferir por ello una nueva ABI ni una nueva operación de sincronización allí donde el código no cambia.

El cambio es real en el mecanismo de vida de objetos y en el recorrido del grafo. No se puede afirmar que cambie una secuencia concreta de eventos, que toda carrera anterior se elimine o que se garantice progreso sin ensayos.

**Ensayos pendientes:** ADD/MOD/DEL con duplicados y reutilización de fd; cierre simultáneo de epolld y observado; inserciones concurrentes en epoll anidado (ciclos y excesos de caminos); EPOLLEXCLUSIVE y EPOLLWAKEUP según capacidades/configuración. Capturar retornos, continuidad de los registros y eventos entregados, no solo el errno.

## Fuentes fijadas

| Ruta | Base | Destino |
|---|---|---|
| `arch/x86/entry/syscalls/syscall_32.tbl` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/arch/x86/entry/syscalls/syscall_32.tbl) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/arch/x86/entry/syscalls/syscall_32.tbl) |
| `arch/x86/entry/syscalls/syscall_64.tbl` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/arch/x86/entry/syscalls/syscall_64.tbl) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/arch/x86/entry/syscalls/syscall_64.tbl) |
| `fs/eventpoll.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/fs/eventpoll.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/eventpoll.c) |
| `fs/file.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/fs/file.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/file.c) |
| `fs/file_table.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/fs/file_table.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/file_table.c) |
| `include/linux/eventpoll.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/eventpoll.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/eventpoll.h) |
| `include/linux/file.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/file.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/file.h) |
| `include/linux/file_ref.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/file_ref.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/file_ref.h) |
| `include/uapi/linux/eventpoll.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/eventpoll.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/eventpoll.h) |

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->

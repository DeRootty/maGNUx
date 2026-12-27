# Dependencias de epoll: poll, select e io_uring

> [Índice semántico](README.md) · [Evidencia lote 016](lote-016.json) · [Descriptores de notificación](notificacion-descriptores.md)

## L016-J — Cambio de validación select nativo

En `fs/select.c`, kern_select comprueba ahora explícitamente si tv_sec o tv_usec son negativos antes de la normalización del timeval. En 6.18.66 un par (-1, 1000000) podía normalizarse a (0, 0), alcanzando la ruta de consulta inmediata con los demás argumentos válidos; en 7.3.10 la nueva guarda lo rechaza con EINVAL. Es un cambio localizado confirmado de dominio de entrada, no una conjetura de rendimiento. La ruta do_compat_select no contiene esa misma nueva guarda: no extender el hallazgo a todos los wrappers de 32 bits (distinguir i386 nativo de compat sobre 64 bits), ni a pselect, epoll_pwait2 o ppoll, que usan otros caminos y formatos.

## L016-K — Esperas y cancelación io_uring

En fs/select.c se cotejan los cambios de acceso/copia a usuario y helpers de asignación de poll. La lógica de restart_block conserva el plazo absoluto en la ruta examinada; no se certifica equivalencia de reinicio con señales bajo todas las interfaces. En `io_uring/poll.c`, io_poll_remove_waitq publica head=NULL con smp_store_release en la retirada; ya existía una publicación release en POLLFREE y se usa un helper común. La comprobación de cabeza de espera conserva la adquisición; se toma una muestra de máscara de eventos en la reevaluación. Son cambios de sincronización interna pertinentes a los efectos observables, pero no prueban una cardinalidad o un orden determinado de CQE.

Se conserva el antecedente de pseudo-edge-trigger de pipe revisado en [lote 013](io-uring-epoll-pipe-xattr.md) y el de NAPI/poll en [lote 012](io-uring-poll-futex.md). No se vuelven a contar como altas ABI.

**Ensayos pendientes:** matriz nativo/compat, timeouts válidos e inválidos y señal/reinicio; pipe/eventfd/epoll con consumidores simultáneos io_uring, cancelación, POLLFREE y cierre. Verificar retornos y secuencias de eventos contra el perfil real.

## Fuentes fijadas

| Ruta | Base | Destino |
|---|---|---|
| `fs/pipe.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/fs/pipe.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/pipe.c) |
| `fs/select.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/fs/select.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/select.c) |
| `include/linux/poll.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/poll.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/poll.h) |
| `include/linux/restart_block.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/restart_block.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/restart_block.h) |
| `include/uapi/linux/io_uring.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/io_uring.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/io_uring.h) |
| `io_uring/epoll.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/io_uring/epoll.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/io_uring/epoll.c) |
| `io_uring/poll.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/io_uring/poll.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/io_uring/poll.c) |

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->

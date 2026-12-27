# epoll: espera, entrega y observabilidad

> [Índice semántico](README.md) · [Evidencia lote 016](lote-016.json) · [Control y referencias](epoll-control.md)

## L016-G — Plazo y espera

`ep_poll` desplaza el cálculo de slack (select_estimate_accuracy) al punto previo a dormir: se recalcula por iteración en lugar de quedar fijado al inicio del recorrido. La estimación depende del tiempo restante y de timer_slack; no establece una garantía temporal de entrega. Se preserva el uso del plazo absoluto, la consulta no bloqueante con timeout=0 y la espera indefinida con timeout negativo en la interfaz de milisegundos. Para epoll_pwait2, puntero de timeout nulo significa espera indefinida; el valor se valida/convierte por poll_select_set_timeout. Se mantienen los caminos de máscara de señales temporal, restauración y EINTR. No equiparar estas interfaces al select() nativo en la validación timeval (véase [poll y select](notificacion-poll.md)).

## L016-H — Copia de eventos

El helper `epoll_put_uevent` cambia a una región de acceso de usuario acotada con escrituras de campos; no cambia el layout UAPI. La copia de un par eventos/datos no es una transacción atómica: puede fallar después de escribir un campo. Se conserva el tratamiento de error de `ep_send_events`: EFAULT si no se entregó ningún evento, retorno positivo si se entregaron eventos anteriores; no deducir de un retorno positivo que todo el buffer quedó escrito. No se postula equivalencia de detalles temporales del despertar ni del calendario de entrega.

## L016-I — Observabilidad externa

La salida procfs fdinfo de epoll cambia el formato de ino de %lx a %llx, acompañando el cambio de inode.i_ino de unsigned long a u64. También se localiza el ajuste de formato en fdinfo de inotify/fanotify; no significa una longitud fija de texto ni que todas las instancias reciban números mayores de inode. Es relevante especialmente donde unsigned long es de 32 bits. El contrato de representación no debe reducirse a la syscall que creó el descriptor. El helper interno empleado por KCMP_EPOLL_TFD se reubica; el cuerpo cotejado no fundamenta una nueva operación kcmp.

**Ensayos pendientes:** expiración con y sin eventos, señales y máscaras, repetición de despertares y timer_slack, buffers con fallo parcial y recuento frente a memoria visible, parseo fdinfo en 32/64 bits. No se han medido latencias.

## Fuentes fijadas

| Ruta | Base | Destino |
|---|---|---|
| `fs/eventpoll.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/fs/eventpoll.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/eventpoll.c) |
| `fs/notify/fdinfo.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/fs/notify/fdinfo.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/notify/fdinfo.c) |
| `fs/select.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/fs/select.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/select.c) |
| `include/linux/eventpoll.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/eventpoll.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/eventpoll.h) |
| `include/linux/fs.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/fs.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/fs.h) |
| `include/linux/uaccess.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/uaccess.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/uaccess.h) |

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->

# io_uring: SEND, RECV, SEND_ZC y RECVMSG

> [Índice semántico](README.md) · [Lote 004: formatos y operaciones](io-uring.md) · [Evidencia lote 011](lote-011.json)

**Corte:** vanilla 6.18.66 → 7.3.10, 23-12-2026. Cotejo estático de las dos revisiones fijadas; no prueba de ejecución. Los errores de operación se expresan como valores negativos de `cqe.res`; los de las syscalls de registro o mapeo se expresan como errno (la envoltura libc puede devolver -1).

## 1. Ampliación de buffers registrados en operaciones existentes

El flag UAPI IORING_RECVSEND_FIXED_BUF existía. No hay que confundirlo con IOSQE_FIXED_FILE (descriptor en tabla de archivos), ni con IOSQE_BUFFER_SELECT (selección de un buffer proporcionado).

| SQE y combinación | 6.18.66 | 7.3.10 |
|---|---|---|
| IORING_OP_SEND + FIXED_BUF | Rechazo EINVAL en flags admitidos. | Admite buf_index, addr y len de bytes con importación ITER_SOURCE. |
| IORING_OP_RECV + FIXED_BUF | Rechazo EINVAL. | Admite buf_index, addr y len de bytes con importación ITER_DEST. |
| SEND con FIXED_BUF + BUFFER_SELECT/BUNDLE/SEND_VECTORIZED | No. | EINVAL. |
| RECV con FIXED_BUF + BUFFER_SELECT/BUNDLE/MULTISHOT | No. | EINVAL. |
| SENDMSG y RECVMSG (sin ZC) + FIXED_BUF | No. | EINVAL explícito; la ampliación es para las operaciones sencillas. |
| SEND_ZC con FIXED_BUF + SEND_VECTORIZED | EINVAL en io_send_setup. | Admite vector; addr referencia iovecs, len es número de segmentos, buf_index referencia el buffer registrado. |
| SENDMSG_ZC con FIXED_BUF | Ya admite iovecs registrados. | Se mantiene; se comparte la importación de recursos con SEND_ZC. |

El nuevo soporte usa io_import_reg_buf o io_import_reg_vec; un índice o subrango inválido sigue sujeto a comprobaciones de recursos/dirección/longitud. No convierte cualquier puntero a un buffer válido. En SEND_ZC/SENDMSG_ZC las referencias de buffer se vinculan a la notificación; el resultado del envío no es por sí solo evidencia de que se pueda reutilizar la memoria. Requiere socket y soporte de zero-copy en el camino correspondiente; la copia como alternativa se puede informar por el mecanismo de reporte ya existente.

## 2. Identidad de finalización zero-copy

SEND_ZC y SENDMSG_ZC comparten la función de preparación `io_send_zc_prep`:

| Campo | 6.18.66 | 7.3.10 |
|---|---|---|
| SQE.addr3 no cero | EINVAL | user_data de la notificación |
| SQE.addr3 cero | Identidad de SQE.user_data | Identidad de SQE.user_data (fallback) |
| Notificación | IORING_CQE_F_NOTIF | IORING_CQE_F_NOTIF |
| CQE principal que anuncia notificación pendiente | IORING_CQE_F_MORE | IORING_CQE_F_MORE |

La identidad de la CQE principal sigue siendo user_data de la solicitud. El campo reservado __pad2[0] sigue obligado a cero; IOSQE_CQE_SKIP_SUCCESS sigue rechazado por la preparación ZC. La notificación se diferencia por flags, no sólo por el valor de user_data; el usuario puede escoger una identidad diferente y el valor cero en addr3 no expresa una identidad independiente cero cuando la principal no lo es. Si la preparación o emisión falla, observar flags de la CQE y la política de limpieza antes de inferir que se producirá una notificación; no se promete éxito o dos CQE para toda SQE errónea. En ninguna versión la notificación prueba recepción remota de los datos.

## 3. Reintentos y precedencia de errores

- En RECVMSG, la ruta no bloqueante restaura msg_control_user y msg_controllen guardados cuando EAGAIN fuerza reintento; antes no los restauraba expresamente. No significa revertir bytes ya escritos por el protocolo en espacio de usuario. Ante recepción parcial que se reintenta, pone uaddr a NULL para no volver a copiar la dirección de origen; conserva el tratamiento existente de MSG_WAITALL con mensajes de control. Cambia el comportamiento de salida/efectos en los reintentos, condicionado por protocolo.
- En RECV y RECV_ZC, sock_from_file y ENOTSOCK preceden al POLL_FIRST interno que retorna EAGAIN, cuando llega a esas funciones. Antes se comprobaba POLL_FIRST primero. En SENDMSG_ZC la comprobación de socket y capacidad ZC precede ahora a importar buffers fijos; antes la importación precedía a esas comprobaciones. Es diferencia de precedencia local, no una tabla universal de errores finales.
- En el camino de SENDMSG/RECVMSG con selección que lee un único iovec, se sustituye la copia directa por iovec_from_user con el modo compat del anillo. Pendiente cotejar todas sus validaciones y precedencias; no se atribuye en este lote un cambio concreto de errno al helper externo.
- En el armado de fragmentos de socket de SEND_ZC con buffer registrado, la estimación truesize usa el desplazamiento dentro de la página y no todo el desplazamiento respecto al folio. Corrección de contabilidad de memoria de socket para folios fusionados, potencialmente visible en presión de memoria/backpressure. No se afirma una mejora porcentual de rendimiento ni se iguala truesize con los bytes enviados.

## 4. Pruebas pendientes

Con sockets compatibles y un buffer de cada tipo, comparar recepción/envío, subrango e índice inválido; combinar flags incompatibles sin efectos de red. Para ZC, cotejar vector, dos identidades y F_MORE/F_NOTIF, reutilización de buffers y fallback de copia. Comprobar socket no válido, ausencia de soporte y POLL_FIRST. RECVMSG con MSG_WAITALL, cmsg, dirección de origen, reintento no bloqueante y recepción parcial; repetir con ABI compat. ZCRX es otra interfaz y se trata en [lote 004](io-uring-zcrx.md). No ejecutadas.

## Fuentes fijadas

- `include/uapi/linux/io_uring.h`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/io_uring.h) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/io_uring.h).
- `io_uring/net.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/io_uring/net.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/io_uring/net.c).
- `io_uring/rsrc.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/io_uring/rsrc.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/io_uring/rsrc.c).
- `io_uring/opdef.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/io_uring/opdef.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/io_uring/opdef.c).
- `io_uring/kbuf.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/io_uring/kbuf.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/io_uring/kbuf.c).

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->

# io_uring: recursos registrados y buffers proporcionados

> [Índice semántico](README.md) · [Lote 004: formatos y operaciones](io-uring.md) · [Evidencia lote 011](lote-011.json)

**Corte:** vanilla 6.18.66 → 7.3.10, 23-12-2026. Cotejo estático de las dos revisiones fijadas; no prueba de ejecución. Los errores de operación se expresan como valores negativos de `cqe.res`; los de las syscalls de registro o mapeo se expresan como errno (la envoltura libc puede devolver -1).

## 1. Registro y actualización de buffers

Los registros `IORING_REGISTER_BUFFERS`, `IORING_REGISTER_BUFFERS2` y `IORING_REGISTER_BUFFERS_UPDATE` llegan a las rutas de recursos de `rsrc.c`. Distínganse los buffers fijados de largo plazo de las listas proporcionadas por SQE y de los anillos de buffers proporcionados.

| Condición de validación del buffer no vacío | 6.18.66 | 7.3.10 |
|---|---|---|
| Longitud cero con base no nula | EFAULT | EFAULT |
| Longitud superior a 1 GiB | EFAULT | El límite de esta comprobación aumenta |
| Longitud/dirección superior a ULONG_MAX | La comprobación específica no existía | EFAULT |
| Longitud superior a 1 TiB y representable en unsigned long | EFAULT | EINVAL |
| Desbordamiento de base más longitud alineada | EOVERFLOW | EOVERFLOW |

La rama base nula y longitud cero se mantiene como entrada vacía, sin instalar un nuevo recurso; base nula y longitud no nula falla con EFAULT. Se deben observar las validaciones anteriores de la operación concreta (por ejemplo, etiquetas de entradas vacías).

**Cambio semántico:** la longitud almacenada de `io_mapped_ubuf` pasa de unsigned int a size_t; no se cambia a size_t el campo UAPI SQE.len. El nuevo umbral de 1 TiB no equivale a una capacidad efectiva o garantizada: `io_pin_pages` limita el número de punteros a páginas a INT_MAX / sizeof(struct page *) (antes INT_MAX), además de comprobar aritmética, memoria, acceso, fijación completa y contabilidad. Por ejemplo, con punteros de 8 B y páginas de 4096 B, un rango alineado de exactamente 1 TiB requeriría 268435456 punteros, frente al límite de 268435455; la fijación devolvería EOVERFLOW si llega hasta esa comprobación. En sistemas de 32 bits no se puede asumir el umbral de 64 bits. No confundir la capacidad del recurso, el tamaño de una transferencia individual y la memoria realmente disponible.

## 2. Páginas compuestas y contabilidad

- En 6.18.66 `headpage_already_acct` busca la cabeza de una página compuesta entre las páginas del registro y los recursos anteriores; guarda el cargo en la estructura del buffer.
- En 7.3.10 `hpage_acct_ref/unref` mantiene referencias en una tabla por anillo. La primera referencia contabiliza el tamaño íntegro de la página compuesta, la retirada de su última referencia computa su descarga; las páginas ordinarias se cuentan individualmente. Se deshacen referencias al fallar el registro. Esta modificación puede afectar a qué registros caben bajo RLIMIT_MEMLOCK cuando se crean, sustituyen y retiran buffers que comparten páginas compuestas.
- El nuevo código no fusiona bvecs de folios cuyo desplazamiento excedería los 32 bits de bv_len/bv_offset (folio de 4 GiB o mayor con uint de 32 bits); conserva entradas por página. No se convierte la API interna bvec en interfaz pública.
- En ambas revisiones, la instalación del anillo omite ctx->user cuando el creador posee CAP_IPC_LOCK en el namespace de usuario inicial y conserva ctx->mm_account. El camino antiguo de buffers podía actualizar pinned_vm a través de io_account_mem incluso con user nulo; en el nuevo io_buffer_account_pin e io_buffer_unaccount_pages retornan anticipadamente si no existe ctx->user. Diferencia estática de contabilidad de buffers, no una nueva exención general ni un cambio de valor de RLIMIT_MEMLOCK. Contrastar VmPin en el mm correspondiente y no confundirlo con el límite de usuario.
- `IORING_REGISTER_CLONE_BUFFERS` conserva la exigencia de compartir ctx->user y ctx->mm_account (EINVAL), la regla de reemplazo y el control del submitter de otro anillo (EEXIST). Los buffers clonados comparten la fijación; se añaden referencias de páginas compuestas en el destino sin volver a cargar la misma memoria. Como el cálculo de descarga precede a la reducción de refs del buffer y la descarga se aplica cuando se libera el buffer, queda pendiente comprobar el balance global para distintos órdenes de clonación, sustitución y retirada; no se certifica una fuga ni una equivalencia completa.

## 3. Buffers proporcionados

| Contrato | Diferencia observada |
|---|---|
| `IORING_OP_PROVIDE_BUFFERS` clásico | Límite del grupo en io_add_buffers: USHRT_MAX (65535) → MAX_BIDS_PER_BGID (65536); EOVERFLOW cuando el grupo está lleno y no se añadió ninguna entrada. El retorno sigue siendo 0 si se añadió al menos una; no demuestra que se añadiera todo el lote. El identificador bid sigue siendo u16. Límite de cantidad no garantiza identificadores únicos. |
| Selección sencilla en buffer ring | Antes se asignaba el puntero al seleccionar; ahora se verifica access_ok antes de marcar y comprometer el buffer. Una dirección/rango no admitidos producen selección nula; consumidores como RECV/RECVMSG que comprueban sel.addr devuelven -ENOBUFS. |
| Selección de varios buffers | io_ring_buffers_peek devuelve EFAULT en un rango no admisible por access_ok; acota max_len a MAX_RW_COUNT (antes usaba INT_MAX en el caso sin máximo). El número de segmentos sigue sujeto a las restricciones de la operación. |
| Finalización de lectura/escritura | En io_req_rw_complete y en la recolección IOPOLL, la cantidad comunicada a io_put_kbuf ya no es un resultado negativo: se limita inferiormente a cero. No se cambia por ello el error de CQE a éxito. |

`access_ok` sólo verifica admisibilidad del rango de direcciones; no certifica que las páginas se puedan acceder ni sustituye comprobaciones de copia, permisos o validez del buffer. El error puede cambiar con la ruta de selección, la operación y la fase, no se afirma un errno único para todo buffer inválido.

## 4. Pruebas pendientes

Registrar y actualizar buffers válidos y entradas vacías; observar rechazo de longitudes y desbordamientos sin exigir una reserva de 1 TiB. Contrastar límites en 64/32 bits, tamaños de página, hugetlb, RLIMIT_MEMLOCK, CAP_IPC_LOCK y VmPin; clonar y retirar en ambos órdenes con iguales contadores. Probar grupos clásicos de 65535/65536 entradas y retorno parcial, anillos incrementales, selección sencilla/múltiple y errores de E/S conservando el estado de consumo. No ejecutadas.

Véase también [mapeos y redimensionado](io-uring-memoria-colas.md) y [operaciones de socket](io-uring-operaciones-red.md).

## Fuentes fijadas

- `include/uapi/linux/io_uring.h`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/io_uring.h) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/io_uring.h).
- `io_uring/rsrc.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/io_uring/rsrc.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/io_uring/rsrc.c).
- `io_uring/rsrc.h`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/io_uring/rsrc.h) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/io_uring/rsrc.h).
- `io_uring/memmap.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/io_uring/memmap.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/io_uring/memmap.c).
- `io_uring/kbuf.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/io_uring/kbuf.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/io_uring/kbuf.c).
- `io_uring/kbuf.h`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/io_uring/kbuf.h) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/io_uring/kbuf.h).
- `io_uring/rw.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/io_uring/rw.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/io_uring/rw.c).
- `io_uring/net.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/io_uring/net.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/io_uring/net.c).
- `io_uring/io_uring.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/io_uring/io_uring.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/io_uring/io_uring.c).

## Continuación: lote 013

[Instalación, actualización y cierre de archivos fijos](io-uring-archivos-fijos.md): nuevo EBADF para FMODE_PATH al instalar directamente. [Lectura vectorial y buffers seleccionados](io-uring-es-archivo.md): nueva validación de longitud del iovec en preparación; tratamiento del resultado al devolver buffers. No equivale a cambios de valor de opcode.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->

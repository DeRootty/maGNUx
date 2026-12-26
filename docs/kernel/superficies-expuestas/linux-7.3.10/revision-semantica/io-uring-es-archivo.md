# io_uring: lectura vectorial, escritura, truncado y consejo

> [Índice de revisión](README.md) · [Diferencial general](../README.md) · [Lote 004: io_uring](io-uring.md) · [Evidencia lote 013](lote-013.json)

**Corte: 2026-12-23.** Linux vanilla 6.18.66 → 7.3.10; análisis estático focalizado. Los retornos negativos de las operaciones se expresan como resultados CQE, no como errno de la propia llamada io_uring_enter. Las rutas de código y pruebas abajo delimitan el alcance; no hay ejecución ni certificación de compatibilidad.

## L013-G — iovec con buffer seleccionado

`io_prep_rwv()` mantiene la condición REQ_F_BUFFER_SELECT y requiere un único iovec. Antes `io_iov_buffer_select_prep()` copiaba una estructura (nativa o compat) y asignaba directamente iov_len a rw->len. Ahora usa `iovec_from_user(uiov, 1, 1, &fast_iov, io_is_compat(ctx))`; sus rutinas `copy_iovec_from_user()` y `copy_compat_iovec_from_user()` leen la longitud como ssize_t/compat_ssize_t y rechazan una longitud con signo negativo con EINVAL. El vector inválido/inaccesible devuelve EFAULT según la copia.

Es un **nuevo control temprano**, antes de seleccionar el buffer. En 6.18.66 no había ese control en este punto y no se presume éxito posterior: el tamaño se asignaba al campo rw->len y el flujo ulterior podía limitarlo o fallar. En nativo de 64 bits probar bit 63 de iov_len; en compat probar bit 31. No confundir con la longitud efectiva de transferencia ni con la validación del vector ordinario sin selección. No se afirma que toda escritura vectorial admita selección; comprobar tabla de opcodes. READV es el caso de prueba principal.

## L013-H — Finalización de lectura/escritura

En la ruta asíncrona nueva, `io_complete_rw()` fija el resultado y `io_req_rw_complete()` notifica y devuelve buffer. Desaparece el ramal IOCB_DIO_CALLER_COMP/dio_complete que podía diferir el cálculo final al task_work; cambia el lugar de completado interno, no se declara que el orden visible de todos los side effects sea fijo. La devolución de buffer asíncrona y la IOPOLL llevan `max(req->cqe.res, 0)` al helper y no un resultado negativo. El efecto exacto sobre consumo/reutilización de buffer depende del tipo y de la ruta detectada; contrastar con [lote 011](io-uring-recursos.md) y [IOPOLL](io-uring-cancelacion.md), que ya documentan otros cambios de gestión/completado. No inferir una transformación de error negativo a éxito en la CQE.

## L013-I — FTRUNCATE: cambio de convención interna, no liberalización

La SQE mantiene longitud en off, validación de campos no utilizados y ejecución asíncrona. `do_ftruncate(file,len,1)` tenía tercer argumento small: O_LARGEFILE lo desactivaba. Ahora `do_ftruncate(file,len,0)` tiene argumento flags y FTRUNCATE_LFS es habilitación positiva. En ambos casos la operación del anillo rechaza longitud mayor que MAX_NON_LFS (2^31−1) si el archivo no lleva O_LARGEFILE. Persisten comprobación de archivo regular/escribible y restricción append, controles security_file_truncate y fsnotify_truncate_perm. El cambio aparente 1→0 por sí solo **no** constituye cambio de rango; no confundir con ftruncate64 como syscall. Comprobar tamaños borde, archivos sparse, fd ordinario/fijo y proceso compat.

## L013-J — FADVISE: un helper no modificado puede cambiar de contrato

`io_uring/advise.c` tiene blob idéntico. FADVISE obtiene offset de off y longitud de addr o, cuando es cero, de len; ejecuta vfs_fadvise. En 7.3.10 `generic_fadvise()` añade offset < 0 a la condición EINVAL (antes comprobaba mapping y len < 0, además de ESPIPE para pipe). Un offset negativo pasa a ser rechazado en ese punto, incluso con advice válido y fd válido que use generic_fadvise. No afirmar éxito universal anterior; un callback propio file_operations.fadvise puede imponer otras reglas. La operación DONTNEED cambia a filemap_flush_range; no se ha medido escritura o latencia.

`io_uring/splice.c` y `io_uring/sync.c` conservan exactamente sus blobs; las rutas SPLICE, TEE, FSYNC, SYNC_FILE_RANGE y FALLOCATE de ese último archivo conservan sus adaptadores. Esto no demuestra identidad en fs/splice.c, fs/sync.c, fs/open.c ni en los FS. MADVISE usa do_madvise en ambos cortes; mm/madvise.c cambia representación VMA y tratamiento de folios/entrada de swap. Se mantiene pendiente un cotejo separado por consejo y tipo de mapeo, sin declarar equivalencia global ni extrapolar a process_madvise.

## Matriz pendiente de pruebas

| Operación | Variable aislada | Evidencia esperada |
|---|---|---|
| READV + BUFFER_SELECT | longitud válida, signo alto, puntero inaccesible, compat | CQE, consumo de slot de buffer |
| DIO y buffer seleccionado | éxito, error, parcial, IOPOLL | CQE, flags, estado posterior del grupo |
| FTRUNCATE | límite MAX_NON_LFS, O_LARGEFILE, archivo writable | retorno y tamaño real |
| FADVISE | offset -1/0, longitud y advice válidos | error temprano para offset negativo en implementación genérica |
| MADVISE | mapping privado/compartido, THP, swap, advice | retorno, estado de mapping y efectos |
| SPLICE/TEE/FSYNC/FALLOCATE | archivo, pipe, FS y modo | validar dependencias VFS por operación |


## Fuentes primarias

- `io_uring/rw.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/io_uring/rw.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/io_uring/rw.c).
- `io_uring/splice.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/io_uring/splice.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/io_uring/splice.c).
- `io_uring/sync.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/io_uring/sync.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/io_uring/sync.c).
- `io_uring/advise.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/io_uring/advise.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/io_uring/advise.c).
- `io_uring/truncate.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/io_uring/truncate.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/io_uring/truncate.c).
- `lib/iov_iter.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/lib/iov_iter.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/lib/iov_iter.c).
- `fs/open.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/fs/open.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/open.c).
- `fs/internal.h`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/fs/internal.h) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/internal.h).
- `mm/fadvise.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/mm/fadvise.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/mm/fadvise.c).
- `mm/madvise.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/mm/madvise.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/mm/madvise.c).
- `fs/sync.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/fs/sync.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/sync.c).
- `fs/splice.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/fs/splice.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/splice.c).
- `include/linux/fs.h`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/fs.h) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/fs.h).
- `include/uapi/linux/io_uring.h`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/io_uring.h) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/io_uring.h).

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->

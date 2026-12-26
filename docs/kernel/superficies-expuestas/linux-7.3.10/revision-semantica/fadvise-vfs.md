# FADVISE: dominio de offsets, writeback y vía VFS

> [Índice semántico](README.md) · [Evidencia lote 015](lote-015.json) · [Lote 013, io_uring E/S](io-uring-es-archivo.md)

**Corte:** 26-12-2026. Revisión estática focalizada de fadvise64 / fadvise64_64 y el adaptador IORING_OP_FADVISE. La cabecera linux/fadvise.h conserva el blob y los valores del consejo. No se deduce igualdad de comportamiento por el nombre ni por el valor de las constantes.

## L015-I — Nuevo rechazo genérico de offset negativo

generic_fadvise() sigue rechazando FIFO con ESPIPE antes de consultar mapping. En base rechazaba mapping ausente y longitud negativa; destino agrega offset negativo a EINVAL. En ambas revisiones la resolución de fd inválido ocurre antes vía ksys_fadvise64_64(), y vfs_fadvise() dirige la petición al callback file_operations.fadvise si existe; solo en su ausencia usa generic_fadvise() directamente. No generalizar a todos los FS ni afirmar que cualquier consejo con offset negativo tuvo éxito en base. Como caso local concreto, NORMAL sobre archivo no FIFO, mapping válido y ruta genérica, longitud válida y offset -1, pasaba ese control y no empleaba el offset para ajustar readahead; en destino se rechaza antes del switch. Un FS con callback propio debe cotejarse separadamente.

El adaptador del anillo es idéntico por blob: lee off, longitud de addr o len si es cero, y fadvise_advice; pasa esos valores a vfs_fadvise() y publica resultado de signo en CQE.res. En un sistema x86 normal, un offset con la representación de -1 pasado a loff_t alcanza el mismo rechazo genérico. No confundir retorno del kernel/CQE con posix_fadvise() en libc, que tiene su propia convención de códigos de error positivos; la implementación de libc no ha sido cotejada aquí. Tampoco se confunde una longitud size_t de fadvise64 con la firma loff_t de fadvise64_64; comprobar x86-64/i386 y wrapper compat.

## L015-J — DONTNEED y writeback no integral

El cambio de __filemap_fdatawrite_range(mapping, offset, endbyte, WB_SYNC_NONE) a filemap_flush_range() es una equivalencia localizada de la política de escritura: el nuevo wrapper en mm/filemap.c invoca filemap_writeback() con WB_SYNC_NONE, nr_to_write NULL (LONG_MAX), rango inclusivo y los mismos controles mapping_can_writeback/tag dirty, attach, do_writepages y detach. No exige WB_SYNC_ALL. Ambos ignoran en generic_fadvise() el retorno de ese intento; no prometen persistencia ni éxito de cada escritura. Se conservan el redondeo de los extremos de invalidación (páginas completas y excepción final de archivo), drenajes LRU y reintento si fallan descartes. WILLNEED incluye los extremos parciales para readahead; len cero conserva el significado de hasta el máximo rango calculado. Los avisos NORMAL/RANDOM/SEQUENTIAL/NOREUSE y las rutas DAX/noop conservan sus ramales en el código examinado, con el nuevo filtro de offset antes de estos últimos.

## Matriz de verificación pendiente

| Caso | Evidencia |
|---|---|
| fd válido genérico, advice NORMAL, offset -1 / 0 | diferencia de retorno EINVAL frente a ruta anterior; f_mode/readahead |
| fd inválido, FIFO y callback específico | precedencia real EBADF/ESPIPE/EINVAL; no extrapolar rutas |
| fadvise64/compat y CQE con off extremo | retorno directo/convertido, ancho y extensión del argumento |
| DONTNEED con páginas dirty, extremos parciales y EOF | cache, E/S y errores posteriores; comparar por FS; sin garantía de durabilidad |
| WILLNEED y DONTNEED en DAX/noop | retorno y efectos, rechazo temprano de offset |

No se han ejecutado ensayos ni se certifica el callback de cada FS.

## Fuentes primarias

- include/uapi/linux/fadvise.h: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/fadvise.h) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/fadvise.h).
- io_uring/advise.c: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/io_uring/advise.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/io_uring/advise.c).
- mm/fadvise.c: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/mm/fadvise.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/mm/fadvise.c).
- mm/filemap.c: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/mm/filemap.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/mm/filemap.c).

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->

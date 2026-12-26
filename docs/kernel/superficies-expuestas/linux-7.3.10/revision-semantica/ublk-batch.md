# ublk: protocolo por lotes y entregas multishot

> [Índice semántico](README.md) · [Diferencial general](../README.md) · [Evidencia lote 014](lote-014.json)

**Corte: 2026-12-23.** Linux vanilla 6.18.66 → 7.3.10, commits fijados. Cotejo estático focalizado. Los retornos negativos de una operación URING_CMD se observan en cqe.res, no necesariamente en el retorno de io_uring_enter. No se han ejecutado pruebas ni se ha certificado compatibilidad, seguridad o rendimiento.

## L014-I — Nuevo dominio de E/S por cola

En 6.18.66 el servidor usa FETCH_REQ, COMMIT_AND_FETCH_REQ y opcionalmente NEED_GET_DATA por tag. 7.3.10 permite negociar UBLK_F_BATCH_IO y selecciona otro file_operations para /dev/ublkcN: el nuevo despachador admite los tres comandos de lote, REGISTER_IO_BUF y UNREGISTER_IO_BUF; no admite los selectores tradicionales FETCH_REQ, COMMIT_AND_FETCH_REQ, NEED_GET_DATA (EOPNOTSUPP para selector no soportado por ese camino, tras eventuales validaciones). Se mantiene el cdev tradicional cuando no se negocia. PER_IO_DAEMON y NEED_GET_DATA son retirados de flags negociados para batch; se distingue el modelo de control de dispositivo (común).

| Selector (cmd_op) | Código parcial | Carga en SQE |
|---|---:|---|
| UBLK_U_IO_PREP_IO_CMDS | 0x25 | struct ublk_batch_io |
| UBLK_U_IO_COMMIT_IO_CMDS | 0x26 | struct ublk_batch_io |
| UBLK_U_IO_FETCH_IO_CMDS | 0x27 | struct ublk_batch_io |

Todos son _IOWR('u', ordinal, struct ublk_batch_io), de 16 bytes (qid, flags, nr_elem, elem_bytes, reserved y reserved2); se usa el código completo, no el ordinal aislado. El nuevo helper io_uring_sqe_cmd tipado acredita cabida en carga de 16 bytes de SQE64. No requieren por sí mismos SQE128 como los comandos de control. La preparación lee q_id, flags, nr_elem y elem_bytes; los reservados no se validan en ese punto, deben inicializarse a cero. No confundir la carga de la SQE con el buffer de elementos apuntado por sqe.addr o el grupo de buffers de salida.

## L014-J — PREP y COMMIT: granularidad diferente

La cabecera de elemento tiene 8 bytes: u16 tag, u16 buf_index y s32 result. Se añaden opcionales de 8 bytes, primero buf_addr con HAS_BUF_ADDR (bit 1) y después zone_lba con HAS_ZONE_LBA (bit 0). AUTO_BUF_REG_FALLBACK (bit 2) es incompatible con HAS_BUF_ADDR. elem_bytes debe ser exactamente 8, 16 o 24 según flags; q_id y cada tag deben estar en rango (EINVAL); nr_elem mayor que queue_depth da E2BIG en PREP/COMMIT. HAS_ZONE_LBA exige dispositivo zonificado, HAS_BUF_ADDR exige copia mapeada y FALLBACK exige AUTO_BUF_REG. No utilizar buf_index si no corresponde a auto-registro.

PREP lee la totalidad del vector de entrada a memoria kernel antes de recorrerlo bajo mutex; intenta preparar cada tag y, ante error tras prefijo preparado, recorre ese prefijo para deshacer flags/contabilidad de preparación. Retorno 0 significa éxito de preparación, no número de elementos. No se acredita atomicidad externa ante toda concurrencia, salida o recuperación. 

COMMIT procesa partes del buffer de usuario, comprueba OWNED_BY_SRV (EBUSY si no lo está) y exige buf_addr si hay copia mapeada. Cada entrada completada puede tener efectos irreversibles en la petición de bloque; el resultado del CQE del comando es **número de bytes** consumidos del prefijo si iter.done > 0, incluso si un elemento posterior falla; si ninguno se procesó, devuelve el error encontrado. Para saber cuántas entradas se procesaron, dividir por elem_bytes. El result s32 de cada elemento es el resultado de la E/S de bloque, no el del comando COMMIT mismo. No reemitir sin distinguir el sufijo pendiente. Los efectos de dispositivos zonificados (incluido zone_append_lba) se rigen también por controles específicos del FS/dispositivo.

## L014-K — FETCH multishot

Para FETCH_IO_CMDS, la preparación específica exige q_id válido, IORING_URING_CMD_MULTISHOT, elem_bytes=2 y flags=0; el núcleo de uring_cmd exige simultáneamente IOSQE_BUFFER_SELECT y prohíbe FIXED con MULTISHOT. Grupo de salida de sqe.buf_index. La operación queda pendiente y el driver puede emitir varias CQE de éxito con MORE, identificador del buffer y res igual a bytes copiados de tags u16, no número de E/S; consultar la zona descriptor mapeada usando tag y stride negociado. El límite local MAX_NR_TAG es 128 tags por despacho, también acotado por longitud disponible del buffer. El campo nr_elem no se usa como máximo por despacho en la validación específica de FETCH.

El driver permite múltiples fetch pendientes en una cola pero sólo mantiene un active_fcmd, reasignando trabajo entre contextos y usando task_work si el nuevo receptor pertenece a otro anillo. La vida de cada comando incluye cancelación/cierre, falta de buffers (ENOBUFS) y fallos de copia/capacidad de CQ. En la ruta de error de post/copia se deshacen flags de entrega, auto-registro y se reintroducen tags en FIFO. Pendiente comprobar entrega terminal y caso especial en que todos los tags se filtran (sel.val=0 y llamada al helper multishot, que sólo publica evento intermedio con valor positivo); no inferir que todo evento genera CQE ni que siempre se reencola sin error.

Los helpers internos io_uring_cmd_mark_cancelable y task_work cambian en 7.3.10; ublk no tiene callback uring_cmd_iopoll, por lo que su comando en anillo IOPOLL ahora sigue la ruta ordinaria no marcada IOPOLL, sujeto al protocolo ublk. No significa que el bloque ublk permita IOPOLL para todas las operaciones ordinarias. Registrar buffers de una petición sigue perteneciendo a la tabla de recursos del anillo, no a los buffers compartidos por PFN (véase [datos](ublk-datos.md)).

## Pruebas pendientes

- Negociar batch y comprobar rechazo de selectores tradicionales; en modo tradicional comprobar rechazo de los nuevos.
- PREP con tag repetido/fuera de rango, flag incompatible, memoria inaccesible, probar restauración de preparación y readiness; COMMIT con prefijo correcto y sufijo inválido, comprobar bytes y E/S efectivamente completadas.
- FETCH con buffers de distinto tamaño, 128 tags o más, dos tareas/anillos y misma cola, CQ saturada, sin buffer, error de copia y cancelación, grupo de buffers incremental.
- Comparar efectos de salida del servidor, recuperación y registro automático; no atribuir garantía de progreso al nuevo modo. No se han ejecutado las pruebas.


## Fuentes primarias

- `include/uapi/linux/ublk_cmd.h`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/ublk_cmd.h) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/ublk_cmd.h).
- `drivers/block/ublk_drv.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/block/ublk_drv.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/block/ublk_drv.c).
- `Documentation/block/ublk.rst`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/Documentation/block/ublk.rst) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/Documentation/block/ublk.rst).
- `io_uring/uring_cmd.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/io_uring/uring_cmd.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/io_uring/uring_cmd.c).
- `io_uring/kbuf.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/io_uring/kbuf.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/io_uring/kbuf.c).
- `io_uring/rsrc.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/io_uring/rsrc.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/io_uring/rsrc.c).
- `include/linux/io_uring/cmd.h`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/io_uring/cmd.h) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/io_uring/cmd.h).
- `include/uapi/linux/io_uring.h`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/io_uring.h) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/io_uring.h).

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->

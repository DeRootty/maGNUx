# io_uring: captura de rutas, apertura y metadatos

> [Índice de revisión](README.md) · [Diferencial general](../README.md) · [Lote 004: io_uring](io-uring.md) · [Evidencia lote 013](lote-013.json)

**Corte: 2026-12-23.** Linux vanilla 6.18.66 → 7.3.10; análisis estático focalizado. Los retornos negativos de las operaciones se expresan como resultados CQE, no como errno de la propia llamada io_uring_enter. Las rutas de código y pruebas abajo delimitan el alcance; no hay ejecución ni certificación de compatibilidad.

## L013-C — Apertura y flags nuevos

La [adenda de apertura del lote 003](apertura.md) se extiende a las SQE: en 7.3.10 `__io_openat_prep()` traduce O_EMPTYPATH a AT_EMPTY_PATH para obtener el nombre, y `build_open_flags()` incorpora LOOKUP_EMPTY. Antes la preparación de OPENAT/2 usaba getname sin esa autorización para cadena vacía. La cadena vacía se admite en la preparación con el flag nuevo; el éxito efectivo sigue condicionado al dfd ordinario, resolución, combinación de flags, permisos y tipo de objeto. No equivale a aceptar un puntero NULL ni a tomar un índice registrado como dfd.

OPENAT usa el campo de flags de 32 bits y la normalización de `build_open_how()`; OPENAT2 copia `struct open_how` del usuario (mínimo OPEN_HOW_SIZE_VER0; mantiene validación de extensión) y permite expresar OPENAT2_REGULAR de 64 bits. El VFS convierte este último en su marcador privado, exige archivo regular (`do_open()`: EFTYPE si no lo es) y valida combinaciones. No se debe documentar como flag de OPENAT. Ver lote 003 para condiciones completas. La admisión de O_PATH directo se restringe por [L013-A](io-uring-archivos-fijos.md).

En 7.3.10 OPENAT/OPENAT2 incluyen información específica para los nuevos [filtros BPF de io_uring](io-uring-restricciones.md): flags, mode, resolve de open_how ya preparado (normalización de OPENAT y eventual O_LARGEFILE). El poblador no entrega una cadena de ruta ni un inode a ese filtro. No confundir ese contenido con el resultado de la comprobación VFS o un permiso de apertura.

## L013-D — Capturar el texto no es fijar la identidad del objeto

| Operación | Preparación 6.18.66 | Preparación 7.3.10 |
|---|---|---|
| OPENAT/OPENAT2 | getname | delayed_getname_uflags |
| RENAMEAT, SYMLINKAT | dos getname | dos delayed_getname |
| UNLINKAT, MKDIRAT | getname | delayed_getname |
| LINKAT | getname/getname_uflags | delayed_getname/delayed_getname_uflags |
| STATX | getname_uflags | delayed_getname_uflags |
| GETXATTR, SETXATTR por ruta | getname | delayed_getname |

`do_getname()` en la nueva versión **copia de memoria de usuario durante preparación**, reserva almacenamiento y verifica error/longitud; sólo difiere la finalización de la estructura de filename y su alta en el contexto de auditoría. `complete_getname()` llama a audit_getname al emitir la operación. La antigua captura usaba audit_reusename y registraba el nombre durante getname; 7.3.10 elimina esa reutilización y separa alta de auditoría de la captura. El contexto de auditoría en emisión y la relación nombre/operación pueden ser distintos; no hay evidencia aún de la totalidad de registros emitidos bajo reglas reales. Si no se alcanza la emisión, no se completa ese nombre por dicha ruta.

En OPENAT/2, cuando la resolución optimista devuelve EAGAIN y la aplicación no había solicitado RESOLVE_CACHED, se intenta devolver el nombre a estado diferido. Si el nombre tiene una referencia adicional (p. ej. auditoría), `putname_to_delayed()` crea otra copia **desde el nombre del kernel**, que puede fallar con ENOMEM; no vuelve a leer el puntero de usuario en esa transición. La existencia de una cadena copiada **no** garantiza resolución anticipada, inmutabilidad del dfd, del directorio o del objeto nombrado ni preservación de la autorización a través del tiempo.

## L013-E — Validación adicional UNLINKAT y distinción STATX

En 6.18.66 la preparación de UNLINKAT verifica off, len, buf_index, splice_fd_in, flags permitidos y fd fijo; en 7.3.10 exige además addr3 y __pad2[0] a cero. Si alguno es no cero el rechazo es EINVAL en preparación, antes de resolver/eliminar el nombre. No afecta una SQE correctamente inicializada a cero en esos campos.

STATX de io_uring conserva rechazo a fd fijo, preparación de nombre mediante flags y llamada a do_statx. AT_EMPTY_PATH autoriza la **cadena vacía**; no equiparar a la optimización de la syscall statx directa con NULL (getname_maybe_null). La syscall directa en 7.3.10 añade una validación de flags al camino rápido `vfs_statx_fd` antes de EBADF; no atribuir ese delta automáticamente al STATX de io_uring, que usa do_statx y ya validaba flags en vfs_statx. La salida sigue en el buffer señalado por addr2.

## L013-F — Auditoría de recepción zero-copy

`opdef.c` añade audit_skip a IORING_OP_RECV_ZC. `__io_issue_sqe()` rodea la llamada issue con audit_uring_entry/exit solamente si audit_skip no está puesto. Por tanto se omite esa instrumentación por operación en la nueva tabla. Ello no implica que desaparezca todo registro de red, LSM o syscall relacionada. Complementa [ZCRX lote 004](io-uring-zcrx.md) y [audit lote 008](audit.md).

## Casos pendientes

- OPENAT/2 normal: cadena vacía con/sin O_EMPTYPATH, dfd válido e inválido y O_PATH; OPENAT2_REGULAR en regular/directorio/socket.
- UNLINKAT conservando idéntica ruta y flags: variar sólo addr3 y __pad2[0]; verificar CQE y ausencia de unlink al rechazar.
- Preparar nombre con ejecución diferida, modificar el buffer después de consumo de la SQE, comprobar objeto y registros de audit. Probar cancelación antes de emitir y reintento RESOLVE_CACHED/no CACHE.
- STATX vacío/NULL y flags desconocidos, vía syscall y anillo por separado. RECV_ZC con audit habilitado y comparación del conjunto de registros.
- No se ha revisado exhaustivamente la resolución de nombres, delegaciones, LSM ni cada sistema de archivos: los nuevos helpers internos no se catalogan como entradas públicas.


## Fuentes primarias

- `io_uring/openclose.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/io_uring/openclose.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/io_uring/openclose.c).
- `io_uring/fs.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/io_uring/fs.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/io_uring/fs.c).
- `io_uring/statx.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/io_uring/statx.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/io_uring/statx.c).
- `io_uring/xattr.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/io_uring/xattr.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/io_uring/xattr.c).
- `io_uring/opdef.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/io_uring/opdef.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/io_uring/opdef.c).
- `io_uring/io_uring.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/io_uring/io_uring.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/io_uring/io_uring.c).
- `fs/namei.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/fs/namei.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/namei.c).
- `fs/open.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/fs/open.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/open.c).
- `fs/stat.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/fs/stat.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/stat.c).
- `fs/xattr.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/fs/xattr.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/xattr.c).
- `include/linux/namei.h`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/namei.h) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/namei.h).
- `include/uapi/linux/openat2.h`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/openat2.h) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/openat2.h).
- `include/uapi/linux/io_uring.h`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/io_uring.h) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/io_uring.h).
- `kernel/auditsc.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/kernel/auditsc.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/kernel/auditsc.c).
- `include/uapi/linux/io_uring/bpf_filter.h`: ausente · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/io_uring/bpf_filter.h).

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->

# io_uring: archivos registrados, instalación y cierre

> [Índice de revisión](README.md) · [Diferencial general](../README.md) · [Lote 004: io_uring](io-uring.md) · [Evidencia lote 013](lote-013.json)

**Corte: 2026-12-23.** Linux vanilla 6.18.66 → 7.3.10; análisis estático focalizado. Los retornos negativos de las operaciones se expresan como resultados CQE, no como errno de la propia llamada io_uring_enter. Las rutas de código y pruebas abajo delimitan el alcance; no hay ejecución ni certificación de compatibilidad.

## L013-A — Cierre de una asimetría de O_PATH

- **6.18.66:** `io_install_fixed_file()` descarta los propios archivos del anillo; comprueba tabla, índice y memoria. No descarta `FMODE_PATH`. Por ello una apertura directa de ruta que llega con un archivo O_PATH válido puede instalarlo en un slot válido, aunque el alta normal de archivos mediante fd consulta `fget()` y excluye FMODE_PATH.
- **7.3.10:** la función añade el rechazo explícito `file->f_mode & FMODE_PATH` → `-EBADF` antes de comprobar existencia/tamaño de la tabla. El alta desde un fd ordinario sigue utilizando fget, también en las actualizaciones. `io_fixed_fd_install()` libera la referencia al archivo en caso de error.
- El cambio afecta a OPENAT/OPENAT2 **directos** (file_index no cero). No prohíbe O_PATH en una apertura normal que devuelve fd al proceso. Para un slot explícito, `file_index = índice + 1`; el éxito devuelve 0. En asignación automática (`IORING_FILE_INDEX_ALLOC`), el éxito devuelve índice; si la búsqueda de hueco falla antes de la instalación, prevalece ese error. El rechazo no sustituye los demás controles de apertura; O_CLOEXEC con slot directo ya se rechazaba en preparación.
- No se cambia el significado de `IOSQE_FIXED_FILE` para resolver un fd ya registrado. Las operaciones de ruta que lo rechazan no admiten de repente un dfd fijo.
- Clasificación: **restricción de admisión y precedencia de error local**; no cambia el valor del opcode ni la estructura pública. Si la apertura ya produjo un efecto VFS, el error de instalación no es rollback global de esa apertura.

## L013-B — Tabla, conversión y cierre

`io_uring/rsrc.c` añade una comprobación explícita de índice efectivo antes de acceder al nodo y una barrera de índice especulativo. La ruta de actualización valida previamente el intervalo; no se ha demostrado un nuevo error para intervalos válidos. Se conserva la distinción alta/actualización y devolución de cuenta parcial; no asumir que varias actualizaciones son transacción.

`IORING_OP_FIXED_FD_INSTALL` en ambos cortes requiere fd fijo, rechaza credenciales de personalidad (`REQ_F_CREDS` → EPERM) y flags ajenos a `IORING_FIXED_FD_NO_CLOEXEC`; instala con CLOEXEC salvo petición contraria. La llamada a `receive_fd()` conserva el control `security_file_receive`. En 7.3.10 se prepara reserva y referencia mediante FD_PREPARE, y se realiza `__receive_sock()` **antes** de publicar el descriptor, frente a la publicación anterior a esa operación en 6.18.66. Es un cambio de orden interno con posible efecto observable por hilos que comparten tabla; no se declara resuelto todo intercambio concurrente de fd.

El cuerpo de CLOSE (normal y fijo) conserva la ruta de preparación/ejecución en este cotejo. Eliminar un slot no equivale necesariamente a cerrar toda referencia al objeto subyacente ni a desinstalar un fd ordinario ya duplicado.

## Casos de contraste futuros

| Caso controlado | 6.18.66 | 7.3.10 |
|---|---|---|
| Apertura O_PATH normal, ruta accesible | fd ordinario | fd ordinario |
| Registrar fd O_PATH ya abierto | EBADF | EBADF |
| OPENAT/2 directo O_PATH y slot válido | posible instalación | EBADF al llegar a instalación |
| Directo O_PATH y asignación automática sin hueco | error de hueco | error de hueco, anterior al test |
| FIXED_FD_INSTALL con personalidad | EPERM | EPERM |
| Exportar fd fijo válido con/sin NO_CLOEXEC | comprobar FD_CLOEXEC | misma condición |
| fd de socket recibido con tabla compartida | estudiar orden publicación/recepción | estudiar nuevo orden |

Cruce documental: [recursos lote 011](io-uring-recursos.md), [rutas lote 013](io-uring-rutas-vfs.md), [epoll y PIPE](io-uring-epoll-pipe-xattr.md).


## Fuentes primarias

- `io_uring/filetable.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/io_uring/filetable.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/io_uring/filetable.c).
- `io_uring/filetable.h`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/io_uring/filetable.h) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/io_uring/filetable.h).
- `io_uring/openclose.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/io_uring/openclose.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/io_uring/openclose.c).
- `io_uring/rsrc.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/io_uring/rsrc.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/io_uring/rsrc.c).
- `io_uring/register.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/io_uring/register.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/io_uring/register.c).
- `fs/file.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/fs/file.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/file.c).
- `include/linux/file.h`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/file.h) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/file.h).
- `include/uapi/linux/io_uring.h`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/io_uring.h) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/io_uring.h).

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->

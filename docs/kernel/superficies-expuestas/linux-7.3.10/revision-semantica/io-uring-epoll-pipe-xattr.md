# io_uring: epoll, pipes y atributos de sockets

> [Índice de revisión](README.md) · [Diferencial general](../README.md) · [Lote 004: io_uring](io-uring.md) · [Evidencia lote 013](lote-013.json)

**Corte: 2026-12-23.** Linux vanilla 6.18.66 → 7.3.10; análisis estático focalizado. Los retornos negativos de las operaciones se expresan como resultados CQE, no como errno de la propia llamada io_uring_enter. Las rutas de código y pruebas abajo delimitan el alcance; no hay ejecución ni certificación de compatibilidad.

## L013-K — EPOLL_CTL: identidad del objeto y número

`io_epoll_ctl()` deja de llamar al helper con los dos números y obtiene ambos archivos mediante CLASS(fd, ...), rechazando cada fd inexistente/no utilizable con EBADF. Después construye `epoll_key` con el archivo objetivo y el número de fd, e invoca do_epoll_ctl_file. El helper antiguo obtenía exactamente esos dos descriptores y buscaba la pareja archivo/número: **equivalencia localizada**, no una extensión a ficheros fijos.

Se conserva, en la ruta comparada, el control file_can_poll (EPERM), la validación de epoll y de auto-inserción (EINVAL), la comprobación EPOLLEXCLUSIVE (MOD no permitido, ADD restringido), EEXIST para ADD repetido y ENOENT para DEL/MOD de entrada ausente. La ruta no bloqueante puede devolver EAGAIN por lock y reintentarse. EPOLLWAKEUP continúa condicionado por el helper de autorización. No se concluye identidad de entrega de eventos, anidamiento, concurrencia ni ioctls de epoll: fs/eventpoll.c cambia más allá del adaptador.

## L013-L — PIPE y notificaciones

En ambas versiones IORING_OP_PIPE sigue creando dos archivos y devuelve los dos números en la memoria del usuario. La ruta ordinaria reserva dos fd antes de copiarlos, publica tras copiar, y libera las reservas si falla. La fija instala dos slots (lectura y escritura), contiguos para índice explícito o dos huecos con asignación automática; rechaza O_CLOEXEC; si falla la segunda instalación o el copiado de salida, elimina las instalaciones nuevas. Ello no restaura necesariamente antiguos ocupantes de esos slots: no es una transacción de reemplazo. El contrato de error anterior no se presenta como incorporación.

En fs/pipe.c, 6.18.66 activa poll_usage al pasar por pipe_poll, lo que provoca despertar lector por escritura incluso si el pipe no estaba vacío. 7.3.10 sustituye esa marca por pseudo_edgetrigger, activada en pipe_poll cuando se sondea el lado con FMODE_READ, existe poll_table y se indica EPOLLET. Tras activarse se conserva el comportamiento histórico de despertar por escritura; sin activarla se despierta inicialmente al pasar de vacío a no vacío. La llamada kill_fasync se mantiene; el cambio localizado es del despertar de la cola de lectores, no una eliminación de notificaciones SIGIO. El código señala que los sondeos multishot de io_uring usan EPOLLET; deben probarse así como epoll ET/LT y poll ordinario. La marca es del pipe: otro usuario ET puede habilitarla y afectar al conjunto. No confundir número de despertares con número garantizado de CQE.

La asignación de páginas cambia a un conjunto preasignado y recortado al desbloquear, con prellenado antes de adquirir el mutex de escritura. Pendiente medir memoria, rendimiento y errores bajo presión. No se ha demostrado un cambio de capacidad pública del pipe debido por sí solo a esa refactorización.

## L013-M — user.* en sockets, permiso y límites

| Contrato | 6.18.66 | 7.3.10 |
|---|---|---|
| VFS xattr_permission, user.* sobre socket | tipo no admitido: EPERM al escribir, ENODATA al leer | S_IFSOCK admitido; escritura requiere inode_owner_or_capable y luego inode_permission; lectura pasa al permiso ordinario |
| socket de sockfs, user.* | sin handler de este prefijo | handler get/set, almacenamiento por inode y lista |
| Escritura y reemplazo | no disponible por esa ruta | límite por inode: 128 atributos y suma de 128 KiB de valores; fallo de reserva ENOSPC |
| Lista | nombre de protocolo preexistente | incluye atributos almacenados y conserva nombre de protocolo |

El límite se aplica mediante reserva especulativa de cuenta/tamaño **antes** de sustituir; un reemplazo a capacidad llena también puede fallar ENOSPC aunque disminuyera el total final. Ante error se deshace esa reserva; quitar el valor antiguo reduce sus contadores al éxito. Los xattrs tienen alcance y vida del inode de sockfs; al desalojarlo se liberan. No se afirma permanencia tras cerrar todas las referencias.

Esto alcanza FGETXATTR/FSETXATTR de io_uring (file_getxattr/file_setxattr) y las syscalls de atributos por fd. GETXATTR/SETXATTR por nombre dependen del inode resuelto. Un nodo de socket Unix en un FS distinto también pasa por la nueva regla VFS, pero necesita handler propio; no es automáticamente el mismo inode que el socket abierto. Los controles LSM y del FS siguen aplicándose; las escrituras no se autorizan por el solo hecho de poseer un fd. La helper sock_read_xattr es interna, no una nueva syscall.

## Casos separados de verificación

- EPOLL_CTL: dos fd ordinarios, invalidarlos por separado, ADD/MOD/DEL duplicados; probar epoll anidado y evento exclusive/wakeup.
- PIPE normal y directo: segundo slot fuera de rango o salida EFAULT, comprobar slots previos; comparar wakeups y CQE con LT, ET, poll multishot y escritores concurrentes.
- Socket obtenido por socket(): escribir/leer/listar/eliminar user.* como propietario y no propietario, por fd ordinario y registrado; repetir XATTR_CREATE/REPLACE, límite 128 y bytes, y contrastar nodo Unix por ruta. Comprobar LSM configurado. No se ha ejecutado ninguna de estas pruebas.


## Fuentes primarias

- `io_uring/epoll.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/io_uring/epoll.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/io_uring/epoll.c).
- `io_uring/openclose.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/io_uring/openclose.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/io_uring/openclose.c).
- `io_uring/xattr.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/io_uring/xattr.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/io_uring/xattr.c).
- `fs/eventpoll.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/fs/eventpoll.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/eventpoll.c).
- `fs/pipe.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/fs/pipe.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/pipe.c).
- `fs/xattr.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/fs/xattr.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/xattr.c).
- `net/socket.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/socket.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/socket.c).
- `include/linux/eventpoll.h`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/eventpoll.h) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/eventpoll.h).
- `include/linux/pipe_fs_i.h`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/pipe_fs_i.h) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/pipe_fs_i.h).
- `include/linux/xattr.h`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/xattr.h) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/xattr.h).

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->

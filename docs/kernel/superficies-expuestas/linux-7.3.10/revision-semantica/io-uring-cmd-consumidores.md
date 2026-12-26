# URING_CMD: otros consumidores y límites del lote

> [Índice semántico](README.md) · [Diferencial general](../README.md) · [Evidencia lote 014](lote-014.json)

**Corte: 2026-12-23.** Linux vanilla 6.18.66 → 7.3.10, commits fijados. Cotejo estático focalizado. Los retornos negativos de una operación URING_CMD se observan en cqe.res, no necesariamente en el retorno de io_uring_enter. No se han ejecutado pruebas ni se ha certificado compatibilidad, seguridad o rendimiento.

## L014-O — Socket: consulta de dirección

Complemento de [lote 004](io-uring.md). SOCKET_URING_OP_GETSOCKNAME (5, ya identificado en el lote 004) es un selector nuevo en la UAPI del socket. El consumidor en io_uring/cmd_net.c acepta addr (sockaddr de usuario), addr3 (puntero a int longitud) y optlen como selector 0 local, 1 par; peer > 1 o ioprio, __pad1, len, rw_flags no cero → EINVAL. Usa do_getsockname (misma lógica de obtención de nombre del socket), sujeto a permisos, estado y copia a usuario. Los anteriores SIOCINQ/SIOCOUTQ conservan consulta proto->ioctl y EOPNOTSUPP si falta callback; se refactoriza el helper. No atribuir GETSOCKNAME a todos los tipos de fd ni afirmar que todas las familias de socket devuelven el mismo contenido. La adenda se limita al adaptador; la revisión de protocolos de red queda pendiente.

## L014-P — Archivo mock y bloque

El header UAPI io_uring/mock_file.h conserva blob; io_create_mock_file en 7.3.10 prepara fd y archivo con FD_PREPARE, copia el fd a usuario y publica al éxito. Cambian las rutas de propiedad de referencias y limpieza ante fallo; se mantiene frontera fd y copia, no se añade una operación pública. Control de acceso y configuración del driver de pruebas permanecen; no usar mock como muestra representativa de un FS real.

El selector BLOCK_URING_CMD_ZONE_RESET_ALL de bloque ya quedó descrito en [lote 005](almacenamiento-bloques.md). Este lote no añade otra interpretación ni afirma equivalencia del resto de block/ioctl.c. Al no tener el mismo contrato que NVMe passthrough/ublk, un reset de zona no se convierte en el control de detener un dispositivo ublk.

## Cobertura pendiente

No se declara inventariada toda file_operations.uring_cmd del kernel: FUSE (lote 006 y dependencias pendientes), otros controladores, red y dispositivos especiales pueden exponer sus propios cmd_op; sus tamaños y autorizaciones deberán cotejarse en su familia. La comparación focalizada de NVMe/ublk no demuestra el cierre de io_uring o de la superficie dernelizable. Probar sockets local/par con sockaddr/len válidos e inválidos y cmd flags reservados; mock con copia inválida a usuario en entorno de prueba, sin ejecutar comandos destructivos de bloque.


## Fuentes primarias

- `io_uring/cmd_net.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/io_uring/cmd_net.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/io_uring/cmd_net.c).
- `net/socket.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/socket.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/socket.c).
- `include/uapi/linux/io_uring.h`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/io_uring.h) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/io_uring.h).
- `io_uring/mock_file.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/io_uring/mock_file.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/io_uring/mock_file.c).
- `include/uapi/linux/io_uring/mock_file.h`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/io_uring/mock_file.h) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/io_uring/mock_file.h).
- `io_uring/Kconfig`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/io_uring/Kconfig) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/io_uring/Kconfig).
- `block/ioctl.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/block/ioctl.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/block/ioctl.c).
- `include/uapi/linux/blkdev.h`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/blkdev.h) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/blkdev.h).
- `io_uring/uring_cmd.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/io_uring/uring_cmd.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/io_uring/uring_cmd.c).

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->

# FUSE: protocolo 7.46, pools de buffers y transferencia sin copia

> [Índice de revisión](README.md) · [Diferencial general](../README.md) · [Manifiesto de evidencia 006](lote-006.json)

Corte: 23-12-2026. Linux vanilla v6.18.66 → v7.3.10. Revisión estática focalizada de las dos revisiones exactas; errores no exhaustivos y tamaños UAPI deducidos del layout, pendientes de compilación y prueba nativa/compat. Ninguna operación ejecutada sobre un filesystem real.

## 1. Superficie y negociación

FUSE es un protocolo kernel-servidor de filesystem en espacio de usuario. Las nuevas operaciones no añaden syscalls x86. Importan la versión de protocolo, la conexión/canal, los permisos del servidor, el descriptor /dev/fuse, io_uring y las estructuras compartidas. No confundir la API de libfuse con el contrato del kernel.

| Declaración | Base | Destino |
|---|---|---|
| FUSE_KERNEL_VERSION / MINOR | 7.45 | 7.46 |
| FUSE_OVER_IO_URING | Preexistente | Conservada |
| FUSE_HAS_IO_URING_BUFPOOL | Ausente | Bit 43 |
| FUSE_IO_URING_CMD_REGISTER / COMMIT_AND_FETCH | 1 / 2 | Conservados |
| FUSE_IO_URING_CMD_ADD_QUEUE / ADD_BUFPOOL | Ausentes | 3 / 4 |
| FUSE_URING_ZERO_COPY | Ausente | Bit 0 del comando ADD_QUEUE |
| FUSE_URING_ENT_ZERO_COPY | Ausente | Bit 0 de flags por entrada |
| FOPEN_IO_URING_ZERO_COPY | Ausente | Bit 8 de los flags de apertura |

El protocolo usa negociación INIT de major/minor y flags. Se anuncia FUSE_HAS_IO_URING_BUFPOOL junto con FUSE_OVER_IO_URING si fuse_uring_enabled() es verdadero. En process_init_reply la habilitación del canal io_uring se determina por FUSE_OVER_IO_URING y la disponibilidad efectiva; la nueva declaración de soporte de pools no es prueba de que todo servidor elija ya el modo pool. El soporte requiere FUSE_IO_URING en la configuración (FUSE_FS e IO_URING) y habilitación por parámetro. Se mantiene la vía tradicional. No se asigna versión a libfuse: se deberá fijar y comparar separadamente.

## 2. Layout y cambios de contrato

| Estructura | Base | Destino |
|---|---:|---:|
| fuse_uring_ent_in_out | 32 bytes | 32 bytes; el antiguo padding de 32 bits ubicado en offset 20 pasa a offset del pool |
| fuse_uring_req_header | 288 bytes | 288 bytes |
| fuse_uring_cmd_req | 24 bytes | 40 bytes; unión añadida desde offset 24 |

La unión de comando contiene uaddr de 64 bits, len y reserved de 32 bits para ADD_BUFPOOL, o ent_zero_copy_buf_index de 16 bits para REGISTER. Se aloja en la zona de comando del SQE de 128 bytes; requiere IO_URING_F_SQE128. El comando usa ahora io_uring_sqe128_cmd. Se conserva el formato de la cabecera externa, pero algunos bytes previamente no utilizados tienen ahora significado. Para REGISTER de colas sin zero-copy se exige ent_zero_copy_buf_index=0; esto impone comprobar binarios antiguos que no inicializaban toda la zona de comando. No identificar la compatibilidad con los bytes de la cabecera exclusivamente.

## 3. Creación de colas

En base REGISTER crea diferidamente el ring si no existe, y también crea la cola si falta. En destino fuse_chan_set_initialized crea el ring al completar INIT si io_uring está habilitado (fuse_uring_conn_init); REGISTER exige ring existente y devuelve EINVAL si falta, aunque mantiene creación implícita de cola ordinaria. Esta diferencia modifica quién y cuándo inicializa recursos. La conexión aún no inicializada da EAGAIN y la abortada/desconectada ECONNABORTED/ENOTCONN en las rutas pertinentes. La deshabilitada devuelve EOPNOTSUPP.

ADD_QUEUE permite elegir explícitamente una cola y sus flags. qid debe estar dentro de las colas dimensionadas por el kernel (num_possible_cpus); flag desconocido EINVAL, cola existente EEXIST. Para elegir FUSE_URING_ZERO_COPY se exige capable(CAP_SYS_ADMIN), por lo que un servidor FUSE sin esa autoridad no puede presumir el mismo modo por disponer de /dev/fuse. La vía ordinaria no incorpora esa comprobación adicional para un ADD_QUEUE sin zero-copy. El descriptor, credenciales y los controles LSM de uring_cmd siguen siendo independientes.

## 4. ADD_BUFPOOL y registro

ADD_BUFPOOL exige ring y cola ya existentes, flags cero y reserved cero. Proporciona intervalo uaddr/len. El tamaño de cada buffer corresponde al máximo payload del canal (al menos el mínimo FUSE, max_write y max_pages*PAGE_SIZE); la cantidad es len dividido por ese tamaño con redondeo hacia abajo. Si no cabe uno, EINVAL. Solo se admite cuando payload_mode aún no se ha establecido: después de un registro per-entry o de otro pool se rechaza. Si se usa IORING_URING_CMD_FIXED almacena el índice de buffer registrado de la SQE. Las importaciones posteriores comprueban ese índice y el modo fixed en REGISTER y COMMIT_AND_FETCH, o usan import_ubuf para el pool no registrado. No se afirma que la sola creación del pool valide anticipadamente todas sus direcciones: las importaciones pueden fallar.

REGISTER usa dos iovec (cabecera y payload). Si se usa pool, el iovec payload debe estar vacío y el kernel asigna buffers según necesite; si es per-entry, su longitud debe alcanzar max_payload_sz. Las colas zero-copy solo aceptan la vía de pools. La cabecera entregada por el kernel identifica offset en el pool cuando corresponde; el offset cero no distingue por sí mismo el primer buffer de otros casos sin payload. No reutilizar un buffer antes del compromiso de la solicitud (commit_id). La asignación puede devolver ENOBUFS internamente; cuando no hay buffer para la siguiente solicitud el código puede dejarla pendiente, no equivale automáticamente a CQE ENOBUFS. Los buffers se reciclan por las rutas de compromiso o cancelación.

## 5. Zero-copy: tres niveles y ciclo de vida

El flag de cola, el de apertura del archivo y las características de la solicitud son condiciones distintas. can_zero_copy_req comprueba cola zero-copy, args->zero_copy (derivado de FOPEN_IO_URING_ZERO_COPY en la familia read/write), opcode FUSE_READ o FUSE_WRITE y existencia de in_pages/out_pages. De no cumplirse las condiciones se usa copia convencional. La presencia de zero-copy en el archivo no obliga a que toda operación se sirva sin copia.

Cuando se cumplen, se construyen bio_vec para los folios de la solicitud, se retienen referencias y se registran páginas en la tabla de buffers de io_uring en el índice de entrada, con dirección IO_BUF_SOURCE para datos de escritura y IO_BUF_DEST para datos de lectura. El flag FUSE_URING_ENT_ZERO_COPY informa que el payload correspondiente usa ese registro. No confundir tamaño lógico del payload (incluye las páginas de escritura sin copia) con bytes copiados al pool. La cabecera y otros argumentos siguen otro camino de copia.

La finalización intenta retirar ese registro y libera referencias cuando corresponde; el manejo de cancelación, desmontaje y errores de registro es parte del contrato temporal y exige pruebas. Si falla setup de registro de páginas en una solicitud elegible, esa ruta devuelve error al mecanismo de envío; no se acredita un fallback transparente a copia ante todo fallo de registro. No es equivalente a ZCRX de red.

## 6. Pruebas pendientes

Comprobar servidores 7.45 y 7.46, protocolo tradicional y io_uring, SQE128 y buffers inicializados, secuencia de INIT/ADD_QUEUE/ADD_BUFPOOL/REGISTER, privilegios y namespaces, modos fixed/no fixed, offsets, límites del pool y backpressure, DATA read/write y otros opcodes, cancelación y liberación de referencias. Medir compatibilidad real y rendimiento por separado. Sin ejecutar libfuse ni kernel.

## Fuentes primarias

- `include/uapi/linux/fuse.h`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/fuse.h) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/fuse.h).
- `fs/fuse/dev_uring.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/fs/fuse/dev_uring.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/fuse/dev_uring.c).
- `fs/fuse/dev.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/fs/fuse/dev.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/fuse/dev.c).
- `fs/fuse/inode.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/fs/fuse/inode.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/fuse/inode.c).
- `fs/fuse/file.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/fs/fuse/file.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/fuse/file.c).
- `fs/fuse/fuse_i.h`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/fs/fuse/fuse_i.h) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/fuse/fuse_i.h).
- `fs/fuse/Kconfig`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/fs/fuse/Kconfig) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/fuse/Kconfig).
- `fs/fuse/Makefile`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/fs/fuse/Makefile) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/fuse/Makefile).

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->

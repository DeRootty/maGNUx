# ublk: memoria compartida zero-copy y metadatos de integridad

> [Índice semántico](README.md) · [Diferencial general](../README.md) · [Evidencia lote 014](lote-014.json)

**Corte: 2026-12-23.** Linux vanilla 6.18.66 → 7.3.10, commits fijados. Cotejo estático focalizado. Los retornos negativos de una operación URING_CMD se observan en cqe.res, no necesariamente en el retorno de io_uring_enter. No se han ejecutado pruebas ni se ha certificado compatibilidad, seguridad o rendimiento.

## L014-L — Nuevo protocolo de memoria compartida, distinto del buffer fijo

6.18.66 permite copy, USER_COPY y el zero-copy basado en la tabla de buffers de io_uring. 7.3.10 añade UBLK_F_SHMEM_ZC (bit 19) y REG_BUF/UNREG_BUF en control, que gestionan una tabla de buffers por dispositivo, **no por anillo**. Después de negociar el flag, REG_BUF recibe ublk_shmem_buf_reg mediante addr/len del control: u64 addr, u64 len, u32 flags, u32 reserved (24 bytes). La longitud del buffer compartido no es el len de 16 bits del comando.

- En la implementación, la estructura se inicializa a cero y se copia min(header.len, sizeof); la cabecera recomienda len igual a sizeof. Por tanto una forma corta que incluya addr y len y omita flags/reserved puede pasar validación: no se acredita exigencia exacta de 24 bytes. No se debe depender de aceptación de tamaños truncados. EFAULT si falla copia; EINVAL para flags no reconocidos, reserved no cero, longitud cero/mayor que 2^32 bytes, addr o longitud no alineados a página.
- Se fijan páginas mediante pin_user_pages_fast con FOLL_LONGTERM y, por defecto, FOLL_WRITE; READ_ONLY (bit 0) omite FOLL_WRITE. Pin parcial → EFAULT, error de pin propagado; fallo de memoria → ENOMEM. El índice se asigna hasta USHRT_MAX (16 bits). Se insertan rangos de PFN consecutivos; si la inserción falla, se eliminan rangos de ese índice, se liberan las referencias/páginas y se devuelve error. No se afirma que cualquier mapa compartido sea fijable.
- El alta retorna el índice como valor no negativo, no una dirección ni un fd; REG_BUF sin feature → EOPNOTSUPP. UNREG_BUF recibe data[0] como índice (convertido a int y comprobado 0..USHRT_MAX); si no existe ENOENT. En versiones de entrada utilizar únicamente el índice codificado, no bits extra. Las rutas de inserción y retirada toman mutex del dispositivo y congelan cola si existe; se liberan pins al retirar y al destruir el dispositivo. No se acredita liberación sin espera de I/O ni cancelación automática de operaciones.

El registro sólo se efectúa en la memoria del contexto llamante. El caso previsto es que cliente y servidor mapeen las mismas páginas mediante MAP_SHARED, p. ej. memfd/hugetlbfs y E/S directa. No se exige una clase concreta de fichero en la función local. La autorización del dispositivo de control es la descrita en [control](ublk-control.md): los nuevos comandos tienen ruta de permiso de lectura+escritura de cdev para dispositivo unprivileged; la validación ADD_DEV no incluye SHMEM_ZC en el conjunto explícitamente prohibido USER_COPY/SUPPORT_ZERO_COPY/AUTO_BUF_REG. No inferir bypass de autoridad, cuotas ni LSM; la admisión completa y prueba de memoria de otro proceso quedan pendientes.

## L014-M — Interpretación condicional del descriptor

Si el recorrido de los bvec de una petición con datos encuentra todos los PFN en rangos del mismo índice, con offsets consecutivos, se establece UBLK_IO_F_SHMEM_ZC (bit 19 de op_flags). `addr` pasa a ser **valor codificado**, no puntero del servidor:

| Bits de addr | Contenido |
|---|---|
| 0–31 | Offset en bytes dentro del buffer (máximo representable 2^32−1) |
| 32–47 | Índice registrado |
| 48–63 | Reservados, cero en codificador |

El flag es el discriminante; sin él se conserva el camino normal de mapeo/copia o buffer fijo negociado. Un buffer registrado READ_ONLY sólo coincide para REQ_OP_WRITE en el test de primer rango (no READ ni otras operaciones). Si faltan páginas coincidentes o los offsets no son contiguos, se conserva el flujo no compartido. El código evita copia de datos para el descriptor marcado; no afirmar «todo I/O/direct I/O es zero-copy»; el criterio efectivo es coincidencia de páginas y de offsets, no el flag O_DIRECT por sí solo ni la igualdad de direcciones virtuales. La vida de referencias entre retirada del registro, cola y descriptor consumido por servidor debe probarse.

El otro zero-copy de ublk registra buffers de la petición de bloque vía io_buffer_register_request (antes io_buffer_register_bvec con request) y los desregistra con io_buffer_unregister (antes io_buffer_unregister_bvec). Se mantiene índice de tabla fija, EINVAL fuera de rango o vacío al retirar, EBUSY si la inscripción chocara o si se intenta retirar un buffer que no es de kernel. El nuevo io_buffer_register_bvec acepta vector y dirección de forma interna; no es un comando público adicional. No se debe confundir UNREGISTER_IO_BUF de E/S con UNREG_BUF de control; liberar un slot no desregistra el conjunto de PFN compartidos.

## L014-N — Integridad: otro espacio de datos del request

UBLK_F_INTEGRITY (bit 16) requiere UBLK_F_USER_COPY; el driver lo anuncia según CONFIG_BLK_DEV_INTEGRITY. UBLK_PARAM_TYPE_INTEGRITY (bit 6) extiende ublk_params con ublk_param_integrity de 16 bytes, sin mover campos previos. El servidor negocia len y types; no asume presencia del sufijo en una respuesta anterior. Parámetros: flags u32, max_integrity_segments u16, interval_exp, metadata_size, pi_offset, csum_type, tag_size y padding. Los flags admitidos son LBMD_PI_CAP_INTEGRITY y LBMD_PI_CAP_REFTAG. En validación: metadata_size no cero; checksum NONE, IP, CRC16_T10DIF o CRC64_NVME (tamaño de tupla 0/8/8/16 respectivamente); REFTAG incompatible con NONE; pi_offset + tuple <= metadata_size; interval_exp entre SECTOR_SHIFT y logical_bs_shift, inclusive. Parámetros incorrectos dan EINVAL. Los límites de cola se construyen también con la información de integridad.

La nueva marca UBLK_IO_F_INTEGRITY (bit 18 en op_flags) señala buffer de integridad. Para acceder mediante read_iter/write_iter de /dev/ublkcN, el offset USER_COPY agrega UBLKSRV_IO_INTEGRITY_FLAG (bit 62) a codificación preexistente de q_id/tag/offset. No es un desplazamiento lineal ordinario de disco. Si se usa la marca sin feature devuelve EINVAL; la dirección de transferencia y vida de solicitud se verifican. Cuando se solicita integridad, el tamaño lógico se calcula con bio_integrity_bytes y la copia usa vectores de integridad; si no hay blk_integrity_rq, devuelve cero por esa rutina. Sin marca, usa bytes del request y datos normales. Esta extensión no transforma todo read/write ni todo dispositivo ublk en un dispositivo de integridad.

La ruta user_copy sigue exigiendo iterator respaldado por usuario, dispositivo no DEAD y feature USER_COPY, así como qid/tag y dirección válidos; ahora el daemon propietario del tag puede evitar tomar referencia en el camino local, mientras otra tarea usa referencia. Es un cambio de gestión de vida; no se certifica concurrencia con COMMIT, abortos, recuperación o cierre.

## Pruebas pendientes

- REG_BUF tamaño y alineación válidos/inválidos, reserved y flags, READ_ONLY, alias/rango previamente registrado y pin parcial; UNREG_BUF inexistente, cola activa y teardown.
- Distinguir descriptor marcado de copy/zero-copy fijo; coincidir páginas y offsets entre procesos y comprobar contenido con READ/WRITE, fallback y READ_ONLY. Verificar permisos de control y consumo de memoria.
- Negociación de integridad con/sin USER_COPY y CONFIG_BLK_DEV_INTEGRITY, tamaños de tupla, parámetros/offset límite, metadatos presentes/ausentes y retorno de GET_PARAMS antiguo/nuevo.
- Contrastar modo batch y tradicional, modo zonificado y recuperación. Todos los experimentos pendientes, sólo dispositivos descartables.


## Fuentes primarias

- `include/uapi/linux/ublk_cmd.h`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/ublk_cmd.h) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/ublk_cmd.h).
- `drivers/block/ublk_drv.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/block/ublk_drv.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/block/ublk_drv.c).
- `Documentation/block/ublk.rst`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/Documentation/block/ublk.rst) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/Documentation/block/ublk.rst).
- `include/uapi/linux/fs.h`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/fs.h) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/fs.h).
- `io_uring/rsrc.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/io_uring/rsrc.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/io_uring/rsrc.c).
- `include/linux/io_uring/cmd.h`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/io_uring/cmd.h) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/io_uring/cmd.h).
- `io_uring/uring_cmd.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/io_uring/uring_cmd.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/io_uring/uring_cmd.c).
- `include/uapi/linux/io_uring.h`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/io_uring.h) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/io_uring.h).

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->

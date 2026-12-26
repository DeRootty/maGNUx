# Dispositivos de bloques: zonas, trazas e interfaz asíncrona

> [Índice de revisión](README.md) · [Diferencial general](../README.md) · [Manifiesto de evidencia 005](lote-005.json)

Corte: 23-12-2026. Linux vanilla v6.18.66 → v7.3.10, commits fijados en el índice. Revisión estática focalizada, sin pruebas compiladas ni ejecución. Los tamaños deducidos a partir de tipos UAPI se deben comprobar con sizeof/offsetof nativo y compat; errores no exhaustivos.

## 1. Nuevos contratos y discriminación de ioctl

| Elemento | Base | Destino |
|---|---|---|
| BLKREPORTZONE | _IOWR(0x12, 130, struct blk_zone_report) | Conservado, documentado como obsoleto frente a V2 |
| BLKREPORTZONEV2 | Ausente | _IOWR(0x12, 142, struct blk_zone_report) |
| BLKTRACESETUP2 | Ausente | _IOWR(0x12, 142, struct blk_user_trace_setup2) |
| BLOCK_URING_CMD_ZONE_RESET_ALL | Ausente | _IO(0x12, 1), dentro del contrato uring_cmd de bloque |

Los dos ioctl nuevos con número parcial 142 no son el mismo comando: la dirección y el tamaño de argumento forman parte del identificador ioctl. En x86 el tamaño codificado es 16 para el informe de zonas y 192 para setup2 de trazas. Clasificar solo por tipo y ordinal perdería esa distinción. El comando de uring_cmd pertenece a un dominio de invocación diferente de ioctl.

## 2. Informes de zonas

El formato de blk_zone_report conserva cabecera de 16 bytes (sector, nr_zones, flags) seguida de descriptores blk_zone de 64 bytes. El ordinal legacy conserva flags como salida, ignorando su entrada. El destino define BLK_ZONE_REP_CACHED (bit 31) como opción de entrada de V2 y BLK_ZONE_COND_ACTIVE=0xff como estado que reúne implícitamente abierta, explícitamente abierta y cerrada. La capacidad válida continúa identificándose mediante BLK_ZONE_REP_CAPACITY (bit 0 de salida).

**Discrepancia entre declaración y comportamiento que requiere prueba:** en la implementación fijada de blkdev_report_zones_ioctl, V2 comprueba que no haya bits fuera de BLK_ZONE_REP_CACHED pero llama a blkdev_report_zones_cached tanto si el bit está presente como si no. Esa rutina utiliza información mantenida por el kernel o, si no está disponible, pide reporte al driver con conversión de estados activos. Por tanto no se acredita que V2 con flags=0 sea un equivalente de la consulta ordinaria sin caché. El contrato de cabecera sugiere que se elige con el bit; se registra la diferencia sin corregirla ni atribuir intención al mantenedor.

Entrada nula o nr_zones cero: EINVAL; dispositivo no zonificado: ENOTTY; copia fallida: EFAULT; bits extra en V2: EINVAL. Devuelve cero en éxito y actualiza nr_zones con la cantidad efectivamente entregada y flags con CAPACITY; el valor de entrada CACHED no tiene por qué reaparecer. No atribuir privilegio CAP_SYS_ADMIN adicional a esa ruta de informe: se opera sobre un descriptor de bloque y siguen vigentes permisos de apertura e ioctl, LSM y controles del dispositivo.

## 3. Trazado de bloques: formato 2

BLKTRACESETUP permanece ligado a registros de versión 0x07; BLKTRACESETUP2 selecciona versión 0x08 con magic correspondiente. El setup legacy tiene nombre de 32 bytes y máscara de 16 bits; el nuevo nombre tiene 64 bytes, act_mask 64 bits, buf_size y buf_nr de 32 bits, límites LBA de 64 bits, pid y flags de 32 bits y once palabras reservadas de 64 bits (192 bytes en total). El registro blk_io_trace2 tiene cabecera de 64 bytes frente a los 48 del formato legacy en x86-64, con campo action de 64 bits y 12 bytes de padding; la longitud PDU se mantiene como campo, no incluir el PDU en el tamaño fijo. Se añaden categorías de bits 16–22 para operaciones de zonas y write zeroes, y acciones de zone plug/unplug. La constante fuente BLK_TC_END se sustituye por BLK_TC_END_V1 y BLK_TC_END_V2; esto puede afectar a recompilación, sin cambiar por sí solo todos los códigos de eventos antiguos.

En la ruta setup2 se rechazan buffers cero y flags no cero (EINVAL), copias fallidas (EFAULT), otro trazado activo (EBUSY), falta de debugfs y errores de memoria. El handler no comprueba todos los reservados en ese camino: inicializarlos a cero sin inferir su significado futuro. Los controles de dispositivo, LSM y permisos de debugfs siguen independientes. SETUP no inicia por sí solo el trazado; START, STOP y TEARDOWN siguen siendo operaciones separadas.

La salida de relay distingue ambos formatos; ftrace usa su propia ruta, no se debe confundir con el fichero relay. El parser debe identificar la versión y longitud del registro antes de leer action/PDU. Dependencia: CONFIG_BLK_DEV_IO_TRACE; sin soporte la ruta de fallback retorna ENOTTY. El código de destino descarta eventos de operaciones con nuevas categorías en la ruta de blktrace v1. Además, incluso para setup2 una máscara act_mask=0 se sustituye por (u16)-1, por lo que no demuestra selección automática de todos los bits de categorías nuevas.

**Candidato a regresión de ABI compat:** compat_blk_trace_setup copiaba solo el nombre legacy (32 bytes) a usuario en la base. En destino la variable de trabajo se sustituye por blk_user_trace_setup2 y la longitud de copia se obtiene de su nombre de 64 bytes, aunque la entrada sigue usando compat_blk_user_trace_setup. Se amplía la copia más allá del campo de nombre de 32 bytes, hacia los campos contiguos de la estructura legacy. Esto exige prueba de conservación de dichos campos en i386 sobre x86-64; no se ha demostrado escritura más allá del argumento completo ni se afirma una vulnerabilidad explotable. No se debe utilizar la conformidad del setup nativo para certificar el camino compat.

## 4. Reinicio asíncrono de zonas

El nuevo comando BLOCK_URING_CMD_ZONE_RESET_ALL despacha desde blkdev_uring_cmd. A diferencia de la consulta, modifica el estado del dispositivo y puede invalidar datos. Requiere descriptor abierto con escritura (EBADF de otro modo), dispositivo no de solo lectura (EPERM) y zonificado (EOPNOTSUPP de otro modo). El comando no admite rango parcial; valida también campos SQE no utilizados. Invalida caché de páginas del dispositivo y emite una operación BIO de reset global; la terminación se transmite por CQE. La ruta ahora añade otra operación al uring_cmd ya existente, no una syscall. Las comprobaciones de seguridad de uring_cmd y del dispositivo siguen aplicándose. No se propone ejecutar esta operación sobre discos reales del usuario.

## 5. Pruebas pendientes

Comprobar informes V1 y V2 con ambas opciones de caché, descriptores, retornos y estados agrupados; layout y decodificación de blktrace v1/v2, máscara 0, categorías nuevas y ruta compat con detector de límites; disponibilidad de debugfs; uring_cmd en dispositivo zonificado virtual y descartable con permisos y configuración conocidos. El comportamiento de NVMe/SCSI y dispositivos reales no se certifica con esta ficha.

## Fuentes primarias

- `include/uapi/linux/fs.h`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/fs.h) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/fs.h).
- `include/uapi/linux/blkzoned.h`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/blkzoned.h) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/blkzoned.h).
- `include/uapi/linux/blkdev.h`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/blkdev.h) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/blkdev.h).
- `include/uapi/linux/blktrace_api.h`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/blktrace_api.h) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/blktrace_api.h).
- `block/ioctl.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/block/ioctl.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/block/ioctl.c).
- `block/blk-zoned.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/block/blk-zoned.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/block/blk-zoned.c).
- `block/fops.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/block/fops.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/block/fops.c).
- `kernel/trace/blktrace.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/kernel/trace/blktrace.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/kernel/trace/blktrace.c).
- `include/linux/blktrace_api.h`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/blktrace_api.h) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/blktrace_api.h).

## Continuación: lote 014

[URING_CMD y NVMe](io-uring-cmd-nvme.md) conserva distinción de tipo/ordinal/estructura. [ublk control](ublk-control.md), [batch](ublk-batch.md) y [memoria e integridad](ublk-datos.md) documentan un protocolo independiente de bloques con seis comandos nuevos y nuevos flags negociables. No se extrapola BLOCK_URING_CMD_ZONE_RESET_ALL a los cmd_op de dichos controladores.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->

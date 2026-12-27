# fs-verity y notificación de cuota: integridad y observación

> [Índice semántico](README.md) · [Evidencia lote 017](lote-017.json) · [fscrypt](fscrypt-politica.md) · [TTY](tty-consolas.md)

## L017-P — FS_IOC_ENABLE_VERITY y vida de la información de verificación

include/uapi/linux/fsverity.h es idéntico por blob. En destino, el estado fsverity_info pasa del puntero asociado al inode a una tabla hash por inode. enable.c inserta la información **antes** de llamar a end_enable_verity, de modo que quede disponible cuando se active S_VERITY. Si la inserción falla, libera la información y entra en rollback; si el último paso falla, el código elimina la entrada salvo la guarda de advertencia por estado incompatible. Se conserva serialización inicial y final por inode, prohibición de escrituras durante construcción del Merkle tree y callbacks del filesystem. La inserción añade un punto de error que no era una operación separada con retorno en la publicación anterior. En apertura, ensure_verity_info trata inserciones concurrentes, reutiliza información existente y propaga error de inserción; retirada utiliza rhashtable_remove y liberación diferida RCU. No prometer que el retorno de error revierta todos los efectos del filesystem ni demostrar corrección de toda carrera. Se añaden trazas de habilitación/árbol finalizado; disponibilidad depende del perfil.

## L017-Q — FS_IOC_MEASURE_VERITY y contenido verificado

La función fsverity_ioctl_measure se mantiene textualmente en measure.c: exige lectura FMODE_READ (EBADF), info de verity (ENODATA), obtiene digest_size (EFAULT), devuelve EOVERFLOW si no hay capacidad suficiente y copia cabecera y digest en dos pasos (EFAULT en cualquiera). Una parte de la salida puede estar escrita aunque se devuelva error. No confundir digest de verity con autorización para abrir el fichero o certificación de procedencia. La obtención de información cambia en la dependencia open.c/headers; open.c precalcula zero_digest y verify.c añade readahead de hashes y trazas de los bloques verificados. La función BPF de medida cambia a puntero dynptr const y elimina KF_TRUSTED_ARGS en sus flags BTF; no es un ioctl nuevo y las condiciones del verificador BPF quedan pendientes de cotejo separado. No afirmar equivalencia integral de integridad criptográfica o lecturas sin pruebas.

## L017-R — Avisos de cuota por TTY

fs/quota/dquot.c elimina el código CONFIG_PRINT_QUOTA_WARNING que emitía mensajes directamente al TTY de control de un proceso en determinados avisos de cuota, junto con tty_write_message de tty_io.c. En flush_warnings se mantiene quota_send_warning por netlink; no se deduce entrega a cualquier proceso o que la cuota deje de aplicarse. El cambio de canal es externamente observable para scripts/usuarios dependientes del texto en terminal si la opción previa estaba habilitada. La desaparición de ese camino no cambia por sí sola el contrato de números de quotactl o la semántica de límites. Deben verificarse configuración, mecanismo de notificación de userland y preexistencia de alertas a través de otros canales.

**Ensayos pendientes:** medida con fd sin lectura y capacidad insuficiente, copia parcial, activación con lectores concurrentes y fallos de asignación/rollback en FS de prueba, hash y lectura validada sobre datos conocidos, evento BPF en el entorno específico; cuota con avisos configurados y receptor netlink en imagen descartable. No se han ejecutado ensayos ni validado firmas de archivos.

## Fuentes fijadas

| Ruta | Base | Destino |
|---|---|---|
| `drivers/tty/tty_io.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/tty/tty_io.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/tty/tty_io.c) |
| `fs/quota/dquot.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/fs/quota/dquot.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/quota/dquot.c) |
| `fs/verity/enable.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/fs/verity/enable.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/verity/enable.c) |
| `fs/verity/fsverity_private.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/fs/verity/fsverity_private.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/verity/fsverity_private.h) |
| `fs/verity/measure.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/fs/verity/measure.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/verity/measure.c) |
| `fs/verity/open.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/fs/verity/open.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/verity/open.c) |
| `fs/verity/verify.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/fs/verity/verify.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/verity/verify.c) |
| `include/linux/fsverity.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/fsverity.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/fsverity.h) |
| `include/linux/tty.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/tty.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/tty.h) |
| `include/uapi/linux/fsverity.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/fsverity.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/fsverity.h) |

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->

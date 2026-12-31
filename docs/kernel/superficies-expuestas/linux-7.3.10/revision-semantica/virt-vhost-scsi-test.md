# Vhost SCSI y test: límites de recursos y finalización

> [Índice semántico](README.md) · [Manifiesto lote 045](lote-045.json) · [Cruce man-pages](man-pages-lote-045.md)

**Corte:** Linux 6.18.66 → 7.3.10; análisis estático focalizado. No acredita ejecución, compatibilidad o seguridad y no duplica mérito previo.

## L045-L — max_io_vqs: normalización en la escritura

**Estado:** cambio-de-configuracion-y-observacion-confirmado.

El parámetro max_io_vqs (0644, default 128) pasa de module_param_named y clamp local al abrir a callback kstrtouint: parseo erróneo se devuelve, >1024 se normaliza a 1024, cero a uno y WRITE_ONCE guarda valor; open usa READ_ONCE y suma colas de control/eventos. Antes el valor almacenado podía quedar fuera del intervalo y sólo la apertura ajustaba. No se afirma que un dispositivo existente cambie sus colas tras escritura. Contrastar carga/param sysfs, autoridad, concurrencia, recursos y límites.

Fuentes: `drivers/vhost/scsi.c`, `include/uapi/linux/virtio_scsi.h`.

## L045-M — Reserva de matrices y alcance de memoria

**Estado:** cambio-de-implementacion-con-fallo-potencial.

La matriz vs->vqs usa kvzalloc_objs frente a kmalloc_array con GFP_KERNEL|__GFP_ZERO; liberación tanto en error como release pasa a kvfree; otras reservas sustituyen tamaños explícitos por alocadores tipados. No garantiza éxito, rendimiento ni misma contigüidad física. Mantener compat, fallos de asignación, entorno y revisión de target.

Fuentes: `drivers/vhost/scsi.c`.

## L045-N — Finalización de SCSI y capacidad declarada del fabric

**Estado:** cambio-de-declaracion-confirmado.

vhost_scsi_ops incorpora default_compl_type=TARGET_QUEUE_COMPL y direct_compl_supp=1; target_core_fabric.h documenta que direct_compl_supp permite completar comandos exitosos sin exigir worker al llamar queue_data_in/queue_status/check_stop_free. Separar soporte declarado de modo realmente elegido; implementación del target core y controles configfs quedan por cotejar, no se afirma nueva operación UAPI. Ensayar selección, fallos, sincronización y carga.

Fuentes: `drivers/vhost/scsi.c`, `include/target/target_core_fabric.h`.

## L045-O — Backend test y representación local de features

**Estado:** equivalencia-localizada-de-representacion.

vhost-test usa vhost_test_bits con lista VHOST_FEATURES y VHOST_FEATURES_U64(...,0) en GET y validación SET; conserva -EOPNOTSUPP para bits fuera de soporte. SCSI agrega HOTPLUG/T10_PI a lista y reconstruye low word. Helper y transición general ya tratados L043-R, vhost-vsock en L025-I; aquí sólo comprobación localizada en proveedores test/SCSI distintos. No afirmar palabras superiores disponibles por ioctl ni compat certificada. Kconfig, Makefile, UAPI vhost y virtio-scsi idénticos; ensayar máscaras y perfiles.

Fuentes: `drivers/vhost/test.c`, `drivers/vhost/scsi.c`, `drivers/vhost/vhost.h`, `include/uapi/linux/vhost.h`, `include/uapi/linux/virtio_scsi.h`, `drivers/vhost/Kconfig`, `drivers/vhost/Makefile`.

## Fuentes fijadas

| Ruta | Base | Destino |
|---|---|---|
| `drivers/vhost/Kconfig` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/vhost/Kconfig) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/vhost/Kconfig) |
| `drivers/vhost/Makefile` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/vhost/Makefile) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/vhost/Makefile) |
| `drivers/vhost/scsi.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/vhost/scsi.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/vhost/scsi.c) |
| `drivers/vhost/test.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/vhost/test.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/vhost/test.c) |
| `drivers/vhost/vhost.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/vhost/vhost.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/vhost/vhost.h) |
| `include/target/target_core_fabric.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/target/target_core_fabric.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/target/target_core_fabric.h) |
| `include/uapi/linux/vhost.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/vhost.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/vhost.h) |
| `include/uapi/linux/virtio_scsi.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/virtio_scsi.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/virtio_scsi.h) |

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->

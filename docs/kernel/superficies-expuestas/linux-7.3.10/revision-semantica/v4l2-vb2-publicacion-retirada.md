# V4L2 / VB2: publicación, retirada y cancelación de búferes

> [Índice semántico](README.md) · [Inicio de maGNUx](../../../../../README.md) · [Manifiesto 064](lote-064.json) · [Cruce man-pages](man-pages-lote-064.md)

**01-01-2027 · Linux 6.18.66 → 7.3.10.** Contraste estático focalizado. No acredita ejecución, revisión textual integral ni reacción de firmware/hardware. No repite 060–063.

## L064-A — Asignación frente a publicación de búferes

**Clasificación:** modificación de visibilidad interna.

En base vb2_queue_add_buffer escribe puntero, índice y cola y activa el bit de publicación antes de la inicialización de memoria y del callback buf_init. En destino separa almacenamiento de publicación mediante vb2_queue_publish_buffers bajo mmap_lock; los lectores que usan vb2_get_buffer solo acceden a entradas con bit activo. REQBUFS y CREATE_BUFS publican tras aceptar el número efectivamente asignado. No es una nueva UAPI; el acceso por índice no adquiere referencia de vida. No se presupone que todo lector respete el contrato de acceso.

**Evidencia:** [videobuf2-core.c · 6.18.66 · L431-L467](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/media/common/videobuf2/videobuf2-core.c#L431-L467) · [videobuf2-core.c · 7.3.10 · L432-L493](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/common/videobuf2/videobuf2-core.c#L432-L493) · [videobuf2-core.c · 7.3.10 · L530-L584](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/common/videobuf2/videobuf2-core.c#L530-L584) · [videobuf2-core.c · 7.3.10 · L998-L1064](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/common/videobuf2/videobuf2-core.c#L998-L1064) · [videobuf2-core.c · 7.3.10 · L1132-L1189](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/common/videobuf2/videobuf2-core.c#L1132-L1189) · [videobuf2-core.h · 7.3.10 · L564-L573](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/media/videobuf2-core.h#L564-L573) · [videobuf2-core.h · 7.3.10 · L1274-L1294](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/media/videobuf2-core.h#L1274-L1294).

**Verificación pendiente:** Ensayar asignación concurrente con QUERYBUF, mmap y lectores del proveedor; inspeccionar usos directos de bufs[], sincronización y duración de punteros. Forzar fallo de init y aceptación parcial.

## L064-B — Deshacer asignación no publicada

**Clasificación:** modificación de limpieza y tratamiento de error.

El destino busca la entrada directamente en q->bufs[] para limpiar aun si no tiene bit publicado; verifica q->bufs no nulo, invoca cleanup si procede, libera memoria y quita puntero y bit antes de kfree. Si no queda ningún búfer visible reinicia tipo de memoria y lista. Tras rechazo de queue_setup, REQBUFS preserva ret; CREATE_BUFS retorna ENOMEM en ese recorrido, comportamiento ya presente. No atribuir al bitmap una garantía global de vida ni afirmar equivalencia entre error de capacidad y error del proveedor.

**Evidencia:** [videobuf2-core.c · 6.18.66 · L580-L609](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/media/common/videobuf2/videobuf2-core.c#L580-L609) · [videobuf2-core.c · 6.18.66 · L1006-L1024](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/media/common/videobuf2/videobuf2-core.c#L1006-L1024) · [videobuf2-core.c · 6.18.66 · L1131-L1149](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/media/common/videobuf2/videobuf2-core.c#L1131-L1149) · [videobuf2-core.c · 7.3.10 · L476-L480](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/common/videobuf2/videobuf2-core.c#L476-L480) · [videobuf2-core.c · 7.3.10 · L595-L642](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/common/videobuf2/videobuf2-core.c#L595-L642) · [videobuf2-core.c · 7.3.10 · L719-L734](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/common/videobuf2/videobuf2-core.c#L719-L734) · [videobuf2-core.c · 7.3.10 · L1041-L1055](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/common/videobuf2/videobuf2-core.c#L1041-L1055) · [videobuf2-core.c · 7.3.10 · L1168-L1182](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/common/videobuf2/videobuf2-core.c#L1168-L1182).

**Verificación pendiente:** Inyectar rechazo de segunda llamada queue_setup, ausencia de almacenamiento, MMAP/USERPTR/DMABUF y conservación de búferes antiguos; observar propagación del errno e invariantes de reservas.

## L064-C — Admisión al ioctl REMOVE_BUFS

**Clasificación:** contrato previo conservado y corrección documental.

El número ioctl 104 y capacidad SUPPORTS_REMOVE_BUFS ya existían. El manual solo cambia forma de enlace de referencia; la función de despacho requiere callback o retorna ENOTTY. El helper VB2 valida el tipo antes del caso count=0; ese caso retorna 0 sin comprobar propiedad/fileio. Para count positivo comprueba cola ocupada y fileio; el core examina límites y todos los índices en estado DEQUEUED antes de modificar. No convertir éxito de operación vacía en autorización de retirada real, ni equiparar el helper con todos los drivers.

**Evidencia:** [vidioc-remove-bufs.rst · 6.18.66 · L34-L68](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/Documentation/userspace-api/media/v4l/vidioc-remove-bufs.rst#L34-L68) · [vidioc-remove-bufs.rst · 7.3.10 · L34-L85](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/Documentation/userspace-api/media/v4l/vidioc-remove-bufs.rst#L34-L85) · [videodev2.h · 6.18.66 · L1097-L1105](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/videodev2.h#L1097-L1105) · [videodev2.h · 6.18.66 · L2815-L2818](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/videodev2.h#L2815-L2818) · [videodev2.h · 7.3.10 · L2825-L2829](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/videodev2.h#L2825-L2829) · [v4l2-ioctl.c · 7.3.10 · L2239-L2248](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/v4l2-core/v4l2-ioctl.c#L2239-L2248) · [videobuf2-v4l2.c · 7.3.10 · L986-L1007](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/common/videobuf2/videobuf2-v4l2.c#L986-L1007) · [videobuf2-core.c · 7.3.10 · L1823-L1852](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/common/videobuf2/videobuf2-core.c#L1823-L1852).

**Verificación pendiente:** Comprobar soporte por proveedor, count=0 con tipo válido/inválido, índices extremos, huecos, estados, propiedad de fd y concurrencia. No repetir como nuevo el identificador de ioctl.

## L064-D — Cancelación previa a la liberación

**Clasificación:** modificación de ciclo de vida por búfer.

En base remove_bufs, tras validar todos, pasa directamente a __vb2_queue_free. En destino llama primero __vb2_buf_cancel a cada entrada; helper extraído de cancelación global. Lee estado de request bajo spinlock; si QUEUED llama buf_request_complete, termina sincronía de memoria, llama buf_finish si preparado, ejecuta dqbuf interno y libera asociaciones/referencias de request, borra request y timestamp copiado. Se conserva validación DEQUEUED previa: no significa que se puedan retirar arbitrariamente búferes en vuelo. No afirmar completitud universal de operaciones de proveedor por callback void.

**Evidencia:** [videobuf2-core.c · 6.18.66 · L1726-L1762](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/media/common/videobuf2/videobuf2-core.c#L1726-L1762) · [videobuf2-core.c · 7.3.10 · L1783-L1863](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/common/videobuf2/videobuf2-core.c#L1783-L1863) · [videobuf2-core.c · 7.3.10 · L2353-L2368](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/common/videobuf2/videobuf2-core.c#L2353-L2368).

**Verificación pendiente:** Ensayar PREPARE_BUF y retirada, solicitudes asociadas, contadores y callbacks exactamente una vez, error de segundo índice sin retirada parcial, DMA y concurrencia STREAMOFF.

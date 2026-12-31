# Virtio-fs: identidad, colas, datos y canal

> [Índice semántico](README.md) · [Manifiesto lote 046](lote-046.json) · [Cruce man-pages](man-pages-lote-046.md)

**Corte:** Linux 6.18.66 → 7.3.10; contraste estático focalizado. No acredita ejecución, seguridad, compatibilidad o autoridad efectiva. Separar hechos de implementación de comportamiento comprobado.

## L046-A — Vida del identificador de montaje y del dispositivo

**Estado:** cambio-de-vida-confirmado.

La etiqueta tag pasa de devm_kmalloc asociado a vdev a kmalloc, liberado por virtio_fs_ktype_release junto a vfs. El objeto puede sobrevivir a la retirada del dispositivo; no equiparar vida de identificador a disponibilidad de IO o derecho de montaje. El config UAPI virtio_fs permanece idéntico. Contrastar montaje/desmontaje, hot-unplug, referencias pendientes y error de alta.

Fuentes: `fs/fuse/virtio_fs.c`, `include/uapi/linux/virtio_fs.h`.

## L046-B — ENOSPC: inserción en cola bajo el mismo lock

**Estado:** cambio-de-concurrencia-y-progreso-confirmado.

Antes los llamantes de enqueue añadían a queued_reqs tras fallo -ENOSPC, una vez liberado lock. Ahora, bajo fsvq->lock, se libera argbuf, se pone NULL, se encola una sola vez y se incrementa in-flight si procede antes de abandonar lock; dispatch y send dejan de reencolar por su cuenta. La limpieza al salir evita tocar req después de -ENOSPC porque dispatch puede haberlo tomado. No implica progreso garantizado; ensayar saturación, callback simultáneo, contabilidad y desconexión.

Fuentes: `fs/fuse/virtio_fs.c`.

## L046-C — Reserva atómica fallida y continuidad de FORGET

**Estado:** cambio-de-error-y-reaccion-confirmado.

Si send obtiene -ENOMEM, con conexión activa entrega la solicitud a dispatch bajo lock, incrementa in-flight y programa worker, que reintenta con GFP_KERNEL; si no conectada retorna -ENOTCONN por vía de finalización. En el camino de FORGET descartado, se libera y devuelve 0 para que el worker continúe. Distinguir aceptación de reintento, descarte y conclusión de operación; no prometer éxito tras falta de memoria. Contrastar fallos persistentes, desconexión y orden.

Fuentes: `fs/fuse/virtio_fs.c`.

## L046-D — Respuesta no escrita y frontera de evidencia

**Estado:** cambio-de-datos-confirmado.

copy_args_to_argbuf calcula in_len y out_len por separado, asigna suma y pone a cero la región de respuesta. El comentario explicita que la longitud informada por used ring no demuestra que servidor haya escrito esa región. El cambio evita dejar bytes de heap anteriores en ese buffer de salida no escrito; no acredita toda la seguridad del protocolo ni la corrección del contenido. Contrastar respuestas parciales, longitudes, errores y datos de páginas excluidas de argbuf.

Fuentes: `fs/fuse/virtio_fs.c`.

## L046-E — Canal FUSE y referencias del proveedor

**Estado:** cambio-de-delegacion-confirmado.

Virtio-fs crea fuse_chan mediante fuse_chan_new, inicializa su iqueue y cede la propiedad a fuse_conn_init; instala dispositivos por fc->chan y usa fuse_dev_put al retirarlos. Identificación del superblock y teardown usan chan->iq.priv. Canal FUSE y cambios de protocolo 7.46 ya tratados en 006; aquí sólo aplicación a virtio-fs, no doble mérito del header común. Contrastar refcount, canales compartidos, eliminación, DAX y compat; comentario iomap_next no acredita cambio de contrato por sí.

Fuentes: `fs/fuse/virtio_fs.c`, `fs/fuse/dev.c`, `fs/fuse/fuse_i.h`, `include/uapi/linux/fuse.h`, `fs/fuse/Kconfig`.

## Fuentes fijadas

| Ruta | Base | Destino |
|---|---|---|
| `fs/fuse/Kconfig` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/fs/fuse/Kconfig) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/fuse/Kconfig) |
| `fs/fuse/dev.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/fs/fuse/dev.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/fuse/dev.c) |
| `fs/fuse/fuse_i.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/fs/fuse/fuse_i.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/fuse/fuse_i.h) |
| `fs/fuse/virtio_fs.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/fs/fuse/virtio_fs.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/fuse/virtio_fs.c) |
| `include/uapi/linux/fuse.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/fuse.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/fuse.h) |
| `include/uapi/linux/virtio_fs.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/virtio_fs.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/virtio_fs.h) |

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->

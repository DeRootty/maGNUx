# VDUSE: mensajes confirmados, suspensión y continuidad

> [Índice semántico](README.md) · [Manifiesto lote 044](lote-044.json) · [Cruce man-pages](man-pages-lote-044.md)

**Corte:** Linux 6.18.66 → 7.3.10. Cotejo estático focalizado; separar identidad UAPI, autoridad, observabilidad, implementación y pruebas. Sin ejecución ni certificación de compatibilidad; no duplicar acreditación de 019/020/038–041.

## L044-G — Reconocimiento de ready y fallo del proveedor

**Estado:** cambio-de-protocolo-y-reaccion-confirmado.

Negociada VDUSE_F_QUEUE_READY, set_vq_ready emite VDUSE_SET_VQ_READY con número y bool; vduse_dev_msg_sync asigna request_id, encola y espera respuesta, éxito solo VDUSE_REQ_RESULT_OK; error devuelve -EIO internamente y callback marca device broken en lugar de publicar ready. Esta reacción interna no debe atribuirse como errno de un ioctl. Estado ready bajo nuevo ready_lock, usado en get, kick, irq e info; al romper se despiertan solicitudes y quedan fallidas. Sin feature, actualización local preservada. Contrastar rechazo, timeout, respuesta tardía, reconexión, generación, solicitudes simultáneas y prueba de efecto final; no confundir ACK con éxito material.

Fuentes: `drivers/vdpa/vdpa_user/vduse_dev.c`, `include/uapi/linux/vduse.h`.

## L044-H — SUSPEND optativo, barreras de actividad y reinicio

**Estado:** cambio-de-fases-y-concurrencia-confirmado.

Con VDUSE_F_SUSPEND, vduse_vdpa_suspend pide VDUSE_SUSPEND y solo en éxito escribe suspended bajo rwsem, recorre kick_lock para esperar kicks que pasaron comprobación y cancela trabajos de inyección. Kick comprueba suspended antes de ready, irq/irqfd y queue_irq_work rechazan o retornan sin efecto si suspended (queue_irq_work -EINVAL cuando suspended o sin DRIVER_OK). Reset recorre dominios de bounce, limpia suspended, status, features, callbacks, ready, direcciones y referencias kickfd; flush_work después de soltar rwsem. No equiparar silencio de evento con suspensión completa ni garantizar ausencia de IRQ en todas rutas; contrastar in-flight, callback, reset/reconexión, bloqueo, perfil y fallos.

Fuentes: `drivers/vdpa/vdpa_user/vduse_dev.c`, `include/uapi/linux/vduse.h`, `include/linux/vdpa.h`.

## Fuentes fijadas

| Ruta | Base | Destino |
|---|---|---|
| `drivers/vdpa/vdpa_user/vduse_dev.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/vdpa/vdpa_user/vduse_dev.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/vdpa/vdpa_user/vduse_dev.c) |
| `include/linux/vdpa.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/vdpa.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/vdpa.h) |
| `include/uapi/linux/vduse.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/vduse.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/vduse.h) |

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->

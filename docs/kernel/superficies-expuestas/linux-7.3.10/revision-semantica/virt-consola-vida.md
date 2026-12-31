# Consola — cotejo diferencial Linux 6.18.66 → 7.3.10

> [Índice](README.md) · [Manifiesto 047](lote-047.json) · [Cruce man-pages](man-pages-lote-047.md)

**Estado:** estático focalizado. No ensayos, no prueba de hardware/host, no validación humana. Los contratos siguientes distinguen operación observable, protocolo y cambios internos.

## L047-A — Consola: admisión de TX y descarte durante freeze

**Clasificación:** cambio-observable-condicionado.

En __send_to_port(), el portdev se lee bajo outvq_lock; NULL devuelve cero, pm_freezing conserva in_count y libera el buffer sin encolarlo. put_chars() devuelve count anticipadamente si portdev es NULL o está congelado. En el corte anterior no existía esta puerta de PM. El contador de bytes enviados también puede aumentar en el camino de freeze interno. No confundir retorno positivo con entrega al host ni con impresión física. Los caminos write/splice transfieren propiedad al helper; su comportamiento depende del estado y del momento de la carrera.

**Fuentes:** `drivers/char/virtio_console.c` ([base](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/char/virtio_console.c) · [destino](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/char/virtio_console.c)).

**Prueba pendiente:** Medir write/splice y HVC antes/durante/después de PM y hot-unplug; cotejar retorno, cola, contador y recepción del host por separado.

## L047-B — Consola: propiedad y liberación de buffer TX

**Clasificación:** cambio-de-vida.

alloc_buf() recibe GFP explícito; put_chars usa GFP_ATOMIC, copia a port_buffer y transfiere propiedad al helper, que libera en error o retorno de buffer. En modo no bloqueante deja el buffer en la cola; si la cola se rompe durante espera, conserva el buffer hasta detach de remove_vqs. Antes el HVC liberaba su copia después del helper. El nuevo contrato de vida no constituye garantía de progreso: se mantiene bucle de espera hasta retorno o cola rota.

**Fuentes:** `drivers/char/virtio_console.c` ([base](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/char/virtio_console.c) · [destino](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/char/virtio_console.c)).

**Prueba pendiente:** Inyectar fallo de asignación, add_outbuf, cola rota, retorno tardío, comprobar liberación y ausencia de doble liberación; no asumir límite temporal.

## L047-C — Consola: orden de freeze y restauración multiport

**Clasificación:** cambio-de-orden.

virtcons_freeze() publica pm_freezing con release y sincroniza outvq_lock de cada puerto antes del reset. restore() reasigna colas de los puertos y rellena la cola de control después de recorrer la lista (antes se rellenaba antes); solo entonces libera el bloqueo de TX mediante store_release(false). init_vqs puede fallar; fill_queue no aporta prueba de entrega de cada puerto. Se limita la ventana de modificación de lista por PORT_REMOVE durante restauración, no acredita ausencia de todas las carreras.

**Fuentes:** `drivers/char/virtio_console.c` ([base](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/char/virtio_console.c) · [destino](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/char/virtio_console.c)).

**Prueba pendiente:** Suspend/resume con no_console_suspend, múltiples puertos, PORT_REMOVE y fallo de init_vqs/fill_queue; comprobar coherencia de listas, errores y recuperación.

## L047-D — Consola: hot-unplug y sondeo HVC diferido

**Clasificación:** cambio-de-concurrencia.

unplug_port coloca portdev=NULL bajo outvq_lock después de remove_port_data. in_intr deja de llamar hvc_poll con puntero de adaptador de vida no retenida; solo solicita hvc_kick si el puntero leído no es NULL/error. El sondeo se delega a khvcd y su lista serializada. No inferir latencia máxima, entrega o inmunidad total a UAF.

**Fuentes:** `drivers/char/virtio_console.c` ([base](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/char/virtio_console.c) · [destino](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/char/virtio_console.c)); `drivers/tty/hvc/hvc_console.c` ([base](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/tty/hvc/hvc_console.c) · [destino](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/tty/hvc/hvc_console.c)).

**Prueba pendiente:** Concurrencia de callback RX, retirada del puerto, lectura HVC y cierre; verificar vida, wakeup y orden.

## L047-E — Consola: representación diagnóstica y UAPI

**Clasificación:** diagnostico-sin-delta-uapi.

Dos trazas de id de paquete de control pasan a virtio32_to_cpu. La cabecera pública solo corrige el comentario columns; campos y constantes no cambian en el par. No se acredita cambio del formato de protocolo ni una nueva operación.

**Fuentes:** `drivers/char/virtio_console.c` ([base](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/char/virtio_console.c) · [destino](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/char/virtio_console.c)); `include/uapi/linux/virtio_console.h` ([base](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/virtio_console.h) · [destino](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/virtio_console.h)).

**Prueba pendiente:** Contrastar traza de índice inválido con codificación del transporte, endianidad y límites de puerto.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->

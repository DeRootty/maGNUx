# GPIO: UAPI estable, desregistro y evidencia de eventos

**Lote 050 — Linux 6.18.66 → 7.3.10.** Cotejo estático de extremos fijados; [manifiesto](lote-050.json) · [índice](README.md) · [cruce man-pages](man-pages-lote-050.md).

El contrato observable depende del proveedor, del estado y del perfil. Lo documentado aquí no es un resultado experimental ni adjudica competencias maGNUx. Las consultas de un solo extremo se contrastan con integración y documentación; no se infiere ausencia por error de consulta.

## L050-J — Declaraciones y disponibilidad de nodo GPIO

**Clasificación:** contexto-con-cambio-de-apertura.

La cabecera GPIO y documento chardev conservan blobs, el índice retira únicamente bloque de índice HTML; la documentación obsolete y sysfs-gpio queda igual. gpio_chrdev_open retira comprobación temprana chip bajo SRCU; chardev se registra con gc y se retira al final del camino gpiochip_remove. Existencia de nodo o éxito de open durante carrera no garantiza chip operativo, ni se afirma que open tenga éxito tras retirada del nodo. Legacy sysfs mantiene registro/parent preferente y libera nombre al unexport.

**Evidencia:**
- `include/uapi/linux/gpio.h`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/gpio.h) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/gpio.h).
- `Documentation/userspace-api/gpio/index.rst`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/Documentation/userspace-api/gpio/index.rst) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/Documentation/userspace-api/gpio/index.rst).
- `Documentation/userspace-api/gpio/chardev.rst`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/Documentation/userspace-api/gpio/chardev.rst) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/Documentation/userspace-api/gpio/chardev.rst).
- `Documentation/userspace-api/gpio/obsolete.rst`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/Documentation/userspace-api/gpio/obsolete.rst) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/Documentation/userspace-api/gpio/obsolete.rst).
- `Documentation/ABI/obsolete/sysfs-gpio`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/Documentation/ABI/obsolete/sysfs-gpio) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/Documentation/ABI/obsolete/sysfs-gpio).
- `drivers/gpio/gpiolib-cdev.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/gpio/gpiolib-cdev.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/gpio/gpiolib-cdev.c).
- `drivers/gpio/gpiolib.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/gpio/gpiolib.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/gpio/gpiolib.c).
- `drivers/gpio/gpiolib-sysfs.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/gpio/gpiolib-sysfs.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/gpio/gpiolib-sysfs.c).

**Verificación pendiente:** Probar apertura y operaciones antes/durante/después de retirada, perfiles v1/v2 y sysfs, ACL/LSM, compat y permisos.

## L050-K — Lectura bloqueada, despertar y retirada del chip

**Clasificación:** cambio-de-read-y-observacion.

V2 linereq_read, v1 lineevent_read y lectura de cambios de información verifican chip mediante SRCU breve, dejan de mantener sección SRCU al dormir y esperan evento o puntero chip nulo. Despertar sin evento devuelve -ENODEV, al principio si chip nulo también; si había datos puede retornar bytes ya obtenidos o consumir cola tras inicio. Se conserva -EAGAIN en no bloqueante si vacío después de comprobación, -EINVAL por tamaño insuficiente y copy_to_user posterior a extracción con -EFAULT. poll comprueba chip nulo y devuelve EPOLLHUP|EPOLLERR; notificador despierta con EPOLLIN|EPOLLERR. No equiparar despertar con evento disponible ni lectura con efecto físico.

**Evidencia:**
- `drivers/gpio/gpiolib-cdev.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/gpio/gpiolib-cdev.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/gpio/gpiolib-cdev.c).
- `drivers/gpio/gpiolib.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/gpio/gpiolib.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/gpio/gpiolib.c).
- `include/uapi/linux/gpio.h`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/gpio.h) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/gpio.h).

**Verificación pendiente:** Ejecutar read bloqueante sin flanco al retirar, no bloqueante, señales, cola parcial, v1 compat, info watch, poll/epoll y correlación de tiempos.

## L050-L — IRQ, notificación y referencias al desregistrar

**Clasificación:** cambio-de-restitucion.

En gpiochip_remove el core retira de lista, anula chip, sincroniza SRCU, notifica clientes para parar detectores (v2 config_mutex, v1 irq_lock), desmonta shared y libera restantes IRQ antes de retirar irqchip. El helper free_line_irq conserva etiqueta separada y condiciona liberación a IRQ con acción; se evita posponer hasta cierre de fd, cuando número podría reutilizarse. El workqueue de estado pasa a liberación final de gdev y srcu_barrier espera callbacks de etiquetas, no solo lectores. No probar ausencia de carreras ni propiedad del IRQ por número; API sysfs antigua conserva su camino separado.

**Evidencia:**
- `drivers/gpio/gpiolib-cdev.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/gpio/gpiolib-cdev.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/gpio/gpiolib-cdev.c).
- `drivers/gpio/gpiolib.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/gpio/gpiolib.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/gpio/gpiolib.c).
- `drivers/gpio/gpiolib.h`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/gpio/gpiolib.h) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/gpio/gpiolib.h).

**Verificación pendiente:** Hotplug, IRQ reutilizado, HTE/debounce, lectura/cierre simultáneos, notificación pendiente, balance de workqueue y referencias.

## L050-M — Clasificación de flanco, bits y observabilidad

**Clasificación:** cambio-de-reaccion.

V1 y v2 IRQ de ambos flancos y callback HTE que consultan nivel ahora abandonan la reacción de evento si el acceso devuelve error negativo, en vez de tratarlo como nivel. Debounce agenda en system_percpu_wq. Actualizaciones flags v1/v2 y free_commit pasan a máscara explícita (no copiar y sustituir toda palabra); desc_set_label serializa escritores con spinlock y libera etiqueta con SRCU. En lectura agregada comprueba capacidad del bitmap, y trace_gpio_value registra valor raw antes de invertir active-low en ruta cotejada; no identificar traza raw, valor lógico y estado eléctrico. Fallo de gpio_desc_to_lineinfo libera contexto de notificación.

**Evidencia:**
- `drivers/gpio/gpiolib-cdev.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/gpio/gpiolib-cdev.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/gpio/gpiolib-cdev.c).
- `drivers/gpio/gpiolib.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/gpio/gpiolib.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/gpio/gpiolib.c).
- `drivers/gpio/gpiolib.h`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/gpio/gpiolib.h) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/gpio/gpiolib.h).

**Verificación pendiente:** Errores backend, ambos flancos y reloj HTE, nivel activo bajo, pérdida/secuencia de eventos, modificación concurrente de flags/label, bitmap y traza.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->

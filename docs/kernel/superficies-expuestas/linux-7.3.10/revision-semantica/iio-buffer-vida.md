# IIO: layout de muestras, estado y restitución

**Lote 050 — Linux 6.18.66 → 7.3.10.** Cotejo estático de extremos fijados; [manifiesto](lote-050.json) · [índice](README.md) · [cruce man-pages](man-pages-lote-050.md).

El contrato observable depende del proveedor, del estado y del perfil. Lo documentado aquí no es un resultado experimental ni adjudica competencias maGNUx. Las consultas de un solo extremo se contrastan con integración y documentación; no se infiere ausencia por error de consulta.

## L050-D — Tamaño de registro, padding y posición de timestamp

**Clasificación:** cambio-de-layout.

El almacenamiento por elemento pasa de multiplicar por repeat a multiplicar por su siguiente potencia de dos (para repeat > 1). Se computa alineación y tamaño final, y se conserva offset de timestamp en bytes antes del padding final; el helper de envío ya no presupone que ocupa los últimos ocho bytes del registro. La ruta que verifica actualizaciones inicializa config a cero; los fallos de cálculo se devuelven antes de configurar bytes_per_datum y en el cálculo de configuración. No deducir layout binario solo de la cabecera UAPI, cuyo blob es idéntico. Ejemplo aritmético no ejecutado: elemento de 16 bytes con timestamp a offset 16, tamaño final 32, no offset 24. Verificar coherencia demux y proveedor.

**Evidencia:**
- `drivers/iio/industrialio-buffer.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/iio/industrialio-buffer.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/iio/industrialio-buffer.c).
- `include/linux/iio/iio.h`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/iio/iio.h) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/iio/iio.h).
- `include/linux/iio/buffer.h`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/iio/buffer.h) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/iio/buffer.h).
- `include/uapi/linux/iio/buffer.h`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/iio/buffer.h) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/iio/buffer.h).
- `Documentation/ABI/testing/sysfs-bus-iio`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/Documentation/ABI/testing/sysfs-bus-iio) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/Documentation/ABI/testing/sysfs-bus-iio).

**Verificación pendiente:** Matriz repeat 1/2/3/4, elementos de alineaciones dispares, timestamp activo/inactivo, múltiples buffers, lectura por cliente previo/nuevo, fallos de scan_type. No afirmar prueba ejecutada.

## L050-E — Modo directo/buffer, disparador y DMA-BUF

**Clasificación:** cambio-de-vida-interno-con-efecto-potencial.

Se centraliza mlock en __iio_dev_mode_lock/unlock, helpers de claim directo y try_claim_buffer_mode con retorno bool y guardas cleanup opcionales. Cros EC adapta el consumidor y mantiene descarte cuando no hay buffer activo. Trigger inicializa struct device después de recursos de IRQ y pasa devres a devm_add_action_or_reset; contraste de ruta de error por liberar. DMA-BUF detach sustituye secuencia lock/unmap/unlock por unmap_attachment_unlocked; no atribuir un delta de ioctl, estructuras ni garantías de fences solo al helper. En envío unaligned se anota contexto sleep y se añade might_sleep. No certificar compat de módulos, concurrencia ni hardware.

**Evidencia:**
- `drivers/iio/industrialio-core.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/iio/industrialio-core.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/iio/industrialio-core.c).
- `drivers/iio/industrialio-buffer.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/iio/industrialio-buffer.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/iio/industrialio-buffer.c).
- `drivers/iio/industrialio-trigger.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/iio/industrialio-trigger.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/iio/industrialio-trigger.c).
- `include/linux/iio/iio.h`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/iio/iio.h) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/iio/iio.h).
- `include/linux/iio/buffer.h`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/iio/buffer.h) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/iio/buffer.h).
- `include/uapi/linux/iio/buffer.h`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/iio/buffer.h) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/iio/buffer.h).
- `drivers/iio/common/cros_ec_sensors/cros_ec_sensors_core.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/iio/common/cros_ec_sensors/cros_ec_sensors_core.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/iio/common/cros_ec_sensors/cros_ec_sensors_core.c).

**Verificación pendiente:** Probar transición buffer/directo, fracaso de reserva IRQ/devres, release, importación DMA-BUF, fences, modo bloqueante y desconexión.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->

# IIO: tipos, representación y precisión de atributos

**Lote 050 — Linux 6.18.66 → 7.3.10.** Cotejo estático de extremos fijados; [manifiesto](lote-050.json) · [índice](README.md) · [cruce man-pages](man-pages-lote-050.md).

El contrato observable depende del proveedor, del estado y del perfil. Lo documentado aquí no es un resultado experimental ni adjudica competencias maGNUx. Las consultas de un solo extremo se contrastan con integración y documentación; no se infiere ausencia por error de consulta.

## L050-A — Magnitudes, modificadores y atributos de evento

**Clasificación:** cambio-uapi-y-documentacion.

Se añaden al final del enum IIO_COVERAGE y IIO_VOLUMEFLOW, y al final de modificadores IIO_MOD_QUATERNION_AXIS; el núcleo registra coverage/volumeflow/quaternionaxis. Los valores anteriores del enum no se desplazan en el texto cotejado. Los eventos UAPI conservan blob; aparece IIO_EV_INFO_SCALE con sufijo scale en la composición interna. El ABI documenta cobertura porcentual, eje de cuaternión y sus restricciones, caudal en m³/s, nuevos nombres de umbral/aceleración, valores/períodos disponibles y modos resistivos. En estas últimas familias no se acreditan todos los proveedores: una entrada documental con KernelVersion anterior al corte puede ser documentación tardía y no operación que nazca ahora.

**Evidencia:**
- `include/uapi/linux/iio/types.h`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/iio/types.h) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/iio/types.h).
- `drivers/iio/industrialio-core.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/iio/industrialio-core.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/iio/industrialio-core.c).
- `drivers/iio/industrialio-event.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/iio/industrialio-event.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/iio/industrialio-event.c).
- `include/linux/iio/types.h`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/iio/types.h) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/iio/types.h).
- `include/linux/iio/iio.h`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/iio/iio.h) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/iio/iio.h).
- `Documentation/ABI/testing/sysfs-bus-iio`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/Documentation/ABI/testing/sysfs-bus-iio) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/Documentation/ABI/testing/sysfs-bus-iio).
- `include/uapi/linux/iio/events.h`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/iio/events.h) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/iio/events.h).

**Verificación pendiente:** Contrastar numéricos, generadores de nombre, atributos realmente expuestos por proveedor, rango/escala, composición de código de evento y compat; proveedor de coverage/cuaternión/eventos/DAC pendiente.

## L050-B — Formato de muestra en punto flotante

**Clasificación:** cambio-de-representacion.

La estructura interna scan_type comparte mediante unión el campo sign (compatibilidad de fuente para drivers) y format; incorpora f para IEEE 754. El atributo _type sigue imprimiendo ese carácter, también endian, bits, storagebits, repeat (Xn) y shift. Se amplía la gramática documental antes limitada a s/u. No implica cálculo flotante en kernel, nueva syscall ni que todo dispositivo emita float.

**Evidencia:**
- `include/linux/iio/iio.h`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/iio/iio.h) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/iio/iio.h).
- `drivers/iio/industrialio-buffer.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/iio/industrialio-buffer.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/iio/industrialio-buffer.c).
- `Documentation/ABI/testing/sysfs-bus-iio`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/Documentation/ABI/testing/sysfs-bus-iio) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/Documentation/ABI/testing/sysfs-bus-iio).

**Verificación pendiente:** Verificar proveedor que declare f, endian, binary16/otras anchuras soportadas, parser de usuario previo y destino, padding/repeticiones.

## L050-C — Decimal fijo de 64 bits en sysfs

**Clasificación:** cambio-de-codificacion-y-entrada.

IIO_VAL_DECIMAL64_MILLI/MICRO/NANO/PICO/FEMTO introducen escalas de 3/6/9/12/15 dígitos, composición y descomposición signed64 mediante dos palabras. El formateo divide por potencia de diez, emite signo incluso para valores negativos de magnitud menor que uno y rellena fracción. La escritura, si el proveedor declara ese formato, usa kstrtodec64: truncamiento de dígitos sobrantes, ceros implícitos y errores -ERANGE/-EINVAL en el parser; la operación final depende de write_raw. No confundir valor escrito, su formato, precisión efectiva ni exactitud del sensor; no certificar todos los llamantes de kstrtox.

**Evidencia:**
- `include/linux/iio/types.h`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/iio/types.h) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/iio/types.h).
- `drivers/iio/industrialio-core.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/iio/industrialio-core.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/iio/industrialio-core.c).
- `lib/kstrtox.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/lib/kstrtox.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/lib/kstrtox.c).

**Verificación pendiente:** Probar cero, signo, límites signed64, desbordamiento, truncado, atributos con y sin write_raw, equivalencia readback.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->

# IIO: caudal, calibración y frecuencia

**Lote 050 — Linux 6.18.66 → 7.3.10.** Cotejo estático de extremos fijados; [manifiesto](lote-050.json) · [índice](README.md) · [cruce man-pages](man-pages-lote-050.md).

El contrato observable depende del proveedor, del estado y del perfil. Lo documentado aquí no es un resultado experimental ni adjudica competencias maGNUx. Las consultas de un solo extremo se contrastan con integración y documentación; no se infiere ausencia por error de consulta.

## L050-F — Proveedor SLF3S: admisión, identidad y medición

**Clasificación:** incorporacion-proveedor.

El enlace de compilación de flow aparece en ambos ficheros principales y el subdirectorio incorpora SENSIRION_SLF3S (I2C, CRC8). Proveedor de modo directo publica caudal y temperatura raw/scale. Identificación via lectura de bloque con CRC de cada palabra y subtipo: prevalece subtipo conocido sobre firmware, desconocido puede usar match de firmware con aviso; si no existe alternativa falla -ENODEV. Byte de familia inesperado se anota, no es rechazo por sí solo. Muestra consume dos valores s16 big endian con CRC y longitud exacta, no el tercer word de status. Escala de caudal usa FEMTO fijo, temperatura en miligrados. CRC/identidad/longitud no prueban calibración, autenticidad ni estado de salud.

**Evidencia:**
- `drivers/iio/Kconfig`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/iio/Kconfig) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/iio/Kconfig).
- `drivers/iio/Makefile`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/iio/Makefile) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/iio/Makefile).
- `drivers/iio/flow/Kconfig`: [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/iio/flow/Kconfig).
- `drivers/iio/flow/Makefile`: [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/iio/flow/Makefile).
- `drivers/iio/flow/slf3s.c`: [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/iio/flow/slf3s.c).
- `Documentation/ABI/testing/sysfs-bus-iio`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/Documentation/ABI/testing/sysfs-bus-iio) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/Documentation/ABI/testing/sysfs-bus-iio).
- `Documentation/ABI/testing/sysfs-bus-iio-flow`: [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/Documentation/ABI/testing/sysfs-bus-iio-flow).
- `drivers/iio/industrialio-core.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/iio/industrialio-core.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/iio/industrialio-core.c).
- `include/linux/iio/types.h`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/iio/types.h) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/iio/types.h).

**Verificación pendiente:** Probar detección con subtipo inesperado, CRC y lectura parcial, presencia de status no leído, exactitud de unidades y escala por variante, configuración I2C/regulador, perfil.

## L050-G — Medio de calibración y recuperación parcial

**Clasificación:** incorporacion-y-restitucion.

medium y medium_available exponen water/ipa; lectura devuelve estado sf->medium cacheado, escritura detiene medición e intenta iniciar con nuevo medio bajo mutex; actualiza el cache tras éxito. Si falla inicio, intenta reiniciar con el medio anterior; si también falla emite aviso y conserva el error original/cache anterior. En suspend detiene antes de apagar regulador; resume habilita, espera y reinicia con medio recordado; si el último paso falla, no se ve restitución del regulador en esa función. No asumir correspondencia entre medio nominal y fluido real, lecturas disponibles o compensación exitosa.

**Evidencia:**
- `drivers/iio/Kconfig`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/iio/Kconfig) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/iio/Kconfig).
- `drivers/iio/Makefile`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/iio/Makefile) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/iio/Makefile).
- `drivers/iio/flow/Kconfig`: [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/iio/flow/Kconfig).
- `drivers/iio/flow/Makefile`: [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/iio/flow/Makefile).
- `drivers/iio/flow/slf3s.c`: [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/iio/flow/slf3s.c).
- `Documentation/ABI/testing/sysfs-bus-iio-flow`: [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/Documentation/ABI/testing/sysfs-bus-iio-flow).

**Verificación pendiente:** Inyectar fallo stop/start/restart, PM y regulador; distinguir estado cacheado del proceso físico, primera muestra válida y medio real.

## L050-H — Cros EC: entrada/salida de calibración y escala

**Clasificación:** cambio-de-operacion.

La escritura de calibrate ya no rechaza false: transmite enable al nuevo campo perform_calib del comando firmware. 1 ejecuta FOC o entra en modo; 0 sale o no actúa en FOC según documentación. Se actualiza cache de offsets en éxito del comando; se conserva retorno del error o longitud. CALIBSCALE usa sensor_scale.flags en lugar de sensor_offset.flags. No certificar que firmware de todos los modelos interprete el nuevo campo ni que aceptación implique calibración físicamente completada.

**Evidencia:**
- `drivers/iio/common/cros_ec_sensors/cros_ec_sensors_core.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/iio/common/cros_ec_sensors/cros_ec_sensors_core.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/iio/common/cros_ec_sensors/cros_ec_sensors_core.c).
- `drivers/iio/common/cros_ec_sensors/cros_ec_sensors.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/iio/common/cros_ec_sensors/cros_ec_sensors.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/iio/common/cros_ec_sensors/cros_ec_sensors.c).
- `include/linux/platform_data/cros_ec_commands.h`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/platform_data/cros_ec_commands.h) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/platform_data/cros_ec_commands.h).
- `Documentation/ABI/testing/sysfs-bus-iio-cros-ec`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/Documentation/ABI/testing/sysfs-bus-iio-cros-ec) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/Documentation/ABI/testing/sysfs-bus-iio-cros-ec).

**Verificación pendiente:** FW antiguo/nuevo, booleanos válidos y no, modo FOC y continuo, error, offsets y escala, confirmación externa de calibración.

## L050-I — Frecuencia, preferencia diferencial y texto AD7192

**Clasificación:** traslado-documental-y-cambio-acotado.

frequency_resolution se traslada de ficha ADF4350 a ABI general frequency; atributo sigue declarado en proveedor y se conserva el cálculo localizado de divisores. No retirada del atributo. Fallo de asignación pdata cambia -EINVAL a -ENOMEM en probe con fwnode. AD7192 corrige texto y comentario de registro, sustituye usleep_range por fsleep(500) tras reset; no incorporar operación por esa corrección. La preferencia documental diferencial para chips solo diferenciales no prueba renombrado efectivo de los canales de AD7192.

**Evidencia:**
- `Documentation/ABI/testing/sysfs-bus-iio-frequency`: [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/Documentation/ABI/testing/sysfs-bus-iio-frequency).
- `Documentation/ABI/testing/sysfs-bus-iio-frequency-adf4350`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/Documentation/ABI/testing/sysfs-bus-iio-frequency-adf4350) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/Documentation/ABI/testing/sysfs-bus-iio-frequency-adf4350).
- `drivers/iio/frequency/adf4350.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/iio/frequency/adf4350.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/iio/frequency/adf4350.c).
- `Documentation/ABI/testing/sysfs-bus-iio-adc-ad7192`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/Documentation/ABI/testing/sysfs-bus-iio-adc-ad7192) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/Documentation/ABI/testing/sysfs-bus-iio-adc-ad7192).
- `drivers/iio/adc/ad7192.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/iio/adc/ad7192.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/iio/adc/ad7192.c).
- `Documentation/ABI/testing/sysfs-bus-iio`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/Documentation/ABI/testing/sysfs-bus-iio) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/Documentation/ABI/testing/sysfs-bus-iio).

**Verificación pendiente:** Validar atributo de frecuencia/espaciado y PLL, fallo reserva/sonda y temporización de reset; localizar otros proveedores de preferencia diferencial.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->

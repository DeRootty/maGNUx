# RNG físico y Crypto API: traslados y retirada Exynos — Linux 6.18.66 → 7.3.10

> [Índice](README.md) · [Manifiesto 048](lote-048.json) · [Cruce man-pages](man-pages-lote-048.md)

**Estado:** estático focalizado. Se verifican blobs de los cortes fijados; consulta unilateral no prueba por sí sola inexistencia. No ensayos, no prueba de hardware/host, no validación humana. Los resultados distinguen retiro de integración, traslado, configuración, comportamiento de proveedor y superficie general.

## L048-H — Qualcomm RNG: traslado y configuración

**Clasificación:** traslado-confirmado-no-nueva-capacidad.

La pareja cruzada 6.18.66 drivers/crypto/qcom-rng.c → 7.3.10 drivers/char/hw_random/qcom-rng.c muestra que el proveedor ya registraba hwrng, con igual nombre de módulo y condiciones ARCH_QCOM || COMPILE_TEST y HW_RANDOM. El símbolo pasa de CRYPTO_DEV_QCOM_RNG a HW_RANDOM_QCOM, los Makefiles trasladan qcom-rng.o. Única diferencia textual del cuerpo recuperado: .of_match_table usa la tabla directa en vez de of_match_ptr. Las rutas cruzadas opuestas dieron 404. Clasificar como traslado de integración y referencia de configuración, no incorporar dos proveedores ni inferir equivalencia en perfiles sin OF. Una configuración antigua requiere revisar el nuevo símbolo.

**Fuentes:** `drivers/crypto/Kconfig` ([base](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/crypto/Kconfig) · [destino](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/crypto/Kconfig)); `drivers/crypto/Makefile` ([base](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/crypto/Makefile) · [destino](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/crypto/Makefile)); `drivers/crypto/qcom-rng.c` ([base](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/crypto/qcom-rng.c) · destino: consulta sin contenido); `drivers/char/hw_random/Kconfig` ([base](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/char/hw_random/Kconfig) · [destino](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/char/hw_random/Kconfig)); `drivers/char/hw_random/Makefile` ([base](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/char/hw_random/Makefile) · [destino](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/char/hw_random/Makefile)); `drivers/char/hw_random/qcom-rng.c` (base: consulta sin contenido · [destino](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/char/hw_random/qcom-rng.c)).

**Prueba pendiente:** Construir perfiles equivalentes con/sin OF/ACPI, verificar módulo, binding, sysfs y migración de configuración; no afirmar alias de configuración automático.

## L048-I — Qualcomm: dispositivo enlazado sin servicio de entropía

**Clasificación:** contrato-conservado-en-traslado.

qcom_rng_probe retorna cero sin registrar HWRNG cuando los datos de coincidencia no admiten TRNG: la unión al dispositivo se mantiene por el propósito comentado de evitar efectos en el estado del controlador de clocks (GCC), no del compilador GCC. PRNG/PRNG-EE y coincidencia ACPI QCOM8160 se distinguen de qcom,trng. Con soporte, el proveedor qcom_hwrng declara calidad 1024, controla clock y registra hwrng. El lector conserva sondeo sin usar wait y devuelve el error de timeout aunque haya copiado palabras al buffer interno. Estos comportamientos están ya en base, no se presentan como novedades de implementación; son necesarios para interpretar el traslado. El núcleo HWRNG no devuelve bytes no acreditados por el contador del proveedor de esa llamada.

**Fuentes:** `drivers/crypto/qcom-rng.c` ([base](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/crypto/qcom-rng.c) · destino: consulta sin contenido); `drivers/char/hw_random/qcom-rng.c` (base: consulta sin contenido · [destino](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/char/hw_random/qcom-rng.c)); `drivers/char/hw_random/core.c` ([base](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/char/hw_random/core.c) · [destino](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/char/hw_random/core.c)).

**Prueba pendiente:** Contrastar bind exitoso versus registro/rng_available, estados del clock, ausencia de servicio por match_data, no bloqueo y error parcial; no asumir garantía de entropía por nombre o valor de quality.

## L048-J — Xilinx Versal TRNG: traslado y dependencia de hash

**Clasificación:** traslado-con-delta-de-configuracion.

La pareja cruzada muestra proveedor existente con nombre HWRNG Xilinx Versal Crypto Engine TRNG y coincidencia OF xlnx,versal-trng. Se retira CRYPTO_DEV_XILINX_TRNG de crypto (que seleccionaba HW_RANDOM) y se incorpora HW_RANDOM_XILINX dentro del menú HW_RANDOM, con select CRYPTO_LIB_SHA512. El objeto conservado xilinx-trng.o se mueve del Makefile de crypto/xilinx al de hw_random. Dependencia ZYNQMP_FIRMWARE || COMPILE_TEST permanece. Rutas cruzadas opuestas no accesibles, cambio de build corroborado. La separación de ubicación no es creación de nueva syscall ni una segunda capacidad de hardware.

**Fuentes:** `drivers/crypto/Kconfig` ([base](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/crypto/Kconfig) · [destino](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/crypto/Kconfig)); `drivers/crypto/xilinx/Makefile` ([base](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/crypto/xilinx/Makefile) · [destino](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/crypto/xilinx/Makefile)); `drivers/crypto/xilinx/xilinx-trng.c` ([base](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/crypto/xilinx/xilinx-trng.c) · destino: consulta sin contenido); `drivers/char/hw_random/Kconfig` ([base](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/char/hw_random/Kconfig) · [destino](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/char/hw_random/Kconfig)); `drivers/char/hw_random/Makefile` ([base](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/char/hw_random/Makefile) · [destino](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/char/hw_random/Makefile)); `drivers/char/hw_random/xilinx-trng.c` (base: consulta sin contenido · [destino](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/char/hw_random/xilinx-trng.c)).

**Prueba pendiente:** Comparar oldconfig/perfiles, dependencia SHA512 y HWRNG, módulo y registro, coincidencia OF, autoload y autoridad. Binding no recuperado en la consulta propuesta.

## L048-M — Exynos PRNG: retirada de proveedor Crypto API y dependencia HASH

**Clasificación:** retirada-de-proveedor-no-del-nombre-generico.

La base CONFIG_CRYPTO_DEV_EXYNOS_RNG construye exynos-rng.o y registra rng_alg denominado stdrng con driver exynos_rng, prioridad 300, generación y semilla; en destino desaparecen símbolo y objeto, la antigua ruta no se recupera. CRYPTO_DEV_EXYNOS_HASH elimina exclusión por el PRNG (documentaba conflicto de hardware); la implementación S5P mantiene registro de algoritmos y cambia limpieza/diagnóstico, que queda como línea de revisión separada. HW_RANDOM_EXYNOS y exynos-trng.o permanecen; el archivo HWRNG conserva devm_hwrng_register con lectura SMC/reg y solo retira include. Retira proveedor específico de Crypto API, no todo stdrng, no todo HW_RANDOM_EXYNOS ni todo RNG del sistema. Conexión AF_ALG L026 sin duplicar la política previa.

**Fuentes:** `drivers/crypto/Kconfig` ([base](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/crypto/Kconfig) · [destino](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/crypto/Kconfig)); `drivers/crypto/Makefile` ([base](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/crypto/Makefile) · [destino](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/crypto/Makefile)); `drivers/crypto/exynos-rng.c` ([base](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/crypto/exynos-rng.c) · destino: consulta sin contenido); `drivers/char/hw_random/Kconfig` ([base](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/char/hw_random/Kconfig) · [destino](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/char/hw_random/Kconfig)); `drivers/char/hw_random/Makefile` ([base](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/char/hw_random/Makefile) · [destino](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/char/hw_random/Makefile)); `drivers/char/hw_random/exynos-trng.c` ([base](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/char/hw_random/exynos-trng.c) · [destino](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/char/hw_random/exynos-trng.c)); `drivers/crypto/s5p-sss.c` ([base](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/crypto/s5p-sss.c) · [destino](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/crypto/s5p-sss.c)).

**Prueba pendiente:** Cotejar algoritmos efectivos y selección/fallback, conflicto de perfiles HASH y PRNG, AF_ALG bajo política vigente, pruebas de hardware/firmware, rendimiento y compat; sin afirmar que otro proveedor sustituye idénticamente.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->

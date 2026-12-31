# HWRNG: admisión, restitución y servicio observado — Linux 6.18.66 → 7.3.10

> [Índice](README.md) · [Manifiesto 048](lote-048.json) · [Cruce man-pages](man-pages-lote-048.md)

**Estado:** estático focalizado. Se verifican blobs de los cortes fijados; consulta unilateral no prueba por sí sola inexistencia. No ensayos, no prueba de hardware/host, no validación humana. Los resultados distinguen retiro de integración, traslado, configuración, comportamiento de proveedor y superficie general.

## L048-D — OMAP HWRNG: ampliación de admisión por arquitectura

**Clasificación:** cambio-de-perfil-configurable.

HW_RANDOM_OMAP añade ARCH_RZN1 a su condición de Kconfig. El nombre del objeto omap-rng.o no cambia y la tabla OF de la implementación mantiene familias ti,omap2-rng, ti,omap4-rng e inside-secure,safexcel-eip76. Es ampliación de elegibilidad de configuración, no nueva identificación OF en esas líneas ni prueba de que cada hardware RZ/N1 esté disponible. La calidad declarada sigue 900. Cotejar selección efectiva con la descripción de plataforma.

**Fuentes:** `drivers/char/hw_random/Kconfig` ([base](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/char/hw_random/Kconfig) · [destino](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/char/hw_random/Kconfig)); `drivers/char/hw_random/Makefile` ([base](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/char/hw_random/Makefile) · [destino](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/char/hw_random/Makefile)); `drivers/char/hw_random/omap-rng.c` ([base](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/char/hw_random/omap-rng.c) · [destino](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/char/hw_random/omap-rng.c)).

**Prueba pendiente:** Contrastar perfiles Kconfig, árbol de dispositivos/clock/IRQ, registro y lectura en RZ/N1; la consulta de binding propuesta no fue accesible.

## L048-E — OMAP HWRNG: restitución de clocks y referencia de PM

**Clasificación:** cambio-de-unwind.

omap_rng_probe adquiere runtime PM y clocks. Antes, los retornos directos -EPROBE_DEFER podían omitir la restitución; en destino, fallo de runtime_get lleva a err_pm_disable, defer del primer clock a err_pm_put y defer/error del clock reg a err_clk. Los clocks con otros errores de adquisición se ponen a NULL; los labels separan desactivación de reg/clock, put y disable PM. Se elimina una traza redundante de IRQ, no su retorno de error. Cambio verificable de secuencia de restitución; no asegura completar probe ni ausencia general de fuga.

**Fuentes:** `drivers/char/hw_random/omap-rng.c` ([base](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/char/hw_random/omap-rng.c) · [destino](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/char/hw_random/omap-rng.c)).

**Prueba pendiente:** Ensayar defer, fallo de clock y de IRQ/registro, múltiples sondas y retirada, contadores PM y estado de clock; confirmar semántica real del proveedor y del gestor de PM.

## L048-F — HiSilicon TRNG V2: proveedor incorporado y selección

**Clasificación:** incorporacion-integrada-condicionada.

En destino HW_RANDOM_HISI_TRNG depende de ARM64 y ACPI; Makefile enlaza hisi-trng-v2.o y la implementación enlaza el ID ACPI HISI02B3, hace ioremap, registra devm_hwrng y declara quality=512 con nombre de plataforma. No había opción ni enlace de compilación en base y su ruta no se pudo recuperar allí. Los dos proveedores HiSilicon antes existentes siguen consultables (hisi-rng idéntico, histb-rng con retirada de include), por lo que V2 no sustituye toda la familia. En core, elección automática prioriza calidad declarada después de ajuste; proveedor nuevo no significa selección automática ni mayor calidad medida. El efecto es condicionado por arquitectura, firmware, registro y política.

**Fuentes:** `drivers/char/hw_random/Kconfig` ([base](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/char/hw_random/Kconfig) · [destino](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/char/hw_random/Kconfig)); `drivers/char/hw_random/Makefile` ([base](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/char/hw_random/Makefile) · [destino](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/char/hw_random/Makefile)); `drivers/char/hw_random/hisi-trng-v2.c` (base: consulta sin contenido · [destino](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/char/hw_random/hisi-trng-v2.c)); `drivers/char/hw_random/hisi-rng.c` ([base](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/char/hw_random/hisi-rng.c) · [destino](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/char/hw_random/hisi-rng.c)); `drivers/char/hw_random/histb-rng.c` ([base](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/char/hw_random/histb-rng.c) · [destino](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/char/hw_random/histb-rng.c)); `drivers/char/hw_random/core.c` ([base](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/char/hw_random/core.c) · [destino](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/char/hw_random/core.c)).

**Prueba pendiente:** Probar inventario sysfs, comparación de proveedores, elección manual/automática, errores de ioremap/registro, concurrencia y autoridad; sin asumir calidad física de 512.

## L048-G — HiSilicon TRNG V2: lectura, timeout y contador parcial

**Clasificación:** contrato-de-proveedor-nuevo-condicionado.

En hisi_trng_read, el parámetro wait se recibe pero no condiciona el sondeo; readl_poll_timeout espera palabra no nula (10 µs entre sondeos, timeout 10000 µs por sondeo), copia hasta max incluyendo resto de palabra, y ante timeout devuelve currsize, incluso cero. No se convierte toda palabra cero en evidencia de falta de entropía; se deja como condición observada en ese código. El core usa el flag derivado de O_NONBLOCK pero solo traduce a -EAGAIN el retorno cero; no impone que el proveedor no espere. Un retorno positivo puede ser parcial; ningún plazo total se deriva del timeout de una palabra.

**Fuentes:** `drivers/char/hw_random/hisi-trng-v2.c` (base: consulta sin contenido · [destino](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/char/hw_random/hisi-trng-v2.c)); `drivers/char/hw_random/core.c` ([base](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/char/hw_random/core.c) · [destino](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/char/hw_random/core.c)); `include/linux/hw_random.h` ([base](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/hw_random.h) · [destino](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/hw_random.h)).

**Prueba pendiente:** Medir O_NONBLOCK, tamaño y retorno ante valores cero/timeout inicial y tras progreso, contexto y latencia; validar hardware y comportamiento bajo señal y concurrencia.

## L048-N — HWRNG: frontera de servicio, calidad y evidencia

**Clasificación:** contraste-transversal-no-merito-de-core.

El core registra /dev/hwrng (misc 10:183) y sysfs; selección por calidad declarada/máximo, salvo elección de usuario; quality se limita por default_quality y 1024, con valor cero sustituido por 1024 en el registro. HiSilicon V2 declara 512, Qualcomm 1024, OMAP 900 y Xilinx no asigna explícitamente quality antes del registro. La documentación admin-guide/hw_random.rst, idéntica en el par, advierte que el dato directo no se somete allí a pruebas de aptitud; el crédito del hilo hwrng se calcula a partir de longitud/calidad, no mediante una medición instantánea de esa calidad. Cabecera UAPI random.h idéntica; pérdida o traslado de proveedor no es modificación de syscall getrandom. No se cuenta como nuevo delta el cambio de PM del core ya acreditado en L047-J ni su sysfs.

**Fuentes:** `drivers/char/hw_random/core.c` ([base](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/char/hw_random/core.c) · [destino](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/char/hw_random/core.c)); `include/linux/hw_random.h` ([base](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/hw_random.h) · [destino](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/hw_random.h)); `Documentation/admin-guide/hw_random.rst` ([base](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/Documentation/admin-guide/hw_random.rst) · [destino](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/Documentation/admin-guide/hw_random.rst)); `include/uapi/linux/random.h` ([base](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/random.h) · [destino](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/random.h)); `drivers/char/hw_random/hisi-trng-v2.c` (base: consulta sin contenido · [destino](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/char/hw_random/hisi-trng-v2.c)); `drivers/char/hw_random/qcom-rng.c` (base: consulta sin contenido · [destino](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/char/hw_random/qcom-rng.c)); `drivers/char/hw_random/xilinx-trng.c` (base: consulta sin contenido · [destino](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/char/hw_random/xilinx-trng.c)); `drivers/char/hw_random/omap-rng.c` ([base](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/char/hw_random/omap-rng.c) · [destino](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/char/hw_random/omap-rng.c)).

**Prueba pendiente:** Cotejar acceso y selección, crédito por proveedor, pruebas estadísticas y evaluación de fuente (las primeras no demuestran seguridad por sí solas), getrandom separado de /dev/hwrng y efecto de política. No otorgar garantía criptográfica.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->

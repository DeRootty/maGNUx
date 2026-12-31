# Virtio mem, input y RTC: estado y observación

> [Índice semántico](README.md) · [Manifiesto lote 045](lote-045.json) · [Cruce man-pages](man-pages-lote-045.md)

**Corte:** Linux 6.18.66 → 7.3.10; análisis estático focalizado. No acredita ejecución, compatibilidad o seguridad y no duplica mérito previo.

## L045-F — Admisión de virtio-mem en kernel de volcado

**Estado:** cambio-de-estado-confirmado.

virtio_mem_init_kdump mueve virtio_device_ready al bloque CONFIG_PROC_VMCORE. Con configuración ausente retorna -EBUSY sin esa habilitación inicial; con ella conserva registro de vmcore y desactiva hot(un)plug; CONFIG_PROC_VMCORE_DEVICE_RAM condiciona callback adicional. Cabecera y tamaños de request/response idénticos; las macros de recorrido BBM corrigen referencia al parámetro _vm y se destruye mutex en salidas. No afirmar hotplug, disponibilidad de dump o compat demostrada. Ensayar ambos perfiles, errores y cleanup.

Fuentes: `drivers/virtio/virtio_mem.c`, `include/uapi/linux/virtio_mem.h`.

## L045-G — Buffer de entrada DMA de virtio-input

**Estado:** cambio-de-implementacion-externamente-relevante.

La estructura interna agrupa evts[64] con marcadores DMA_FROM_DEVICE; el suministro a evt pasa de virtqueue_add_inbuf a virtqueue_add_inbuf_cache_clean. Estructuras UAPI input y feature VERSION_1 permanecen; el mecanismo general de DMA fue tratado en 044-O–Q, aquí solo aplicación específica. No declarar nuevo ioctl, evento o seguridad de DMA. Contrastar coherencia no-coherente, alineación, fallos de add y ciclo de vida.

Fuentes: `drivers/virtio/virtio_input.c`, `include/uapi/linux/virtio_input.h`.

## L045-H — Referencia temporal elegida para cross timestamp PTP

**Estado:** cambio-de-observacion-confirmado.

viortc_ptp_getcrosststamp sustituye ktime_get_snapshot por ktime_get_snapshot_id(xtstamp->clock_id); conserva verificación cs_id y error -EOPNOTSUPP si no soportado o incompatible, y lectura del dispositivo antes de get_device_system_crosststamp. Cabeceras virtio_rtc y ptp_clock y drivers RTC class, ARM, driver principal idénticos en este corte; no se acredita semántica general de nuevos clock_id ni exactitud. Contrastar clock_id y clocksource, cambios de reloj, hardware y latencia.

Fuentes: `drivers/virtio/virtio_rtc_ptp.c`, `drivers/virtio/virtio_rtc_driver.c`, `drivers/virtio/virtio_rtc_class.c`, `drivers/virtio/virtio_rtc_arm.c`, `include/uapi/linux/virtio_rtc.h`, `include/uapi/linux/ptp_clock.h`.

## Fuentes fijadas

| Ruta | Base | Destino |
|---|---|---|
| `drivers/virtio/virtio_input.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/virtio/virtio_input.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/virtio/virtio_input.c) |
| `drivers/virtio/virtio_mem.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/virtio/virtio_mem.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/virtio/virtio_mem.c) |
| `drivers/virtio/virtio_rtc_arm.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/virtio/virtio_rtc_arm.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/virtio/virtio_rtc_arm.c) |
| `drivers/virtio/virtio_rtc_class.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/virtio/virtio_rtc_class.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/virtio/virtio_rtc_class.c) |
| `drivers/virtio/virtio_rtc_driver.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/virtio/virtio_rtc_driver.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/virtio/virtio_rtc_driver.c) |
| `drivers/virtio/virtio_rtc_ptp.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/virtio/virtio_rtc_ptp.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/virtio/virtio_rtc_ptp.c) |
| `include/uapi/linux/ptp_clock.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/ptp_clock.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/ptp_clock.h) |
| `include/uapi/linux/virtio_input.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/virtio_input.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/virtio_input.h) |
| `include/uapi/linux/virtio_mem.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/virtio_mem.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/virtio_mem.h) |
| `include/uapi/linux/virtio_rtc.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/virtio_rtc.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/virtio_rtc.h) |

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->

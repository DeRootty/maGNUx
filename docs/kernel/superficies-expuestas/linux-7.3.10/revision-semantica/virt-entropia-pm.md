# Entropía — cotejo diferencial Linux 6.18.66 → 7.3.10

> [Índice](README.md) · [Manifiesto 047](lote-047.json) · [Cruce man-pages](man-pages-lote-047.md)

**Estado:** estático focalizado. No ensayos, no prueba de hardware/host, no validación humana. Los contratos siguientes distinguen operación observable, protocolo y cambios internos.

## L047-I — Entropía: aislamiento de grupo DMA

**Clasificación:** cambio-de-disposicion-interna.

En virtrng_info, el array data queda marcado por __dma_from_device_group_begin/end; la definición de destino introduce grupo de cacheline y alineación condicional. Tamaño declarado del array no cambia. El clamp de used.len y array_index_nospec ya estaban en la base: no es mérito diferencial. No acreditar calidad ni origen criptográfico por alineación o disponibilidad.

**Fuentes:** `drivers/char/hw_random/virtio-rng.c` ([base](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/char/hw_random/virtio-rng.c) · [destino](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/char/hw_random/virtio-rng.c)); `include/linux/dma-mapping.h` ([base](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/dma-mapping.h) · [destino](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/dma-mapping.h)).

**Prueba pendiente:** Contrastar disposición efectiva por arquitectura/configuración, DMA no coherente, longitudes y backend anómalo; separar disponibilidad y calidad.

## L047-J — Entropía: pausa del alimentador HWRNG y sysfs

**Clasificación:** cambio-de-ciclo-de-vida.

Nuevo notificador PM: PREPARE detiene hilo hwrng bajo rng_mutex y fija hwrng_fillfn_stopped; POST lo limpia y reinicia si current_rng existe. El helper impide arrancarlo durante intervalo. Se añade registro del notificador y unwind de miscdev en error; rng_available usa sysfs_emit_at en vez de strlcat. No equivale a detener toda lectura directa ni a cambiar semántica general de getrandom. La selección y calidad efectiva siguen dependientes del proveedor.

**Fuentes:** `drivers/char/hw_random/core.c` ([base](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/char/hw_random/core.c) · [destino](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/char/hw_random/core.c)).

**Prueba pendiente:** Probar suspend/hibernación/restore, selección por sysfs durante transición, fallo de creación de hilo/notificador, lectura directa y evolución de crédito de entropía.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->

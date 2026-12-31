# Crypto — cotejo diferencial Linux 6.18.66 → 7.3.10

> [Índice](README.md) · [Manifiesto 047](lote-047.json) · [Cruce man-pages](man-pages-lote-047.md)

**Estado:** estático focalizado. No ensayos, no prueba de hardware/host, no validación humana. Los contratos siguientes distinguen operación observable, protocolo y cambios internos.

## L047-F — Crypto: finalización de cola en workqueue BH

**Clasificación:** cambio-de-contexto-y-vida.

El tasklet done_task se reemplaza por done_work, INIT_WORK y queue_work(system_bh_wq). Se conserva bucle de desactivación/activación de callback y alg_cb fuera del lock. remove() sustituye tasklet_kill por cancel_work_sync antes de reset y limpieza. BH no equivale a contexto de trabajo ordinario dormible. Freeze tiene secuencia propia de reset/liberación sin cancel_work_sync explícito en esta función; no extrapolar la seguridad de remove a PM.

**Fuentes:** `drivers/crypto/virtio/virtio_crypto_core.c` ([base](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/crypto/virtio/virtio_crypto_core.c) · [destino](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/crypto/virtio/virtio_crypto_core.c)); `drivers/crypto/virtio/virtio_crypto_common.h` ([base](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/crypto/virtio/virtio_crypto_common.h) · [destino](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/crypto/virtio/virtio_crypto_common.h)).

**Prueba pendiente:** Pruebas de callback concurrente, reencolado, retirada y PM con solicitudes pendientes; comprobar exactamente una finalización, contexto y consumo de recursos.

## L047-G — Crypto: selección por nodo NUMA

**Clasificación:** cambio-de-seleccion.

virtio_crypto_get_current_node cambia de topology_physical_package_id(cpu) a cpu_to_node(cpu), conservando get_cpu/put_cpu. Los caminos de clave de skcipher y akcipher consumen esa selección; el gestor no cambia en el par. Paquete físico y nodo NUMA no son la misma identidad. No se promete afinidad absoluta ni rendimiento; depende del inventario y fallback.

**Fuentes:** `drivers/crypto/virtio/virtio_crypto_common.h` ([base](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/crypto/virtio/virtio_crypto_common.h) · [destino](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/crypto/virtio/virtio_crypto_common.h)); `drivers/crypto/virtio/virtio_crypto_mgr.c` ([base](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/crypto/virtio/virtio_crypto_mgr.c) · [destino](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/crypto/virtio/virtio_crypto_mgr.c)); `drivers/crypto/virtio/virtio_crypto_skcipher_algs.c` ([base](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/crypto/virtio/virtio_crypto_skcipher_algs.c) · [destino](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/crypto/virtio/virtio_crypto_skcipher_algs.c)); `drivers/crypto/virtio/virtio_crypto_akcipher_algs.c` ([base](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/crypto/virtio/virtio_crypto_akcipher_algs.c) · [destino](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/crypto/virtio/virtio_crypto_akcipher_algs.c)).

**Prueba pendiente:** Comparar selección en topologías con más de un nodo por paquete y sin dispositivo local; registrar elección, retorno y latencia.

## L047-H — Crypto: representación del identificador y estabilidad UAPI

**Clasificación:** diagnostico-sin-delta-uapi.

En diagnóstico de error de cierre de sesión ambas familias convierten session_id con le64_to_cpu; se conserva -EINVAL para status no OK. Cabecera UAPI idéntica. Sustituciones de kzalloc por kzalloc_obj no son una nueva operación ni evidencia de cambio criptográfico. No duplicar contratos AF_ALG de 026.

**Fuentes:** `drivers/crypto/virtio/virtio_crypto_skcipher_algs.c` ([base](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/crypto/virtio/virtio_crypto_skcipher_algs.c) · [destino](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/crypto/virtio/virtio_crypto_skcipher_algs.c)); `drivers/crypto/virtio/virtio_crypto_akcipher_algs.c` ([base](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/crypto/virtio/virtio_crypto_akcipher_algs.c) · [destino](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/crypto/virtio/virtio_crypto_akcipher_algs.c)); `include/uapi/linux/virtio_crypto.h` ([base](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/virtio_crypto.h) · [destino](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/virtio_crypto.h)).

**Prueba pendiente:** Comprobar status no OK, representación de id y cierre de sesión real; conservar pruebas de backend y validación de algoritmos.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->

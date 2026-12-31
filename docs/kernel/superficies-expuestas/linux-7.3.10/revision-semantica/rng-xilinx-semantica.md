# Xilinx TRNG: semilla y contador de lectura — Linux 6.18.66 → 7.3.10

> [Índice](README.md) · [Manifiesto 048](lote-048.json) · [Cruce man-pages](man-pages-lote-048.md)

**Estado:** estático focalizado. Se verifican blobs de los cortes fijados; consulta unilateral no prueba por sí sola inexistencia. No ensayos, no prueba de hardware/host, no validación humana. Los resultados distinguen retiro de integración, traslado, configuración, comportamiento de proveedor y superficie general.

## L048-K — Xilinx: extracción de semilla y saneamiento

**Clasificación:** cambio-del-proceso-de-reseed.

Antes xtrng_reseed_internal obtenía exactamente 48 bytes del TRNG y escribía 12 palabras de ese material a los registros de semilla. En destino obtiene los mismos 48 bytes, exige longitud exacta, aplica HMAC-SHA512 con salt fijo de ceros (paso de extracción descrito como HKDF-Extract), escribe 12 palabras del resultado y borra explícitamente el buffer de la pila tras escribir. La igualdad de longitud no equivale a igualdad de material de semilla. El camino de error temprano por longitud insuficiente devuelve -EINVAL antes del borrado explícito localizado; el sondeo posterior verifica DONE, y el comentario CERTF no acredita una comprobación explícita de ese bit en esta función. No certificar SP800-90A/B, propiedades de entropía ni secreto del hardware por comentario o algoritmo.

**Fuentes:** `drivers/crypto/xilinx/xilinx-trng.c` ([base](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/crypto/xilinx/xilinx-trng.c) · destino: consulta sin contenido); `drivers/char/hw_random/xilinx-trng.c` (base: consulta sin contenido · [destino](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/char/hw_random/xilinx-trng.c)); `drivers/char/hw_random/Kconfig` ([base](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/char/hw_random/Kconfig) · [destino](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/char/hw_random/Kconfig)).

**Prueba pendiente:** Contrastar vectores de extracción, endianness, escritura de semilla, error parcial/timeout y borrado en todas las salidas; evaluación física e independiente del estado de salud y del proceso.

## L048-L — Xilinx: devolución de longitud acumulada

**Clasificación:** cambio-observable-de-retorno.

El read del proveedor repite bloques de hasta 32 bytes, copia min(ret,max-i) y acumula i. En base devolvía ret (resultado del último intento), incluso después de copiar bloques anteriores o una fracción final. En destino devuelve i si completó o tuvo progreso previo, y retorna el error negativo solo si i==0. Esto alinea el contador del proveedor con la cantidad acumulada copiada en ese buffer, sin prometer que /dev/hwrng entregue exactamente esa cantidad en una syscall (buffer y contador del core). El reseed sigue después de cada generación, también para wait=false, con sus propios fallos; no acreditar no-bloqueo o calidad. Al no haber ejecución, no se certifica ausencia de caminos de progreso cero ni errores del backend.

**Fuentes:** `drivers/crypto/xilinx/xilinx-trng.c` ([base](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/crypto/xilinx/xilinx-trng.c) · destino: consulta sin contenido); `drivers/char/hw_random/xilinx-trng.c` (base: consulta sin contenido · [destino](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/char/hw_random/xilinx-trng.c)); `drivers/char/hw_random/core.c` ([base](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/char/hw_random/core.c) · [destino](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/char/hw_random/core.c)).

**Prueba pendiente:** Probar max menor/igual/mayor que 32 en llamada de proveedor, error antes/después de progreso, lectura de /dev/hwrng, O_NONBLOCK y timeouts; comparar dato, longitud y error observados.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->

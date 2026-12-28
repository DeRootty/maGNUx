# AF_ALG: temporización, configuración y documentación de proveedor

> [Índice semántico](README.md) · [Evidencia lote 026](lote-026.json) · [Política AF_ALG](sockets-af-alg-politica.md)

**Alcance:** comparación estática focalizada de las dos revisiones fijadas; no se ejecutaron los kernels. Los símbolos internos son evidencia de la frontera, no API pública.

## L026-E — Eliminación de vía AIO específica en AEAD

Base AEAD distingue kiocb asíncrono y vía síncrona; en la primera la finalización diferida libera recursos, suelta referencia y completa con error o longitud. Destino retira callback af_alg_async_cb e iocb del objeto de solicitud; AEAD espera resultado de la transformación por crypto_wait_req antes de liberar recursos/retornar. La base skcipher recuperada ya fuerza procesamiento síncrono, por lo que su continuidad no se contabiliza como novedad AIO. No equiparar espera interna de transformación con prohibición de toda API asíncrona de usuario o garantía temporal; probar rutas de E/S compatibles y errores del proveedor.


## L026-F — Deprecación explícita de configuración y documentación

Kconfig presenta las interfaces de hash, cifrado simétrico, RNG y AEAD como deprecadas y conservadas por compatibilidad. userspace-if.rst se amplía con política de restricción, recomendaciones de migrar al espacio de usuario y deshabilitar configuración donde no se necesite; se añade documento crypto.rst del sysctl en destino. No convertir la deprecación en eliminación de AF_ALG ni en una prueba de seguridad o rendimiento. La documentación general describe retirada de aceleración; el filtro de proveedor y su excepción L026-C exigen matriz efectiva de implementaciones. No se extrapola el resto de cambios de Kconfig y Makefile del subsistema criptográfico a AF_ALG.


## L026-G — Límites de equivalencia de datos y clave

El camino de obtención de clave sustituye asignación y copia separadas por sock_kmemdup; los cambios de asignadores tipados no son automáticamente nuevos errores ni contratos de autorización. Se conserva la comprobación de solicitud en vuelo, con WARN_ON_ONCE en destino, ahora sin callback AIO. No se certifican igualdad de escenarios de memoria, precedencia de fallo, claves, IV, autenticación AEAD, tamaños o bytes devueltos; no se ejecutaron vectores. Esta ficha no sustituye un contraste general de Crypto API ni de todos los proveedores.

**Ensayos y límites:** Pruebas de AEAD y skcipher con vectores conocidos, resultados/errores, longitudes parciales, memoria, solicitudes concurrentes y diferencias de configuración. No extrapolar benchmarking ni rendimiento. Mantener revisión de proveedores y compat.

## Fuentes fijadas

| Ruta | Base | Destino |
|---|---|---|
| `Documentation/admin-guide/sysctl/crypto.rst` | No figura en el inventario directo de esta revisión | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/Documentation/admin-guide/sysctl/crypto.rst) |
| `Documentation/crypto/userspace-if.rst` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/Documentation/crypto/userspace-if.rst) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/Documentation/crypto/userspace-if.rst) |
| `crypto/Kconfig` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/crypto/Kconfig) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/crypto/Kconfig) |
| `crypto/Makefile` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/crypto/Makefile) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/crypto/Makefile) |
| `crypto/af_alg.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/crypto/af_alg.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/crypto/af_alg.c) |
| `crypto/algif_aead.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/crypto/algif_aead.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/crypto/algif_aead.c) |
| `crypto/algif_hash.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/crypto/algif_hash.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/crypto/algif_hash.c) |
| `crypto/algif_rng.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/crypto/algif_rng.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/crypto/algif_rng.c) |
| `crypto/algif_skcipher.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/crypto/algif_skcipher.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/crypto/algif_skcipher.c) |
| `include/crypto/if_alg.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/crypto/if_alg.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/crypto/if_alg.h) |
| `include/uapi/linux/if_alg.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/if_alg.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/if_alg.h) |

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->

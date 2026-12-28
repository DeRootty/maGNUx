# Bluetooth SMP: proveedor criptográfico, validación y ciclo de vida

> [Índice semántico](README.md) · [Manifiesto lote 030](lote-030.json) · [Cruce man-pages](man-pages-lote-030.md)

**Corte:** Linux 6.18.66 → 7.3.10, cotejo estático focalizado. L030-O–S. Seguridad de emparejamiento y rutas de proveedor seleccionadas; no certificación criptográfica. Sin ejecución ni certificación de hardware.

## L030-O — SMP: cambio de proveedor AES/CMAC y disponibilidad

**Estado:** cambio-de-proveedor-y-rutas-de-error-confirmado.

Kconfig retira selección CRYPTO_SKCIPHER, CMAC, ECB, SHA256 e imply CRYPTO_AES, y selecciona CRYPTO_LIB_AES_CBC_MACS junto con LIB_AES y ECDH. Base reserva shash cmac(aes) por smp_dev/smp_chan; destino usa smp_aes_cmac con aes_cmac_preparekey/aes_cmac, clave local con cleanup, limpia explícitamente temporal de clave; mantiene límite de longitud CMAC_MSG_MAX=80 y swaps entrada/salida. Funciones f4/f5/f6/g2/h6/h7 pasan a usarlo; smp_e pasa a aes_enckey/prepareenckey. Se elimina error de reserva de CMAC en creación de canal/dispositivo, no el de ECDH crypto_alloc_kpp. Los autoensayos presentes llaman funciones sin tfm_cmac; no se ejecutaron. No inferir identidad matemática, limpieza de todos los secretos o cumplimiento FIPS sin cotejar biblioteca, perfiles y vectores. Pendiente librería AES-CBC-MACS, Kconfig, pruebas conocidas e interoperabilidad.

Fuentes: `net/bluetooth/Kconfig`, `net/bluetooth/smp.c`, `net/bluetooth/smp.h`, `net/bluetooth/ecdh_helper.c`.

## L030-P — Negociación de tamaño mínimo de clave LE

**Estado:** cambio-de-validacion-confirmado.

check_enc_key_size mantiene requisito de SMP_MAX_ENC_KEY_SIZE cuando pending_sec_level es FIPS; mantiene techo hdev->le_max_key_size. Base usa piso fijo SMP_MIN_ENC_KEY_SIZE; destino usa hdev->le_min_key_size (inicializado al mínimo constante), configurable por debugfs dentro de límites. Valor negociado fuera de intervalo devuelve SMP_ENC_KEY_SIZE antes de guardarlo. No afirmar que cambia el mínimo por defecto ni que todas las claves previamente guardadas queden revocadas. Pendiente perfiles, configuración y reutilización de claves, política y resultado de pairing.

Fuentes: `net/bluetooth/smp.c`, `net/bluetooth/hci_debugfs.c`, `net/bluetooth/hci_core.c`, `net/bluetooth/smp.h`.

## L030-Q — Comparación de clave pública y disponibilidad de OOB

**Estado:** cambio-de-validacion-y-orden-confirmado.

Base compara 64 bytes de clave pública en recepción si no debug key. Destino limita comparación a primeros 32 (X) durante recepción para iniciador, y en generación de clave local para no iniciador tras disponer de ambas; coincidencia devuelve SMP_DHKEY_CHECK_FAILED en esas condiciones. Los caminos de pairing req/rsp además comprueban hdev->smp_data antes de consultar SMP_DEV(hdev)->local_oob. No afirmar validación exhaustiva de punto o corrección criptográfica; la excepción debug key permanece. Pendiente roles y OOB, vectores, concurrencia y compatibilidad real.

Fuentes: `net/bluetooth/smp.c`, `net/bluetooth/smp.h`, `net/bluetooth/ecdh_helper.c`, `net/bluetooth/hci_event.c`.

## L030-R — Reutilización de LTK y vida útil durante consulta

**Estado:** cambio-de-vida-util-confirmado.

El camino de inicio de cifrado con LTK retiene sección RCU desde hci_find_ltk hasta verificación de nivel, prueba de ENCRYPT_PEND, llamada hci_le_start_enc y lectura de enc_size. Mantiene salida false sin clave/sin nivel suficiente y true si ya había cifrado pendiente; limpia STK_ENCRYPT si inicia cifrado. Cambio protege la duración del objeto clave en esa ruta; no garantiza que no existan referencias fuera de RCU en otros recorridos ni que el cifrado llegue a completarse. Pendiente revocación/carga concurrentes, teardown, key size/política y pruebas.

Fuentes: `net/bluetooth/smp.c`, `net/bluetooth/hci_core.c`, `net/bluetooth/hci_conn.c`, `include/net/bluetooth/hci_core.h`.

## L030-S — SMP BR/EDR: ciclo de registro con controlador apagado

**Estado:** cambio-de-admision-y-ciclo-de-vida-confirmado.

smp_force_bredr toma hdev->lock, comprueba EALREADY; si se solicita habilitar, solo crea CID BR/EDR cuando hdev->smp_data está y hdev->smp_bredr_data falta. Si no está registrado, conserva flag para siguiente power-on, y al deshabilitar comprueba canal no nulo antes de eliminar. Usa set/clear explícitos. El mecanismo debugfs propaga error y devuelve count si éxito; no acredita posibilidad práctica de pairing, ni recomienda activar modos de prueba. Pendiente ciclos on/off, fallo de reserva, register/unregister y permisos/qué canales quedan activos en distintas configuraciones.

Fuentes: `net/bluetooth/smp.c`, `net/bluetooth/hci_debugfs.c`, `net/bluetooth/hci_core.c`, `include/net/bluetooth/hci_core.h`.

## Fuentes fijadas

| Ruta | Base | Destino |
|---|---|---|
| `include/net/bluetooth/hci_core.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/net/bluetooth/hci_core.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/net/bluetooth/hci_core.h) |
| `net/bluetooth/Kconfig` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/bluetooth/Kconfig) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/bluetooth/Kconfig) |
| `net/bluetooth/ecdh_helper.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/bluetooth/ecdh_helper.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/bluetooth/ecdh_helper.c) |
| `net/bluetooth/hci_conn.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/bluetooth/hci_conn.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/bluetooth/hci_conn.c) |
| `net/bluetooth/hci_core.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/bluetooth/hci_core.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/bluetooth/hci_core.c) |
| `net/bluetooth/hci_debugfs.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/bluetooth/hci_debugfs.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/bluetooth/hci_debugfs.c) |
| `net/bluetooth/hci_event.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/bluetooth/hci_event.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/bluetooth/hci_event.c) |
| `net/bluetooth/smp.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/bluetooth/smp.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/bluetooth/smp.c) |
| `net/bluetooth/smp.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/bluetooth/smp.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/bluetooth/smp.h) |

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->

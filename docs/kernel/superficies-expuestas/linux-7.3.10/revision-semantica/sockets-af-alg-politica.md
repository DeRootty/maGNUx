# AF_ALG: admisión, autoridad y selección de algoritmos

> [Índice semántico](README.md) · [Evidencia lote 026](lote-026.json) · [Lote 018: despacho y opciones](sockets-despacho.md)

**Alcance:** comparación estática focalizada de las dos revisiones fijadas; no se ejecutaron los kernels. Los símbolos internos son evidencia de la frontera, no API pública.

## L026-A — Restricción global y admisión de socket/bind

Destino incorpora af_alg_restrict global (1 inicial), /proc/sys/crypto/af_alg_restrict con modo 0644 y rango entero 0–2. La creación del socket en nivel 2 retorna EAFNOSUPPORT antes de las comprobaciones tipo SOCK_SEQPACKET y protocolo 0. En los cuatro proveedores examinados, bind consulta la política: 0 no aplica la lista, 1 exige nombre admitido y, cuando proceda, autoridad, 2 rechaza la selección. Los rechazos de algoritmo son ENOENT deliberadamente, no EACCES; indistinguibles por ese errno de algoritmo inexistente. No afirmar que nivel 0 recupere todas las implementaciones anteriores: hay filtros independientes (L026-C). El registro sysctl depende de configuración; no se comprobó su exposición ni permisos efectivos. La base no tiene este control.


## L026-B — Autoridad en namespace inicial y listas por tipo

En nivel 1 se compara nombre exacto de algoritmo con la lista de cada tipo. Se marca AF_ALG_UNPRIVILEGED en sha1 y un subconjunto de cifradores simétricos; otros nombres de hash, AEAD y cifradores requieren capacidad CAP_NET_ADMIN en init_user_ns (consulta sin auditoría) o capable(CAP_SYS_ADMIN), de alcance inicial según documentación upstream. El proveedor RNG tiene lista vacía. La coincidencia de nombre y autoridad no obliga al proveedor a existir, a cargar ni a superar otras políticas. No confundir capacidades dentro de un namespace hijo con autoridad inicial, ni inferir admisión para variantes de nombres o plantillas no enumeradas. No se asigna esta autoridad a dominios maGNUx.


## L026-C — Campos UAPI conservados pero selección de proveedor modificada

La única diferencia de la cabecera UAPI aquí es anotación counted_by en iv[]; no introduce opción ni cambia por sí sola el layout. alg_bind conserva la validación de longitud, terminaciones y rechazo EINVAL de flags fuera de CRYPTO_ALG_KERN_DRIVER_ONLY en salg_feat/salg_mask. Base pasa ambos campos al proveedor; destino ya no: el callback recibe solo nombre y se aplica tipo 0 y máscara interna AF_ALG_CRYPTOAPI_MASK (ASYNC, ALLOCATES_MEMORY, KERN_DRIVER_ONLY). En skcipher el nombre cbc(paes) es una excepción con máscara cero. Por tanto esos campos siguen aceptándose dentro de la máscara de validación pero ya no seleccionan proveedor en estas rutas. Restricción, disponibilidad y elección de implementación son contratos separados. No certificar que todo nombre admitido tenga proveedor software compatible ni que ninguna implementación de hardware sea alcanzable por la excepción.


## L026-D — Política de admisión y descriptores previamente abiertos

L026-D: el documento sysctl denomina nivel 2 deshabilitación completa e identifica fallo de creación; las comprobaciones nuevas se localizan en creación y bind de los proveedores, no en cada uso de un descriptor previamente asociado. El valor se lee en esos puntos; no hay en el cambio un recorrido de sockets para revocar transformaciones ya existentes. No interpretar la escritura como prueba de revocación retroactiva ni afirmar que cualquier operación posterior quede permitida: contrastar cambio de nivel, reapertura, accept, transferencia de FD, política LSM, condiciones de módulos y concurrencia. El registro del sysctl no comprueba aquí explícitamente cabecera nula; disponibilidad con CONFIG_SYSCTL=n por verificar. La ausencia de registro no acredita un mecanismo alternativo de configuración.

**Ensayos y límites:** Ensayar por tipo de socket, protocolo, lista, algoritmo existente/ausente, credenciales iniciales y de hijo, condiciones de LSM y configuración. Separar retorno de creación, bind y operación; nunca variar la política del equipo del usuario en producción. Conservar L026-D.

## Fuentes fijadas

| Ruta | Base | Destino |
|---|---|---|
| `Documentation/admin-guide/sysctl/crypto.rst` | No figura en el inventario directo de esta revisión | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/Documentation/admin-guide/sysctl/crypto.rst) |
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

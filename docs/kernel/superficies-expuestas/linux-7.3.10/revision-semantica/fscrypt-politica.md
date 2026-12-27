# fscrypt: política, selección de implementación y claves

> [Índice semántico](README.md) · [Evidencia lote 017](lote-017.json) · [ioctl FS y compatibilidad](ioctl-fs-compat.md) · [fs-verity](fsverity-integridad.md)

## L017-M — Dominio admitido de política y copia por versión

include/uapi/linux/fscrypt.h solo elimina un comentario sobre una constante interna; los números de modo y comandos cotejados se mantienen. El helper de validación de políticas IV_INO_LBLK incorpora rechazo de IV_INO_LBLK_32 con s_blocksize distinto de PAGE_SIZE. En la base la selección de inline encryption excluía esa combinación, no la política completa. En destino fscrypt_supported_policy la considera no soportada, con EINVAL en set_encryption_policy al intentar registrar una política nueva con las restantes precondiciones cumplidas. No se afirma que se rechacen todas las operaciones sobre directorios ya existentes: la ruta de comparación con política existente es distinta y el montaje/lectura requiere contraste propio.

En FS_IOC_SET_ENCRYPTION_POLICY, la versión se obtiene con get_user en ambos cortes. La base volvía a copiar la estructura completa tras determinar su tamaño y restauraba el valor de versión guardado (no usaba el segundo byte de versión leído); el destino copia únicamente los bytes posteriores al campo version, conservando la primera lectura. Ello cambia la exposición a cambios concurrentes del buffer y los límites de copia; siguen EFAULT por acceso, EINVAL por versión/tamaño inválido, EACCES si no es propietario según idmap ni capaz y la adquisición de escritura del montaje. Para establecer una nueva política se verifican directorio válido, vivo y vacío; política diferente existente no se aplica y se informa EEXIST en el camino indicado. No confundir set_policy con cargar una clave ni alterar los datos cifrados ya existentes.

## L017-N — Ejecución mediante blk-crypto y fallback

El Makefile base incorpora inline_crypt.o condicional; el destino usa block.o si CONFIG_BLOCK. La ruta base fs/crypto/inline_crypt.c fue recuperada; para la ruta homónima de destino la consulta devolvió 404. Se coteja el cuerpo de destino fs/crypto/block.c y los dos Makefiles; no se declara ausencia por verificación independiente del árbol completo.

En Kconfig de destino, FS_ENCRYPTION selecciona BLK_INLINE_ENCRYPTION y BLK_INLINE_ENCRYPTION_FALLBACK si BLOCK; FS_ENCRYPTION_INLINE_CRYPT pasa a bool interno, con default y si FS_ENCRYPTION && BLOCK. En base la selección por archivo comprobaba regularidad, modo admisible, montaje SB_INLINECRYPT, restricción IV_INO_LBLK_32 y capacidades de todos los dispositivos. En destino fscrypt_using_inline_encryption es predicado de archivo regular sobre FS is_block_based con soporte compilado. El montaje inlinecrypt controla BLK_CRYPTO_CFG_ALLOW_HW al preparar clave, no una garantía de que se use hardware. La función start_using_key intenta soporte nativo; para clave RAW no soportada nativamente pasa a blk_crypto_fallback_start_using_mode. Para clave HW_WRAPPED sin soporte devuelve EOPNOTSUPP, además de EINVAL si se solicita sin SB_INLINECRYPT en la preparación. Se mantiene la restricción de claves envueltas a políticas IV_INO_LBLK examinadas. El mensaje de diagnóstico distingue native/fallback pero no identifica inequívocamente cada archivo o dispositivo efectivo. No deducir que se descifra/exporta una clave hardware por fallback.

## L017-O — Ciclo de vida de claves y referencias

keysetup.c adapta preparación de clave de bloque frente a objeto transform; conserva separación de claves v1/v2 y ENOKEY si la clave buscada no está presente o su tamaño no basta. Se amplía la limpieza de buffers temporales derivados a sizeof completo y se modifica la publicación de ci_master_key: el puntero se asigna antes de publicar crypt_info, y se limpia si no se transfiere la referencia. keyring.c mantiene la serialización de agregar clave con guarda de mutex y cambia el manejo de fallos de registro en inicialización a panic (no es retorno de FS_IOC_ADD_ENCRYPTION_KEY). Se modifica también el acceso a estado de inode durante eliminación. No se afirma corrección de todo ciclo de revocación ni que los datos de claves sean observables por userland; no se expone ningún secreto.

**Ensayos pendientes:** diferencias de bloques/página, nuevas políticas y directorios con política anterior, native/fallback según configuración y montaje, claves RAW/HW_WRAPPED con backend simulado o soportado, add/remove y reapertura concurrente, control de idmap y ausencia de clave. No se han ejecutado cifrados ni se afirma seguridad criptográfica total.

## Fuentes fijadas

| Ruta | Base | Destino |
|---|---|---|
| `block/blk-crypto.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/block/blk-crypto.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/block/blk-crypto.c) |
| `fs/crypto/Kconfig` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/fs/crypto/Kconfig) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/crypto/Kconfig) |
| `fs/crypto/Makefile` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/fs/crypto/Makefile) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/crypto/Makefile) |
| `fs/crypto/block.c` | No consultada | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/crypto/block.c) |
| `fs/crypto/crypto.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/fs/crypto/crypto.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/crypto/crypto.c) |
| `fs/crypto/fscrypt_private.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/fs/crypto/fscrypt_private.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/crypto/fscrypt_private.h) |
| `fs/crypto/hooks.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/fs/crypto/hooks.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/crypto/hooks.c) |
| `fs/crypto/inline_crypt.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/fs/crypto/inline_crypt.c) | Consulta 404 |
| `fs/crypto/keyring.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/fs/crypto/keyring.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/crypto/keyring.c) |
| `fs/crypto/keysetup.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/fs/crypto/keysetup.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/crypto/keysetup.c) |
| `fs/crypto/policy.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/fs/crypto/policy.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/crypto/policy.c) |
| `include/linux/blk-crypto.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/blk-crypto.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/blk-crypto.h) |
| `include/linux/fscrypt.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/fscrypt.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/fscrypt.h) |
| `include/uapi/linux/fscrypt.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/fscrypt.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/fscrypt.h) |

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->

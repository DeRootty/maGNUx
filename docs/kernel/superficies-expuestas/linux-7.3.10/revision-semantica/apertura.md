# Apertura de archivos: O_EMPTYPATH y OPENAT2_REGULAR

> [Índice de revisión](README.md) · [Diferencial general](../README.md) · [Evidencias del lote 003](lote-003.json)

**Revisiones:** Linux vanilla v6.18.66 (`2c7bb1d0212c23234a9f85123eb7a36eecc76776`) → v7.3.10 (`ea5adf2e9e933a41805de530979d773340ee0cc0`). Cotejo estático de contratos seleccionados, no auditoría integral ni prueba ejecutada.

## 1. Diferencial declarativo y disponibilidad

La cabecera asm-generic/fcntl.h reexpresa los valores octales de los flags preexistentes mediante desplazamientos equivalentes (O_CREAT, O_CLOEXEC, otros); no se detecta cambio de sus valores genéricos. Se documentan huecos reservados por colisiones de arquitecturas y se añade O_EMPTYPATH (bit 26, sujeto a las definiciones de arquitectura). openat2.h añade OPENAT2_REGULAR (bit 32 de open_how.flags, u64). La estructura open_how mantiene tres campos u64, tamaño 24 bytes. No equivale al bit interno __O_REGULAR (30), que no se debe pasar como opción pública.

Fuentes: ([base](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/asm-generic/fcntl.h) / [destino](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/asm-generic/fcntl.h)); ([base](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/openat2.h) / [destino](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/openat2.h)); ([base](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/fcntl.h) / [destino](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/fcntl.h)).

## 2. O_EMPTYPATH: resolución por descriptor

- La base no incluye O_EMPTYPATH. En destino se admite en la máscara de open/openat y openat2, incluso en la combinación de flags válidos para O_PATH. Se traduce a LOOKUP_EMPTY en la apertura. Una cadena vacía sin el flag sigue dando ENOENT; con él puede seleccionar el objeto del descriptor indicado, incluso si es un archivo no directorio. Con AT_FDCWD el punto de inicio es el cwd actual.
- Se produce una apertura nueva del objeto seleccionado, no una duplicación equivalente a dup, y permanecen las comprobaciones de apertura aplicables. No se considera que poseer un O_PATH garantice poder convertirlo en un fd de lectura/escritura: las comprobaciones del nuevo modo de acceso, filesystem y LSM se siguen aplicando.
- En el caso de fd explícito inválido, la resolución devuelve EBADF. La regla de que un descriptor de inicio no directorio no permite buscar una ruta no vacía se conserva (ENOTDIR).
- Contrato antiguo relevante: open/openat enmascaran flags desconocidos, mientras openat2 exige validación estricta. Por ello, un flag no reconocido no tiene por qué producir el mismo error en ambos caminos de compatibilidad. El destino tiene prueba upstream de reapertura de O_PATH y ENOENT sin flag.

Fuentes: [flags](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/open.c#L1183-L1233), [LOOKUP_EMPTY](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/open.c#L1330-L1335), [entrada de apertura](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/open.c#L1409-L1467), [selección de descriptor](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/namei.c#L2732-L2775), [validación final](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/namei.c#L4828-L4846), [selftest](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/tools/testing/selftests/filesystems/openat2/emptypath_test.c).

## 3. OPENAT2_REGULAR

- Solicita apertura exclusivamente de archivo regular usando openat2. No es representable con flags int de open/openat; la antigua syscall enmascara el bit interno, no lo convierte en opción pública. En destino se traduce internamente para que pueda ser utilizado también por las vías de apertura del filesystem; se elimina antes de observarlo por F_GETFL.
- O_DIRECTORY y OPENAT2_REGULAR juntos son contradictorios y producen EINVAL; OPENAT2_REGULAR no está en la máscara de flags permitidos para O_PATH (EINVAL en openat2). La condición normal sobre el objeto final no regular provoca EFTYPE; pueden preceder otros errores de nombre, combinación, permiso o filesystem, por ejemplo EISDIR en ciertos modos O_CREAT. No es garantía de un errno único para toda petición inválida ni prueba de filtrado de todo efecto lateral de cada filesystem.
- Se preserva la validación de modos y flags reservados; la restricción del tipo no sustituye permisos ni opciones RESOLVE_*.

Fuentes: [validación](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/open.c#L1202-L1307), [eliminación de flag interno](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/open.c#L1012-L1013), [tipo final](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/namei.c#L4810-L4846), [selftests](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/tools/testing/selftests/filesystems/openat2/openat2_test.c).

## 4. Pendiente

Ejecutar pruebas de archivos regulares, directorios, symlinks, dispositivos y FIFO; modo O_PATH, permisos/LSM, fd inválido, cadena vacía, flags desconocidos en ambas familias, F_GETFL, compat y caminos de atomic_open por filesystem. No se declara una revisión exhaustiva de open, de todas sus flags ni de cada arquitectura.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->

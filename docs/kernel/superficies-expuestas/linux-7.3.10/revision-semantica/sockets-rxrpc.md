# AF_RXRPC: consultas, seguridad RXKAD y transporte

> [Índice semántico](README.md) · [Evidencia lote 028](lote-028.json) · [Despacho común, lote 018](sockets-despacho.md)

**Alcance:** comparación estática focalizada de las dos revisiones fijadas, sin ejecutar el kernel. No se modifica la referencia vanilla 6.18.66 ni se atribuye autoridad a anillos de maGNUx. Los símbolos internos son evidencia, no API de usuario.

## L028-A — AF_RXRPC: identidad de UAPI y consulta RXRPC_SUPPORTED_CMSG

La cabecera UAPI rxrpc.h y rxrpc.rst son idénticas byte a byte; los números no cambian en este corte. La consulta SOL_RXRPC/RXRPC_SUPPORTED_CMSG sigue devolviendo RXRPC__SUPPORTED - 1 como int y exige longitud al menos sizeof(int), con -ETOOSMALL si no alcanza dentro del proveedor. Cambia a getsockopt_iter; el despachador de destino valida longitud negativa con -EINVAL antes del proveedor y escribe optlen incluso si este devuelve error; una escritura de longitud fallida produce -EFAULT antes del hook BPF posterior. En base el proveedor comprobaba nivel antes de leer longitud y solo intentaba escribirla tras copiar correctamente el valor. SOL_SOCKET mantiene despacho distinto. No se repite el contrato común de lote 018: aquí se identifica su efecto en el proveedor. Ensayar buffers solo lectura, insuficientes, longitud negativa y fallos de copia, BPF/LSM, compat.

## L028-B — RXKAD: sustitución del proveedor criptográfico y admisión de claves

Base asigna transformaciones crypto_skcipher (DES-PCBC en claves de servidor y PCBC-FCRYPT en conexión). Destino conserva tamaños de entrada en la preparación de servidor (8 bytes), asigna un contexto DES y llama a des_expand_key; devuelve su error y libera memoria sensible. Para la conexión asigna fcrypt_key, prepara la clave y libera con kfree_sensitive; el fallo de nivel no admitido conserva -EKEYREJECTED y ahora libera la asignación. Kconfig deja de seleccionar CRYPTO_MANAGER, CRYPTO_SKCIPHER, CRYPTO_PCBC y CRYPTO_FCRYPT desde RXKAD, y AF_RXRPC selecciona CRYPTO_LIB_DES si RXKAD; Makefile incluye fcrypt.o. No se presume equivalencia de algoritmo, política de claves débiles, interoperabilidad ni rendimiento; cotejar des_expand_key y los perfiles efectivos y validar alta de keys con pruebas de ambos extremos.

## L028-C — RXKAD: FIPS y disponibilidad de la familia

En destino rxkad_init comprueba fips_enabled y devuelve -ENOENT si está activo. La tabla de security.c incluye RXKAD con CONFIG_RXKAD; rxrpc_init_security propaga el error, deshace inicializaciones anteriores y af_rxrpc.c llama a esa función antes de registrar familia, protocolo y tipos de claves. Por tanto, en esa configuración, no es únicamente rechazo de una operación cifrada: el camino de inicialización observado aborta antes del registro de AF_RXRPC. Base también podía fallar al solicitar la transformación o asignar su request; no se afirma que admitiera FIPS ni que el usuario reciba necesariamente ENOENT al crear socket. Ensayar AF_RXRPC built-in/modular, RXKAD habilitado/deshabilitado y perfiles FIPS; no modificar políticas del sistema para la prueba.

## L028-D — RXKAD: preparación, datos y validación de ticket

La preparación del checksum usa buffer en pila y rutina directa, sin las asignaciones de buffer/request de base. Cifrado y descifrado de paquetes en los niveles AUTH/ENCRYPT emplean llamadas directas; el camino de error por asignación de skcipher_request y retornos de la transformación ya no existe en esas ramas; la validación posterior de longitud y checksum permanece. En el ticket DEST se verifica alineación a DES_BLOCK_SIZE antes de desencriptar y se aborta internamente con RXKADBADTICKET/-EPROTO si no se cumple. La respuesta se cifra antes de skb_store_bits, y se descifra con contexto propio de pila en vez de request global protegido por mutex. No convertir retornos internos en un errno de sendmsg/recvmsg ni declarar que la representación en la red es equivalente: verificar vectores, tickets, errores y pares entre versiones.

## L028-E — RxRPC: MTU y límite de relleno de sondeo

Al obtener ruta de peer, destino acota dst_mtu mediante IP_MAX_MTU para IPv4 o IP6_MAX_MTU para IPv6; antes copiaba el MTU de ruta directamente. El resultado alimenta max_data y pmtud_bad tras descontar cabeceras; afecta rutas cuya MTU exceda el máximo, no promete un tamaño de payload universal. En ACK de sondeo PMTU se omite el sondeo si el relleno con páginas cero no cabe en los kvec restantes; se libera el ACK por skip, sin envío. La decisión no es confirmación de entrega ni nuevo error público. Ensayar IPv4/IPv6, MTU extremo y observación de ACK/estado de PMTU.

## L028-F — AF_RXRPC: perfil IPv6 y nuevos KUnit

La condición Kconfig de AF_RXRPC_IPV6 se simplifica a depends on IPV6 dentro de if AF_RXRPC, frente a la expresión anterior que distinguía valores y/m de ambos. No se deduce una matriz efectiva sin resolver Kconfig y enlazado. La adaptación setup_udp_tunnel_sock recibe local->socket->sk y bind/connect usan sockaddr_unsized (cambios internos de firma; no son nuevas estructuras UAPI). recvmsg.c conserva hash; sendmsg.c cambia asignación de objeto. La nueva opción AF_RXRPC_KUNIT_TEST depende de KUNIT y RXKAD; los archivos de tests añadidos contienen casos test_fcrypt_pcbc y test_des_pcbc. Fueron leídos, no compilados ni ejecutados. Ensayar perfiles y/m/n, matrices de red, pruebas upstream y compatibilidad real de claves/paquetes.

**Pendientes:** error de creación real bajo FIPS, perfil Kconfig y proveedores criptográficos completos, pruebas de claves y tráfico, límites y errores de socket, compat/x32, BPF/LSM y revisión humana; no se acredita seguridad criptográfica. Otros contratos RxRPC/AFS y proveedores quedan fuera.

## Fuentes fijadas

| Ruta | Base | Destino |
|---|---|---|
| `Documentation/networking/rxrpc.rst` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/Documentation/networking/rxrpc.rst) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/Documentation/networking/rxrpc.rst) |
| `include/linux/net.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/net.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/net.h) |
| `include/uapi/linux/rxrpc.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/rxrpc.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/rxrpc.h) |
| `net/rxrpc/.kunitconfig` | No presente en inventario directo | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/rxrpc/.kunitconfig) |
| `net/rxrpc/Kconfig` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/rxrpc/Kconfig) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/rxrpc/Kconfig) |
| `net/rxrpc/Makefile` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/rxrpc/Makefile) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/rxrpc/Makefile) |
| `net/rxrpc/af_rxrpc.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/rxrpc/af_rxrpc.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/rxrpc/af_rxrpc.c) |
| `net/rxrpc/ar-internal.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/rxrpc/ar-internal.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/rxrpc/ar-internal.h) |
| `net/rxrpc/fcrypt.c` | No presente en inventario directo | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/rxrpc/fcrypt.c) |
| `net/rxrpc/key.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/rxrpc/key.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/rxrpc/key.c) |
| `net/rxrpc/local_object.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/rxrpc/local_object.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/rxrpc/local_object.c) |
| `net/rxrpc/output.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/rxrpc/output.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/rxrpc/output.c) |
| `net/rxrpc/peer_object.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/rxrpc/peer_object.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/rxrpc/peer_object.c) |
| `net/rxrpc/recvmsg.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/rxrpc/recvmsg.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/rxrpc/recvmsg.c) |
| `net/rxrpc/rxkad.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/rxrpc/rxkad.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/rxrpc/rxkad.c) |
| `net/rxrpc/security.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/rxrpc/security.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/rxrpc/security.c) |
| `net/rxrpc/sendmsg.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/rxrpc/sendmsg.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/rxrpc/sendmsg.c) |
| `net/rxrpc/server_key.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/rxrpc/server_key.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/rxrpc/server_key.c) |
| `net/rxrpc/tests/Makefile` | No presente en inventario directo | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/rxrpc/tests/Makefile) |
| `net/rxrpc/tests/rxrpc_kunit.c` | No presente en inventario directo | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/rxrpc/tests/rxrpc_kunit.c) |
| `net/socket.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/socket.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/socket.c) |

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->

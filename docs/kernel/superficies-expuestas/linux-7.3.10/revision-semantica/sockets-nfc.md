# AF_NFC: UAPI, sockets y envío digital

> [Índice semántico](README.md) · [Manifiesto lote 029](lote-029.json) · [Cruce man-pages](man-pages-lote-029.md)

**Corte:** Linux 6.18.66 → 7.3.10, cotejo estático focalizado. L029-Q–R: cribado de cabecera, RAW/LLCP, generic netlink y rutas NFC seleccionadas. No se valida firmware, controladores ni todos los proveedores HCI/NCI/digital. No se han ejecutado kernel, pruebas ni hardware.

## L029-Q — NFC: cabecera UAPI, documentación, RAW/LLCP y netlink

**Estado:** equivalencia-localizada-y-editorial.

La diferencia en nfc.h UAPI corrige los nombres en comentarios NFC_EVENT_TM_DEACTIVATED, NFC_ATTR_SE_APDU y comentario de pseudocabecera; no altera declaraciones. nfc.rst modifica encabezados. af_nfc.c, llcp.h y cabecera interna nfc.h seleccionada conservan bytes; bind/connect de LLCP y RAW pasan a sockaddr_unsized interno sin redefinir estructura UAPI. Los cuatro hunks de netlink.c sustituyen asignaciones de iteradores/contextos de APDU y trabajo por macros tipadas; no cambian expresamente números, validación de atributos o operación de envío. No concluir identidad de todo netlink, autoridad, ABI compilada o firmware a partir de este cribado. **Pendiente:** tamaños, compat, permisos y matrices por comando NFC_CMD, SE/APDU, LLCP y proveedores/driver.

Fuentes: `include/uapi/linux/nfc.h`, `Documentation/networking/nfc.rst`, `net/nfc/af_nfc.c`, `net/nfc/llcp.h`, `net/nfc/llcp_sock.c`, `net/nfc/rawsock.c`, `net/nfc/netlink.c`, `net/nfc/core.c`, `include/net/nfc/nfc.h`.

## L029-R — NFC digital: propiedad del skb al fallar envío iniciador

**Estado:** cambio-de-limpieza-de-error-confirmado.

nfc_data_exchange delega al im_transceive del proveedor digital (digital_in_send) cuando el target activo coincide. Base falla ENOMEM si no puede asignar data_exch, y al salir con rc distinto de cero libera únicamente data_exch. Destino también libera skb en ambos casos. En las rutas NFC_DEP, ISO14443 y envío de comando se conserva rc devuelto por la operación; este cambio corrige ownership en salida de error localizada, no acredita ausencia de fugas o doble liberación en todo proveedor ni que ese rc se retorne síncronamente a cada syscall. **Pendiente:** inyección de fallos de asignación, etapas de encapsulado/cola y callback; ownership de digital_in_send_dep_req y demás funciones no adquiridas, trazabilidad hasta socket y pruebas hardware.

Fuentes: `net/nfc/digital_core.c`, `net/nfc/core.c`, `net/nfc/rawsock.c`, `include/net/nfc/digital.h`.

## Fuentes fijadas

| Ruta | Base | Destino |
|---|---|---|
| `Documentation/networking/nfc.rst` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/Documentation/networking/nfc.rst) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/Documentation/networking/nfc.rst) |
| `include/net/nfc/digital.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/net/nfc/digital.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/net/nfc/digital.h) |
| `include/net/nfc/nfc.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/net/nfc/nfc.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/net/nfc/nfc.h) |
| `include/uapi/linux/nfc.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/nfc.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/nfc.h) |
| `net/nfc/af_nfc.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/nfc/af_nfc.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/nfc/af_nfc.c) |
| `net/nfc/core.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/nfc/core.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/nfc/core.c) |
| `net/nfc/digital_core.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/nfc/digital_core.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/nfc/digital_core.c) |
| `net/nfc/llcp.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/nfc/llcp.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/nfc/llcp.h) |
| `net/nfc/llcp_sock.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/nfc/llcp_sock.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/nfc/llcp_sock.c) |
| `net/nfc/netlink.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/nfc/netlink.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/nfc/netlink.c) |
| `net/nfc/rawsock.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/nfc/rawsock.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/nfc/rawsock.c) |

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->

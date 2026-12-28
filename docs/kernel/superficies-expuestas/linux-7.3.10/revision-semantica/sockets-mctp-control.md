# MCTP: dirección, opción de socket y envío/recepción

> [Índice semántico](README.md) · [Manifiesto lote 032](lote-032.json) · [Cruce man-pages](man-pages-lote-032.md)

**Corte:** Linux 6.18.66 → 7.3.10. Interfaz AF_MCTP, despacho de opciones y límites de observación. Cotejo estático focalizado; sin ejecución, certificación de compat ni validación de hardware.

## L032-M — Bind/connect y formato de dirección

**Estado:** equivalencia-localizada-de-validaciones.

La cabecera UAPI mctp.h y mctp.rst son idénticas. Bind cambia al tipo interno sockaddr_unsized y mantiene longitud mínima, familia, padding, CAP_NET_BIND_SERVICE y control de socket ya ligado. Connect exige longitud exacta, familia, padding, tag cero y ausencia de bit IC; solo antes de bind, establece filtro de recepción de peer, no establece una conexión remota de transporte. La coincidencia del formato no acredita autoridad real, compat ni validez de todos los EID. Pendiente matriz de longitudes y estado, wildcard, IC/peer y namespace.

Fuentes: `include/uapi/linux/mctp.h`, `Documentation/networking/mctp.rst`, `net/mctp/af_mctp.c`, `include/net/mctp.h`.

## L032-N — MCTP_OPT_ADDR_EXT y retorno de longitud

**Estado:** cambio-de-despacho-y-error-observable.

En MCTP getsockopt se mantiene SOL_MCTP y longitud exactamente sizeof(int) para MCTP_OPT_ADDR_EXT; destino recibe sockopt con iterador, normaliza valor booleano y copia al iterador, no una nueva opción. Setsockopt conserva longitud exacta. La conversión de net/socket.c previamente acreditada en 028 lee optlen y rechaza negativo antes del callback, y escribe longitud de vuelta incluso cuando callback devuelve error (EFAULT si falla el writeback); en base el proveedor comprobaba nivel antes de leer optlen. Por ello un nivel erróneo con longitud inválida o una opción desconocida con longitud negativa puede presentar precedencia distinta, incluso error final tras copia efectiva. SOL_SOCKET usa camino general distinto; hook de seguridad y BPF cgroup condicionan resultado (BPF no compat). Pendiente matriz de punteros, precedencia, longitud escrita en error, compat y observación del buffer. No se repite acreditación del dispatcher genérico.

Fuentes: `net/mctp/af_mctp.c`, `include/uapi/linux/mctp.h`, `net/socket.c`, `include/linux/net.h`.

## L032-O — Emisión aceptada no equivale a entrega

**Estado:** equivalencia-localizada-de-frontera.

mctp_sendmsg conserva validaciones de dirección, CAP_NET_RAW, regla de MCTP_TAG_PREALLOC con OWNER, EDESTADDRREQ sin dirección, y extensión directa solo con addr_ext y longitud suficiente; valida atributos y libera destino. Retorna longitud tras aceptación por el camino de salida, no confirmación del peer. La recepción expone EID origen observado y, si addr_ext, ifindex/haddr, con semántica MSG_TRUNC. Las rutas pueden alterar la dirección efectivamente usada (L032-P–S); cabecera UAPI de tags y tag2 no cambia. Pendiente ioctl/tag2 completo, errores de copia, EID, autoridad, ruta y hardware; no cerrar control de tags integral.

Fuentes: `net/mctp/af_mctp.c`, `net/mctp/route.c`, `include/uapi/linux/mctp.h`, `net/mctp/test/sock-test.c`.

## Fuentes fijadas

| Ruta | Base | Destino |
|---|---|---|
| `Documentation/networking/mctp.rst` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/Documentation/networking/mctp.rst) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/Documentation/networking/mctp.rst) |
| `include/linux/net.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/net.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/net.h) |
| `include/net/mctp.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/net/mctp.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/net/mctp.h) |
| `include/uapi/linux/mctp.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/mctp.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/mctp.h) |
| `net/mctp/af_mctp.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/mctp/af_mctp.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/mctp/af_mctp.c) |
| `net/mctp/route.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/mctp/route.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/mctp/route.c) |
| `net/mctp/test/sock-test.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/mctp/test/sock-test.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/mctp/test/sock-test.c) |
| `net/socket.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/socket.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/socket.c) |

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->

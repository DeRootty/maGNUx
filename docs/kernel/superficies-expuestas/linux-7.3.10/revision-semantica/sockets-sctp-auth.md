# SCTP: autenticación, cookies y recepción

> [Índice semántico](README.md) · [Evidencia lote 027](lote-027.json)

**Alcance:** comparación estática focalizada de las dos revisiones fijadas; no se ejecutaron los kernels. Los símbolos internos son evidencia de la frontera, no API pública.

## L027-A — UAPI estable y validación de parámetros de cookie

La cabecera UAPI SCTP y sctp.rst conservan hash. Destino incorpora sctp_auth_verify_cookie_params antes de restaurar información de asociación de la cookie. Si la cookie tiene autenticación habilitada o el endpoint ha deshabilitado autenticación, la función devuelve verdadero sin aplicar esta comprobación adicional; en otro caso valida tipos y longitudes de RANDOM, HMAC y CHUNKS, IDs de HMAC admitidos, presencia de SHA1 y exclusión de chunks INIT, INIT_ACK, SHUTDOWN_COMPLETE y AUTH. No se convierte la presencia de SHA1 en obligación universal de negociar ese algoritmo ni se deriva el errno de usuario de una función de validación interna. Ensayar pares, options y cookies inválidas.


## L027-B — Fallo de cálculo de HMAC en recepción y emisión

El cálculo HMAC pasa de void a int: si falla la obtención de clave derivada retorna -ENOMEM. Recepción comprueba el resultado, libera el digest guardado y devuelve SCTP_IERROR_NOMEM; emisión libera recursos asociados al fallo y retorna -ENOMEM desde el empaquetado. El consumidor del resultado trata ahora pkt_count <= 0. No equiparar estas rutas internas con ENOMEM garantizado en sendmsg o recvmsg, ni con entrega de una notificación; falta prueba de presión y de tratamiento completo del error.


## L027-C — Comprobación de longitud en la unidad protocolaria

El límite de la comprobación de longitud de SACK (bloques gap ACK y TSN duplicados) que antes usaba el tamaño de skb se circunscribe en destino a la longitud declarada del chunk descontando su cabecera. La ruta de error IPv6 valida offsets antes de acceder a las cabeceras y contempla ICMP6 INERRORS y -EINVAL en el tratamiento del error malformado. Son protecciones localizadas de límites de entrada; no prueban una política general de descarte, notificación o entrega de errores a cada API.

**Ensayos y límites:** Comparar autenticación habilitada/deshabilitada, parámetros malformados y fallos de memoria; validar errores y notificaciones efectivamente visibles, IPv4/IPv6 y configuraciones. No se ejecutaron ensayos.

## Fuentes fijadas

| Ruta | Base | Destino |
|---|---|---|
| `Documentation/networking/sctp.rst` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/Documentation/networking/sctp.rst) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/Documentation/networking/sctp.rst) |
| `include/net/sctp/auth.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/net/sctp/auth.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/net/sctp/auth.h) |
| `include/uapi/linux/sctp.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/sctp.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/sctp.h) |
| `net/sctp/auth.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/sctp/auth.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/sctp/auth.c) |
| `net/sctp/ipv6.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/sctp/ipv6.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/sctp/ipv6.c) |
| `net/sctp/output.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/sctp/output.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/sctp/output.c) |
| `net/sctp/sm_make_chunk.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/sctp/sm_make_chunk.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/sctp/sm_make_chunk.c) |
| `net/sctp/sm_statefuns.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/sctp/sm_statefuns.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/sctp/sm_statefuns.c) |

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->

# XFRM: identidad de asociación, migración y observación

> [Índice semántico](README.md) · [Evidencia lote 020](lote-020.json)

**Alcance:** comparación estática de las dos revisiones fijadas; no se ha ejecutado ninguno de los kernels.

## L020-U — MARK exacto en búsqueda de asociaciones por SPI

La ruta de xfrm_user que busca por SPI usa xfrm_state_lookup_exact en destino: coincidencia de valor v y máscara m de MARK, tras obtener v&m; sin MARK queda (0,0). Base usaba búsqueda con semántica de máscara del objeto (mark & x->mark.m) == x->mark.v. Afecta comandos de identificación de SA por SPI, incluidas consulta/retirada y otras búsquedas explícitas que pasan por ese helper; xfrm_state_lookup_byaddr para la rama no SPI y búsqueda de paquete siguen con semántica de máscara. Todas las peticiones XFRM requieren netlink_net_capable CAP_NET_ADMIN incluso GET. Identidad, selección de paquete y derecho a controlar SA no se deben fusionar.


## L020-V — XFRM_MSG_MIGRATE_STATE: traslado individual de SA

Nuevo comando con xfrm_user_migrate_state: reserved cero, SPI no cero, flags conocidos CLEAR_OFFLOAD y UPDATE_H2H_SEL; sin CONFIG_XFRM_MIGRATE ENOPROTOOPT. Familia destino AF_INET/AF_INET6, disponibilidad IPv6 y prefijo/selector de host comprobados; búsqueda exacta de SA ESRCH y colisión de tupla EEXIST. La lista de atributos aceptados incluye MARK, ENCAP (omitir hereda, cero limpia, UDP_ENCAP_ESPINUDP admitido), OFFLOAD (explícito o herencia salvo flag), SET_MARK/MASK, MTIMER/keepalive con sus guardas. No admite SA_DIR en la petición. Se clonan parámetros de SA, algoritmos y estado según las ramas de migración, no es creación libre de otra SA ni traslado automático de políticas. CONFIG, familia, estado y proveedor limitan ejecución incluso con autoridad. xfrm_compat incorpora el comando con layout compatible; no se ha ejecutado compat.


## L020-W — Migración: efecto, fallo de instalación y notificación

El camino sincroniza la nueva SA con la anterior mediante xfrm_migrate_sync, retira la anterior e instala la nueva; verifica estado válido. Ante fallo inesperado de instalación después de la retirada pueden quedar ambas ausentes (el código advierte del riesgo de restaurar estados con reutilización). El aviso XFRMNLGRP_MIGRATE es posterior al efecto: fallo de notificación puede dejar extack pero retorno cero. La notificación puede incorporar SA_DIR no admisible en la petición. Por tanto no reenviar fielmente el mensaje recibido como control, ni deducir rollback, entrega de aviso, continuidad de paquetes o atomicidad de la mutación. Mantener separado resultado de petición, estado de SA y evidencia de observador.


## L020-X — TFC padding y actualización de estadísticas de SA

Nuevo límite de TFC padding IP_MAX_MTU, exceso EINVAL además de la validación de tipo previa; no constituye garantía de tamaño de paquete resultante independiente de otras cabeceras/MTU. El dump GETSA pasa a recoger referencias por lotes y actualiza estadísticas de hardware bajo x->lock cuando el estado no está DEAD; consulta exacta también refresca. Hay reanudación ante error de construcción; no convertir volcado multipart en instantánea atómica ni asumir offload efectivo o estadísticas siempre completas. CAP_NET_ADMIN permanece exigido.

**Ensayos y límites:** Ensayar pares MARK con valor igual y máscara distinta por SPI y por dirección, colisiones y familia inválida, migración con/sin configuración y offload, fallo de instalación y multicast, TFC límite y exceso, estadísticas con retirada concurrente. Sin ejecución de IPsec, criptografía, tráfico o compat.

## Fuentes fijadas

| Ruta | Base | Destino |
|---|---|---|
| `include/net/xfrm.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/net/xfrm.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/net/xfrm.h) |
| `include/uapi/linux/xfrm.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/xfrm.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/xfrm.h) |
| `net/xfrm/Kconfig` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/xfrm/Kconfig) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/xfrm/Kconfig) |
| `net/xfrm/xfrm_compat.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/xfrm/xfrm_compat.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/xfrm/xfrm_compat.c) |
| `net/xfrm/xfrm_device.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/xfrm/xfrm_device.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/xfrm/xfrm_device.c) |
| `net/xfrm/xfrm_output.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/xfrm/xfrm_output.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/xfrm/xfrm_output.c) |
| `net/xfrm/xfrm_policy.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/xfrm/xfrm_policy.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/xfrm/xfrm_policy.c) |
| `net/xfrm/xfrm_state.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/xfrm/xfrm_state.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/xfrm/xfrm_state.c) |
| `net/xfrm/xfrm_user.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/xfrm/xfrm_user.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/xfrm/xfrm_user.c) |

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->

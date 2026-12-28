# WireGuard: API de control Generic Netlink y YNL

> [Índice semántico](README.md) · [Manifiesto lote 038](lote-038.json) · [Cruce man-pages](man-pages-lote-038.md)

**Corte:** Linux 6.18.66 → 7.3.10. Cotejo de la familia wireguard y sus políticas generadas, con referencias al despacho común acreditado en 018/019/035. Cotejo estático focalizado; sin ejecución, certificación de compat ni validación de hardware.

## L038-A — Especificación YNL, identificadores y disponibilidad

**Estado:** incorporacion-documental-y-codigo-generado.

El directorio WireGuard conserva sus 28 archivos y subdirectorio selftest, añade generated/ con netlink.c y netlink.h; Makefile enlaza generated/netlink.o. Se incorpora wireguard.yaml, el encabezado UAPI pasa a generado y pierde el comentario extenso anterior, con documentación trasladada a la especificación. Familia wireguard, versión 1, WG_KEY_LEN=32, comandos GET=0 y SET=1, orden de atributos y valores individuales de flags conservados; desaparecen constantes agregadas __WGDEVICE_F_ALL, __WGPEER_F_ALL y __WGALLOWEDIP_F_ALL de la cabecera, sustituidas en políticas por máscaras 1/7/1. Posible incompatibilidad de compilación de consumidores de esos nombres, no cambio de números de mensaje por sí mismo. BUILD_BUG_ON coteja tamaños con Noise. CONFIG_WIREGUARD y WIREGUARD_DEBUG siguen disponibles. Pendiente herramientas, regeneración y traducción, sin compilar ni ejecutar YNL.

Fuentes: `drivers/net/Kconfig`, `drivers/net/Makefile`, `drivers/net/wireguard/Makefile`, `drivers/net/wireguard/netlink.c`, `drivers/net/wireguard/generated/netlink.c`, `drivers/net/wireguard/generated/netlink.h`, `Documentation/netlink/specs/wireguard.yaml`, `include/uapi/linux/wireguard.h`.

## L038-B — GET_DEVICE: política de solicitud y cabecera

**Estado:** cambio-de-validacion-confirmado-estaticamente.

Se reemplaza genl_ops por genl_split_ops con GET solo DUMP y SET solo DO, ambas GENL_UNS_ADMIN_PERM. Base maxattr común WGDEVICE_A_MAX y resv_start_op=SET+1; destino GET maxattr IFNAME (solo IFINDEX/IFNAME), SET maxattr PEERS y sin inicializador resv_start_op. genl_header_check deja de eximir estos comandos del examen de reserved y banderas; bits ambiguos/reservados devuelven EINVAL, además de rechazo por atributos fuera de política con validación estricta. No inferir que GET antes procesaba campos de configuración; cambiaba su admisión/parsing, no su acción de lectura. Pendiente solicitudes antiguas no canónicas, extack, compat y permisos reales.

Fuentes: `drivers/net/wireguard/netlink.c`, `drivers/net/wireguard/generated/netlink.c`, `include/uapi/linux/wireguard.h`, `net/netlink/genetlink.c`, `include/net/genetlink.h`, `lib/nlattr.c`, `include/net/netlink.h`.

## L038-C — SET_DEVICE: validación anidada antes de mutar

**Estado:** cambio-de-validacion-y-orden-confirmado-estaticamente.

Antes las políticas peer y allowedip se aplicaban a cada elemento al recorrer los arrays dentro de set_device/set_peer. Destino incorpora NLA_POLICY_NESTED_ARRAY recursivas en política SET: el dispatcher llama __nlmsg_parse con dicha política antes del callback; lib/nlattr.c valida cada elemento con política hija y conserva extack. Los nla_parse_nested internos usan NULL como política porque ya se comprobó estructura/tipos. Claves 32, endpoint mínimo 16, IP mínima 4, máscaras 1/7/1, intervalo U16 y tiempos 16. Error de política de peer posterior puede impedir toda entrada al callback, a diferencia del orden anterior; no implica atomicidad para errores semánticos o fallos de recurso posteriores. Pendiente orden de efectos, extack y casos anidados/malformados.

Fuentes: `drivers/net/wireguard/netlink.c`, `drivers/net/wireguard/generated/netlink.c`, `Documentation/netlink/specs/wireguard.yaml`, `include/uapi/linux/wireguard.h`, `lib/nlattr.c`, `net/netlink/genetlink.c`, `include/net/netlink.h`.

## L038-D — Autoridad, búsqueda y vida del dump

**Estado:** equivalencia-estatica-localizada-con-delta-de-admision.

GENL_UNS_ADMIN_PERM exige netlink_ns_capable sobre user_ns de la red del socket; netnsok=true se conserva. lookup_interface exige exactamente uno IFINDEX/IFNAME (EBADR), busca en sock_net (ENODEV), rechaza tipo no WireGuard (EOPNOTSUPP). GET start retiene referencia; dumpit bajo RTNL y device_update_lock incluye puerto, fwmark, identidad y peers, NLM_F_MULTI, cursor y comprobación con device_update_gen; done suelta dispositivo y peer. SET exige además ns_capable del creating_net para puerto/fwmark, o EPERM si falta autoridad/red. No confundir CAP_NET_ADMIN de red receptora con la de creación; no atribuir garantía de confidencialidad de material sensible ni snapshot atómico. Pendiente LSM, namespace, migración, interrupciones de dump y usuario autorizado.

Fuentes: `drivers/net/wireguard/netlink.c`, `drivers/net/wireguard/generated/netlink.c`, `drivers/net/wireguard/device.c`, `net/netlink/genetlink.c`, `net/netlink/af_netlink.c`, `include/uapi/linux/wireguard.h`.

## L038-E — SET: cambios de identidad, peers y AllowedIPs

**Estado:** equivalencia-localizada-con-orden-parcial.

Se conservan incremento de generación y orden fwmark/puerto, replace peers, identidad y peers. Peer requiere clave pública exacta; protocolo si presente debe ser 1 (EPFNOSUPPORT); remove/update-only inexistente no crea, clave igual a propia se ignora, endpoint solo se aplica con familia y longitud exactas. AllowedIP exige familia/IP/máscara y longitud exacta IPv4/IPv6, CIDR hasta 32/128; flags eliminar o insertar, EINVAL si combinación inválida; keepalive puede emitir al activar. No confundir rechazo de atributos en C con transacción: cambios previos a error de función pueden persistir; se preserva memzero_explicit de copia de claves al salir. Pendiente autoría, orden, errores semánticos, confidencialidad y ensayos.

Fuentes: `drivers/net/wireguard/netlink.c`, `drivers/net/wireguard/allowedips.c`, `drivers/net/wireguard/peer.c`, `drivers/net/wireguard/socket.c`, `drivers/net/wireguard/noise.c`, `include/uapi/linux/wireguard.h`.

## Fuentes fijadas

| Ruta | Base | Destino |
|---|---|---|
| `Documentation/netlink/specs/wireguard.yaml` | Ausente según inventario de directorio | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/Documentation/netlink/specs/wireguard.yaml) |
| `drivers/net/Kconfig` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/net/Kconfig) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/net/Kconfig) |
| `drivers/net/Makefile` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/net/Makefile) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/net/Makefile) |
| `drivers/net/wireguard/Makefile` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/net/wireguard/Makefile) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/net/wireguard/Makefile) |
| `drivers/net/wireguard/allowedips.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/net/wireguard/allowedips.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/net/wireguard/allowedips.c) |
| `drivers/net/wireguard/device.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/net/wireguard/device.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/net/wireguard/device.c) |
| `drivers/net/wireguard/generated/netlink.c` | Ausente según inventario de directorio | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/net/wireguard/generated/netlink.c) |
| `drivers/net/wireguard/generated/netlink.h` | Ausente según inventario de directorio | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/net/wireguard/generated/netlink.h) |
| `drivers/net/wireguard/netlink.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/net/wireguard/netlink.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/net/wireguard/netlink.c) |
| `drivers/net/wireguard/noise.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/net/wireguard/noise.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/net/wireguard/noise.c) |
| `drivers/net/wireguard/peer.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/net/wireguard/peer.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/net/wireguard/peer.c) |
| `drivers/net/wireguard/socket.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/net/wireguard/socket.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/net/wireguard/socket.c) |
| `include/net/genetlink.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/net/genetlink.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/net/genetlink.h) |
| `include/net/netlink.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/net/netlink.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/net/netlink.h) |
| `include/uapi/linux/wireguard.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/wireguard.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/wireguard.h) |
| `lib/nlattr.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/lib/nlattr.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/lib/nlattr.c) |
| `net/netlink/af_netlink.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/netlink/af_netlink.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/netlink/af_netlink.c) |
| `net/netlink/genetlink.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/netlink/genetlink.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/netlink/genetlink.c) |

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->

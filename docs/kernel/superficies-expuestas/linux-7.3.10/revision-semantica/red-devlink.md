# Devlink: identidad de dispositivo, parámetros, recursos y tasas

> [Índice semántico](README.md) · [Evidencia lote 020](lote-020.json)

**Alcance:** comparación estática de las dos revisiones fijadas; no se ha ejecutado ninguno de los kernels.

## L020-H — DEVLINK_ATTR_INDEX: identidad alternativa y representación

El índice es NLA_UINT acotado a U32_MAX, identificador alternativo al par bus/dev, no una identidad persistente universal. Petición con ambos formatos de identificación EINVAL; sin dispositivo registrado resoluble en el namespace del socket ENODEV. Existe la representación alternativa bus devlink_index y nombre decimal; respuestas incluyen índice y bus/dev. Hallazgo estático: el filtro y la política leen NLA_UINT mediante nla_get_uint (admite 4 u 8 bytes); la búsqueda individual usa nla_get_u32. Una representación nativa de ocho bytes cuyo valor no cero cabe en u32 puede pasar rango pero ser interpretada de modo diferente en big-endian (primera mitad de 32 bits). El emisor normal nla_put_uint elige cuatro bytes cuando cabe. Es discrepancia de representación para ensayo de arquitectura/longitud, no un fallo de seguridad observado ni resultado de ejecución. No confundir índice con autorización; cada operación conserva sus flags.


## L020-I — Valores por defecto y restablecimiento de parámetros

PARAM_VALUE_DEFAULT se emite si el modo/driver aporta valor por defecto; bool por defecto se codifica como u8 para distinguir falso de ausencia, el valor bool corriente conserva flag. Driverinit conserva valor inicial y pendiente; restablecer sin default EOPNOTSUPP. Runtime/permanent dependen de callbacks; get_default EOPNOTSUPP omite campo, otros errores se propagan. PARAM_RESET_DEFAULT requiere nombre, tipo y cmode apropiados igual que SET, GENL_ADMIN_PERM y tipo exacto; se omite validación de valor explícito porque es reset, runtime conserva necesidad de operación set y callback de reset. No es restauración integral de dispositivo ni garantía de efecto inmediato del modo driverinit/permanent.


## L020-J — Parámetros U64_ARRAY e identificadores genéricos

Tipo de parámetro U64_ARRAY, máximo 32 elementos. Se transporta como atributos PARAM_VALUE_DATA repetidos, cada uno de cuatro u ocho bytes leído con nla_get_uint, no como bloque de u64s contiguos. Falta de datos o longitud inválida EINVAL, exceso EMSGSIZE; la emisión usa nla_put_uint por elemento. No se afirma que SET normal represente array de cero elementos. Nuevos parámetros genéricos MAX_MAC_PER_VF y MAX_SFS no obligan a proveedores a registrarlos. Mutación administrativa y validación de callback conservadas; separar sintaxis, valor permitido y aplicación.


## L020-K — Volcado de recursos por dispositivo o puerto

RESOURCE_DUMP individual permite puerto opcional: sin índice usa lista del dispositivo, índice sin puerto ENODEV, lista ausente EOPNOTSUPP. El dump multipart incorpora RESOURCE_SCOPE_MASK: bit dispositivo y bit puerto, por omisión ambos, máscara cero explícita EINVAL; otros bits se rechazan por política. Se emite índice del puerto cuando corresponde y se reanuda el volcado por ámbito. La política de RESOURCE_SET no incorpora puerto; no inferir edición de recursos de puerto por simetría con lectura. Consulta sin flag administrativo de esa operación; SET mantiene el propio. Un volcado no es inventario atómico ni prueba de capacidad física libre.


## L020-L — Padres de nodos de tasa entre dispositivos

PARENT_DEV permite identificar un dispositivo padre mediante handle anidado resuelto en el namespace del socket. Solo si ops soporta supported_cross_device_rate_nodes; de lo contrario EOPNOTSUPP. Los nodos de dispositivos anidados comparten lista en el superior y nombres se resuelven por dispositivo; permanecen comprobaciones de padre y ciclos. Respuesta incorpora handle de padre ajeno si corresponde. RATE_SET/NEW administrativos. No equivale a combinar arbitrariamente dos NIC, ni a transacción atómica del planificador, ni a permiso para cruzar namespaces.

**Ensayos y límites:** Ensayar GET individual y dump con índices 4/8 bytes en little y big-endian, doble handle, dispositivos eliminados, default falso/ausente, reset por cmode, arrays 0/1/32/33 elementos y longitudes, ámbitos 0/1/2/3 y puerto inexistente, topologías y callbacks de tasas. Sin pruebas de firmware ni arquitecturas.

## Fuentes fijadas

| Ruta | Base | Destino |
|---|---|---|
| `Documentation/netlink/specs/devlink.yaml` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/Documentation/netlink/specs/devlink.yaml) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/Documentation/netlink/specs/devlink.yaml) |
| `include/net/devlink.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/net/devlink.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/net/devlink.h) |
| `include/net/netlink.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/net/netlink.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/net/netlink.h) |
| `include/uapi/linux/devlink.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/devlink.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/devlink.h) |
| `lib/nlattr.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/lib/nlattr.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/lib/nlattr.c) |
| `net/devlink/core.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/devlink/core.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/devlink/core.c) |
| `net/devlink/devl_internal.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/devlink/devl_internal.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/devlink/devl_internal.h) |
| `net/devlink/netlink.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/devlink/netlink.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/devlink/netlink.c) |
| `net/devlink/netlink_gen.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/devlink/netlink_gen.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/devlink/netlink_gen.c) |
| `net/devlink/param.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/devlink/param.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/devlink/param.c) |
| `net/devlink/port.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/devlink/port.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/devlink/port.c) |
| `net/devlink/rate.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/devlink/rate.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/devlink/rate.c) |
| `net/devlink/resource.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/devlink/resource.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/devlink/resource.c) |

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->

# Team: control independiente de recepción y transmisión

> [Índice semántico](README.md) · [Manifiesto lote 041](lote-041.json) · [Cruce man-pages](man-pages-lote-041.md)

**Corte:** Linux 6.18.66 → 7.3.10. Cotejo estático focalizado; separar identidad UAPI, autoridad, observabilidad, implementación y pruebas. Sin ejecución ni certificación de compatibilidad; no duplicar acreditación de 019/020/039/040.

## L041-M — Nuevas opciones nominales por puerto y compatibilidad de enabled

**Estado:** ampliacion-de-contrato-de-control-confirmada-estaticamente.

team_option team_options añade rx_enabled y tx_enabled como BOOL per_port, accedidas por el mecanismo OPTIONS_SET/GET existente. team_port_enabled ahora es conjunción de ambos; poner enabled=true habilita los dos, false deshabilita ambos; las opciones separadas no fuerzan la otra dirección. team.yaml idéntico y if_team.h UAPI conserva secuencia al eliminar comentarios y espacios, pero la interfaz nominal cambia: no deducir invariancia semántica del encabezado. OPTIONS_SET, OPTIONS_GET y PORT_LIST_GET conservan GENL_ADMIN_PERM en ambos cortes. El mecanismo team_nl_options_set marca explícitamente la opción procesada y envía evento, no afirmar evento separado para cada cambio implícito. Compatibilidad con cliente anterior/nuevo, permisos y notificaciones pendientes.

Fuentes: `drivers/net/team/team_core.c`, `drivers/net/team/team_nl.c`, `include/linux/if_team.h`, `include/uapi/linux/if_team.h`, `Documentation/netlink/specs/team.yaml`, `tools/testing/selftests/drivers/net/team/options.sh`.

## L041-N — Despacho de RX/TX, cola y selección por modo

**Estado:** cambio-de-distribucion-confirmado-estaticamente.

team_adjust_ops elige receive según rx_en_port_count y transmit según tx_en_port_count; team_handle_frame usa rx_enabled y conserva ruta especial link-local cuando no se recibe. team_port_txable depende de linkup y tx habilitado; TX retiene hash e índice dedicados, con WRITE_ONCE y lookup RCU. La prioridad/queue override usa índice TX, y loadbalance, random y roundrobin consultan los puertos TX habilitados; la transmisión random lee count con READ_ONCE, puede no encontrar puerto y descartar. Notificación de lower state refleja TX; habilitar solo RX notifica peers/rejoin multicast, solo TX notifica peers y no rejoin. No probar coherencia atómica de ambas direcciones ni política de todos los modos/hardware; escenarios rx-only, tx-only, failover y reordenamiento pendientes.

Fuentes: `drivers/net/team/team_core.c`, `include/linux/if_team.h`, `drivers/net/team/team_mode_loadbalance.c`, `drivers/net/team/team_mode_random.c`, `drivers/net/team/team_mode_roundrobin.c`, `tools/testing/selftests/drivers/net/team/decoupled_enablement.sh`.

## L041-O — Validación de datos de opciones y vida del dispositivo

**Estado:** cambio-de-validacion-confirmado-estaticamente.

team_nl_options_set_doit exige nla_len(attr_data)==sizeof(u32) o sizeof(s32) para el tipo correspondiente antes de nla_get, devuelve -EINVAL en otro caso tras localizar opción. Se conserva exigencia de DATA para no BOOL y BOOL por presencia, NUL y límite para string; si no hay opción -ENOENT. No asumir rollback de opciones anteriores en un mensaje múltiple. Se reemplaza team->dev por netdev_from_priv(team) en envío, unicast/multicast, referencias y registro; se toma netdev_lock_ops en alta para cambio de estado y se consulta velocidad vía netif_get_link_ksettings. No es nuevo número de atributo ni acreditación del proveedor ethtool. Init aborta ante fallo de notifier. Pendiente fuzz controlado de longitud, secuencias parciales, namespace, lockdep y refs.

Fuentes: `drivers/net/team/team_core.c`, `drivers/net/team/team_nl.c`, `drivers/net/team/team_nl.h`, `include/linux/if_team.h`.

## Fuentes fijadas

| Ruta | Base | Destino |
|---|---|---|
| `Documentation/netlink/specs/team.yaml` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/Documentation/netlink/specs/team.yaml) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/Documentation/netlink/specs/team.yaml) |
| `drivers/net/team/team_core.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/net/team/team_core.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/net/team/team_core.c) |
| `drivers/net/team/team_mode_loadbalance.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/net/team/team_mode_loadbalance.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/net/team/team_mode_loadbalance.c) |
| `drivers/net/team/team_mode_random.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/net/team/team_mode_random.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/net/team/team_mode_random.c) |
| `drivers/net/team/team_mode_roundrobin.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/net/team/team_mode_roundrobin.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/net/team/team_mode_roundrobin.c) |
| `drivers/net/team/team_nl.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/net/team/team_nl.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/net/team/team_nl.c) |
| `drivers/net/team/team_nl.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/net/team/team_nl.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/net/team/team_nl.h) |
| `include/linux/if_team.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/if_team.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/if_team.h) |
| `include/uapi/linux/if_team.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/if_team.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/if_team.h) |
| `tools/testing/selftests/drivers/net/team/decoupled_enablement.sh` | Ausente según inventario | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/tools/testing/selftests/drivers/net/team/decoupled_enablement.sh) |
| `tools/testing/selftests/drivers/net/team/options.sh` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/tools/testing/selftests/drivers/net/team/options.sh) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/tools/testing/selftests/drivers/net/team/options.sh) |

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->

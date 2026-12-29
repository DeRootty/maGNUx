# netdevsim: trayecto de datos, offload simulado y PSP

> [Índice semántico](README.md) · [Manifiesto lote 043](lote-043.json) · [Cruce man-pages](man-pages-lote-043.md)

**Corte:** Linux 6.18.66 → 7.3.10. Cotejo estático focalizado; separar identidad UAPI, autoridad, observabilidad, implementación y pruebas. Sin ejecución ni certificación de compatibilidad; no duplicar acreditación de 019/020/038–041.

## L043-D — Loopback, GRO y significado del contador RX

**Estado:** cambio-de-datos-y-observacion-confirmado.

nsim_start_xmit usa la propia instancia como peer si NETIF_F_LOOPBACK está activa; en otro caso exige peer RCU. La recepción pasa de netif_receive_skb con clasificación de retorno a contabilizar skb->len antes de napi_gro_receive. La cifra anterior y posterior no implica entrega consumada al socket; se modifica el punto de observación y puede variar agrupación. Se incorpora capacidad hw_features LOOPBACK; ndo_set_rx_mode_async devuelve 0 y recibe listas uc/mc. No acreditar filtro real ni semántica universal de drivers.

Fuentes: `drivers/net/netdevsim/netdev.c`, `drivers/net/netdevsim/netdevsim.h`, `tools/testing/selftests/drivers/net/netdevsim/peer.sh`.

## L043-E — Aceptación TC simulada y representación de filtros VLAN

**Estado:** cambio-de-capacidad-y-observacion-confirmado.

El nuevo tc.c separa despacho: CLSBPF conserva su proveedor; CLSFLOWER, TC_SETUP_FT y operaciones ETS replace/destroy responden éxito sin offload hardware y estadísticas ETS cero; TAPRIO conserva replace/destroy/stats; no soportados -EOPNOTSUPP. ALLOW_ERROR_INJECTION conserva sitio de inyección. NDO VLAN CTAG/STAG mantiene bitmaps por VID, rango >= VLAN_N_VID -EINVAL, duplicación/borrado ausente WARN_ON_ONCE, debugfs vlan 0400 lista por etiqueta, teardown advierte residuos. Capacidad declarada y éxito simulado no equivalen a cumplimiento material; cruzar L042, sin repetir mérito VLAN.

Fuentes: `drivers/net/netdevsim/tc.c`, `drivers/net/netdevsim/Makefile`, `drivers/net/netdevsim/bpf.c`, `drivers/net/netdevsim/netdev.c`, `drivers/net/netdevsim/netdevsim.h`.

## L043-F — PSP: agotamiento SPI, cambio de fase y publicación RCU

**Estado:** cambio-de-recursos-y-vida-confirmado.

La asignación SPI deja de enmascarar/incluir fase desde generación en cada creación: si campo ID agotado devuelve -ENOSPC con extack; la rotación alterna fase y reinicia el espacio de contador, cero inválido se preincrementa. Se añade contabilidad TX/RX de paquetes y octetos según trayecto y lectura atómica, no es prueba de integridad criptográfica. Rereg usa mutex, anula puntero RCU y espera periodo antes de unregister; si falla creación la publicación queda nula, y recepción contempla peer sin dispositivo PSP, con fallback UDP. Libre de afirmar aislamiento o seguridad integral; registrar ventana de revocación, resultado negativo, restauración no garantizada.

Fuentes: `drivers/net/netdevsim/psp.c`, `drivers/net/netdevsim/netdevsim.h`, `drivers/net/netdevsim/netdev.c`.

## L043-G — Autopruebas: peers, defaults, dos retiradas locales

**Estado:** pruebas-identificadas-no-ejecutadas.

peer.sh verifica carrier en ambos namespaces al enlazar/desenlazar y al ciclar UP/DOWN. devlink.sh añade default/reset, scopes y recursos; ethtool-coalesce ajusta prueba. Se eliminan ethtool-ring.sh y macsec-offload.sh de este directorio y Makefile; no inferir retirada de funcionalidades o de todas las pruebas, buscar sus reemplazos/traslados antes de certificar. No ejecutar ni registrar PASS, distinguir SKIP dependiente de herramientas.

Fuentes: `tools/testing/selftests/drivers/net/netdevsim/peer.sh`, `tools/testing/selftests/drivers/net/netdevsim/devlink.sh`, `tools/testing/selftests/drivers/net/netdevsim/ethtool-coalesce.sh`, `tools/testing/selftests/drivers/net/netdevsim/Makefile`, `tools/testing/selftests/drivers/net/netdevsim/ethtool-ring.sh`, `tools/testing/selftests/drivers/net/netdevsim/macsec-offload.sh`.

## Fuentes fijadas

| Ruta | Base | Destino |
|---|---|---|
| `drivers/net/netdevsim/Makefile` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/net/netdevsim/Makefile) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/net/netdevsim/Makefile) |
| `drivers/net/netdevsim/bpf.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/net/netdevsim/bpf.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/net/netdevsim/bpf.c) |
| `drivers/net/netdevsim/netdev.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/net/netdevsim/netdev.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/net/netdevsim/netdev.c) |
| `drivers/net/netdevsim/netdevsim.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/net/netdevsim/netdevsim.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/net/netdevsim/netdevsim.h) |
| `drivers/net/netdevsim/psp.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/net/netdevsim/psp.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/net/netdevsim/psp.c) |
| `drivers/net/netdevsim/tc.c` | Ausente según inventario | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/net/netdevsim/tc.c) |
| `tools/testing/selftests/drivers/net/netdevsim/Makefile` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/tools/testing/selftests/drivers/net/netdevsim/Makefile) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/tools/testing/selftests/drivers/net/netdevsim/Makefile) |
| `tools/testing/selftests/drivers/net/netdevsim/devlink.sh` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/tools/testing/selftests/drivers/net/netdevsim/devlink.sh) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/tools/testing/selftests/drivers/net/netdevsim/devlink.sh) |
| `tools/testing/selftests/drivers/net/netdevsim/ethtool-coalesce.sh` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/tools/testing/selftests/drivers/net/netdevsim/ethtool-coalesce.sh) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/tools/testing/selftests/drivers/net/netdevsim/ethtool-coalesce.sh) |
| `tools/testing/selftests/drivers/net/netdevsim/ethtool-ring.sh` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/tools/testing/selftests/drivers/net/netdevsim/ethtool-ring.sh) | Ausente según inventario |
| `tools/testing/selftests/drivers/net/netdevsim/macsec-offload.sh` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/tools/testing/selftests/drivers/net/netdevsim/macsec-offload.sh) | Ausente según inventario |
| `tools/testing/selftests/drivers/net/netdevsim/peer.sh` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/tools/testing/selftests/drivers/net/netdevsim/peer.sh) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/tools/testing/selftests/drivers/net/netdevsim/peer.sh) |

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->

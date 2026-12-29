# VLAN, MACsec y HSR/PRP: evidencia de pruebas sin ejecución

> [Índice semántico](README.md) · [Manifiesto lote 042](lote-042.json) · [Cruce man-pages](man-pages-lote-042.md)

**Corte:** Linux 6.18.66 → 7.3.10. Cotejo estático focalizado; separar identidad UAPI, autoridad, observabilidad, implementación y pruebas. Sin ejecución ni certificación de compatibilidad; no duplicar acreditación de 019/020/038–041.

## L042-N — Selftests y KUnit: ampliación comprobada, resultado pendiente

**Estado:** ampliacion-de-pruebas-sin-ejecucion.

macsec.py nuevo comprueba API offload, límites SecY/SC, estado y VLAN/toggle, con precondiciones iproute2 y proveedor (incluye observación netdevsim), sin demostrar éxito en hardware real. PRP KUnit actualiza estado de prueba al bitmap y casos de avance, duplicado, timeout, fuera de secuencia y llegada tardía LAN B; los scripts nuevos hsr_prp_redbox verifican ping, MAC SAN y TLV/EOT, link_faults usa pérdida/reordenamiento/corte en HSRv0/v1 y PRP, prp_ping redundancia básica; cambian Makefile/registro y settings. vlan_bridge_binding/vlan_hw_filter idénticos y bond_vlan_real_dev acreditado 041. Ningún PASS/FAIL/SKIP observado; pendientes dependencias, perfiles, tolerancias, cobertura de errores y ejecución en entorno controlado.

Fuentes: `tools/testing/selftests/drivers/net/macsec.py`, `tools/testing/selftests/drivers/net/Makefile`, `tools/testing/selftests/drivers/net/config`, `net/hsr/prp_dup_discard_test.c`, `net/hsr/Kconfig`, `net/hsr/Makefile`, `tools/testing/selftests/net/hsr/Makefile`, `tools/testing/selftests/net/hsr/hsr_ping.sh`, `tools/testing/selftests/net/hsr/hsr_prp_redbox.sh`, `tools/testing/selftests/net/hsr/link_faults.sh`, `tools/testing/selftests/net/hsr/prp_ping.sh`, `tools/testing/selftests/net/hsr/settings`, `tools/testing/selftests/net/hsr/config`, `tools/testing/selftests/net/vlan_bridge_binding.sh`, `tools/testing/selftests/net/vlan_hw_filter.sh`, `tools/testing/selftests/drivers/net/bonding/bond_vlan_real_dev.sh`, `tools/testing/selftests/net/Makefile`, `tools/testing/selftests/net/config`.

## Fuentes fijadas

| Ruta | Base | Destino |
|---|---|---|
| `net/hsr/Kconfig` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/hsr/Kconfig) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a42805de530979d773340ee0cc0/net/hsr/Kconfig) |
| `net/hsr/Makefile` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/hsr/Makefile) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a42805de530979d773340ee0cc0/net/hsr/Makefile) |
| `net/hsr/prp_dup_discard_test.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/hsr/prp_dup_discard_test.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a42805de530979d773340ee0cc0/net/hsr/prp_dup_discard_test.c) |
| `tools/testing/selftests/drivers/net/Makefile` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/tools/testing/selftests/drivers/net/Makefile) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a42805de530979d773340ee0cc0/tools/testing/selftests/drivers/net/Makefile) |
| `tools/testing/selftests/drivers/net/bonding/bond_vlan_real_dev.sh` | Ausente según inventario | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a42805de530979d773340ee0cc0/tools/testing/selftests/drivers/net/bonding/bond_vlan_real_dev.sh) |
| `tools/testing/selftests/drivers/net/config` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/tools/testing/selftests/drivers/net/config) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a42805de530979d773340ee0cc0/tools/testing/selftests/drivers/net/config) |
| `tools/testing/selftests/drivers/net/macsec.py` | Ausente según inventario | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a42805de530979d773340ee0cc0/tools/testing/selftests/drivers/net/macsec.py) |
| `tools/testing/selftests/net/Makefile` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/tools/testing/selftests/net/Makefile) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a42805de530979d773340ee0cc0/tools/testing/selftests/net/Makefile) |
| `tools/testing/selftests/net/config` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/tools/testing/selftests/net/config) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a42805de530979d773340ee0cc0/tools/testing/selftests/net/config) |
| `tools/testing/selftests/net/hsr/Makefile` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/tools/testing/selftests/net/hsr/Makefile) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a42805de530979d773340ee0cc0/tools/testing/selftests/net/hsr/Makefile) |
| `tools/testing/selftests/net/hsr/config` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/tools/testing/selftests/net/hsr/config) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a42805de530979d773340ee0cc0/tools/testing/selftests/net/hsr/config) |
| `tools/testing/selftests/net/hsr/hsr_ping.sh` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/tools/testing/selftests/net/hsr/hsr_ping.sh) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a42805de530979d773340ee0cc0/tools/testing/selftests/net/hsr/hsr_ping.sh) |
| `tools/testing/selftests/net/hsr/hsr_prp_redbox.sh` | Ausente según inventario | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a42805de530979d773340ee0cc0/tools/testing/selftests/net/hsr/hsr_prp_redbox.sh) |
| `tools/testing/selftests/net/hsr/link_faults.sh` | Ausente según inventario | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a42805de530979d773340ee0cc0/tools/testing/selftests/net/hsr/link_faults.sh) |
| `tools/testing/selftests/net/hsr/prp_ping.sh` | Ausente según inventario | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a42805de530979d773340ee0cc0/tools/testing/selftests/net/hsr/prp_ping.sh) |
| `tools/testing/selftests/net/hsr/settings` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/tools/testing/selftests/net/hsr/settings) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a42805de530979d773340ee0cc0/tools/testing/selftests/net/hsr/settings) |
| `tools/testing/selftests/net/vlan_bridge_binding.sh` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/tools/testing/selftests/net/vlan_bridge_binding.sh) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a42805de530979d773340ee0cc0/tools/testing/selftests/net/vlan_bridge_binding.sh) |
| `tools/testing/selftests/net/vlan_hw_filter.sh` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/tools/testing/selftests/net/vlan_hw_filter.sh) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a42805de530979d773340ee0cc0/tools/testing/selftests/net/vlan_hw_filter.sh) |

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->

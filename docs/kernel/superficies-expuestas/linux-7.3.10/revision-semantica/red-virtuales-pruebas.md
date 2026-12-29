# Dispositivos virtuales y agregación: alcance de las pruebas upstream

> [Índice semántico](README.md) · [Manifiesto lote 041](lote-041.json) · [Cruce man-pages](man-pages-lote-041.md)

**Corte:** Linux 6.18.66 → 7.3.10. Cotejo estático focalizado; separar identidad UAPI, autoridad, observabilidad, implementación y pruebas. Sin ejecución ni certificación de compatibilidad; no duplicar acreditación de 019/020/039/040.

## L041-Q — Cobertura localizada de pruebas y dependencias

**Estado:** ampliacion-de-pruebas-sin-ejecucion.

Se incorporan macvlan_mcast_shared_mac (multicast bridge con igual MAC fuente), ipvtap_test (crea IPVTAP L2 bridge en netns y modifica direcciones IPv4/IPv6 concurrentemente), bond_lacp_strict, bond_stacked_header_parse (GRE y bonds superpuestos, AF_PACKET), bond_vlan_real_dev (propagación UP/MTU/features y topología de bloqueo), team decoupled_enablement, non_ether_header_ops (GRE→bond→team, MLD), refleak, teamd_activebackup y transmit_failover; team_lib y settings son soporte. options.sh amplía set/get y cambios implícitos de enabled. Se revisan objetivos y registro Makefile/config, sin atribuir el arreglo causante de header_ops/VLAN a estos cuerpos si no se ha contrastado proveedor. Distinguir cobertura, configuración, dependencias externas y resultados PASS/FAIL/SKIP. No se ejecutan pruebas, ni se afirma que toda carrera/autoridad esté cubierta.

Fuentes: `tools/testing/selftests/net/macvlan_mcast_shared_mac.sh`, `tools/testing/selftests/net/ipvtap_test.sh`, `tools/testing/selftests/drivers/net/bonding/bond_lacp_strict.sh`, `tools/testing/selftests/drivers/net/bonding/bond_stacked_header_parse.sh`, `tools/testing/selftests/drivers/net/bonding/bond_vlan_real_dev.sh`, `tools/testing/selftests/drivers/net/team/decoupled_enablement.sh`, `tools/testing/selftests/drivers/net/team/non_ether_header_ops.sh`, `tools/testing/selftests/drivers/net/team/refleak.sh`, `tools/testing/selftests/drivers/net/team/teamd_activebackup.sh`, `tools/testing/selftests/drivers/net/team/transmit_failover.sh`, `tools/testing/selftests/drivers/net/team/team_lib.sh`, `tools/testing/selftests/drivers/net/team/settings`, `tools/testing/selftests/drivers/net/team/options.sh`, `tools/testing/selftests/drivers/net/team/Makefile`, `tools/testing/selftests/drivers/net/team/config`, `tools/testing/selftests/drivers/net/bonding/Makefile`, `tools/testing/selftests/drivers/net/bonding/config`, `tools/testing/selftests/net/Makefile`, `tools/testing/selftests/net/config`.

## Fuentes fijadas

| Ruta | Base | Destino |
|---|---|---|
| `tools/testing/selftests/drivers/net/bonding/Makefile` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/tools/testing/selftests/drivers/net/bonding/Makefile) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/tools/testing/selftests/drivers/net/bonding/Makefile) |
| `tools/testing/selftests/drivers/net/bonding/bond_lacp_strict.sh` | Ausente según inventario | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/tools/testing/selftests/drivers/net/bonding/bond_lacp_strict.sh) |
| `tools/testing/selftests/drivers/net/bonding/bond_stacked_header_parse.sh` | Ausente según inventario | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/tools/testing/selftests/drivers/net/bonding/bond_stacked_header_parse.sh) |
| `tools/testing/selftests/drivers/net/bonding/bond_vlan_real_dev.sh` | Ausente según inventario | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/tools/testing/selftests/drivers/net/bonding/bond_vlan_real_dev.sh) |
| `tools/testing/selftests/drivers/net/bonding/config` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/tools/testing/selftests/drivers/net/bonding/config) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/tools/testing/selftests/drivers/net/bonding/config) |
| `tools/testing/selftests/drivers/net/team/Makefile` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/tools/testing/selftests/drivers/net/team/Makefile) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/tools/testing/selftests/drivers/net/team/Makefile) |
| `tools/testing/selftests/drivers/net/team/config` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/tools/testing/selftests/drivers/net/team/config) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/tools/testing/selftests/drivers/net/team/config) |
| `tools/testing/selftests/drivers/net/team/decoupled_enablement.sh` | Ausente según inventario | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/tools/testing/selftests/drivers/net/team/decoupled_enablement.sh) |
| `tools/testing/selftests/drivers/net/team/non_ether_header_ops.sh` | Ausente según inventario | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/tools/testing/selftests/drivers/net/team/non_ether_header_ops.sh) |
| `tools/testing/selftests/drivers/net/team/options.sh` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/tools/testing/selftests/drivers/net/team/options.sh) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/tools/testing/selftests/drivers/net/team/options.sh) |
| `tools/testing/selftests/drivers/net/team/refleak.sh` | Ausente según inventario | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/tools/testing/selftests/drivers/net/team/refleak.sh) |
| `tools/testing/selftests/drivers/net/team/settings` | Ausente según inventario | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/tools/testing/selftests/drivers/net/team/settings) |
| `tools/testing/selftests/drivers/net/team/team_lib.sh` | Ausente según inventario | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/tools/testing/selftests/drivers/net/team/team_lib.sh) |
| `tools/testing/selftests/drivers/net/team/teamd_activebackup.sh` | Ausente según inventario | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/tools/testing/selftests/drivers/net/team/teamd_activebackup.sh) |
| `tools/testing/selftests/drivers/net/team/transmit_failover.sh` | Ausente según inventario | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/tools/testing/selftests/drivers/net/team/transmit_failover.sh) |
| `tools/testing/selftests/net/Makefile` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/tools/testing/selftests/net/Makefile) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/tools/testing/selftests/net/Makefile) |
| `tools/testing/selftests/net/config` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/tools/testing/selftests/net/config) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/tools/testing/selftests/net/config) |
| `tools/testing/selftests/net/ipvtap_test.sh` | Ausente según inventario | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/tools/testing/selftests/net/ipvtap_test.sh) |
| `tools/testing/selftests/net/macvlan_mcast_shared_mac.sh` | Ausente según inventario | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/tools/testing/selftests/net/macvlan_mcast_shared_mac.sh) |

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->

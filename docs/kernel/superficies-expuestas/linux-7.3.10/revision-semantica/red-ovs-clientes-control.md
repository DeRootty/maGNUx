# Open vSwitch: precisión de contratos en herramientas y pruebas

> [Índice semántico](README.md) · [Manifiesto lote 040](lote-040.json) · [Cruce man-pages](man-pages-lote-040.md)

**Corte:** Linux 6.18.66 → 7.3.10. Cotejo estático focalizado. Diferenciar delta de comportamiento, documentación, implementación y cobertura de pruebas. No ejecución ni certificación de compatibilidad; no repetir mérito de L038-M ni L039-N–S.

## L040-L — SET de flujo: distinguir ausencia de acciones de sustitución

**Estado:** contraste-estatico-de-cliente-y-proveedor-sin-ejecucion.

L039-S ya acreditó ampliación de casos y mod-flow con acciones opcionales; no sumar como nueva capacidad del kernel. Precisión de contrato: NEW exige KEY/ACTIONS, SET exige KEY o UFID válido, reserva/valida acciones cuando presentes y sustituye RCU; sin actions construye respuesta sobre flujo existente y puede limpiar stats con CLEAR. No se modifica esa lógica bilateral. Cliente omite atributo si actstr es None y envía OVS_FLOW_CMD_SET con REQUEST|ACK; nuevo test usa UFID, verifica paso inicial, cambio a drop, SET sin actions conserva drop según dump y fallo de ping. No igualar ausencia a lista vacía. No prueba de ejecución ni de idempotencia general; pendientes UFID, máscaras, errores, stats y compat.

Fuentes: `net/openvswitch/datapath.c`, `net/openvswitch/flow_netlink.c`, `include/uapi/linux/openvswitch.h`, `Documentation/netlink/specs/ovs_flow.yaml`, `tools/testing/selftests/net/openvswitch/ovs-dpctl.py`, `tools/testing/selftests/net/openvswitch/openvswitch.sh`.

## L040-M — Representación cliente VLAN y DEC_TTL

**Estado:** precision-de-codificacion-y-cobertura-sin-ejecucion.

Profundización no duplicativa de L039-S: parser push_vlan valida vid 0..4095, pcp 0..7, tpid 0..65535, pone bit CFI 0x1000 y codifica dos big-endian u16; DEC_TTL usa nested OVS_DEC_TTL_ATTR_ACTION y representación le_1. ENCAP de VLAN utiliza encap_ovskey separado para posiciones de atributos internos y deja metadatos externos como none, y visualiza máscaras TCI. No aparición nueva de atributos ni validación kernel nueva: UAPI tokens conservados (A), flow_netlink solo cambio de reserva UFID ya L039-Q. Tests cubren restauración de tag y TTL=1 vs valores superiores. Validar roundtrip, tpid admitido realmente, VLAN doble, subacciones, errores y ejecución.

Fuentes: `tools/testing/selftests/net/openvswitch/ovs-dpctl.py`, `tools/testing/selftests/net/openvswitch/openvswitch.sh`, `include/uapi/linux/openvswitch.h`, `net/openvswitch/flow_netlink.c`, `net/openvswitch/actions.c`.

## L040-N — Comprobaciones de resultados, claves y precondiciones de pruebas

**Estado:** precision-de-cobertura-y-diagnostico-sin-ejecucion.

No repetir recuento de las siete pruebas nuevas L039-S. Se precisa alcance: pruebas de trunc verifican rechazo bajo ETH_HLEN, pérdida de ping con trunc(14) y recuperación; ICMPv6 comprueba ausencia/reinstalación de flujos de echo; SCTP usa /proc/net/sctp/eps y verifica matching de puertos en ambos sentidos (config incorpora IP_SCTP ya 039), no certifica SCTP general. En test_psample falla explícitamente si falta PID de upcall; en drop_reason si falta ID de pahole devuelve SKIP; arp_ping comprueba extracción de MAC. Diferenciar FAIL por entorno, SKIP y éxito comprobado, ninguno ejecutado. Pendientes dependencias de herramientas, flags, evidencia de paquetes, regresión y reproducibilidad.

Fuentes: `tools/testing/selftests/net/openvswitch/ovs-dpctl.py`, `tools/testing/selftests/net/openvswitch/openvswitch.sh`, `tools/testing/selftests/net/openvswitch/config`, `tools/testing/selftests/net/openvswitch/Makefile`, `tools/testing/selftests/net/openvswitch/settings`, `include/uapi/linux/openvswitch.h`, `net/openvswitch/datapath.c`, `net/psample/psample.c`.

## Fuentes fijadas

| Ruta | Base | Destino |
|---|---|---|
| `Documentation/netlink/specs/ovs_flow.yaml` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/Documentation/netlink/specs/ovs_flow.yaml) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/Documentation/netlink/specs/ovs_flow.yaml) |
| `include/uapi/linux/openvswitch.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/openvswitch.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/openvswitch.h) |
| `net/openvswitch/actions.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/openvswitch/actions.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/openvswitch/actions.c) |
| `net/openvswitch/datapath.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/openvswitch/datapath.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/openvswitch/datapath.c) |
| `net/openvswitch/flow_netlink.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/openvswitch/flow_netlink.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/openvswitch/flow_netlink.c) |
| `net/psample/psample.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/psample/psample.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/psample/psample.c) |
| `tools/testing/selftests/net/openvswitch/Makefile` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/tools/testing/selftests/net/openvswitch/Makefile) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/tools/testing/selftests/net/openvswitch/Makefile) |
| `tools/testing/selftests/net/openvswitch/config` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/tools/testing/selftests/net/openvswitch/config) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/tools/testing/selftests/net/openvswitch/config) |
| `tools/testing/selftests/net/openvswitch/openvswitch.sh` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/tools/testing/selftests/net/openvswitch/openvswitch.sh) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/tools/testing/selftests/net/openvswitch/openvswitch.sh) |
| `tools/testing/selftests/net/openvswitch/ovs-dpctl.py` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/tools/testing/selftests/net/openvswitch/ovs-dpctl.py) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/tools/testing/selftests/net/openvswitch/ovs-dpctl.py) |
| `tools/testing/selftests/net/openvswitch/settings` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/tools/testing/selftests/net/openvswitch/settings) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/tools/testing/selftests/net/openvswitch/settings) |

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->

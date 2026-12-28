# RDS: RDMA, cabeceras internas y regresión de proveedores

> [Índice semántico](README.md) · [Evidencia lote 026](lote-026.json) · [RDS multipath](sockets-rds-multipath.md)

**Alcance:** comparación estática focalizada de las dos revisiones fijadas; no se ejecutaron los kernels. Los símbolos internos son evidencia de la frontera, no API pública.

## L026-Q — Validación de mensaje auxiliar RDMA

Tras CMSG_OK y nivel SOL_RDS, destino añade comprobación de longitud mínima CMSG_LEN(sizeof(struct rds_rdma_args)) antes de interpretar el argumento y calcular espacio extra. Error EINVAL en esa rama; la base no tenía esa comprobación en el cribado mostrado. Sustituye también cálculo manual de tamaño de vector en krealloc por krealloc_array. No afirmar que toda entrada inválida alcance esa rama, ni cierre de otras operaciones CMSG, cálculo de tamaños o permisos RDMA. No se modificó el layout UAPI.


## L026-R — Extensiones múltiples y anuncio de bytes RDMA

Base admite una única extensión y exige espacio para terminador; destino inicializa el espacio completo, recorre entradas de longitud conocida y permite concatenar en los 16 bytes existentes, incluso llenarlos. Si no cabe una extensión retorna fallo al productor, no directamente errno de usuario. Nuevo identificador interno RDMA_BYTES, byte count en orden de red y dirección; proveedor IB intenta añadirlo y marca extensión si lo consigue. Nuevo SPORT_IDX se consume en negociación, no en la ABI de opciones. L026-R: el parser genérico reconoce longitudes nuevas pero el switch de recepción de datos examinado solo trata RDMA/RDMA_DEST; no se observa un caso que materialice RDMA_BYTES como dato entregado o contador por esa ruta. No convertir la presencia de cabecera en evidencia de contabilidad remota, ni concluir incompatibilidad de pares sin comprobar consumidores y orden de extensiones. El campo de protocolo interno no es nuevo syscall ni nueva constante UAPI.


## L026-S — Regresiones RDS de options, tráfico y topología

Inventario directo de selftests pasa de 6 a 9 entradas: aparecen getsockopt.c, config, settings y rds_run.sh; deja de figurar run.sh (no se presume que sea una simple renombrada). getsockopt.c agrega ocho pruebas de valores escalares, longitudes, sonda INFO y snapshot multípágina/desalineado; el caso kvec EOPNOTSUPP se declara no alcanzable por esa prueba de usuario. test.py y wrapper se amplían para escenarios de transporte/topología y verificación de tráfico por hashes. Son evidencia del criterio esperado, no resultados. No se ejecutan sin entorno aislado que permita módulos, namespaces y proveedor de red/RDMA.

**Ensayos y límites:** Validar CMSG y retorno de operación en los dos kernels, recursos de registro/cancelación, negociación y recepción de varias extensiones, incluyendo evidencia remota y contadores; repetir selftests y registrar versiones/configuraciones. Conservar L026-R y demás proveedores RDMA pendientes.

## Fuentes fijadas

| Ruta | Base | Destino |
|---|---|---|
| `include/uapi/linux/rds.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/rds.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/rds.h) |
| `net/rds/ib_send.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/rds/ib_send.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/rds/ib_send.c) |
| `net/rds/message.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/rds/message.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/rds/message.c) |
| `net/rds/rdma.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/rds/rdma.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/rds/rdma.c) |
| `net/rds/rds.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/rds/rds.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/rds/rds.h) |
| `net/rds/recv.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/rds/recv.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/rds/recv.c) |
| `net/rds/send.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/rds/send.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/rds/send.c) |
| `net/rds/stats.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/rds/stats.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/rds/stats.c) |
| `tools/testing/selftests/net/rds/Makefile` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/tools/testing/selftests/net/rds/Makefile) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/tools/testing/selftests/net/rds/Makefile) |
| `tools/testing/selftests/net/rds/README.txt` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/tools/testing/selftests/net/rds/README.txt) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/tools/testing/selftests/net/rds/README.txt) |
| `tools/testing/selftests/net/rds/config` | No figura en el inventario directo de esta revisión | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/tools/testing/selftests/net/rds/config) |
| `tools/testing/selftests/net/rds/getsockopt.c` | No figura en el inventario directo de esta revisión | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/tools/testing/selftests/net/rds/getsockopt.c) |
| `tools/testing/selftests/net/rds/rds_run.sh` | No figura en el inventario directo de esta revisión | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/tools/testing/selftests/net/rds/rds_run.sh) |
| `tools/testing/selftests/net/rds/run.sh` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/tools/testing/selftests/net/rds/run.sh) | No figura en el inventario directo de esta revisión |
| `tools/testing/selftests/net/rds/settings` | No figura en el inventario directo de esta revisión | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/tools/testing/selftests/net/rds/settings) |
| `tools/testing/selftests/net/rds/test.py` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/tools/testing/selftests/net/rds/test.py) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/tools/testing/selftests/net/rds/test.py) |

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->

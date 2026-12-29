# netdevsim: recursos, configuración y ciclo de vida

> [Índice semántico](README.md) · [Manifiesto lote 043](lote-043.json) · [Cruce man-pages](man-pages-lote-043.md)

**Corte:** Linux 6.18.66 → 7.3.10. Cotejo estático focalizado; separar identidad UAPI, autoridad, observabilidad, implementación y pruebas. Sin ejecución ni certificación de compatibilidad; no duplicar acreditación de 019/020/038–041.

## L043-A — Retirada del límite VF configurable y recursos de puerto

**Estado:** cambio-de-superficie-y-admision-confirmado.

Se retira el fichero debugfs max_vfs y sus read/write: antes aceptaba entero decimal, comprobaba rangos e impedía redimensionar con VFs configuradas (-EBUSY), intercambiando vector bajo devl_lock. Ahora se reserva vector de NSIM_BUS_DEV_MAX_VFS (definido como 4) y la configuración que excede ese máximo falla con -ENOMEM. No es retirada de syscall ni un límite universal de SR-IOV. En la creación de PF se registra test_resource (20 entradas iniciales, máximo 100, granularidad 1) y se desregistra en unwind y eliminación, no para VF. Conservar autoridad, vida del puerto, concurrencia, disponibilidad debugfs y herramientas; no confundir recurso simulado con capacidad hardware.

Fuentes: `drivers/net/netdevsim/dev.c`, `drivers/net/netdevsim/bus.c`, `drivers/net/netdevsim/netdevsim.h`, `tools/testing/selftests/drivers/net/netdevsim/devlink.sh`.

## L043-B — Parámetro de runtime y valores por defecto

**Estado:** cambio-de-control-y-observacion-confirmado.

dev.c incorpora parámetro devlink test2 U32 runtime, get/set sobre nsim_dev->test2, get_default/reset_default = 1234; debugfs test2 0600. Selftest params_default_test separa valores activos de driverinit hasta reload y runtime inmediato, verifica default con CLI compatible o SKIP; resource_dump_test y port_resource_doit_test añaden contraste de ámbito dispositivo/puerto. Son nuevos comportamientos del proveedor de simulación, no prueba de ejecución ni de que el número UAPI por sí solo refleje el default. La política Netlink genérica y derechos quedan por contrastar con perfiles.

Fuentes: `drivers/net/netdevsim/dev.c`, `drivers/net/netdevsim/netdevsim.h`, `tools/testing/selftests/drivers/net/netdevsim/devlink.sh`, `include/uapi/linux/devlink.h`.

## L043-C — Publicación y retirada de interfaces debugfs FIB y ethtool

**Estado:** cambio-de-ciclo-de-vida-confirmado.

nsim_fib_create adelanta mutex/tablas/notifiers respecto a publicación debugfs; si falla debugfs desregistra fib notifier y nexthop antes de liberar tablas. En teardown retira debugfs antes de retirar notifiers y cancelar trabajo. ethtool guarda dentry de directorio y lo retira tanto en unwind como destroy; marca ETHTOOL_OP_NEEDS_RTNL_SCHANNELS. No se afirma eliminación de carreras en todos los perfiles; verificar operaciones abiertas, bloqueo, recarga y contadores.

Fuentes: `drivers/net/netdevsim/fib.c`, `drivers/net/netdevsim/netdev.c`, `drivers/net/netdevsim/ethtool.c`, `drivers/net/netdevsim/netdevsim.h`.

## Fuentes fijadas

| Ruta | Base | Destino |
|---|---|---|
| `drivers/net/netdevsim/bus.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/net/netdevsim/bus.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/net/netdevsim/bus.c) |
| `drivers/net/netdevsim/dev.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/net/netdevsim/dev.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/net/netdevsim/dev.c) |
| `drivers/net/netdevsim/ethtool.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/net/netdevsim/ethtool.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/net/netdevsim/ethtool.c) |
| `drivers/net/netdevsim/fib.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/net/netdevsim/fib.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/net/netdevsim/fib.c) |
| `drivers/net/netdevsim/netdev.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/net/netdevsim/netdev.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/net/netdevsim/netdev.c) |
| `drivers/net/netdevsim/netdevsim.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/net/netdevsim/netdevsim.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/net/netdevsim/netdevsim.h) |
| `include/uapi/linux/devlink.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/devlink.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/devlink.h) |
| `tools/testing/selftests/drivers/net/netdevsim/devlink.sh` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/tools/testing/selftests/drivers/net/netdevsim/devlink.sh) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/tools/testing/selftests/drivers/net/netdevsim/devlink.sh) |

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->

# ATM: documentación retirada y contraste sch_atm

> [Índice semántico](README.md) · [Manifiesto lote 037](lote-037.json) · [Cruce man-pages](man-pages-lote-037.md)

**Corte:** Linux 6.18.66 → 7.3.10. Cierre del candidato sch_atm por ausencia a ambos lados; no se contabiliza como retirada diferencial de proveedor. Cotejo estático focalizado; sin ejecución, certificación de compat ni validación de hardware.

## L037-K — Documentación de drivers: retirada de manuales FORE200E e Interphase

**Estado:** retirada-documental-confirmada.

Directorio Documentation/networking/device_drivers/atm pasa de cinco a tres archivos. fore200e.rst e iphase.rst desaparecen y index.rst retira entradas y bloque de índices; cxacru.rst/cxacru-cf.py permanecen idénticos. Esto complementa la retirada de proveedores FORE200E/IA del lote 036 sin repetirla ni asumir traducción o traslado de manual. No se hallaron nombres ATM/CXACRU/UEagle/SpeedTouch/PPP en los listados ABI testing/stable consultados (filtro de nombres, no lectura de todos los archivos). Pendiente ayuda de herramientas históricas, revisión humana/textual y firmware.

Fuentes: `Documentation/networking/device_drivers/atm/index.rst`, `Documentation/networking/device_drivers/atm/fore200e.rst`, `Documentation/networking/device_drivers/atm/iphase.rst`, `Documentation/networking/device_drivers/atm/cxacru.rst`, `Documentation/networking/device_drivers/atm/cxacru-cf.py`, `Documentation/networking/atm.rst`.

## L037-L — sch_atm: ausencia bilateral y distinción de nomenclatura TC

**Estado:** ausencia-bilateral-confirmada-sin-retirada-diferencial.

Los listados completos de net/sched contienen 83 entradas en ambos cortes y no sch_atm.c; consulta exacta 404 para base y destino, Kconfig/Makefile idénticos sin entrada ATM. Por tanto no hay delta de retirada de ese qdisc acreditable entre estos cortes. pkt_sched.h mantiene TC_LINKLAYER_ATM y TCA_CAKE_ATM/CAKE_ATM_*; no equivalen a existencia de sch_atm. Comentario de user_back en atmdev.h conserva mención sch_atm, no registro. No se analiza CAKE, ni se afirma falta de todo soporte ATM en TC. Pendiente usuarios, módulos externos y proveedores TC distintos.

Fuentes: `net/sched/Kconfig`, `net/sched/Makefile`, `include/uapi/linux/pkt_sched.h`, `include/linux/atmdev.h`.

## Fuentes fijadas

| Ruta | Base | Destino |
|---|---|---|
| `Documentation/networking/atm.rst` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23237a9f85123eb7a37eecc76776/Documentation/networking/atm.rst) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773370ee0cc0/Documentation/networking/atm.rst) |
| `Documentation/networking/device_drivers/atm/cxacru-cf.py` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23237a9f85123eb7a37eecc76776/Documentation/networking/device_drivers/atm/cxacru-cf.py) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773370ee0cc0/Documentation/networking/device_drivers/atm/cxacru-cf.py) |
| `Documentation/networking/device_drivers/atm/cxacru.rst` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23237a9f85123eb7a37eecc76776/Documentation/networking/device_drivers/atm/cxacru.rst) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773370ee0cc0/Documentation/networking/device_drivers/atm/cxacru.rst) |
| `Documentation/networking/device_drivers/atm/fore200e.rst` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23237a9f85123eb7a37eecc76776/Documentation/networking/device_drivers/atm/fore200e.rst) | Ausente según inventario de directorio o consulta específica |
| `Documentation/networking/device_drivers/atm/index.rst` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23237a9f85123eb7a37eecc76776/Documentation/networking/device_drivers/atm/index.rst) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773370ee0cc0/Documentation/networking/device_drivers/atm/index.rst) |
| `Documentation/networking/device_drivers/atm/iphase.rst` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23237a9f85123eb7a37eecc76776/Documentation/networking/device_drivers/atm/iphase.rst) | Ausente según inventario de directorio o consulta específica |
| `include/linux/atmdev.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23237a9f85123eb7a37eecc76776/include/linux/atmdev.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773370ee0cc0/include/linux/atmdev.h) |
| `include/uapi/linux/pkt_sched.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23237a9f85123eb7a37eecc76776/include/uapi/linux/pkt_sched.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773370ee0cc0/include/uapi/linux/pkt_sched.h) |
| `net/sched/Kconfig` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23237a9f85123eb7a37eecc76776/net/sched/Kconfig) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773370ee0cc0/net/sched/Kconfig) |
| `net/sched/Makefile` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23237a9f85123eb7a37eecc76776/net/sched/Makefile) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773370ee0cc0/net/sched/Makefile) |

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->

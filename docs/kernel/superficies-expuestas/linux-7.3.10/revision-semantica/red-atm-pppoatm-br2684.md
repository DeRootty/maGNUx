# ATM: PPPoATM y BR2684 supervivientes

> [Índice semántico](README.md) · [Manifiesto lote 036](lote-036.json) · [Cruce man-pages](man-pages-lote-036.md)

**Corte:** Linux 6.18.66 → 7.3.10. Cotejo de adaptación a VCC y PPP sin volver a acreditar proveedor PPP genérico del 035. Cotejo estático focalizado; sin ejecución, certificación de compat ni validación de hardware.

## L036-N — PPPoATM: asociación y autorización

**Estado:** equivalencia-estatica-localizada.

PPPOATM continúa dependiendo de ATM; ATM_SETBACKEND carga pppoatm y handler exige backend PPP, CAP_NET_ADMIN y SS_CONNECTED; asignación copia atm_backend_ppp, admite AUTODETECT/VC/LLC, reserva pvcc, calcula MTU descontando cabeceras, registra canal PPP y sustituye callbacks, reprocesa cola. PPPIOCGCHAN/UNIT requieren handler asociado y copian int. Cambia kzalloc(sizeof(*pvcc), GFP_KERNEL) a kzalloc_obj(*pvcc), no cambio explícito de tamaño ni ENOMEM. atmppp.h idéntica. Pendiente perfiles, validación de MTU, referencias y autoridad.

Fuentes: `drivers/net/ppp/Kconfig`, `net/atm/Makefile`, `net/atm/ioctl.c`, `net/atm/pppoatm.c`, `include/uapi/linux/atmppp.h`, `include/linux/slab.h`.

## L036-O — PPPoATM: datos y ciclo del canal

**Estado:** adaptacion-de-proveedor-confirmada-estaticamente.

pppoatm_push conserva selección LLC/VC/autodetect y, en error, libera skb; ppp_input_error(&chan, 0) pasa a ppp_input_error(&chan) en correspondencia con cambio común acreditado en L035. En pppoatm_send se elimina RELEASED, se mantienen CLOSE/!READY y liberación skb; no inferir equivalencia temporal del canal. ppp_register_channel/unregister, callbacks y tasklet requieren análisis de vida y concurrencia. No volver a contabilizar PPP genérico. Pendiente compresión, buffers, interoperabilidad y pruebas.

Fuentes: `net/atm/pppoatm.c`, `net/atm/common.c`, `include/linux/atmdev.h`, `include/linux/ppp_channel.h`, `drivers/net/ppp/ppp_generic.c`, `Documentation/networking/ppp_generic.rst`.

## L036-P — BR2684: dispositivos, asociación y filtros

**Estado:** equivalencia-localizada-y-adaptacion-de-estado.

CONFIG_ATM_BR2684 depende ATM e INET; filtro IP opcional. Handler ATM_NEWBACKENDIF/SETBACKEND coteja backend y CAP_NET_ADMIN; asociación exige SS_CONNECTED, dispositivo existente, push, un VCC por interfaz y opciones compatibles (VC/LLC; varias opciones FCS/VPI/padding rechazadas). BR2684_SETFILT condicionado, verifica asociación y capacidad. Conserva estructura UAPI atmbr2684.h. Reserva pasa a kzalloc_obj; en envío elimina RELEASED, conserva CLOSE/!READY con descarte y contador. Pendiente estado de red, filtros, perfil, memoria, compat y hardware.

Fuentes: `net/atm/Kconfig`, `net/atm/Makefile`, `net/atm/br2684.c`, `net/atm/ioctl.c`, `include/uapi/linux/atmbr2684.h`, `include/linux/atmdev.h`, `include/linux/slab.h`.

## Fuentes fijadas

| Ruta | Base | Destino |
|---|---|---|
| `Documentation/networking/ppp_generic.rst` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23236a9f85123eb7a36eecc76776/Documentation/networking/ppp_generic.rst) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773360ee0cc0/Documentation/networking/ppp_generic.rst) |
| `drivers/net/ppp/Kconfig` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23236a9f85123eb7a36eecc76776/drivers/net/ppp/Kconfig) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773360ee0cc0/drivers/net/ppp/Kconfig) |
| `drivers/net/ppp/ppp_generic.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23236a9f85123eb7a36eecc76776/drivers/net/ppp/ppp_generic.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773360ee0cc0/drivers/net/ppp/ppp_generic.c) |
| `include/linux/atmdev.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23236a9f85123eb7a36eecc76776/include/linux/atmdev.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773360ee0cc0/include/linux/atmdev.h) |
| `include/linux/ppp_channel.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23236a9f85123eb7a36eecc76776/include/linux/ppp_channel.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773360ee0cc0/include/linux/ppp_channel.h) |
| `include/linux/slab.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23236a9f85123eb7a36eecc76776/include/linux/slab.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773360ee0cc0/include/linux/slab.h) |
| `include/uapi/linux/atmbr2684.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23236a9f85123eb7a36eecc76776/include/uapi/linux/atmbr2684.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773360ee0cc0/include/uapi/linux/atmbr2684.h) |
| `include/uapi/linux/atmppp.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23236a9f85123eb7a36eecc76776/include/uapi/linux/atmppp.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773360ee0cc0/include/uapi/linux/atmppp.h) |
| `net/atm/Kconfig` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23236a9f85123eb7a36eecc76776/net/atm/Kconfig) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773360ee0cc0/net/atm/Kconfig) |
| `net/atm/Makefile` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23236a9f85123eb7a36eecc76776/net/atm/Makefile) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773360ee0cc0/net/atm/Makefile) |
| `net/atm/br2684.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23236a9f85123eb7a36eecc76776/net/atm/br2684.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773360ee0cc0/net/atm/br2684.c) |
| `net/atm/common.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23236a9f85123eb7a36eecc76776/net/atm/common.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773360ee0cc0/net/atm/common.c) |
| `net/atm/ioctl.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23236a9f85123eb7a36eecc76776/net/atm/ioctl.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773360ee0cc0/net/atm/ioctl.c) |
| `net/atm/pppoatm.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23236a9f85123eb7a36eecc76776/net/atm/pppoatm.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773360ee0cc0/net/atm/pppoatm.c) |

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->

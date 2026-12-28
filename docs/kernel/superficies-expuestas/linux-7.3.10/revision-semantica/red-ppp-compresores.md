# PPP: negociación y proveedores BSD-Compress, Deflate y MPPE

> [Índice semántico](README.md) · [Manifiesto lote 037](lote-037.json) · [Cruce man-pages](man-pages-lote-037.md)

**Corte:** Linux 6.18.66 → 7.3.10. Compresores restantes seleccionados; despacho común de PPP no vuelve a acreditarse, se cruza con proveedores y política. Cotejo estático focalizado; sin ejecución, certificación de compat ni validación de hardware.

## L037-Q — BSD-Compress y admisión de proveedor CCP

**Estado:** equivalencia-localizada-con-adaptacion-de-asignacion.

PPPIOCSCOMPRESS copia ppp_option_data, valida longitud máxima y copia opción CCP, luego valida al menos dos bytes y tamaño interno, busca proveedor o solicita módulo. Falta proveedor EINVAL; callback alloc NULL ENOBUFS (no distingue aquí error de opción, memoria y política); éxito cambia estado de una dirección bajo lock, libera estado previo y referencia. Compat PPPIOCSCOMPRESS32 traduce estructura. BSD-Compress registrado por CI_BSD_COMPRESS, valida longitud tres, versión y 9–15 bits; reserva bsd_db tipada (mismo tipo, NULL si falla), diccionario/longitudes vmalloc y cleanup. UAPI ppp-comp.h y contrato interno ppp-comp.h idénticos; no certificar todos los datos comprimidos ni repetir genérico. Pendiente permisos, CCP, memoria y prueba.

Fuentes: `drivers/net/ppp/bsd_comp.c`, `drivers/net/ppp/ppp_generic.c`, `drivers/net/ppp/Kconfig`, `drivers/net/ppp/Makefile`, `include/linux/ppp-comp.h`, `include/uapi/linux/ppp-comp.h`, `include/uapi/linux/ppp-ioctl.h`, `include/linux/slab.h`.

## L037-R — Deflate: registro estándar/draft y estado de ambas direcciones

**Estado:** equivalencia-localizada-con-adaptacion-de-asignacion.

CONFIG_PPP_DEFLATE selecciona ZLIB_INFLATE/DEFLATE. Se registran proveedor estándar y draft, rollback si falla segundo. z_comp_alloc/z_decomp_alloc validan longitud, id estándar/draft, método, secuencia y rango ventana; ambos pasan a kzalloc_obj del mismo estado, conservan reserva workspace zlib, inicialización y liberación en error. No atribuir nueva capacidad o equivalencia de rendimiento; revisar datos malformados, memoria, negociación, límites y retorno común ENOBUFS.

Fuentes: `drivers/net/ppp/ppp_deflate.c`, `drivers/net/ppp/Kconfig`, `drivers/net/ppp/Makefile`, `include/linux/ppp-comp.h`, `include/uapi/linux/ppp-comp.h`, `include/linux/slab.h`, `drivers/net/ppp/ppp_generic.c`.

## L037-S — MPPE: política FIPS y ciclo de estado criptográfico

**Estado:** equivalencia-localizada-con-adaptacion-de-asignacion.

PPP_MPPE selecciona bibliotecas ARC4/SHA1, no se afirma seguridad criptográfica. mppe_alloc conserva rechazo si longitud no coincide con opción+clave, tipo/tamaño inválido o fips_enabled; retorna NULL (camino común ENOBUFS si llega a proveedor), reserva pasa a kzalloc_obj; copia estado de clave, mppe_init controla opción y longitud de clave, genera estado de sesión; mppe_free usa kfree_sensitive. No se incorpora nueva política FIPS en este delta ni se acredita criptografía, ni se reproduce material de clave. Pendiente perfil FIPS, autoridad, protocolos, fugas/errores, compat, revisión de proveedores criptográficos y ejecución.

Fuentes: `drivers/net/ppp/ppp_mppe.c`, `drivers/net/ppp/ppp_mppe.h`, `drivers/net/ppp/Kconfig`, `drivers/net/ppp/Makefile`, `include/linux/ppp-comp.h`, `include/uapi/linux/ppp-comp.h`, `include/linux/slab.h`, `drivers/net/ppp/ppp_generic.c`.

## Fuentes fijadas

| Ruta | Base | Destino |
|---|---|---|
| `drivers/net/ppp/Kconfig` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23237a9f85123eb7a37eecc76776/drivers/net/ppp/Kconfig) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773370ee0cc0/drivers/net/ppp/Kconfig) |
| `drivers/net/ppp/Makefile` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23237a9f85123eb7a37eecc76776/drivers/net/ppp/Makefile) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773370ee0cc0/drivers/net/ppp/Makefile) |
| `drivers/net/ppp/bsd_comp.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23237a9f85123eb7a37eecc76776/drivers/net/ppp/bsd_comp.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773370ee0cc0/drivers/net/ppp/bsd_comp.c) |
| `drivers/net/ppp/ppp_deflate.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23237a9f85123eb7a37eecc76776/drivers/net/ppp/ppp_deflate.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773370ee0cc0/drivers/net/ppp/ppp_deflate.c) |
| `drivers/net/ppp/ppp_generic.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23237a9f85123eb7a37eecc76776/drivers/net/ppp/ppp_generic.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773370ee0cc0/drivers/net/ppp/ppp_generic.c) |
| `drivers/net/ppp/ppp_mppe.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23237a9f85123eb7a37eecc76776/drivers/net/ppp/ppp_mppe.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773370ee0cc0/drivers/net/ppp/ppp_mppe.c) |
| `drivers/net/ppp/ppp_mppe.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23237a9f85123eb7a37eecc76776/drivers/net/ppp/ppp_mppe.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773370ee0cc0/drivers/net/ppp/ppp_mppe.h) |
| `include/linux/ppp-comp.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23237a9f85123eb7a37eecc76776/include/linux/ppp-comp.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773370ee0cc0/include/linux/ppp-comp.h) |
| `include/linux/slab.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23237a9f85123eb7a37eecc76776/include/linux/slab.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773370ee0cc0/include/linux/slab.h) |
| `include/uapi/linux/ppp-comp.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23237a9f85123eb7a37eecc76776/include/uapi/linux/ppp-comp.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773370ee0cc0/include/uapi/linux/ppp-comp.h) |
| `include/uapi/linux/ppp-ioctl.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23237a9f85123eb7a37eecc76776/include/uapi/linux/ppp-ioctl.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773370ee0cc0/include/uapi/linux/ppp-ioctl.h) |

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->

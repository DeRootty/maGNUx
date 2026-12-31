# GPIB: promoción de subsistema y continuidad de UAPI

**Lote 049 — Linux 6.18.66 → 7.3.10.** Cotejo estático de extremos fijados; [manifiesto](lote-049.json) · [índice](README.md) · [cruce man-pages](man-pages-lote-049.md).

El cambio de ruta de una implementación no acredita un nuevo contrato. Los contextos conservados no se contabilizan como deltas. Ensayo, clasificación de competencias y revisión humana pendientes.

## L049-A — Promoción de integración y configuración

**Clasificación:** traslado-confirmado.

GPIB ya está integrado bajo staging en 6.18.66. En 7.3.10 se enlaza directamente desde drivers/Kconfig y drivers/Makefile, desaparece su enlace de staging y el Kconfig trasladado mantiene las opciones y dependencias del proveedor observadas. Se elimina el include path local de uapi del Makefile. El cambio no constituye la creación de una syscall ni la aparición de un bus antes inexistente.

**Evidencia:**
- `drivers/Kconfig`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/Kconfig) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/Kconfig).
- `drivers/Makefile`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/Makefile) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/Makefile).
- `drivers/staging/Kconfig`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/staging/Kconfig) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/staging/Kconfig).
- `drivers/staging/Makefile`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/staging/Makefile) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/staging/Makefile).
- `drivers/staging/gpib/Kconfig`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/staging/gpib/Kconfig).
- `drivers/gpib/Kconfig`: [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/gpib/Kconfig).
- `drivers/staging/gpib/Makefile`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/staging/gpib/Makefile).
- `drivers/gpib/Makefile`: [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/gpib/Makefile).

**Verificación pendiente:** Compilar perfiles GPIB=y/m/n y dependencias por proveedor; contrastar exportación de cabeceras, carga y nodos.

## L049-B — Identificadores ioctl, estructuras y cabeceras públicas

**Clasificación:** traslado-uapi-con-representacion-conservada.

Las dos rutas añadidas include/uapi/linux/gpib.h y gpib_ioctl.h corresponden a cabeceras de staging/uapi. Coinciden los identificadores, enums y campos cotejados; cambian SPDX (Linux-syscall-note) y comentarios, no las declaraciones observadas. El código pasa a incluir las cabeceras linux. Se conserva major GPIB_CODE=160, límite de 16 placas y tabla de 0x1000 descriptores donde se definen en el núcleo. El campo puntero codificado en 64 bits, bitfields y estructura ioctl requieren comprobar tamaño/alineación y codificación por ABI; compat_ioctl usa ibioctl, no es prueba de equivalencia de x86-64/i386/x32.

**Evidencia:**
- `drivers/staging/gpib/uapi/gpib.h`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/staging/gpib/uapi/gpib.h).
- `drivers/staging/gpib/uapi/gpib_ioctl.h`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/staging/gpib/uapi/gpib_ioctl.h).
- `include/uapi/linux/gpib.h`: [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/gpib.h).
- `include/uapi/linux/gpib_ioctl.h`: [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/gpib_ioctl.h).
- `drivers/staging/gpib/include/gpibP.h`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/staging/gpib/include/gpibP.h).
- `drivers/gpib/include/gpibP.h`: [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/gpib/include/gpibP.h).
- `drivers/staging/gpib/include/gpib_types.h`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/staging/gpib/include/gpib_types.h).
- `drivers/gpib/include/gpib_types.h`: [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/gpib/include/gpib_types.h).

**Verificación pendiente:** Comparar headers_install y _IOC_SIZE/sizeof/offsetof por ABI y endian; contrastar binarios de usuario previos y licencias; no afirmar ABI validada.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->

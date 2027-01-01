# V4L2: códigos media-bus y discrepancias del manual

> [Índice semántico](README.md) · [Inicio de maGNUx](../../../../../README.md) · [Manifiesto 065](lote-065.json) · [Cruce man-pages](man-pages-lote-065.md)

**01-01-2027 · Linux 6.18.66 → 7.3.10.** Contraste estático focalizado. No acredita ejecución, revisión textual integral ni reacción de firmware/hardware. No repite 060–064.

## L065-H — Convención de código para bus serie

**Clasificación:** corrección semántica documental.

El manual base describía un ejemplo BGR888 usando el código 1X24 en bus serie. Destino explicita que para buses serie se reutilizan códigos de muestra en ciclo único cuyo orden LSB→MSB coincide con el de transmisión; para RGB888 CSI-2 indica MEDIA_BUS_FMT_RGB888_1X24 (azul primero) y excluye RGB888_3X8 y BGR888_1X24 en ese contexto. Los códigos numéricos de esos tres identificadores no cambian. Registrar la aclaración como regla documental del transporte, no como prueba de la señal eléctrica ni nueva política de un controlador.

**Evidencia:** [subdev-formats.rst · 6.18.66 · L150-L175](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/Documentation/userspace-api/media/v4l/subdev-formats.rst#L150-L175) · [subdev-formats.rst · 7.3.10 · L150-L175](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/Documentation/userspace-api/media/v4l/subdev-formats.rst#L150-L175) · [media-bus-format.h · 6.18.66 · L55-L63](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/media-bus-format.h#L55-L63) · [media-bus-format.h · 7.3.10 · L55-L63](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/media-bus-format.h#L55-L63).

**Verificación pendiente:** Contrastar sensores y receptores CSI-2, enumeración y negociación por enlace, orden de componentes y formatos, verificar medición física y revisión humana; no extrapolar a todos buses.

## L065-I — RGB202020 de 60 bits: discrepancia numérica nueva

**Clasificación:** incorporación UAPI con discrepancia documental confirmada.

El header destino define MEDIA_BUS_FMT_RGB202020_1X60 con 0x1028, ausente de base. La tabla nueva del manual escribe 0x1026, que ya corresponde a MEDIA_BUS_FMT_RGB101010_1X7X5_SPWG (también así figura en su propia tabla). No son alias: el código efectivo del header es 0x1028 y no debe usarse 0x1026 para RGB202020. La tabla de bits presenta R19..0, G19..0, B19..0; es una incorporación de identificador al dominio media-bus, no de cuatrocc de memoria ni de soporte físico universal. No corregir el original upstream; documentar discrepancia.

**Evidencia:** [media-bus-format.h · 6.18.66 · L65-L79](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/media-bus-format.h#L65-L79) · [media-bus-format.h · 7.3.10 · L65-L79](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/media-bus-format.h#L65-L79) · [subdev-formats.rst · 7.3.10 · L2323-L2394](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/Documentation/userspace-api/media/v4l/subdev-formats.rst#L2323-L2394) · [subdev-formats.rst · 7.3.10 · L2627-L2633](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/Documentation/userspace-api/media/v4l/subdev-formats.rst#L2627-L2633).

**Verificación pendiente:** Revisión humana del valor, rastrear corrección upstream, inventariar proveedores que lo aceptan y compatibilidad de herramienta/userspace; probar que 0x1026 no se confunde con 0x1028. No declarar colisión en el header.

## L065-J — Bayer de 20 bits y representación de tabla

**Clasificación:** incorporación de cuatro identificadores UAPI.

Se añaden SBGGR20_1X20=0x3021, SGBRG20_1X20=0x3022, SGRBG20_1X20=0x3023, SRGGB20_1X20=0x3024. Los cuatro coinciden en tabla y header, el comentario next pasa a 0x3025. Se amplía la tabla de 16 a 20 columnas de datos y se anteponen celdas vacías a filas previas; los nuevos códigos describen muestras Bayer de 20 bits, no un fourcc de memoria. El documento pixfmt-bayer, a diferencia de subdev-formats, solo añade namespace. No se acredita negociación ni hardware.

**Evidencia:** [media-bus-format.h · 6.18.66 · L124-L161](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/media-bus-format.h#L124-L161) · [media-bus-format.h · 7.3.10 · L127-L164](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/media-bus-format.h#L127-L164) · [subdev-formats.rst · 6.18.66 · L2648-L2678](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/Documentation/userspace-api/media/v4l/subdev-formats.rst#L2648-L2678) · [subdev-formats.rst · 7.3.10 · L2821-L2860](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/Documentation/userspace-api/media/v4l/subdev-formats.rst#L2821-L2860) · [subdev-formats.rst · 7.3.10 · L3753-L3852](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/Documentation/userspace-api/media/v4l/subdev-formats.rst#L3753-L3852) · [pixfmt-bayer.rst · 7.3.10 · L1-L6](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/Documentation/userspace-api/media/v4l/pixfmt-bayer.rst#L1-L6).

**Verificación pendiente:** Comprobar activación de códigos en sensores/bridges, orden de mosaico, precisión real, empaquetado y correlación con memoria; renderizar la tabla de datos.

## L065-K — Discrepancias documentales heredadas del catálogo

**Clasificación:** auditoría de nombres y valores preexistentes.

La extracción literal de nombre MEDIA_BUS_FMT_* seguido de hexadecimal de subdev-formats obtiene 125 filas únicas en base y 130 destino. Frente a 129/134 defines del header, detecta dos discrepancias comunes: ARGB888_1X32 en tabla (0x100d) frente a ARGB8888_1X32 del header, y VUY8_1X24 en tabla con 0x201a frente a 0x2024 del header; 0x201a corresponde a UYVY10_1X20 en ambos extremos. Se conservan como incidencias heredadas, no cambios 7.3.10; la nueva discrepancia RGB202020 de L065-I es adicional. El alcance se limita a filas extraídas, no equivale a inventario universal de todos códigos, alias y providers.

**Evidencia:** [media-bus-format.h · 6.18.66 · L65-L72](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/media-bus-format.h#L65-L72) · [media-bus-format.h · 7.3.10 · L65-L72](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/media-bus-format.h#L65-L72) · [media-bus-format.h · 6.18.66 · L105-L113](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/media-bus-format.h#L105-L113) · [media-bus-format.h · 7.3.10 · L105-L114](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/media-bus-format.h#L105-L114) · [subdev-formats.rst · 6.18.66 · L1753-L1759](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/Documentation/userspace-api/media/v4l/subdev-formats.rst#L1753-L1759) · [subdev-formats.rst · 7.3.10 · L1758-L1764](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/Documentation/userspace-api/media/v4l/subdev-formats.rst#L1758-L1764) · [subdev-formats.rst · 6.18.66 · L6863-L6869](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/Documentation/userspace-api/media/v4l/subdev-formats.rst#L6863-L6869) · [subdev-formats.rst · 7.3.10 · L7284-L7290](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/Documentation/userspace-api/media/v4l/subdev-formats.rst#L7284-L7290) · [subdev-formats.rst · 6.18.66 · L7151-L7157](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/Documentation/userspace-api/media/v4l/subdev-formats.rst#L7151-L7157) · [subdev-formats.rst · 7.3.10 · L7572-L7578](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/Documentation/userspace-api/media/v4l/subdev-formats.rst#L7572-L7578).

**Verificación pendiente:** Inspección humana y notificación/seguimiento upstream; revisar cuatro defines sin fila literal extraída y posibles formatos reservados, render y compatibilidad de aplicaciones; todo nuevo mérito es hallazgo, no cambio del código.

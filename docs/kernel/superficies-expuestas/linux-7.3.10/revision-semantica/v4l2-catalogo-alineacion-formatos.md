# V4L2: catálogo RGB y alineación de formatos de memoria

> [Índice semántico](README.md) · [Inicio de maGNUx](../../../../../README.md) · [Manifiesto 065](lote-065.json) · [Cruce man-pages](man-pages-lote-065.md)

**01-01-2027 · Linux 6.18.66 → 7.3.10.** Contraste estático focalizado. No acredita ejecución, revisión textual integral ni reacción de firmware/hardware. No repite 060–064.

## L065-D — Catálogo interno RGB ampliado

**Clasificación:** ampliación de reconocimiento en helper del kernel.

Se extraen 113 inicializadores únicos en base y 134 en destino de v4l2_format_info, sin retiradas: 21 nuevas entradas RGB332, familias 444 y 555 con y sin alfa y variantes RGB555X/ARGB555X/XRGB555X. Los 21 identificadores fourcc ya estaban definidos con igual expresión UAPI en ambos extremos. Comparando campos sin espacios ni nueva marca has_alpha, los 113 anteriores coinciden. El helper devuelve entrada por identificador o NULL; esto no acredita que un driver enumere todos los formatos nuevos del catálogo interno.

**Evidencia:** [v4l2-common.c · 6.18.66 · L245-L279](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/media/v4l2-core/v4l2-common.c#L245-L279) · [v4l2-common.c · 7.3.10 · L245-L302](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/v4l2-core/v4l2-common.c#L245-L302) · [v4l2-common.c · 6.18.66 · L382-L391](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/media/v4l2-core/v4l2-common.c#L382-L391) · [v4l2-common.c · 7.3.10 · L408-L418](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/v4l2-core/v4l2-common.c#L408-L418) · [videodev2.h · 6.18.66 · L549-L596](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/videodev2.h#L549-L596) · [videodev2.h · 7.3.10 · L549-L596](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/videodev2.h#L549-L596).

**Verificación pendiente:** Comprobar catálogo con compilación y prueba de lookup, driver ENUM_FMT/TRY_FMT/S_FMT, variantes big endian, tamaños, layout y validación de referencias; no atribuir nuevo fourcc.

## L065-E — Marca has_alpha y naturaleza del componente

**Clasificación:** incorporación de metadato interno.

La estructura interna v4l2_format_info añade bool has_alpha. El catálogo destino tiene 16 entradas con la marca true (9 de las nuevas y 7 anteriores), entre ellas ARGB444, ABGR555, ARGB555X, los cuatro formatos 32-bit A explícitos, RGBA1010102, ARGB2101010 y ABGR64_12. Las variantes X no quedan marcadas, ni los nombres BGR32/RGB32 heredados. Es una declaración de componente representado, no de opacidad de píxeles, composición ejecutada o mecanismo de autorización; no cambia el layout de structs UAPI por la marca interna.

**Evidencia:** [v4l2-common.h · 6.18.66 · L512-L538](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/media/v4l2-common.h#L512-L538) · [v4l2-common.h · 7.3.10 · L511-L552](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/media/v4l2-common.h#L511-L552) · [v4l2-common.c · 7.3.10 · L245-L302](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/v4l2-core/v4l2-common.c#L245-L302) · [videodev2.h · 6.18.66 · L549-L596](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/videodev2.h#L549-L596) · [videodev2.h · 7.3.10 · L549-L596](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/videodev2.h#L549-L596) · [pixfmt-rgb.rst · 7.3.10 · L1-L6](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/Documentation/userspace-api/media/v4l/pixfmt-rgb.rst#L1-L6).

**Verificación pendiente:** Inventariar consumidores de has_alpha, comprobar inicialización de entradas, orden de canales, uso de alfa en composición real y compatibilidad de módulos; no asumir que false significa imposibilidad física.

## L065-F — Helper de plano alineado y parámetros

**Clasificación:** incorporación de API interna y modificación aritmética.

Se incorpora v4l2_fill_pixfmt_mp_aligned, símbolo GPL, con stride_alignment de tipo u8 e indicación de potencia de dos en bytes. Retorna EINVAL para formato sin entrada, establece width/height/pixelformat/num_planes y calcula bytesperline y sizeimage; si hay un plano de memoria suma tamaños de componentes, si hay varios usa cada plano. El wrapper previo llama con alineación 1; la variante single-planar sigue rechazando formato con mem_planes > 1. No aparece validación explícita de cero o no potencia de dos, ni protección explícita de todas operaciones multiplicación/suma en las funciones contrastadas. No es nuevo ioctl ni prueba de alcanzabilidad de valores inválidos.

**Evidencia:** [v4l2-common.c · 6.18.66 · L452-L517](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/media/v4l2-core/v4l2-common.c#L452-L517) · [v4l2-common.h · 7.3.10 · L554-L564](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/media/v4l2-common.h#L554-L564) · [v4l2-common.c · 7.3.10 · L434-L479](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/v4l2-core/v4l2-common.c#L434-L479) · [v4l2-common.c · 7.3.10 · L499-L573](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/v4l2-core/v4l2-common.c#L499-L573) · [videodev2.h · 7.3.10 · L2448-L2485](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/videodev2.h#L2448-L2485).

**Verificación pendiente:** Revisar todos llamantes, dominio u8 (potencias representables 1–128), validación previa, máximos de anchura/altura, sin desbordamientos ni subasignación, formatos no reconocidos y múltiplos de bloques; ensayos con hardware.

## L065-G — Planos de componente y coherencia de stride

**Clasificación:** modificación aritmética incluso en wrappers anteriores.

La función de cálculo mantiene alineación de ancho a bloques y división cromática, pero multiplica byte_alignment por la relación redondeada de hdiv/bpp en formatos con un plano de memoria y varios componentes; comenta hipótesis de divisor común e incremento potencia de dos. Luego alinea bytes de cada componente y suma tamaños. Para YUV420, evaluación aritmética de width=641 height=480 y alineación 1: base y=641, cromas=321, tamaño=461760; destino y=642, cromas=321, tamaño=462240. Es un contraejemplo a igualdad incondicional del wrapper aun con 1, no prueba de que un proveedor acepte ese ancho ni fallo observado. NV12 y YUV420M tienen organizaciones distintas, no extrapolar.

**Evidencia:** [v4l2-common.c · 6.18.66 · L305-L307](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/media/v4l2-core/v4l2-common.c#L305-L307) · [v4l2-common.c · 6.18.66 · L407-L436](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/media/v4l2-core/v4l2-common.c#L407-L436) · [v4l2-common.c · 6.18.66 · L503-L517](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/media/v4l2-core/v4l2-common.c#L503-L517) · [v4l2-common.c · 7.3.10 · L318-L345](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/v4l2-core/v4l2-common.c#L318-L345) · [v4l2-common.c · 7.3.10 · L434-L479](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/v4l2-core/v4l2-common.c#L434-L479) · [v4l2-common.c · 7.3.10 · L516-L571](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/v4l2-core/v4l2-common.c#L516-L571) · [pixfmt-yuv-planar.rst · 7.3.10 · L1-L6](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/Documentation/userspace-api/media/v4l/pixfmt-yuv-planar.rst#L1-L6).

**Verificación pendiente:** Verificar hipotesis de bpp_div, factores y alineación de todos los formatos de catálogo; probar widths pares/impares, padding y offsets con mplanes, mmap y DMA-BUF, comparar stride anunciado y efectivo; no garantizar aceptación.

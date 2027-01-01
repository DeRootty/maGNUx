# V4L2 ISP: formato común, validación e identificación

> [Índice semántico](README.md) · [Inicio de maGNUx](../../../../../README.md) · [Manifiesto 060](lote-060.json) · [Cruce man-pages](man-pages-lote-060.md)

**01-01-2027 · Linux 6.18.66 → 7.3.10.** Contraste estático focalizado. Ausencias comprobadas mediante inventarios completos de directorios y ancestros; no cobertura de toda media ni pruebas en ejecución.

## L060-A — Identidad y serialización común ISP

**Clasificación:** incorporación literal de UAPI y documentación.

Los dos objetos nuevos, cabecera y especificación, no existen con esas rutas en el extremo base. El encabezado de búfer contiene versión y longitud de datos, ambos de 32 bits; los bloques contiguos comienzan por tipo y flags de 16 bits, tamaño de 32 bits (incluye la cabecera) y alineación declarada de ocho bytes. V0 y V1 nombran el mismo primer formato y se mantienen alias históricos de parámetros; el tamaño efectivo excluye la cabecera global. El tipo y la parte alta de los flags pertenecen al proveedor (primeros ocho bits reservados a flags comunes). La nueva familia no crea una syscall ni hace intercambiables los datos de distintos ISP. El índice meta-formats incorpora las tres páginas; el cambio en v4l2.rst es la directiva documental de namespace C, no un número de API.

**Evidencia:** [v4l2-isp.h · 7.3.10 · L15-L88](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/media/v4l2-isp.h#L15-L88) · [v4l2-isp.h · 7.3.10 · L90-L135](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/media/v4l2-isp.h#L90-L135) · [v4l2-isp.rst · 7.3.10 · L9-L66](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/Documentation/userspace-api/media/v4l/v4l2-isp.rst#L9-L66) · [meta-formats.rst · 6.18.66 · L1](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/Documentation/userspace-api/media/v4l/meta-formats.rst#L1) · [meta-formats.rst · 7.3.10 · L1-L30](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/Documentation/userspace-api/media/v4l/meta-formats.rst#L1-L30) · [v4l2.rst · 6.18.66 · L1-L13](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/Documentation/userspace-api/media/v4l/v4l2.rst#L1-L13) · [v4l2.rst · 7.3.10 · L1-L14](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/Documentation/userspace-api/media/v4l/v4l2.rst#L1-L14).

**Verificación pendiente:** Comprobar layout con compiladores y ABI nativa/compat, endianness y consumidores de alias; revisar historia anterior y restantes formatos sin inferir ausencia universal en 6.18.66.

## L060-B — Validación estructural de parámetros y continuidad de estado

**Clasificación:** nuevo helper y contrato de validación focalizado.

El helper comprueba payload mínimo igual al encabezado y máximo dado por el proveedor; la segunda fase acepta versiones 0/1 y exige longitud efectiva más encabezado igual al payload. Recorre bloques verificando tipo en tabla, tamaño dentro del remanente, exclusión mutua de ENABLE/DISABLE, tamaño definido no cero y tamaño exacto salvo DISABLE con solo encabezado; callback opcional por tipo, cola residual no vacía es error. Las negativas observadas son -EINVAL. Se admiten datos vacíos (cero bloques) por la comprobación del código, aunque el comentario del prototipo habla de al menos un bloque. El comentario pide copia en memoria exclusiva del kernel entre ambas fases; no basta con validar una referencia mutable. El helper no prueba rango físico de todos los parámetros ni autorización del descriptor.

**Evidencia:** [v4l2-isp.c · 7.3.10 · L16-L144](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/v4l2-core/v4l2-isp.c#L16-L144) · [v4l2-isp.h · 7.3.10 · L17-L74](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/media/v4l2-isp.h#L17-L74) · [v4l2-isp.h · 7.3.10 · L76-L108](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/media/v4l2-isp.h#L76-L108) · [v4l2-isp.rst · 7.3.10 · L14-L52](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/Documentation/userspace-api/media/v4l/v4l2-isp.rst#L14-L52) · [Kconfig · 7.3.10 · L86-L88](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/v4l2-core/Kconfig#L86-L88) · [Makefile · 7.3.10 · L30-L33](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/v4l2-core/Makefile#L30-L33).

**Verificación pendiente:** Contrastar casos frontera y layout, cero bloques frente al comentario, duplicados/orden, callbacks, tamaño/alineación y concurrencia; revisar integración VIDEOBUF2_CORE y cada proveedor. No reproducido error de ejecución.

## L060-C — Estadísticas extensibles y límites de construcción

**Clasificación:** nuevo helper de salida.

El escritor inicializa versión y longitud cero; hay guardas de puntero y versión. Para añadir estadísticas se comprueba tipo en rango y espacio respecto al máximo de datos, se incrementa data_size y se obtiene una cabecera con tipo, longitud y flags cero; errores como punteros de error -EINVAL o -ENOMEM. La tabla y capacidad deben ser válidas por contrato del llamante, y la aplicación debe consumir solo bloques y bytes acreditados por encabezado y tamaño real. No todos los proveedores entregan esta representación para estadísticas: Mali-C55 usa estructura fija (L060-H).

**Evidencia:** [v4l2-isp.c · 7.3.10 · L146-L196](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/v4l2-core/v4l2-isp.c#L146-L196) · [v4l2-isp.h · 7.3.10 · L113-L150](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/media/v4l2-isp.h#L113-L150) · [v4l2-isp.rst · 7.3.10 · L54-L85](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/Documentation/userspace-api/media/v4l/v4l2-isp.rst#L54-L85).

**Verificación pendiente:** Verificar inicialización completa, ausencia de datos residuales, tratamiento de error parcial, tipos con tamaño cero, versiones, capacidad y consumidor por proveedor; sin afirmar un formato universal.

## L060-D — Identificadores de cuatro caracteres y su registro

**Clasificación:** incorporación declarativa y descripción de ioctl.

En videodev2.h se añaden C55P/C55S y DR1P/DR1S (parámetros y estadísticas respectivos de Mali-C55 y RPPX1); el despachador común asigna sus descripciones. Son códigos fourcc distintos, no operaciones nuevas independientes. Se acredita solo esa incorporación dentro del delta más amplio de videodev2.h y v4l2-ioctl.c. La disponibilidad efectiva depende de que un nodo anuncie el formato, sus capacidades, permisos y hardware.

**Evidencia:** [videodev2.h · 6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/videodev2.h) · [videodev2.h · 7.3.10 · L885-L895](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/videodev2.h#L885-L895) · [v4l2-ioctl.c · 6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/media/v4l2-core/v4l2-ioctl.c) · [v4l2-ioctl.c · 7.3.10 · L1472-L1475](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/v4l2-core/v4l2-ioctl.c#L1472-L1475) · [metafmt-arm-mali-c55.rst · 7.3.10 · L3-L18](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/Documentation/userspace-api/media/v4l/metafmt-arm-mali-c55.rst#L3-L18) · [metafmt-rppx1.rst · 7.3.10 · L3-L22](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/Documentation/userspace-api/media/v4l/metafmt-rppx1.rst#L3-L22).

**Verificación pendiente:** Inventariar restantes cambios de videodev2.h y v4l2-ioctl.c por contrato; comprobar ENUM_FMT y formatos en nodos concretos, compat y autorización, sin doble mérito literal futuro.

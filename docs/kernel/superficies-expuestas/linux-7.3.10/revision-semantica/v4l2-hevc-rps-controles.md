# V4L2: controles HEVC SPS extendidos y validación

> [Índice semántico](README.md) · [Inicio de maGNUx](../../../../../README.md) · [Manifiesto 061](lote-061.json) · [Cruce man-pages](man-pages-lote-061.md)

**01-01-2027 · Linux 6.18.66 → 7.3.10.** Contraste estático focalizado. Ausencias comprobadas por inventarios de directorios fijados; no cobertura de toda media ni pruebas en ejecución.

## L061-F — Identidad de controles HEVC SPS extendidos

**Clasificación:** incorporación UAPI.

Dos CIDs stateless (base +408 y +409) y dos tipos compuestos 0x0275/0x0276 añaden RPS de corto y largo plazo. Extienden SPS sin sustituir el códec ni crear syscall. El array corto incluye predicción, deltas, números de imágenes, máscaras, 16 deltas por signo y flags; el largo contiene POC LSB y flags. Se distingue número de elementos del tamaño de cada elemento.

**Evidencia:** [v4l2-controls.h · 7.3.10 · L2095-L2110](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/v4l2-controls.h#L2095-L2110) · [videodev2.h · 6.18.66 · L1979-L1989](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/videodev2.h#L1979-L1989) · [videodev2.h · 7.3.10 · L1987-L1998](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/videodev2.h#L1987-L1998) · [v4l2-controls.h · 7.3.10 · L2563-L2620](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/v4l2-controls.h#L2563-L2620) · [ext-ctrls-codec-stateless.rst · 7.3.10 · L2962-L3079](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/Documentation/userspace-api/media/v4l/ext-ctrls-codec-stateless.rst#L2962-L3079).

**Verificación pendiente:** Validar layout, tamaños y compat de las dos estructuras, documentación y bitstreams; el protocolo completo de requests y seguridad no queda acreditado.

## L061-G — Control compuesto y transporte dinámico

**Clasificación:** incorporación al registro genérico.

El core registra nombres, tipo y flag de array dinámico, imprime identificadores y calcula elem_size con sizeof. El transporte común copia desde user space, puede reasignar y fija new_elems según tamaño; en la ruta observada se distinguen EFAULT por copia y ENOMEM por reserva. No implica que el proveedor registre estos CIDs ni que el número de elementos acompañe siempre la cuenta SPS.

**Evidencia:** [v4l2-ctrls-defs.c · 7.3.10 · L1235-L1244](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/v4l2-core/v4l2-ctrls-defs.c#L1235-L1244) · [v4l2-ctrls-defs.c · 7.3.10 · L1582-L1598](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/v4l2-core/v4l2-ctrls-defs.c#L1582-L1598) · [v4l2-ctrls-core.c · 7.3.10 · L433-L445](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/v4l2-core/v4l2-ctrls-core.c#L433-L445) · [v4l2-ctrls-core.c · 7.3.10 · L2110-L2120](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/v4l2-core/v4l2-ctrls-core.c#L2110-L2120) · [v4l2-ctrls-api.c · 7.3.10 · L115-L149](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/v4l2-core/v4l2-ctrls-api.c#L115-L149).

**Verificación pendiente:** Probar QUERY_EXT_CTRL, copia, TRY/S_EXT_CTRLS, tamaños no múltiplos, límites y requests, memoria y compat por proveedor; no atribuir capacidad universal.

## L061-H — Validación por elemento y límites SPS

**Clasificación:** modificación del contrato de admisión.

En el extremo destino el SPS rechaza cuentas ST >64 y LT >32 si el flag de presencia está activado; si no está activo normaliza LT a cero (ya en base). En el RPS corto se rechazan flags desconocidos, cada cuenta negativa/positiva >16 o suma >16; en largo se rechazan flags no previstos. El retorno es EINVAL. Esto no demuestra una validación de coherencia cruzada array/SPS, del índice de predicción ni del contenido semántico completo.

**Evidencia:** [v4l2-ctrls-core.c · 6.18.66 · L1145-L1161](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/media/v4l2-core/v4l2-ctrls-core.c#L1145-L1161) · [v4l2-ctrls-core.c · 7.3.10 · L19-L20](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/v4l2-core/v4l2-ctrls-core.c#L19-L20) · [v4l2-ctrls-core.c · 7.3.10 · L1245-L1264](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/v4l2-core/v4l2-ctrls-core.c#L1245-L1264) · [v4l2-ctrls-core.c · 7.3.10 · L1327-L1345](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/v4l2-core/v4l2-ctrls-core.c#L1327-L1345).

**Verificación pendiente:** Contrastar coherencia de cuentas y longitud por request, deltas/índices, casos extremos y compat; ensayar rechazo y normalización antes de hardware.

## L061-I — Dimensiones declaradas frente a capacidad efectiva

**Clasificación:** discrepancia documental focalizada.

Los comentarios de ambas estructuras UAPI dicen hasta 65 elementos. El core define 64 ST y 32 LT en SPS y Rockchip VDPU38x registra dimensiones 64/32. La documentación dice ignorar ST con cuenta cero y LT con cuenta cero o sin flag LONG_TERM_REF_PICS_PRESENT. No equiparar máximo de comentario a capacidad registrada ni a máximo semántico permitido. La discrepancia queda explícita para revisión humana.

**Evidencia:** [v4l2-controls.h · 7.3.10 · L2566-L2571](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/v4l2-controls.h#L2566-L2571) · [v4l2-controls.h · 7.3.10 · L2608-L2615](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/v4l2-controls.h#L2608-L2615) · [v4l2-ctrls-core.c · 7.3.10 · L19-L20](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/v4l2-core/v4l2-ctrls-core.c#L19-L20) · [v4l2-ctrls-core.c · 7.3.10 · L1245-L1264](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/v4l2-core/v4l2-ctrls-core.c#L1245-L1264) · [rkvdec.c · 7.3.10 · L278-L288](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/platform/rockchip/rkvdec/rkvdec.c#L278-L288) · [ext-ctrls-codec-stateless.rst · 7.3.10 · L2962-L2974](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/Documentation/userspace-api/media/v4l/ext-ctrls-codec-stateless.rst#L2962-L2974) · [ext-ctrls-codec-stateless.rst · 7.3.10 · L3007-L3016](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/Documentation/userspace-api/media/v4l/ext-ctrls-codec-stateless.rst#L3007-L3016).

**Verificación pendiente:** Confirmar documentación, resolución de 65/64/32, corner cases 0/32/64/65, query de dimensiones y pruebas de consistencia. No afirmar error de memoria reproducido.

## Fuentes auxiliares preservadas

Adquisición de objetos y contexto sin atribución de análisis contractual exhaustivo. Incluye cambios del documento de controles codec distintos de los tratados aquí (background detection, pendiente 062).

- [ext-ctrls-codec.rst · 6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/Documentation/userspace-api/media/v4l/ext-ctrls-codec.rst) / [ext-ctrls-codec.rst · 7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/Documentation/userspace-api/media/v4l/ext-ctrls-codec.rst)
- [v4l2-ctrls.h · 6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/media/v4l2-ctrls.h) / [v4l2-ctrls.h · 7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/media/v4l2-ctrls.h)

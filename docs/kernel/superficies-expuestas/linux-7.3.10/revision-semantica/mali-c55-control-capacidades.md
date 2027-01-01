# Mali-C55: control de capacidades y reacción

> [Índice semántico](README.md) · [Inicio de maGNUx](../../../../../README.md) · [Manifiesto 062](lote-062.json) · [Cruce man-pages](man-pages-lote-062.md)

**01-01-2027 · Linux 6.18.66 → 7.3.10.** Contraste estático focalizado. No acredita ejecución, revisión textual integral, ni disponibilidad por cada nodo. No repite 060/061.

## L062-H — Mali-C55: espacio de controles y máscara de capacidades

**Clasificación:** incorporación literal de UAPI.

Se reserva una base USER_BASE + 0x1230 para 16 controles. El primer CID, MALI_C55_CAPABILITIES, identifica máscara de bits 0–10 de bloques físicos, no autorización de uso. La documentación enumera los bloques, pero usa nombres MALI_C55_... sin prefijo GPS frente a macros MALI_C55_GPS_... de la cabecera; sus posiciones sí coinciden. No se modifica la fuente upstream ni se repiten las estructuras de metadatos de 060.

**Evidencia:** [v4l2-controls.h · 6.18.66 · L221-L233](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/v4l2-controls.h#L221-L233) · [v4l2-controls.h · 7.3.10 · L228-L237](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/v4l2-controls.h#L228-L237) · [mali-c55-config.h · 7.3.10 · L11-L26](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/media/arm/mali-c55-config.h#L11-L26) · [mali-c55.rst · 7.3.10 · L6-L55](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/Documentation/userspace-api/media/drivers/mali-c55.rst#L6-L55) · [mali-c55-registers.h · 7.3.10 · L80-L91](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/platform/arm/mali-c55/mali-c55-registers.h#L80-L91).

**Verificación pendiente:** Confirmar macros con compilación y documentación, consulta de máscara, significado de cada bloque y otros proveedores; mantener discrepancia nominal como pendiente textual.

## L062-I — Mali-C55: adquisición del estado y admisión

**Clasificación:** ampliación de proveedor identificado.

Tras power on, el controlador lee configuración; requiere PONG para el modo inline soportado y retorna EINVAL si no existe; conserva los 16 bits bajos de status. Ese valor alimenta el control personalizado, pero el máximo anunciado solo combina los 11 bits declarados. La presencia física de un bloque no acredita parametrización o funcionamiento ni que todos los bits bajos no documentados estén a cero.

**Evidencia:** [mali-c55-core.c · 7.3.10 · L525-L557](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/platform/arm/mali-c55/mali-c55-core.c#L525-L557) · [mali-c55-core.c · 7.3.10 · L819-L842](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/platform/arm/mali-c55/mali-c55-core.c#L819-L842) · [mali-c55-isp.c · 7.3.10 · L528-L567](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/platform/arm/mali-c55/mali-c55-isp.c#L528-L567) · [mali-c55-registers.h · 7.3.10 · L80-L91](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/platform/arm/mali-c55/mali-c55-registers.h#L80-L91).

**Verificación pendiente:** Contrastar configuraciones sin PONG, bits reservados 11–15, comportamiento al registrar la máscara y admisión; confirmar hardware y semántica de la lectura.

## L062-J — Mali-C55: publicación de capacidad de solo lectura

**Clasificación:** ampliación de observabilidad.

El proveedor crea un control personalizado BITMASK con default derivado de mali_c55->capabilities, marca READ_ONLY y enlaza ctrl_handler al subdispositivo; la función s_ctrl retorna EINVAL, no programa bloques. El máximo combina bits 0–10. La configuración de creación es un arreglo estático mutable cuyo default se cambia en la inicialización: revisar inicialización concurrente de varias instancias y no inferir que se haya producido una carrera. La capacidad publicada no sustituye permisos ni prueba de bloque activo.

**Evidencia:** [mali-c55-isp.c · 7.3.10 · L514-L578](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/platform/arm/mali-c55/mali-c55-isp.c#L514-L578) · [mali-c55-isp.c · 7.3.10 · L580-L619](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/platform/arm/mali-c55/mali-c55-isp.c#L580-L619) · [v4l2-ctrls-core.c · 7.3.10 · L2317-L2358](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/v4l2-core/v4l2-ctrls-core.c#L2317-L2358).

**Verificación pendiente:** Ensayar QUERYCTRL/G_EXT_CTRLS, escritura denegada, máscara y múltiples dispositivos concurrentes; revisar vida de controles, compat y autoridad.

# V4L2: propagación de error y asignadores de controles

> [Índice semántico](README.md) · [Inicio de maGNUx](../../../../../README.md) · [Manifiesto 062](lote-062.json) · [Cruce man-pages](man-pages-lote-062.md)

**01-01-2027 · Linux 6.18.66 → 7.3.10.** Contraste estático focalizado. No acredita ejecución, revisión textual integral, ni disponibilidad por cada nodo. No repite 060/061.

## L062-K — Propiedades fwnode: error persistente del handler

**Clasificación:** modificación de propagación de error.

El caso de orientación desconocida pasa de retorno EINVAL directo a asignar hdl->error y devolverlo; permite que un consumidor que inspecciona el estado del handler observe el fallo. OV9282 llama a creación de propiedades después de parsear y comprueba handler->error o ret. No se extiende a todos los consumidores ni se demuestra una corrección universal del retorno.

**Evidencia:** [v4l2-ctrls-core.c · 6.18.66 · L2757-L2779](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/media/v4l2-core/v4l2-ctrls-core.c#L2757-L2779) · [v4l2-ctrls-core.c · 7.3.10 · L2890-L2910](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/v4l2-core/v4l2-ctrls-core.c#L2890-L2910) · [ov9282.c · 7.3.10 · L1262-L1274](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/i2c/ov9282.c#L1262-L1274).

**Verificación pendiente:** Revisar todos los llamantes y parseo, ret frente a handler->error, limpieza y estado de probe; probar orientación no reconocida.

## L062-L — Recursos internos de controles: asignadores tipados

**Clasificación:** modificación interna de asignación, sin nueva UAPI.

Las rutas de controles extendidos cambian kvmalloc_array por kvmalloc_objs cuando el número excede la pila de helpers; ambas conservan el retorno ENOMEM observado. El handler cambia kvcalloc por kvzalloc_objs para buckets, conservando el chequeo del puntero. No se acredita equivalencia de expansión de macros, flags, overflow o latencia sin cotejar sus definiciones y ejecutar pruebas.

**Evidencia:** [v4l2-ctrls-api.c · 6.18.66 · L426-L440](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/media/v4l2-core/v4l2-ctrls-api.c#L426-L440) · [v4l2-ctrls-api.c · 7.3.10 · L426-L440](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/v4l2-core/v4l2-ctrls-api.c#L426-L440) · [v4l2-ctrls-api.c · 6.18.66 · L612-L628](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/media/v4l2-core/v4l2-ctrls-api.c#L612-L628) · [v4l2-ctrls-api.c · 7.3.10 · L612-L628](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/v4l2-core/v4l2-ctrls-api.c#L612-L628) · [v4l2-ctrls-core.c · 6.18.66 · L1680-L1694](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/media/v4l2-core/v4l2-ctrls-core.c#L1680-L1694) · [v4l2-ctrls-core.c · 7.3.10 · L1806-L1820](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/v4l2-core/v4l2-ctrls-core.c#L1806-L1820).

**Verificación pendiente:** Contrastar definiciones de asignadores, GFP, overflow, recursos, error y concurrencia; conservar como delta interno focalizado.

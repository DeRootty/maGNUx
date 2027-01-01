# V4L2: UVC, controles y proveedores

> [Índice semántico](README.md) · [Inicio de maGNUx](../../../../../README.md) · [Manifiesto 067](lote-067.json) · [Cruce man-pages](man-pages-lote-067.md)

**01-01-2027 · Linux 6.18.66 → 7.3.10.** Contraste estático focalizado. No acredita ejecución del kernel, render Sphinx, revisión textual integral ni reacción de firmware/hardware. No repite trabajo acreditado 060–066.

## L067-K — Deprecación de UVCIOC_CTRL_MAP

**Clasificación:** aviso de retirada futura; ioctl conservado.

El documento UVC declara retirada futura del mapeo XU; cabecera UAPI uvcvideo.h idéntica (MAP y QUERY), recorrido nativo y compat conservan despacho y aviso. Deprecación no es retirada ejecutada ni existe aquí fecha cierta. Separar control de usuario, permiso y implementación.

**Evidencia:** [uvcvideo.rst · 6.18.66 · L95-L125](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/Documentation/userspace-api/media/drivers/uvcvideo.rst#L95-L125) · [uvcvideo.rst · 7.3.10 · L95-L125](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/Documentation/userspace-api/media/drivers/uvcvideo.rst#L95-L125) · [uvcvideo.h · 6.18.66 · L69-L87](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/uvcvideo.h#L69-L87) · [uvcvideo.h · 7.3.10 · L69-L87](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/uvcvideo.h#L69-L87) · [uvc_v4l2.c · 6.18.66 · L124-L145](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/media/usb/uvc/uvc_v4l2.c#L124-L145) · [uvc_v4l2.c · 7.3.10 · L124-L145](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/usb/uvc/uvc_v4l2.c#L124-L145) · [uvc_v4l2.c · 7.3.10 · L1056-L1068](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/usb/uvc/uvc_v4l2.c#L1056-L1068) · [uvc_v4l2.c · 7.3.10 · L1172-L1191](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/usb/uvc/uvc_v4l2.c#L1172-L1191).

**Verificación pendiente:** Verificar compatibilidad nativa/compat, aviso, permisos, dispositivos y futuras versiones; no afirmar eliminación actual.

## L067-L — Privacidad UVC y autorización

**Clasificación:** modificación focal de política y errores.

La lista no exhaustiva contiene dos controles reconocidos por la nueva comprobación; los recorridos de mapeo y consulta raw devuelven EACCES bajo política restrictiva predeterminada. Se distingue búsqueda de entidad/control, autorización y bloqueo de control. El manual actualizado sólo evidencia deprecación, no acredita privacidad efectiva. Ampliación del caso focal de 066, sin doble adjudicación.

**Evidencia:** [uvc_ctrl.c · 7.3.10 · L3004-L3090](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/usb/uvc/uvc_ctrl.c#L3004-L3090) · [uvc_v4l2.c · 7.3.10 · L124-L145](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/usb/uvc/uvc_v4l2.c#L124-L145) · [uvc_driver.c · 7.3.10 · L34-L40](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/usb/uvc/uvc_driver.c#L34-L40) · [uvc_driver.c · 7.3.10 · L2502-L2512](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/usb/uvc/uvc_driver.c#L2502-L2512) · [uvcvideo.h · 7.3.10 · L520-L533](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/usb/uvc/uvcvideo.h#L520-L533).

**Verificación pendiente:** Ensayos defensivos con controles permitidos/denegados, nativo/compat, orden de errores y diversidad de hardware; no extrapolar protección por lista a privacidad universal.

## L067-M — Mapeos UVC incorporados

**Clasificación:** ampliación de soporte en proveedor; IDs existentes.

Cinco bloques de información de controles y nueve mapeos incorporados, dos grupos de cuatro pan/tilt relativo y reset y uno de foco absoluto. Selección condicionada por descriptores y control del dispositivo. No equivalen a nueve IDs UAPI nuevos o garantía de exposición en cada cámara.

**Evidencia:** [uvc_ctrl.c · 6.18.66 · L380-L390](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/media/usb/uvc/uvc_ctrl.c#L380-L390) · [uvc_ctrl.c · 7.3.10 · L384-L480](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/usb/uvc/uvc_ctrl.c#L384-L480) · [uvc_ctrl.c · 6.18.66 · L1000-L1014](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/media/usb/uvc/uvc_ctrl.c#L1000-L1014) · [uvc_ctrl.c · 7.3.10 · L1101-L1190](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/usb/uvc/uvc_ctrl.c#L1101-L1190) · [v4l2-controls.h · 7.3.10 · L1007-L1017](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/v4l2-controls.h#L1007-L1017).

**Verificación pendiente:** Enumerar mapeos, condiciones y límites, compatibilidad de controles, foco y PTZ; verificar hardware.

## L067-N — Rango relativo de velocidad

**Clasificación:** modificación efectiva de consulta y ajuste.

ZOOM_CONTINUOUS, PAN_SPEED y TILT_SPEED pasan a mínimo simétrico del máximo tanto en consulta como en clamp; antes el parser del mínimo tomaba velocidad mínima reportada. Otros controles mantienen su recorrido de mínimo y la consulta respeta flags. No generalizar a PAN_RELATIVE/TILT_RELATIVE. El clamp conserva ajuste al step.

**Evidencia:** [uvc_ctrl.c · 6.18.66 · L1586-L1610](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/media/usb/uvc/uvc_ctrl.c#L1586-L1610) · [uvc_ctrl.c · 7.3.10 · L1704-L1714](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/usb/uvc/uvc_ctrl.c#L1704-L1714) · [uvc_ctrl.c · 7.3.10 · L1771-L1806](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/usb/uvc/uvc_ctrl.c#L1771-L1806) · [uvc_ctrl.c · 6.18.66 · L2459-L2500](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/media/usb/uvc/uvc_ctrl.c#L2459-L2500) · [uvc_ctrl.c · 7.3.10 · L2659-L2710](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/usb/uvc/uvc_ctrl.c#L2659-L2710) · [uvc_ctrl.c · 7.3.10 · L2800-L2815](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/usb/uvc/uvc_ctrl.c#L2800-L2815).

**Verificación pendiente:** Probar valores negativos/cero/positivos, límites, step, flags y descriptores incoherentes, sin acreditar movimiento físico.

## L067-O — Identificación de proveedores y colas

**Clasificación:** ampliación de tabla de dispositivos; contexto de cola.

Las entradas D555 y D436 incorporan metadatos D4XX para dispositivos específicos; fourcc ya existente. El driver pasa stream al init de cola, coherente con la modificación acreditada en 066. No se atribuye de nuevo la introducción de D4XX ni el cambio de tamaño de cola. Las nuevas llamadas de asignación son incidentales al alcance.

**Evidencia:** [uvc_driver.c · 7.3.10 · L3245-L3264](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/usb/uvc/uvc_driver.c#L3245-L3264) · [uvc_driver.c · 7.3.10 · L3280-L3298](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/usb/uvc/uvc_driver.c#L3280-L3298) · [uvc_driver.c · 7.3.10 · L2032-L2044](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/usb/uvc/uvc_driver.c#L2032-L2044) · [videodev2.h · 6.18.66 · L869-L873](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/videodev2.h#L869-L873) · [videodev2.h · 7.3.10 · L869-L873](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/videodev2.h#L869-L873).

**Verificación pendiente:** Verificar asociación real USB, negociación de formatos, inicialización, vida de cola, memoria y captura efectiva.

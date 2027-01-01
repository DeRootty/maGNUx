# V4L2: UVC, formatos de memoria, colas y metadatos

> [Índice semántico](README.md) · [Inicio de maGNUx](../../../../../README.md) · [Manifiesto 066](lote-066.json) · [Cruce man-pages](man-pages-lote-066.md)

**01-01-2027 · Linux 6.18.66 → 7.3.10.** Contraste estático focalizado y microensayo local de layout UAPI C3 en espacio de usuario. No acredita ejecución del kernel, revisión textual integral ni reacción de firmware/hardware. No repite trabajo acreditado 060–065.

## L066-J — Tamaño de metadatos UVC negociable

**Clasificación:** modificación efectiva del contrato de formato.

Antes G/TRY_FMT daban 10240 bytes fijos. En destino el mínimo sigue siendo 10240, TRY_FMT conserva tamaño solicitado si es mayor, devuelve formato admitido o fallback UVC, limpia estructura sin comprometer estado; S_FMT aplica TRY y rechaza cola ocupada con EBUSY, guarda dataformat y buffersize al éxito; G_FMT devuelve tamaño guardado. Registro inicial mínimo. Ejemplo aritmético: solicitud de 20480 retorna 20480 en TRY del destino frente a 10240 en base; no demuestra que la asignación posterior tenga éxito.

**Evidencia:** [uvc_metadata.c · 6.18.66 · L42-L110](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/media/usb/uvc/uvc_metadata.c#L42-L110) · [uvc_metadata.c · 7.3.10 · L42-L112](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/usb/uvc/uvc_metadata.c#L42-L112) · [uvc_metadata.c · 7.3.10 · L114-L146](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/usb/uvc/uvc_metadata.c#L114-L146) · [uvc_metadata.c · 7.3.10 · L230-L241](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/usb/uvc/uvc_metadata.c#L230-L241) · [uvcvideo.h · 6.18.66 · L409-L413](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/media/usb/uvc/uvcvideo.h#L409-L413) · [uvcvideo.h · 7.3.10 · L410-L414](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/usb/uvc/uvcvideo.h#L410-L414) · [uvcvideo.h · 7.3.10 · L481-L490](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/usb/uvc/uvcvideo.h#L481-L490).

**Verificación pendiente:** Ensayar tipos, fallback, tamaño menor/igual/mayor, solicitud grande, cola ocupada, concurrencia, memoria disponible, mmap/DMA-BUF y dispositivo real.

## L066-K — Del formato a la reserva y al payload

**Clasificación:** modificación efectiva de tamaño de cola y referencia interna.

uvc_queue_init recibe streaming y almacena queue->stream para ambas clases de cola. Antes la cola metadata usaba constante, después obtiene stream->meta.buffersize; un plano y tamaño suficiente siguen obligatorios. Cola metadata depende de streaming video. El decodificador conserva comprobación de espacio disponible y marca error si no cabe encabezado; mayor capacidad negociada no elimina descartes ni obliga a llegada de datos. No demostrar aún todos los lugares de inicialización o teardown.

**Evidencia:** [uvc_queue.c · 6.18.66 · L76-L106](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/media/usb/uvc/uvc_queue.c#L76-L106) · [uvc_queue.c · 7.3.10 · L76-L105](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/usb/uvc/uvc_queue.c#L76-L105) · [uvc_queue.c · 7.3.10 · L230-L271](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/usb/uvc/uvc_queue.c#L230-L271) · [uvcvideo.h · 6.18.66 · L331-L344](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/media/usb/uvc/uvcvideo.h#L331-L344) · [uvcvideo.h · 7.3.10 · L331-L345](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/usb/uvc/uvcvideo.h#L331-L345) · [uvc_video.c · 7.3.10 · L1462-L1517](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/usb/uvc/uvc_video.c#L1462-L1517) · [v4l2-ioctl.c · 7.3.10 · L1833-L1851](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/v4l2-core/v4l2-ioctl.c#L1833-L1851).

**Verificación pendiente:** Verificar llamantes de init, vida de stream, tamaño de payload vs reserva, interrupciones/desconexión, presión de memoria y buffers insuficientes.

## L066-L — P010: stride anunciado por UVC

**Clasificación:** modificación focalizada de cálculo.

P010 ya existe en videodev2.h con el mismo fourcc. Antes el cálculo general de UVC usaba bpp por width / 8, destino añade caso width*2 para P010 y ambos recorridos TRY/G lo usan; sizeimage sigue derivándose del máximo de trama negociado. El helper de catálogo define un plano de memoria, dos componentes para P010; no se presume que toda cámara lo enumere o entregue trama conforme.

**Evidencia:** [uvc_v4l2.c · 6.18.66 · L223-L242](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/media/usb/uvc/uvc_v4l2.c#L223-L242) · [uvc_v4l2.c · 7.3.10 · L230-L246](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/usb/uvc/uvc_v4l2.c#L230-L246) · [uvc_v4l2.c · 7.3.10 · L374-L389](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/usb/uvc/uvc_v4l2.c#L374-L389) · [uvc_v4l2.c · 7.3.10 · L413-L424](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/usb/uvc/uvc_v4l2.c#L413-L424) · [videodev2.h · 6.18.66 · L653-L665](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/videodev2.h#L653-L665) · [videodev2.h · 7.3.10 · L653-L665](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/videodev2.h#L653-L665) · [v4l2-common.c · 7.3.10 · L318-L341](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/v4l2-core/v4l2-common.c#L318-L341).

**Verificación pendiente:** Comprobar exposición por dispositivo, bpp real, stride, sizeimage y capacidad de tramas, conversión y datos de diez bits; no asignar nuevo fourcc.

## L066-M — UVC: reloj, URB y mapeo de control

**Clasificación:** cambios conexos focalizados; alcance parcial.

La recepción distingue SOF crudo y procesado, enmascara a 11 bits y evita repetir muestras crudas; obtiene timestamp de host sólo para muestra añadida. La liberación de URB recibe tamaño explícito y la publicación de stream->urb_size se desplaza hasta éxito de todas las reservas; el tamaño local se usa en rollback. El camino de mapeo XU añade rechazo EACCES para ciertos controles de privacidad cuando no hay autorización de política y advierte de retirada futura del ioctl. Se delimita a funciones cotejadas; no se certifica el resto de control, compatibilidad ni todas las rutas de firmware.

**Evidencia:** [uvc_video.c · 6.18.66 · L524-L534](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/media/usb/uvc/uvc_video.c#L524-L534) · [uvc_video.c · 7.3.10 · L524-L535](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/usb/uvc/uvc_video.c#L524-L535) · [uvc_video.c · 6.18.66 · L599-L697](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/media/usb/uvc/uvc_video.c#L599-L697) · [uvc_video.c · 7.3.10 · L599-L705](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/usb/uvc/uvc_video.c#L599-L705) · [uvc_video.c · 7.3.10 · L1793-L1886](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/usb/uvc/uvc_video.c#L1793-L1886) · [uvc_v4l2.c · 6.18.66 · L124-L145](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/media/usb/uvc/uvc_v4l2.c#L124-L145) · [uvc_v4l2.c · 7.3.10 · L124-L145](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/usb/uvc/uvc_v4l2.c#L124-L145) · [uvc_v4l2.c · 7.3.10 · L1056-L1065](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/usb/uvc/uvc_v4l2.c#L1056-L1065) · [uvc_v4l2.c · 7.3.10 · L1172-L1183](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/usb/uvc/uvc_v4l2.c#L1172-L1183) · [uvcvideo.h · 7.3.10 · L520-L533](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/usb/uvc/uvcvideo.h#L520-L533).

**Verificación pendiente:** Ensayar timestamp, rollback de reserva y desconexión, semántica de autorización, control nativo/compat y política completa en proveedores; no concluir privacidad efectiva por un rechazo focal.

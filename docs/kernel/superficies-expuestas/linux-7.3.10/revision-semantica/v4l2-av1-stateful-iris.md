# V4L2: AV1 con estado, formatos y proveedor Qualcomm Iris

> [Índice semántico](README.md) · [Inicio de maGNUx](../../../../../README.md) · [Manifiesto 061](lote-061.json) · [Cruce man-pages](man-pages-lote-061.md)

**01-01-2027 · Linux 6.18.66 → 7.3.10.** Contraste estático focalizado. Ausencias comprobadas por inventarios de directorios fijados; no cobertura de toda media ni pruebas en ejecución.

## L061-A — AV1 con estado, formato de búfer

**Clasificación:** incorporación literal de UAPI y documentación.

Se incorpora V4L2_PIX_FMT_AV1 con fourcc AV01 y descripción AV1 OBU Stream; el formato AV1F para frame analizado ya existía en el extremo base. La especificación del nuevo formato espera una unidad temporal por búfer OBU en decodificación con estado y declara una unidad temporal por búfer en codificación. No es una nueva syscall ni acredita la presencia de un codificador. No se repiten los cuatro formatos de metadatos del 060.

**Evidencia:** [videodev2.h · 6.18.66 · L770-L783](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/videodev2.h#L770-L783) · [videodev2.h · 7.3.10 · L770-L783](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/videodev2.h#L770-L783) · [v4l2-ioctl.c · 7.3.10 · L1545-L1553](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/v4l2-core/v4l2-ioctl.c#L1545-L1553) · [pixfmt-compressed.rst · 7.3.10 · L262-L285](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/Documentation/userspace-api/media/v4l/pixfmt-compressed.rst#L262-L285).

**Verificación pendiente:** Comprobar enumeración real, empaquetado OBU, unidad temporal, fragmentación, flush, diagnósticos y diferencia estado/stateless en hardware.

## L061-B — Proveedor Iris: catálogo de formatos y admisión

**Clasificación:** ampliación de proveedor identificado.

El catálogo base del decoder Iris incluye H264/HEVC/VP9. El destino define catálogos por plataforma; el arreglo VPU3x incluye AV1 y se asigna a qcs8300, sm8550, sm8650, sm8750 y x1p42100. La selección por compatible en probe enlaza los datos de plataforma; no atribuir AV1 a todas las variantes Iris. La enumeración OUTPUT multiplano marca comprimido y resolución dinámica; CAPTURE usa el catálogo de salida decodificada. TRY_FMT vuelve al formato corriente si no se admite el solicitado. El establecimiento de estado no equivale por sí mismo a decodificación.

**Evidencia:** [iris_vdec.c · 6.18.66 · L64-L79](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/media/platform/qcom/iris/iris_vdec.c#L64-L79) · [iris_platform_vpu3x.c · 7.3.10 · L51-L56](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/platform/qcom/iris/iris_platform_vpu3x.c#L51-L56) · [iris_platform_vpu3x.c · 7.3.10 · L92-L112](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/platform/qcom/iris/iris_platform_vpu3x.c#L92-L112) · [iris_platform_vpu3x.c · 7.3.10 · L121-L141](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/platform/qcom/iris/iris_platform_vpu3x.c#L121-L141) · [iris_platform_vpu3x.c · 7.3.10 · L156-L177](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/platform/qcom/iris/iris_platform_vpu3x.c#L156-L177) · [iris_platform_vpu3x.c · 7.3.10 · L187-L206](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/platform/qcom/iris/iris_platform_vpu3x.c#L187-L206) · [iris_platform_vpu3x.c · 7.3.10 · L222-L241](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/platform/qcom/iris/iris_platform_vpu3x.c#L222-L241) · [iris_probe.c · 7.3.10 · L425-L456](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/platform/qcom/iris/iris_probe.c#L425-L456) · [iris_vdec.c · 7.3.10 · L72-L175](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/platform/qcom/iris/iris_vdec.c#L72-L175) · [iris_vidc.c · 7.3.10 · L328-L339](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/platform/qcom/iris/iris_vidc.c#L328-L339).

**Verificación pendiente:** Verificar sondaje, configuración, firmware requerido y formato admitido por variante; pruebas de VIDIOC_ENUM_FMT, TRY/S_FMT, recursos y autoridad.

## L061-C — Perfil y nivel AV1: puente V4L2–firmware

**Clasificación:** ampliación de traducción de capacidades.

Los identificadores públicos AV1 PROFILE y LEVEL ya existían en la base. El destino añade traducción entre esos identificadores y capacidades PROFILE_AV1/LEVEL_AV1 en Iris, configuración dependiente del códec y selección de HFI_CODEC_DECODE_AV1. La información de respuesta alimenta las capacidades de sesión. El valor informado/seleccionado no garantiza que se haya consumido material AV1 ni que todas las combinaciones sean admitidas.

**Evidencia:** [v4l2-controls.h · 6.18.66 · L832-L855](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/v4l2-controls.h#L832-L855) · [v4l2-controls.h · 7.3.10 · L840-L862](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/v4l2-controls.h#L840-L862) · [iris_ctrls.c · 7.3.10 · L95-L108](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/platform/qcom/iris/iris_ctrls.c#L95-L108) · [iris_ctrls.c · 7.3.10 · L240-L253](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/platform/qcom/iris/iris_ctrls.c#L240-L253) · [iris_hfi_gen2_command.c · 7.3.10 · L401-L450](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/platform/qcom/iris/iris_hfi_gen2_command.c#L401-L450) · [iris_hfi_gen2_command.c · 7.3.10 · L750-L773](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/platform/qcom/iris/iris_hfi_gen2_command.c#L750-L773) · [iris_hfi_gen2_defines.h · 7.3.10 · L189-L198](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/platform/qcom/iris/iris_hfi_gen2_defines.h#L189-L198) · [iris_hfi_gen2_response.c · 7.3.10 · L622-L639](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/platform/qcom/iris/iris_hfi_gen2_response.c#L622-L639).

**Verificación pendiente:** Verificar perfiles y niveles por sesión/variante, respuesta de firmware, roles, límites y transiciones; no extrapolar API de codificación AV1.

## L061-D — Parámetros AV1 y retroalimentación HFI

**Clasificación:** ampliación de configuración y lectura de estado.

El código configura tier según códec, propiedades film grain y super block, y usa listas específicas AV1 de configuración de entrada y suscripción de salida. El parser de respuesta usa propiedades correspondientes y copia perfil/nivel. Se distingue propiedad del firmware de control público: no se afirma que todas las propiedades HFI se expongan como CID nuevo ni que tengan efecto físico constatado.

**Evidencia:** [iris_hfi_gen2_command.c · 7.3.10 · L600-L714](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/platform/qcom/iris/iris_hfi_gen2_command.c#L600-L714) · [iris_hfi_gen2_command.c · 7.3.10 · L926-L941](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/platform/qcom/iris/iris_hfi_gen2_command.c#L926-L941) · [iris_hfi_gen2_command.c · 7.3.10 · L1015-L1031](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/platform/qcom/iris/iris_hfi_gen2_command.c#L1015-L1031) · [iris_hfi_gen2_command.c · 7.3.10 · L1080-L1092](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/platform/qcom/iris/iris_hfi_gen2_command.c#L1080-L1092) · [iris_hfi_gen2_response.c · 7.3.10 · L750-L769](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/platform/qcom/iris/iris_hfi_gen2_response.c#L750-L769) · [iris_platform_common.h · 7.3.10 · L108-L118](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/platform/qcom/iris/iris_platform_common.h#L108-L118) · [iris_platform_common.h · 7.3.10 · L250-L277](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/platform/qcom/iris/iris_platform_common.h#L250-L277).

**Verificación pendiente:** Confirmar semántica y sincronización de grano, superblock, tier y estado de sesión mediante firmware/hardware; auditar el resto de rutas HFI y propiedades.

## L061-E — Cambio de espacio de color en decodificación con estado

**Clasificación:** modificación documental del flujo de evento.

La página dev-decoder añade cambio del espacio de color del bitstream sin necesidad de reasignación de búferes a los desencadenantes de SOURCE_CHANGE con SRC_CH_RESOLUTION. En Iris se observan traducción de colorimetría y construcción de ese evento; no es prueba de que cada transición sin nueva reserva se notifique según la página. El cambio de dev-stateless-decoder es únicamente la directiva de namespace C en el diff de estos extremos.

**Evidencia:** [dev-decoder.rst · 7.3.10 · L925-L950](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/Documentation/userspace-api/media/v4l/dev-decoder.rst#L925-L950) · [iris_hfi_gen2_response.c · 7.3.10 · L580-L607](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/platform/qcom/iris/iris_hfi_gen2_response.c#L580-L607) · [iris_vdec.c · 7.3.10 · L337-L354](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/platform/qcom/iris/iris_vdec.c#L337-L354) · [dev-stateless-decoder.rst · 6.18.66 · L1-L12](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/Documentation/userspace-api/media/v4l/dev-stateless-decoder.rst#L1-L12) · [dev-stateless-decoder.rst · 7.3.10 · L1-L13](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/Documentation/userspace-api/media/v4l/dev-stateless-decoder.rst#L1-L13).

**Verificación pendiente:** Probar cambio aislado de color, orden de evento/consulta y continuidad sin realocación; revisar otros decoders; no confundir cambio documental con implementación universal.

## Fuentes auxiliares preservadas

Adquisición de objetos y contexto sin atribución de análisis contractual exhaustivo. Incluye cambios del documento de controles codec distintos de los tratados aquí (background detection, pendiente 062).

- [iris_common.c · 6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/media/platform/qcom/iris/iris_common.c) / [iris_common.c · 7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/platform/qcom/iris/iris_common.c)
- [iris_platform_gen2.c · 6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/media/platform/qcom/iris/iris_platform_gen2.c)
- [iris_platform_milos.h · 7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/platform/qcom/iris/iris_platform_milos.h)
- [iris_platform_qcs8300.h · 6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/media/platform/qcom/iris/iris_platform_qcs8300.h) / [iris_platform_qcs8300.h · 7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/platform/qcom/iris/iris_platform_qcs8300.h)
- [iris_platform_sm8550.h · 7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/platform/qcom/iris/iris_platform_sm8550.h)
- [iris_platform_sm8650.h · 6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/media/platform/qcom/iris/iris_platform_sm8650.h) / [iris_platform_sm8650.h · 7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/platform/qcom/iris/iris_platform_sm8650.h)
- [iris_platform_sm8750.h · 6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/media/platform/qcom/iris/iris_platform_sm8750.h) / [iris_platform_sm8750.h · 7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/platform/qcom/iris/iris_platform_sm8750.h)
- [iris_platform_x1p42100.h · 7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/platform/qcom/iris/iris_platform_x1p42100.h)

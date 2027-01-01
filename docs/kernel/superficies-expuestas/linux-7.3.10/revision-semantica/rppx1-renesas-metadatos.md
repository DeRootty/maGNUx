# Dreamchip RPPX1 y Renesas R-Car: biblioteca y metadatos

> [Índice semántico](README.md) · [Inicio de maGNUx](../../../../../README.md) · [Manifiesto 060](lote-060.json) · [Cruce man-pages](man-pages-lote-060.md)

**01-01-2027 · Linux 6.18.66 → 7.3.10.** Contraste estático focalizado. Ausencias comprobadas mediante inventarios completos de directorios y ancestros; no cobertura de toda media ni pruebas en ejecución.

## L060-I — RPPX1 como biblioteca y consumidor Renesas

**Clasificación:** incorporación de biblioteca y ampliación de proveedor existente.

VIDEO_DCT_RPPX1 es una biblioteca seleccionable por otros drivers, no un nodo de carácter autónomo; selecciona V4L2_ISP. R-Car ISP añade dependencia VSP1 y selección de la biblioteca frente a la base, y enlaza core y core-io nuevos. La creación del RPP verifica la versión HDR y módulos del hardware, falla con NULL si no corresponde. El consumidor R-Car toma VSP-X, habilita clock temporalmente, crea la biblioteca y trata NULL como -ENODEV. Distinguir declaración UAPI de biblioteca y de nodos del consumidor.

**Evidencia:** [Kconfig · 7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/platform/dreamchip/Kconfig) · [Makefile · 7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/platform/dreamchip/Makefile) · [Kconfig · 7.3.10 · L1-L12](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/platform/dreamchip/rppx1/Kconfig#L1-L12) · [Makefile · 7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/platform/dreamchip/rppx1/Makefile) · [rppx1.c · 7.3.10 · L153-L185](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/platform/dreamchip/rppx1/rppx1.c#L153-L185) · [rppx1.c · 7.3.10 · L270-L282](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/platform/dreamchip/rppx1/rppx1.c#L270-L282) · [Kconfig · 6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/media/platform/renesas/rcar-isp/Kconfig) · [Kconfig · 7.3.10 · L1-L16](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/platform/renesas/rcar-isp/Kconfig#L1-L16) · [Makefile · 6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/media/platform/renesas/rcar-isp/Makefile) · [Makefile · 7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/platform/renesas/rcar-isp/Makefile) · [core.c · 7.3.10 · L819-L860](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/platform/renesas/rcar-isp/core.c#L819-L860).

**Verificación pendiente:** Completar csisp, VSP1, plataforma/DT, reloj, compat, autoridad y módulos no revisados; comprobar admisión en hardware y retirada/recursos.

## L060-J — Parámetros RPPX1: tamaño, tipos y aplicación selectiva

**Clasificación:** incorporación focalizada con diferencia entre tabla y ejecución.

La UAPI declara 18 tipos. rppx1_ext_params_blocks_info les asigna tamaños, pero el switch procesa nueve tipos concretos (BLS_PRE1, LIN_PRE1, LSC_PRE1, AWBG_PRE1, CCOR_POST, HIST_POST, EXM_PRE1, WBMEAS_POST y GA_HV), para los demás emite aviso y continúa. Por tanto aceptar tamaño no asegura aplicar todos los tipos declarados. La función llama a ambos validadores sobre la vista de vb2, sin copia privada previa visible aquí; el contrato superior debe esclarecer estabilidad del contenido durante prepare. El caso AWBG ignora retorno del callback write y devuelve cero; su comentario registra discrepancia documental de la unidad de ganancia. El módulo hist256 adquirido solo acredita probe, no un tipo estadístico público implementado por ese archivo.

**Evidencia:** [rppx1-config.h · 7.3.10 · L98-L117](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/media/dreamchip/rppx1-config.h#L98-L117) · [rppx1-config.h · 7.3.10 · L613-L634](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/media/dreamchip/rppx1-config.h#L613-L634) · [rpp_params.c · 7.3.10 · L13-L116](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/platform/dreamchip/rppx1/rpp_params.c#L13-L116) · [rpp_module.h · 7.3.10 · L48-L77](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/platform/dreamchip/rppx1/rpp_module.h#L48-L77) · [rpp_module.h · 7.3.10 · L106-L117](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/platform/dreamchip/rppx1/rpp_module.h#L106-L117) · [rppx1_awbg.c · 7.3.10 · L20-L63](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/platform/dreamchip/rppx1/rppx1_awbg.c#L20-L63) · [rppx1_hist256.c · 7.3.10 · L36-L47](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/platform/dreamchip/rppx1/rppx1_hist256.c#L36-L47).

**Verificación pendiente:** Determinar tipos efectivos y límites por hardware, estabilidad frente a mutaciones, tratamiento de retorno write y discrepancia de ganancia mediante hardware/documentación; no declarar vulnerabilidad o fallo reproducido.

## L060-K — R-Car: preparación de parámetros y ConfigDMA

**Clasificación:** nuevo consumidor de META_OUTPUT y respuesta a error.

R-Car registra DR1P, formato fijo con tamaño por helper, ENUM de índice cero y S_FMT ocupado -EBUSY. Reserva un búfer auxiliar VSP para traducir parámetros durante prepare a operaciones de configuración, y lo libera en cleanup. El callback de construcción comprueba capacidad y devuelve -ENOMEM; el llamante propaga error de rppx1_params antes de completar la cabecera. La fase posterior de trabajo comprueba cantidad con otro criterio, separa contabilización de cabecera y selecciona ruta ConfigDMA o MMIO de acuerdo con su código. Debe revisarse coherencia de límites, propagación del callback (L060-J) y ausencia de efectos prematuros. No se certifican la aritmética de todos los casos ni la transmisión efectiva.

**Evidencia:** [core-io.c · 7.3.10 · L469-L550](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/platform/renesas/rcar-isp/core-io.c#L469-L550) · [core-io.c · 7.3.10 · L561-L621](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/platform/renesas/rcar-isp/core-io.c#L561-L621) · [core.c · 7.3.10 · L273-L302](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/platform/renesas/rcar-isp/core.c#L273-L302) · [risp-core.h · 7.3.10 · L27-L36](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/platform/renesas/rcar-isp/risp-core.h#L27-L36).

**Verificación pendiente:** Contrastar capacidades y tamaño del auxiliar, unidad de pares, reserva de cabecera, tratamiento completo de retorno, fallos y sincronización; validar con VSP-X y sin inferir defecto reproducido.

## L060-L — RPPX1: estadísticas por bloque y devolución del frame

**Clasificación:** nuevo contrato extensible META_CAPTURE.

La UAPI enumera seis tipos de estadística y tamaños para máximos; el ensamblador observado solo inicializa HIST_POST, EXM_PRE1 y WBMEAS_POST en función de las señales de interrupción, versión V1. Los helpers devuelven error de bloque, el llenador de retorno void sale temprano y la ruta IRQ de R-Car sigue devolviendo DONE; el código no propaga un estado individual de llenado en esa llamada. El nodo DR1S prepara payload de capacidad fija, mientras data_size en el encabezado describe bloques efectivamente poblados. Han de distinguirse capacidad del contenedor, datos efectivos y evidencia de éxito.

**Evidencia:** [rppx1-config.h · 7.3.10 · L645-L730](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/media/dreamchip/rppx1-config.h#L645-L730) · [rpp_stats.c · 7.3.10 · L13-L66](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/platform/dreamchip/rppx1/rpp_stats.c#L13-L66) · [core-io.c · 7.3.10 · L133-L168](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/platform/renesas/rcar-isp/core-io.c#L133-L168) · [core-io.c · 7.3.10 · L627-L676](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/platform/renesas/rcar-isp/core-io.c#L627-L676) · [core.c · 7.3.10 · L680-L724](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/platform/renesas/rcar-isp/core.c#L680-L724).

**Verificación pendiente:** Comprobar retorno de fill_stats, payload efectivo, buffers parciales y errores, identidad de frame, reserved/flags y validación del lector; no anunciar entrega de seis bloques ni ausencia de errores en ejecución.

## L060-M — R-Car: cuatro colas, trabajo y admisión de formato

**Clasificación:** nuevo proveedor de nodos y ciclo de vida.

El consumidor registra nodos input, params, stats y output, enlaces media habilitados e inmutables, MMAP/DMABUF, capacidades streaming e IO_MC. En start se verifica coincidencia de dimensiones de entrada y salida, se devuelve -EPIPE ante diferencia; en stop se devuelven errores y se espera el retorno de los trabajos ya iniciados, con advertencia de posibles retornos fuera de orden. Para formar job exige búfer disponible en cada pad bajo lock; IRQ asigna secuencia y tiempo a los datos y completa buffers. Una entrega de params no acredita individualmente aplicación física. Quedan fuera el cotejo íntegro de formats, VSP e implementación csisp.

**Evidencia:** [core-io.c · 7.3.10 · L197-L240](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/platform/renesas/rcar-isp/core-io.c#L197-L240) · [core-io.c · 7.3.10 · L870-L1005](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/platform/renesas/rcar-isp/core-io.c#L870-L1005) · [core.c · 7.3.10 · L220-L260](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/platform/renesas/rcar-isp/core.c#L220-L260) · [core.c · 7.3.10 · L680-L724](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/platform/renesas/rcar-isp/core.c#L680-L724).

**Verificación pendiente:** Verificar ciclo de vida, open/close, selección de nodo, orden y competencia, errores y concurrencia en cuatro colas, formatos/capacidades y autoridad efectiva; resto de VSP/CSISP pendiente.

## L060-N — Discrepancias de ejemplos documentales

**Clasificación:** contraste textual focalizado, pendiente de confirmación humana.

La página Mali-C55 repite cuatro asignaciones al mismo miembro gain00, mientras la estructura y el handler distinguen los cuatro canales. La página RPPX1 usa un nombre de cabecera de estadísticas que no se define en v4l2-isp.h (el nombre público allí es v4l2_isp_block_header); además su fragmento de impresión no establece la variable hist en el fragmento mostrado. Son discrepancias entre ejemplo e implementación/declaración, no una prueba de error de hardware ni cambio del corpus original. Revisar también el comentario de tamaño mínimo L060-B. No reproducir los ejemplos como recetas de uso sin comprobación.

**Evidencia:** [metafmt-arm-mali-c55.rst · 7.3.10 · L42-L65](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/Documentation/userspace-api/media/v4l/metafmt-arm-mali-c55.rst#L42-L65) · [mali-c55-config.h · 7.3.10 · L512-L524](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/media/arm/mali-c55-config.h#L512-L524) · [mali-c55-params.c · 7.3.10 · L263-L283](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/platform/arm/mali-c55/mali-c55-params.c#L263-L283) · [metafmt-rppx1.rst · 7.3.10 · L72-L94](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/Documentation/userspace-api/media/v4l/metafmt-rppx1.rst#L72-L94) · [v4l2-isp.h · 7.3.10 · L76-L88](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/media/v4l2-isp.h#L76-L88) · [rppx1-config.h · 7.3.10 · L711-L714](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/media/dreamchip/rppx1-config.h#L711-L714).

**Verificación pendiente:** Revisión humana y textual, compilar ejemplos corregidos bajo ambas ABI y confirmar con mantenedores; no alterar upstream ni asumir que la documentación sea normativa frente al comportamiento.

## Fuentes auxiliares preservadas

Adquisición de objetos y contexto; no se atribuye análisis contractual exhaustivo a estas rutas.

- [rpp_module.c · 7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/platform/dreamchip/rppx1/rpp_module.c)
- [rppx1.h · 7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/platform/dreamchip/rppx1/rppx1.h)

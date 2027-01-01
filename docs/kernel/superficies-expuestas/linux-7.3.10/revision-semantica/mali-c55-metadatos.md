# ARM Mali-C55: metadatos de parámetros y estadísticas

> [Índice semántico](README.md) · [Inicio de maGNUx](../../../../../README.md) · [Manifiesto 060](lote-060.json) · [Cruce man-pages](man-pages-lote-060.md)

**01-01-2027 · Linux 6.18.66 → 7.3.10.** Contraste estático focalizado. Ausencias comprobadas mediante inventarios completos de directorios y ancestros; no cobertura de toda media ni pruebas en ejecución.

## L060-E — Admisión y topología de Mali-C55

**Clasificación:** incorporación de proveedor de plataforma.

En destino Kconfig VIDEO_MALI_C55 depende de las arquitecturas/configuración indicadas, VIDEO_DEV, OF y drivers de plataforma, selecciona V4L2_ISP y diversos elementos media/VB2. El match arm,mali-c55 y el probe requieren recursos de E/S, clocks, resets y comprobación hardware; se registran TPG, ISP, resizers, capturas, parámetros y estadísticas y sus enlaces, con unwind ante fallo. La condición de preparación considera colas conectadas por enlaces activos y presencia de DS; arrancar una cola por separado no garantiza que comience captura. Los permisos, namespaces y alcance de plataforma quedan por comprobar.

**Evidencia:** [Kconfig · 7.3.10 · L69-L75](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/platform/Kconfig#L69-L75) · [Makefile · 7.3.10 · L12-L18](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/platform/Makefile#L12-L18) · [Kconfig · 7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/platform/arm/Kconfig) · [Makefile · 7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/platform/arm/Makefile) · [Kconfig · 7.3.10 · L1-L18](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/platform/arm/mali-c55/Kconfig#L1-L18) · [Makefile · 7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/platform/arm/mali-c55/Makefile) · [mali-c55-core.c · 7.3.10 · L337-L375](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/platform/arm/mali-c55/mali-c55-core.c#L337-L375) · [mali-c55-core.c · 7.3.10 · L506-L523](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/platform/arm/mali-c55/mali-c55-core.c#L506-L523) · [mali-c55-core.c · 7.3.10 · L781-L897](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/platform/arm/mali-c55/mali-c55-core.c#L781-L897).

**Verificación pendiente:** Contrastar DT, clocks/resets, registro y retirada, rutas del grafo y autoridad efectiva, recursos y selección de variantes; otros nodos de captura/subdev quedan sin revisión exhaustiva.

## L060-F — Nodo de parámetros: formato, cola y copia de validación

**Clasificación:** incorporación del contrato META_OUTPUT.

El nodo mali-c55 3a params se registra como META_OUTPUT con streaming e IO_MC, MMAP/DMABUF y un mínimo de un búfer encolado. ENUM_FMT permite índice cero y código de bus ausente o METADATA_FIXED; G/S/TRY devuelven el formato fijo C55P y capacidad calculada. La cola usa un plano y memoria DMA contigua. buf_init reserva almacenamiento kernel privado; buf_prepare comprueba dirección virtual, tamaño por helper, copia el contenido al almacenamiento privado y valida por tabla; cleanup libera. La copia separa el dato validado del contenido que posteriormente puede modificar quien posea el búfer. La tabla define tamaños para 14 tipos, sin callbacks específicos visibles en sus entradas. No se acredita validación de todos los campos físicos.

**Evidencia:** [mali-c55-params.c · 7.3.10 · L533-L661](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/platform/arm/mali-c55/mali-c55-params.c#L533-L661) · [mali-c55-params.c · 7.3.10 · L664-L732](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/platform/arm/mali-c55/mali-c55-params.c#L664-L732) · [mali-c55-params.c · 7.3.10 · L994-L1071](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/platform/arm/mali-c55/mali-c55-params.c#L994-L1071) · [mali-c55-config.h · 7.3.10 · L229-L244](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/media/arm/mali-c55-config.h#L229-L244) · [v4l2-isp.h · 7.3.10 · L35-L53](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/media/v4l2-isp.h#L35-L53).

**Verificación pendiente:** Medir límites de payload/copia, propiedad DMA-BUF, compat, casos DISABLE y campos por tipo, accesos no autorizados y vida de memoria; validar con hardware sin extrapolar a V4L2 genérico.

## L060-G — Parámetros, aplicación diferida y transiciones

**Clasificación:** incorporación de materialización focalizada.

Los 14 tipos se despachan por tabla; ejemplos: desactivar ganancia digital/AWB lleva a ganancia unitaria, sensor offset desactiva o modifica registros y CCM habilita tras cargar valores. Los handlers de la muestra no retornan estado de aplicación. El inicio obtiene PM runtime y pipeline, devuelve búferes QUEUED al fallar, y la parada devuelve ERROR y libera PM. Cuando comienza un frame, ISR selecciona el siguiente espacio ping/pong, consume un búfer de parámetros, extrae estadísticas del otro espacio y conmuta configuración. El retorno DONE identifica que el búfer de parámetros se procesó en el driver; no acredita el efecto óptico ni que el usuario haya observado el cuadro correspondiente. Se conserva TODO para hardware sin espacio pong.

**Evidencia:** [mali-c55-params.c · 7.3.10 · L76-L115](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/platform/arm/mali-c55/mali-c55-params.c#L76-L115) · [mali-c55-params.c · 7.3.10 · L223-L284](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/platform/arm/mali-c55/mali-c55-params.c#L223-L284) · [mali-c55-params.c · 7.3.10 · L423-L467](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/platform/arm/mali-c55/mali-c55-params.c#L423-L467) · [mali-c55-params.c · 7.3.10 · L734-L864](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/platform/arm/mali-c55/mali-c55-params.c#L734-L864) · [mali-c55-core.c · 7.3.10 · L559-L618](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/platform/arm/mali-c55/mali-c55-core.c#L559-L618).

**Verificación pendiente:** Pruebas de transición y error de STREAMON/OFF, PM, orden, flags, secuencia de frame, variantes y registro de reacción física; distinguir aceptación y materialización efectiva.

## L060-H — Estadísticas Mali-C55: objeto fijo y devolución

**Clasificación:** incorporación del contrato META_CAPTURE.

C55S es una sola estructura packed de estadísticas 3A, no el búfer extensible de L060-C: histogramas, arrays por zona y regiones reservadas cuyo contenido puede no ser cero y que no se deben interpretar. El nodo stats usa META_CAPTURE, MMAP/DMABUF, un plano y tamaño fijo; al encolar fija payload a sizeof de la estructura. En ISR se retira un búfer de cola, se asignan secuencia y timestamp, se copian las dos partes de memoria de medición; si falta dirección virtual, ERROR, si no DONE. El código anuncia timestamp monotonic pero llama a ktime_get_boottime_ns; se registra la diferencia nominal para comprobar la semántica frente a suspensiones.

**Evidencia:** [mali-c55-config.h · 7.3.10 · L169-L198](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/media/arm/mali-c55-config.h#L169-L198) · [metafmt-arm-mali-c55.rst · 7.3.10 · L10-L25](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/Documentation/userspace-api/media/v4l/metafmt-arm-mali-c55.rst#L10-L25) · [mali-c55-stats.c · 7.3.10 · L33-L127](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/platform/arm/mali-c55/mali-c55-stats.c#L33-L127) · [mali-c55-stats.c · 7.3.10 · L142-L252](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/platform/arm/mali-c55/mali-c55-stats.c#L142-L252) · [mali-c55-stats.c · 7.3.10 · L267-L320](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/platform/arm/mali-c55/mali-c55-stats.c#L267-L320).

**Verificación pendiente:** Confirmar tamaño/layout, zonas reservadas, metering/sincronización, timestamp frente a suspend, ausencia de datos irrelevantes y propiedad del búfer. No afirmar reproducción de discordancia temporal o fuga de datos.

## Fuentes auxiliares preservadas

Adquisición de objetos y contexto; no se atribuye análisis contractual exhaustivo a estas rutas.

- [mali-c55-capture.c · 7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/platform/arm/mali-c55/mali-c55-capture.c)
- [mali-c55-common.h · 7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/platform/arm/mali-c55/mali-c55-common.h)
- [mali-c55-isp.c · 7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/platform/arm/mali-c55/mali-c55-isp.c)
- [mali-c55-resizer.c · 7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/platform/arm/mali-c55/mali-c55-resizer.c)
- [mali-c55-tpg.c · 7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/platform/arm/mali-c55/mali-c55-tpg.c)

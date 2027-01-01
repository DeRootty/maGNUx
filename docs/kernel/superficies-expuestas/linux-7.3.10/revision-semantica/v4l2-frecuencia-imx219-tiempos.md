# V4L2: frecuencia de enlace, IMX219 y temporización

> [Índice semántico](README.md) · [Inicio de maGNUx](../../../../../README.md) · [Manifiesto 067](lote-067.json) · [Cruce man-pages](man-pages-lote-067.md)

**01-01-2027 · Linux 6.18.66 → 7.3.10.** Contraste estático focalizado. No acredita ejecución del kernel, render Sphinx, revisión textual integral ni reacción de firmware/hardware. No repite trabajo acreditado 060–066.

## L067-G — Frecuencia del enlace y pixel rate

**Clasificación:** aclaración semántica documental, helpers conservados.

La definición explicita frecuencia de enlace como inversa de dos intervalos unitarios de CSI-2 y distingue frecuencia de operación, símbolo y muestreo. Cuerpos de v4l2_get_link_freq y v4l2_get_link_freq_ctrl idénticos: prioriza frecuencia no nula devuelta por get_mbus_config, propaga error distinto de ENOIOCTLCMD, usa control de menú o estimación pixel_rate × mul/div. No es medición física. IMX219 conserva menú read-only: 456 MHz dos lanes y 364 MHz cuatro lanes; no identificar pixel rate con la frecuencia del enlace ni afirmar que todos los dispositivos compartan esos valores.

**Evidencia:** [ext-ctrls-image-process.rst · 6.18.66 · L20-L33](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/Documentation/userspace-api/media/v4l/ext-ctrls-image-process.rst#L20-L33) · [ext-ctrls-image-process.rst · 7.3.10 · L20-L35](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/Documentation/userspace-api/media/v4l/ext-ctrls-image-process.rst#L20-L35) · [v4l2-common.c · 6.18.66 · L519-L576](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/media/v4l2-core/v4l2-common.c#L519-L576) · [v4l2-common.c · 7.3.10 · L579-L635](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/v4l2-core/v4l2-common.c#L579-L635) · [imx219.c · 6.18.66 · L137-L152](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/media/i2c/imx219.c#L137-L152) · [imx219.c · 7.3.10 · L141-L153](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/i2c/imx219.c#L141-L153) · [imx219.c · 6.18.66 · L575-L582](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/media/i2c/imx219.c#L575-L582) · [imx219.c · 7.3.10 · L580-L587](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/i2c/imx219.c#L580-L587).

**Verificación pendiente:** Medir señal y contrastar especificación eléctrica, lanes, D-PHY/C-PHY, cálculos, errores, selección y control en cada proveedor.

## L067-H — Patrones de prueba IMX219

**Clasificación:** ampliación efectiva de menú de proveedor.

Cinco a diez patrones: índices 0–4 conservados, cinco opciones añadidas a las tablas de nombres y valores del sensor. V4L2_CID_TEST_PATTERN preexistente, no ID nuevo; valores de registro y elección del menú son específicos de IMX219.

**Evidencia:** [imx219.c · 6.18.66 · L224-L254](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/media/i2c/imx219.c#L224-L254) · [imx219.c · 7.3.10 · L229-L265](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/i2c/imx219.c#L229-L265) · [v4l2-controls.h · 6.18.66 · L1246-L1248](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/v4l2-controls.h#L1246-L1248) · [v4l2-controls.h · 7.3.10 · L1246-L1248](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/v4l2-controls.h#L1246-L1248) · [imx219.c · 6.18.66 · L623-L625](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/media/i2c/imx219.c#L623-L625) · [imx219.c · 7.3.10 · L627-L630](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/i2c/imx219.c#L627-L630).

**Verificación pendiente:** Enumerar/seleccionar cada patrón, comprobar imagen, validación de índices y correspondencia con registros sin presumir disponibilidad en otro sensor.

## L067-I — Binning y geometría

**Clasificación:** cambio focal de selección de binning.

El nuevo helper elige binning analógico en ambos ejes si ambos factores valen dos; si no, ninguno, en lugar de la elección anterior analógica/digital independiente. set_pad conserva elección de modo cercano con CFA/RAW y recorte simétrico; no se afirma que la combinación asimétrica anterior fuera alcanzable. Valores de área activa conservados bajo nombres nuevos.

**Evidencia:** [imx219.c · 6.18.66 · L405-L440](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/media/i2c/imx219.c#L405-L440) · [imx219.c · 7.3.10 · L420-L446](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/i2c/imx219.c#L420-L446) · [imx219.c · 7.3.10 · L503-L505](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/i2c/imx219.c#L503-L505) · [imx219.c · 6.18.66 · L858-L957](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/media/i2c/imx219.c#L858-L957) · [imx219.c · 7.3.10 · L850-L955](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/i2c/imx219.c#L850-L955) · [imx219.c · 7.3.10 · L977-L989](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/i2c/imx219.c#L977-L989).

**Verificación pendiente:** Contrastar selección TRY/ACTIVE, recorte, modos, bpp, imagen y hardware; acreditar dominio de caminos antes de atribuir cambio observable global.

## L067-J — HBLANK e intervalo de línea en ACTIVE

**Clasificación:** modificación efectiva de valor elegido.

Al cambiar formato activo, destino vuelve a mínimo de HBLANK, longitud mínima de línea menos ancho del modo; antes conservaba la longitud anterior (ancho más HBLANK) dentro del rango de la nueva configuración. Los límites de longitud se conservan; no deducir frecuencia de cuadro efectiva sin considerar otros controles y hardware.

**Evidencia:** [imx219.c · 6.18.66 · L858-L957](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/media/i2c/imx219.c#L858-L957) · [imx219.c · 7.3.10 · L850-L955](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/i2c/imx219.c#L850-L955).

**Verificación pendiente:** Ensayar cambios de modo, HBLANK distinto del mínimo, VBLANK/pixel rate, control de exposición, TRY sin mutación y sensor físico.

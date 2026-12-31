# GPIO: descriptores, reservas de firmware y proxies

**Lote 050 — Linux 6.18.66 → 7.3.10.** Cotejo estático de extremos fijados; [manifiesto](lote-050.json) · [índice](README.md) · [cruce man-pages](man-pages-lote-050.md).

El contrato observable depende del proveedor, del estado y del perfil. Lo documentado aquí no es un resultado experimental ni adjudica competencias maGNUx. Las consultas de un solo extremo se contrastan con integración y documentación; no se infiere ausencia por error de consulta.

## L050-N — Preparación y publicación del descriptor de archivo

**Clasificación:** cambio-interno-de-restitucion.

Las tres creaciones v1 handle/event y v2 line request usan __free para recursos y FD_PREPARE, trasladan propiedad al archivo mediante retain_and_null_ptr, copian fd al usuario y publican solo tras copy_to_user correcto. El helper FD_PREPARE/cleanup de file.h (blob idéntico y ya citado en 013/016/018/033) reserva fd, libera fd/file si no publicados y fd_publish instala. No es nuevo mérito de VFS ni cambio del número ioctl. Adquisición de varias líneas puede completar primeras antes de fallar; restitución debe comprobarse, no certificar atomicidad física.

**Evidencia:**
- `drivers/gpio/gpiolib-cdev.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/gpio/gpiolib-cdev.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/gpio/gpiolib-cdev.c).
- `include/linux/file.h`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/file.h) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/file.h).
- `include/uapi/linux/gpio.h`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/gpio.h) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/gpio.h).

**Verificación pendiente:** Agotar fd, ENOMEM, offset inválido posterior, conflicto de línea, copyout fallido, close/dup, liberar notificador e IRQ, comprobar cambios físicos transitorios.

## L050-O — Reservas hog por firmware y resolución de nombres

**Clasificación:** cambio-de-admision.

Se retiran machine_hogs/gpiod_add_hogs y scan OF anterior; gpiochip_add_hog procesa nodos hijos gpio-hog por fwnode: número de celdas, divisibilidad, input/output-low/output-high, flags OF traducidos o active-low no OF, label y error por línea. Notificador OF dinámico usa el nuevo flujo. Se elimina of_get_named_gpio y soporte legacy of_mm_gpiochip (API interna, no syscall); lookup por fwnode contempla secondary y busca en todas las tablas de consumidor en lugar de primera, retorna primer resultado o error, cuenta entradas coincidentes. No equiparar reserva firmware con permiso de usuario. Otros deltas Kconfig/proveedores no concluidos.

**Evidencia:**
- `drivers/gpio/gpiolib.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/gpio/gpiolib.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/gpio/gpiolib.c).
- `drivers/gpio/gpiolib-of.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/gpio/gpiolib-of.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/gpio/gpiolib-of.c).
- `drivers/gpio/gpiolib.h`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/gpio/gpiolib.h) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/gpio/gpiolib.h).
- `drivers/gpio/Kconfig`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/gpio/Kconfig) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/gpio/Kconfig).
- `drivers/gpio/Makefile`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/gpio/Makefile) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/gpio/Makefile).

**Verificación pendiente:** Perfiles OF/no OF, hog dinámico/múltiple/fallido, OF_POPULATED, secuencia de restitución, colisión de lookup y secondary, módulos migrados y autoridad.

## L050-P — GPIO compartido: admisión por proxy y restitución de alta

**Clasificación:** incorporacion-y-incertidumbre.

GPIO_SHARED depende de HAVE_SHARED_GPIOS o COMPILE_TEST; GPIO_SHARED_PROXY es opción de proveedor. Scanner de firmware implementado para OF, limita bindings a dos celdas y nombres convencionales, ignora hogs; descarta referencias exclusivas y contempla reset-gpio. Marca la línea física compartida y la solicita internamente antes de registrar chip, genera auxiliares por consumidor y redirige lookup a proxy de un GPIO; no todos los chips/perfiles lo usan. gpiod_is_shared identifica proxy, no uso concurrente demostrado. Hipótesis de restitución: si falla alta posterior de auxiliar, gpiochip_setup_shared libera desc actual y retorna; caller salta err_remove_irqchip sin pasar err_teardown_shared. Consultar si auxiliares/entradas de altas anteriores quedan y comprobar ciclo completo; no defecto confirmado.

**Evidencia:**
- `drivers/gpio/gpiolib.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/gpio/gpiolib.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/gpio/gpiolib.c).
- `drivers/gpio/gpiolib-shared.c`: [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/gpio/gpiolib-shared.c).
- `drivers/gpio/gpiolib-shared.h`: [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/gpio/gpiolib-shared.h).
- `drivers/gpio/gpio-shared-proxy.c`: [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/gpio/gpio-shared-proxy.c).
- `drivers/gpio/gpiolib.h`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/gpio/gpiolib.h) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/gpio/gpiolib.h).
- `drivers/gpio/Kconfig`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/gpio/Kconfig) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/gpio/Kconfig).
- `drivers/gpio/Makefile`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/gpio/Makefile) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/gpio/Makefile).

**Verificación pendiente:** DT con referencias compartidas/single, reset, terceros, perfil/driver presente o ausente, permisos de char, fallos escalonados de auxiliares y reprobe, no tratar firmware como autoridad maGNUx.

## L050-Q — Arbitraje de dirección, voto y efecto material

**Clasificación:** incorporacion-de-politica-de-proveedor.

Proxy duerme y serializa por mutex; separa usecnt de cfgcnt y votecnt. Primer configurador fija dirección y valor por defecto; no permite inversión de dirección si otro ya configuró (-EPERM). El primer voto por valor no default modifica línea, último voto retirado la devuelve; contadores cambian tras éxito, salvo free donde fallo al retornar a default se anota y se descuenta voto porque consumidor desaparece. get lee línea compartida, no voto individual. set_config acepta valores distintos aunque advierte posible conflicto; no garantía de independencia ni congruencia física al declarar voto cero. Un fd/proxy no es una línea físicamente separada.

**Evidencia:**
- `drivers/gpio/gpiolib-shared.c`: [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/gpio/gpiolib-shared.c).
- `drivers/gpio/gpiolib-shared.h`: [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/gpio/gpiolib-shared.h).
- `drivers/gpio/gpio-shared-proxy.c`: [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/gpio/gpio-shared-proxy.c).
- `drivers/gpio/gpiolib.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/gpio/gpiolib.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/gpio/gpiolib.c).

**Verificación pendiente:** Dos o más consumidores, GPIOD_ASIS, default opuesto, conflictos de configuración/dirección, error de set/release, lectura física independiente; contrastar acceso externo y semánticas de IRQ.

## L050-R — Multiplexor GPIO de solo lectura y perfiles

**Clasificación:** incorporacion-proveedor.

GPIO_LINE_MUX depende de OF y selecciona MULTIPLEXER. Cada offset virtual selecciona estado de mux, lee GPIO real raw tras demora de selección y deselecciona; declara dirección input y solo get/get_direction, can_sleep. No son varias líneas físicas simultáneas; retorno de lectura representa el canal seleccionado, no muestreo simultáneo de todos; deselección no sustituye evidencia física de restitución. No analizar todos los nuevos proveedores listados en Kconfig ni afirmar plena cobertura GPIO.

**Evidencia:**
- `drivers/gpio/gpio-line-mux.c`: [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/gpio/gpio-line-mux.c).
- `drivers/gpio/Kconfig`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/gpio/Kconfig) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/gpio/Kconfig).
- `drivers/gpio/Makefile`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/gpio/Makefile) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/gpio/Makefile).

**Verificación pendiente:** Configurar mux y offsets, fallos select/read/deselect, concurrencia y tiempos, intento de salida, dirección/permiso, prueba de hardware.

## L050-S — Comedi: cribado de integración y denominación

**Clasificación:** contexto-documental-focalizado.

Los dos prompts/help se precisan con el fabricante ACCES, símbolos y enlaces consultados conservan configuración; Makefile general y cabecera UAPI idénticos. Esta evidencia no acredita revisión semántica de Comedi ni ausencia de cambios en drivers o implementaciones. Se conserva como cribado de prioridad: no extender artificialmente este lote por coincidencia de categoría.

**Evidencia:**
- `drivers/comedi/Kconfig`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/comedi/Kconfig) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/comedi/Kconfig).
- `drivers/comedi/Makefile`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/comedi/Makefile) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/comedi/Makefile).
- `include/uapi/linux/comedi.h`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/comedi.h) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/comedi.h).

**Verificación pendiente:** Consultar deltas de proveedores/código Comedi si se acredita mérito restante.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->

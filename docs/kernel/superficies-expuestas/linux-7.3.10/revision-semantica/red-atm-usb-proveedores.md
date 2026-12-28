# USB/ATM: CXACRU, SpeedTouch, UEagle y XUSBATM

> [Índice semántico](README.md) · [Manifiesto lote 037](lote-037.json) · [Cruce man-pages](man-pages-lote-037.md)

**Corte:** Linux 6.18.66 → 7.3.10. Deltas específicos de los cuatro proveedores USB; no pruebas de hardware/firmware. Cotejo estático focalizado; sin ejecución, certificación de compat ni validación de hardware.

## L037-E — CXACRU: cancelación al desasociar

**Estado:** cambio-de-sincronizacion-confirmado-estaticamente.

Base cxacru_unbind marca SHUTDOWN bajo poll_state_serialize y omite cancel_delayed_work_sync si estado previo STOPPED. Destino elimina is_polling y cancela sin condición después de soltar mutex, antes de matar/liberar URB, buffers y estado. Se amplía la obligación local de sincronización de trabajo pendiente incluso cuando el estado lógico era STOPPED. Reserva de instancia pasa a kzalloc_obj. No afirmar carrera explotable ni garantía global de seguridad; pendiente secuencia poll/stop/unbind, reentrancia, referencias, bloqueo, USB y prueba con desconexión.

Fuentes: `drivers/usb/atm/cxacru.c`, `drivers/usb/atm/usbatm.c`, `drivers/usb/atm/usbatm.h`, `include/linux/slab.h`.

## L037-F — CXACRU: controles sysfs y autoridad de operaciones

**Estado:** equivalencia-estatica-localizada.

Atributos de estadísticas ro muestran tasas, estados, errores y MAC; callbacks devuelven ENODEV sin instancia. adsl_state_store y adsl_config_store exigen CAP_NET_ADMIN (EACCES), además del acceso al fichero. State acepta stop/start/restart/poll, rechazo EINVAL, mutex y retardo/reinicio de línea; config analiza índice/valor, restringe índice y entrega por lotes CMD_MAX_CONFIG; error de parseo o hardware posterior no implica reversión de lotes anteriores. cxacru.rst y conversor cxacru-cf.py idénticos (script no ejecutado), documentación remite a firmware. No declarar identidad de estado observado tras cambio de cancelación E. Pendiente autoridad efectiva, gramática, efectos parciales, firmware y ejecución.

Fuentes: `drivers/usb/atm/cxacru.c`, `Documentation/networking/device_drivers/atm/cxacru.rst`, `Documentation/networking/device_drivers/atm/cxacru-cf.py`.

## L037-G — SpeedTouch: parámetros, firmware y selección de transporte

**Estado:** equivalencia-localizada-con-adaptacion-interna.

Cambios del archivo: inclusión linux/hex.h y kzalloc_obj del mismo estado, ENOMEM conservado. Parámetros de módulo altsetting, dl_512_first, enable_isoc, sw_buffering, BMaxDSL, ModemMode y ModemOption conservados. Proveedor busca firmware por fases con rutas de fallback, libera ambos objetos, selecciona alternate setting/isoc vs bulk y cae a default si falla la petición. Se conserva dependencia FW_LOADER; identidad de código no demuestra disponibilidad de firmware ni éxito del modem. Pendiente autorización de parámetros, firmware externo, transporte, fallos y hardware.

Fuentes: `drivers/usb/atm/speedtch.c`, `drivers/usb/atm/Kconfig`, `drivers/usb/atm/usbatm.h`, `include/linux/slab.h`, `include/linux/usb.h`.

## L037-H — UEagle ATM: límite del índice sync_wait

**Estado:** cambio-de-validacion-confirmado-estaticamente.

NB_MODEM=4 y sync_wait es un array de ese tamaño. En base uea_bind consultaba sync_wait[modem_index] antes de asignar sc->modem_index con fallback a 0; el índice global se incrementa mientras es menor que NB_MODEM y puede alcanzar el límite. Destino comprueba modem_index < NB_MODEM antes de leer sync_wait; fuera del límite selecciona UDSL_SKIP_HEAVY_INIT. El fallback posterior de índice a 0 sigue existiendo, no se toma sync_wait[0] en la nueva decisión fuera de límite. Diferencia local de acceso y decisión de esperar sincronización, no diagnóstico de vulnerabilidad ni prueba de conexión simultánea. Pendiente orden de probes, concurrencia, perfiles, hardware y ensayos.

Fuentes: `drivers/usb/atm/ueagle-atm.c`, `drivers/usb/atm/usbatm.c`, `drivers/usb/atm/usbatm.h`.

## L037-I — UEagle ATM: nombre CMV y control de reinicio

**Estado:** adaptacion-de-representacion-confirmada-estaticamente.

cmvs_file_name protegida por kernel_param_lock selecciona nombre de CMV por chip/tipo línea o parámetro cmv_file; base concatenaba FW_DIR, file y opcional .v2 mediante strcpy/strlcat, destino snprintf con límite UEA_FW_NAME_MAX y mismo prefijo/sufijo condicional. Retorno de snprintf no utilizado, por lo que la truncación de nombre largo no genera error explícito aquí; request_firmware posterior puede fallar. Inclusión hex.h y kzalloc_obj de instancia. stat_status RW conserva store que marca reset bajo mutex si hay sc y retorna count, sin prueba de ejecución inmediata; no atribuir autoridad solo por modo ni confundir firmware con contrato ABI. Pendiente nombres límite, parámetro, firmware, permisos y reinicio.

Fuentes: `drivers/usb/atm/ueagle-atm.c`, `drivers/usb/atm/usbatm.h`, `include/linux/slab.h`.

## L037-J — XUSBATM: proveedor parametrizado por usuario

**Estado:** equivalencia-estatica-de-archivo-y-frontera.

xusbatm.c y usbatm.h idénticos. Parámetros array 0444 con hasta ocho entradas, validación de cardinalidad de vendor/product/rx_endpoint/tx_endpoint, normalización de dirección USB, registro de ids generados sin dynamic_id. Bind busca interfaces/alternate settings y endpoints, solicita interfaces y delega a usbatm_usb_probe; configuración de modem/firmware puede depender de programa externo. Identidad de proveedor no garantiza las rutas del núcleo, dispositivos ni autoridad efectiva de carga. Pendiente pruebas de parámetros, endpoints ausentes, desconexión, perfil y HW.

Fuentes: `drivers/usb/atm/xusbatm.c`, `drivers/usb/atm/usbatm.h`, `drivers/usb/atm/usbatm.c`, `drivers/usb/atm/Kconfig`, `include/linux/usb.h`.

## Fuentes fijadas

| Ruta | Base | Destino |
|---|---|---|
| `Documentation/networking/device_drivers/atm/cxacru-cf.py` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23237a9f85123eb7a37eecc76776/Documentation/networking/device_drivers/atm/cxacru-cf.py) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773370ee0cc0/Documentation/networking/device_drivers/atm/cxacru-cf.py) |
| `Documentation/networking/device_drivers/atm/cxacru.rst` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23237a9f85123eb7a37eecc76776/Documentation/networking/device_drivers/atm/cxacru.rst) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773370ee0cc0/Documentation/networking/device_drivers/atm/cxacru.rst) |
| `drivers/usb/atm/Kconfig` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23237a9f85123eb7a37eecc76776/drivers/usb/atm/Kconfig) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773370ee0cc0/drivers/usb/atm/Kconfig) |
| `drivers/usb/atm/cxacru.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23237a9f85123eb7a37eecc76776/drivers/usb/atm/cxacru.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773370ee0cc0/drivers/usb/atm/cxacru.c) |
| `drivers/usb/atm/speedtch.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23237a9f85123eb7a37eecc76776/drivers/usb/atm/speedtch.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773370ee0cc0/drivers/usb/atm/speedtch.c) |
| `drivers/usb/atm/ueagle-atm.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23237a9f85123eb7a37eecc76776/drivers/usb/atm/ueagle-atm.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773370ee0cc0/drivers/usb/atm/ueagle-atm.c) |
| `drivers/usb/atm/usbatm.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23237a9f85123eb7a37eecc76776/drivers/usb/atm/usbatm.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773370ee0cc0/drivers/usb/atm/usbatm.c) |
| `drivers/usb/atm/usbatm.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23237a9f85123eb7a37eecc76776/drivers/usb/atm/usbatm.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773370ee0cc0/drivers/usb/atm/usbatm.h) |
| `drivers/usb/atm/xusbatm.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23237a9f85123eb7a37eecc76776/drivers/usb/atm/xusbatm.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773370ee0cc0/drivers/usb/atm/xusbatm.c) |
| `include/linux/slab.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23237a9f85123eb7a37eecc76776/include/linux/slab.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773370ee0cc0/include/linux/slab.h) |
| `include/linux/usb.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23237a9f85123eb7a37eecc76776/include/linux/usb.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773370ee0cc0/include/linux/usb.h) |

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->

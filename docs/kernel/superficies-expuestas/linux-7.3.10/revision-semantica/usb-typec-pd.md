# USB Type-C y Power Delivery: política y capacidad

> [Índice semántico](README.md) · [Inicio de maGNUx](../../../../../README.md) · [Manifiesto 076](lote-076.json) · [Cruce man-pages](man-pages-lote-076.md)

**02-01-2027 · Linux 6.18.66 → 7.3.10.** Contraste estático focalizado y microensayos C de cabeceras públicas y modelo de longitud; sin ejecutar kernel, netlink, ioctl, sysfs, firmware ni hardware.

## L076-A — Type-C: prioridad de modos alternativos

**Clasificación:** nuevo atributo RW condicionado.

priority es entero decimal u8 de 0 a 255, visible sólo en modo del puerto y si mode_control; no en todo partner/cable. El valor inferior da precedencia. Se comprueba cadena de colisiones hasta encontrar hueco antes de incrementar prioridades ajenas; si u8 desborda, restaura prioridad original y retorna EOVERFLOW. Registro de modo de puerto inserta con prioridad 0 y desregistra si falla. No se observa mutex específico alrededor de las dos pasadas de store; no acreditar atomicidad con altas/bajas/escrituras concurrentes. El valor no activa por sí mismo el modo ni acredita conectividad.

**Evidencia:** [sysfs-class-typec · 7.3.10 · L165-L174](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/Documentation/ABI/testing/sysfs-class-typec#L165-L174) · [class.c · 7.3.10 · L448-L556](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/usb/typec/class.c#L448-L556) · [class.c · 7.3.10 · L2647-L2679](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/usb/typec/class.c#L2647-L2679) · [class.c · 7.3.10 · L2867-L2873](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/usb/typec/class.c#L2867-L2873) · [typec_altmode.h · 7.3.10 · L23-L47](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/usb/typec_altmode.h#L23-L47) · [class.h · 7.3.10 · L49-L74](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/usb/typec/class.h#L49-L74).

**Verificación pendiente:** Validar concurrencia, colisiones y overflow con dispositivos simulados, visibilidad y permisos por proveedor; no alterar puerto físico.

## L076-B — Type-C: selección automática e instantánea de prioridades

**Clasificación:** nuevo consumidor de política, no garantía de modo activo.

El nuevo selector recopila modos partner con contraparte de puerto y callback activate, copia SVID/prioridad, ordena lista en start y usa delayed_work; no hay reordenación explícita de una lista ya creada en priority_store. Rechaza inicio si USB4 o ya existe selector; si lista vacía retorna ret (puede ser 0 sin crear selector). Distinguir prioridad por modo de selección por SVID: activación busca primer partner con SVID, no ID de modo, y callback de estado usa SVID. Trabajo sale de modo previo, intenta entrada, espera callback y timeout, limpia o avanza ante error; libera mutex durante callback para evitar inversión de locks. UCSI configura mode_selection según capacidad de override y ops; no acreditar todos los proveedores ni cambio inmediato de modo. La descripción de mode_selection no implica que el filtro focal lo use directamente.

**Evidencia:** [mode_selection.c · 7.3.10 · L63-L100](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/usb/typec/mode_selection.c#L63-L100) · [mode_selection.c · 7.3.10 · L130-L197](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/usb/typec/mode_selection.c#L130-L197) · [mode_selection.c · 7.3.10 · L199-L283](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/usb/typec/mode_selection.c#L199-L283) · [typec.h · 7.3.10 · L141-L172](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/usb/typec.h#L141-L172) · [typec_altmode.h · 7.3.10 · L23-L47](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/usb/typec_altmode.h#L23-L47) · [class.h · 7.3.10 · L30-L47](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/usb/typec/class.h#L30-L47) · [bus.c · 7.3.10 · L117-L149](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/usb/typec/bus.c#L117-L149) · [bus.c · 7.3.10 · L237-L245](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/usb/typec/bus.c#L237-L245) · [ucsi.c · 7.3.10 · L790-L805](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/usb/typec/ucsi/ucsi.c#L790-L805) · [ucsi.c · 7.3.10 · L1890-L1903](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/usb/typec/ucsi/ucsi.c#L1890-L1903).

**Verificación pendiente:** Contrastar selección por SVID vs modo, callbacks y lista vacía, prioridades modificadas durante selección, timeout/lifetime y todos los drivers; sin negociar.

## L076-C — USB Power Delivery: PDO SPR AVS

**Clasificación:** nuevos atributos de capacidad, no medida.

Se añade tipo de APDO spr_adjustable_voltage_supply. En source y sink se publican dos máximos de corriente por tramo de tensión: extracción de bits de PDO multiplicados por 10 mA, texto con sufijo mA. peak_current se publica sólo en source y devuelve código bruto (dos bits), no amperios. Registro crea objeto por posición; APDO que no sea PPS o SPR_AVS se omite con aviso y retorno 0. No confundir PDO anunciado con contrato activo ni capacidad con potencia suministrada; continuidad contextual del lote 075.

**Evidencia:** [sysfs-class-usb_power_delivery · 7.3.10 · L258-L284](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/Documentation/ABI/testing/sysfs-class-usb_power_delivery#L258-L284) · [pd.c · 7.3.10 · L365-L438](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/usb/typec/pd.c#L365-L438) · [pd.c · 7.3.10 · L448-L527](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/usb/typec/pd.c#L448-L527) · [pd.h · 7.3.10 · L412-L425](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/usb/pd.h#L412-L425) · [pd.h · 7.3.10 · L526-L539](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/usb/pd.h#L526-L539).

**Verificación pendiente:** Contrastar revisión PD por proveedor, codificación pico, actualizaciones de PDO y errores, EPR no acreditado; no operar carga.

## L076-D — USB bus: corrección editorial y obsolescencia

**Clasificación:** cambio documental, no recuperación de ABI.

En BESL se elimina paréntesis sobrante de referencia normativa; power/level pierde la promesa histórica de retirada después de 2010, sigue deprecated y recomienda power/control. El proveedor sysfs.c es idéntico por blob; BESL valida rango 0–15 y guarda l1_params, power/level mantiene aviso y on/auto con control de autosuspend. No deducir retirada ni adopción universal de atributo, ni que valor configurado equivalga a latencia física.

**Evidencia:** [sysfs-bus-usb · 6.18.66 · L288-L301](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/Documentation/ABI/testing/sysfs-bus-usb#L288-L301) · [sysfs-bus-usb · 7.3.10 · L288-L301](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/Documentation/ABI/testing/sysfs-bus-usb#L288-L301) · [sysfs-bus-usb · 6.18.66 · L1-L31](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/Documentation/ABI/obsolete/sysfs-bus-usb#L1-L31) · [sysfs-bus-usb · 7.3.10 · L1-L31](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/Documentation/ABI/obsolete/sysfs-bus-usb#L1-L31) · [sysfs.c · 7.3.10 · L425-L480](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/usb/core/sysfs.c#L425-L480) · [sysfs.c · 7.3.10 · L551-L572](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/usb/core/sysfs.c#L551-L572) · [usb.c · 7.3.10 · L667-L677](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/usb/core/usb.c#L667-L677) · [common.c · 7.3.10 · L85-L105](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/usb/common/common.c#L85-L105).

**Verificación pendiente:** Verificar visibilidad por configuración, control runtime PM, parámetros y documentación normativa; no modificar dispositivos.

# GPIB: transferencias, espera y observabilidad

**Lote 049 — Linux 6.18.66 → 7.3.10.** Cotejo estático de extremos fijados; [manifiesto](lote-049.json) · [índice](README.md) · [cruce man-pages](man-pages-lote-049.md).

El cambio de ruta de una implementación no acredita un nuevo contrato. Los contextos conservados no se contabilizan como deltas. Ensayo, clasificación de competencias y revisión humana pendientes.

## L049-G — Longitud solicitada y material comunicado

**Clasificación:** contexto-conservado.

IBRD/IBWRT/IBCMD transportan petición, progreso y puntero codificado. Se verifica progreso frente a solicitud y access_ok en la ruta correspondiente; se actualiza longitud en estructura, diferente del retorno ioctl. En lectura se suprime el error final si se agotó longitud o se marcó fin; escritura lo suprime si se agotó longitud; comando tiene rama do/while incluso de longitud cero y condición cmd.end para io_in_progress. No equiparar aceptación, transferencia efectiva ni respuesta de instrumento.

**Evidencia:**
- `drivers/staging/gpib/common/gpib_os.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/staging/gpib/common/gpib_os.c).
- `drivers/gpib/common/gpib_os.c`: [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/gpib/common/gpib_os.c).
- `drivers/staging/gpib/uapi/gpib.h`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/staging/gpib/uapi/gpib.h).
- `drivers/staging/gpib/uapi/gpib_ioctl.h`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/staging/gpib/uapi/gpib_ioctl.h).
- `include/uapi/linux/gpib.h`: [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/gpib.h).
- `include/uapi/linux/gpib_ioctl.h`: [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/gpib_ioctl.h).
- `drivers/staging/gpib/common/iblib.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/staging/gpib/common/iblib.c).
- `drivers/gpib/common/iblib.c`: [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/gpib/common/iblib.c).

**Verificación pendiente:** Probar cero, parcial, fin anticipado, timeout, fallo de usuario, overflow/compat y progreso frente a medición independiente de bus.

## L049-H — Espera, estado y cola de eventos

**Clasificación:** contexto-conservado.

IBWAIT opera con máscaras de espera/limpieza/establecimiento y descriptor; IBEVENT consulta cola con estado de descarte (-EPIPE) y vacío EVENT_NONE. Una copia al usuario puede fallar después de extraer un evento. No identificar bit CMPL con efecto físico ni ausencia de evento con ausencia de incidencia. Se documenta el contexto conservado, no una nueva operación.

**Evidencia:**
- `drivers/staging/gpib/common/gpib_os.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/staging/gpib/common/gpib_os.c).
- `drivers/gpib/common/gpib_os.c`: [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/gpib/common/gpib_os.c).
- `drivers/staging/gpib/common/iblib.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/staging/gpib/common/iblib.c).
- `drivers/gpib/common/iblib.c`: [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/gpib/common/iblib.c).

**Verificación pendiente:** Carreras evento/lectura/espera, interrupción, timeout, cola saturada, copyout fallido y confirmación física.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->

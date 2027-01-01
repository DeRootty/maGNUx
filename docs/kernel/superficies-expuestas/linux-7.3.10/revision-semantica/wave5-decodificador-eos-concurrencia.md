# Wave5: estados, EOS, drenaje y concurrencia

> [Índice semántico](README.md) · [Inicio de maGNUx](../../../../../README.md) · [Manifiesto 063](lote-063.json) · [Cruce man-pages](man-pages-lote-063.md)

**01-01-2027 · Linux 6.18.66 → 7.3.10.** Contraste estático focalizado. No acredita ejecución, revisión textual integral ni reacción de firmware/hardware. No repite 060–062.

## L063-E — Transición de estado y bloqueo de instancia

**Clasificación:** modificación de serialización de cambios de estado.

switch_state valida transiciones OPEN, INIT_SEQ, PIC_RUN y STOP; la función nueva set_instance_state envuelve ese cambio con state_spinlock e IRQ save/restore. Se usa en error de start_decode, inicialización, preparación de framebuffer y aborto. En finish_decode ya hay región protegida que cambia estado y maneja resolución/EOS y LAST. El bloqueo no cubre automáticamente todos los campos retry, empty_queue y contadores ni demuestra ausencia de carreras.

**Evidencia:** [wave5-vpu-dec.c · 7.3.10 · L109-L150](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/platform/chips-media/wave5/wave5-vpu-dec.c#L109-L150) · [wave5-vpu-dec.c · 7.3.10 · L231-L249](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/platform/chips-media/wave5/wave5-vpu-dec.c#L231-L249) · [wave5-vpu-dec.c · 7.3.10 · L445-L465](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/platform/chips-media/wave5/wave5-vpu-dec.c#L445-L465) · [wave5-vpu-dec.c · 7.3.10 · L1697-L1755](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/platform/chips-media/wave5/wave5-vpu-dec.c#L1697-L1755) · [wave5-vpu-dec.c · 7.3.10 · L1804-L1812](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/platform/chips-media/wave5/wave5-vpu-dec.c#L1804-L1812).

**Verificación pendiente:** Inventariar lectores/escritores de estado y flags, órdenes de bloqueos, IRQ concurrente con ioctl y retornos de transición, ensayar lockdep; no atribuir garantía global.

## L063-F — Fin de secuencia y señales a user space

**Clasificación:** modificación de seguimiento de señal EOS.

El drenaje definido por V4L2 usa DEC_CMD_STOP con ambas colas activas y termina con LAST en CAPTURE más devolución de OUTPUT, no con EOS exclusivamente: el evento EOS es compatibilidad histórica. En el proveedor, send_eos_event bajo state_spinlock encola V4L2_EVENT_EOS, borra eos y ahora marca sent_eos. finish_decode distingue cambio de resolución del fin de secuencia, intenta marcar LAST o defiere al próximo búfer si no hay CAPTURE. El flag interno sent_eos representa encolado del evento, no recepción por aplicación ni por sí solo todos los frames devueltos.

**Evidencia:** [dev-decoder.rst · 7.3.10 · L1009-L1068](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/Documentation/userspace-api/media/v4l/dev-decoder.rst#L1009-L1068) · [wave5-vpu-dec.c · 7.3.10 · L252-L285](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/platform/chips-media/wave5/wave5-vpu-dec.c#L252-L285) · [wave5-vpu-dec.c · 7.3.10 · L445-L465](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/platform/chips-media/wave5/wave5-vpu-dec.c#L445-L465).

**Verificación pendiente:** Ejecutar drenaje normal y sin CAPTURE, resolución dinámica durante drenaje, LAST vacío y evento no suscrito; cotejar orden y devolución de todos los buffers.

## L063-G — Cesión del slot M2M e interrupción pendiente

**Clasificación:** modificación del ciclo de trabajo compartido.

Antes device_run en caso PIC_RUN exitoso dejaba el trabajo activo y finish_decode lo terminaba con criterio de report_queue e instance_queue/resolución. Ahora device_run ejecuta pm_runtime_put_autosuspend y termina el trabajo salvo sent_eos y cmd_issued; el comentario explica el fin diferido solo cuando se emitió un comando que debería producir IRQ. finish_decode termina bajo sent_eos si existe trabajo corriente y ambas cuentas son cero, o en los caminos tempranos de error/no streaming. start_decode también finaliza trabajo al fallar, y el llamante llega a otro fin: examinar doble finalización (el patrón ya tenía dos caminos en base). No presumir que v4l2_m2m_get_curr_priv confirma identidad de la instancia.

**Evidencia:** [wave5-vpu-dec.c · 6.18.66 · L1692-L1712](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/media/platform/chips-media/wave5/wave5-vpu-dec.c#L1692-L1712) · [wave5-vpu-dec.c · 6.18.66 · L456-L468](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/media/platform/chips-media/wave5/wave5-vpu-dec.c#L456-L468) · [wave5-vpu-dec.c · 7.3.10 · L231-L250](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/platform/chips-media/wave5/wave5-vpu-dec.c#L231-L250) · [wave5-vpu-dec.c · 7.3.10 · L361-L390](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/platform/chips-media/wave5/wave5-vpu-dec.c#L361-L390) · [wave5-vpu-dec.c · 7.3.10 · L468-L481](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/platform/chips-media/wave5/wave5-vpu-dec.c#L468-L481) · [wave5-vpu-dec.c · 7.3.10 · L1757-L1802](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/platform/chips-media/wave5/wave5-vpu-dec.c#L1757-L1802) · [wave5-vpu.c · 7.3.10 · L120-L139](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/platform/chips-media/wave5/wave5-vpu.c#L120-L139).

**Verificación pendiente:** Ensayos multiinstancia, ausencia de IRQ, error tras comando, identidad de contexto corriente y liberación una sola vez; revisar núcleo M2M, runtime PM y garantías temporales.

## L063-H — Aborto y STREAMOFF

**Clasificación:** modificación de cancelación y espera de colas.

Ahora job_abort llama set_instance_state STOP y, tras intentar EOS en firmware y devolver su referencia PM, invoca job_finish. stop_streaming marca empty_queue, espera report_queue=0 y además estado STOP/INIT_SEQ o instance_queue=0, con salida por timeout; actualiza estado M2M, ejecuta streamoff_output o capture y borra sent_eos y empty_queue. En OUTPUT borra retry, reinicia contador y drena lista auxiliar antes de devolver fuentes M2M con ERROR; tras flush reinicia punteros. El callback stop_streaming es void y no comprueba los retornos de esas rutinas. El timeout no acredita que el firmware esté parado.

**Evidencia:** [wave5-vpu-dec.c · 6.18.66 · L1504-L1536](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/media/platform/chips-media/wave5/wave5-vpu-dec.c#L1504-L1536) · [wave5-vpu-dec.c · 7.3.10 · L1453-L1510](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/platform/chips-media/wave5/wave5-vpu-dec.c#L1453-L1510) · [wave5-vpu-dec.c · 7.3.10 · L1554-L1590](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/platform/chips-media/wave5/wave5-vpu-dec.c#L1554-L1590) · [wave5-vpu-dec.c · 7.3.10 · L1804-L1831](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/platform/chips-media/wave5/wave5-vpu-dec.c#L1804-L1831).

**Verificación pendiente:** Probar STREAMOFF de ambas colas y en distinto orden, cancelación con firmware activo o suspendido, timeout, flag queuing_fail residual, recursos y autorización; comprobar retorno de errores y limpieza efectiva.

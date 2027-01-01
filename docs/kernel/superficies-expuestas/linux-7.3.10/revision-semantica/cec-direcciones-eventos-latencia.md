# CEC: direcciones lógicas, eventos y Latency Indication Protocol

> [Índice semántico](README.md) · [Inicio de maGNUx](../../../../../README.md) · [Manifiesto 068](lote-068.json) · [Cruce man-pages](man-pages-lote-068.md)

**01-01-2027 · Linux 6.18.66 → 7.3.10.** Contraste estático focalizado y microensayos C de espacio de usuario CEC. No acredita ejecución del kernel, render Sphinx, revisión textual integral ni reacción de firmware/hardware. No repite trabajo acreditado en 064.

## L068-A — Direcciones lógicas: fallo de configuración

**Clasificación:** incorporación UAPI y modificación de estado observable.

Se incorpora el bit 3 (valor 8) CEC_LOG_ADDRS_FL_CONFIG_FAILED en flags de cec_log_addrs. Se limpia al iniciar configuración y se marca al pasar por unconfigure si la dirección física sigue válida. El G_LOG_ADDRS copia flags y direcciones inválidas si no configurado; S_LOG_ADDRS enmascara la entrada al conjunto anterior de flags, por lo que el bit nuevo no constituye un permiso solicitado por usuario. El fallback sin registro se conserva en el camino de agotamiento de candidatos. El manual declara que el fallo nunca ocurre con ALLOW_UNREG_FALLBACK; los retornos negativos de la configuración de una dirección también saltan a unconfigure antes de evaluar ese fallback, y el guard de marcado sólo prueba dirección física válida. Registrar discrepancia de alcance estática (no caso reproducido); contrastar error de callback y estado físico. Microensayo de tres estructuras y cinco ioctl en x86-64: tamaños/alineaciones cec_msg 56/8, cec_log_addrs 92/4, cec_event 80/8, offset flags 12, mismos códigos G/S_LOG_ADDRS, TRANSMIT, RECEIVE y DQEVENT; no ABI universal ni hardware.

**Evidencia:** [cec.h · 6.18.66 · L390-L409](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/cec.h#L390-L409) · [cec.h · 7.3.10 · L390-L411](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/cec.h#L390-L411) · [cec.h · 6.18.66 · L523-L538](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/cec.h#L523-L538) · [cec.h · 7.3.10 · L525-L540](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/cec.h#L525-L540) · [cec-ioc-adap-g-log-addrs.rst · 7.3.10 · L180-L198](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/Documentation/userspace-api/media/cec/cec-ioc-adap-g-log-addrs.rst#L180-L198) · [cec-ioc-adap-g-log-addrs.rst · 6.18.66 · L180-L191](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/Documentation/userspace-api/media/cec/cec-ioc-adap-g-log-addrs.rst#L180-L191) · [cec-api.c · 7.3.10 · L143-L199](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/cec/core/cec-api.c#L143-L199) · [cec-adap.c · 7.3.10 · L1488-L1567](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/cec/core/cec-adap.c#L1488-L1567) · [cec-adap.c · 7.3.10 · L1622-L1635](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/cec/core/cec-adap.c#L1622-L1635).

**Verificación pendiente:** Probar fallo sin/con fallback, error de callback, autorización, estado G/S y transición física, compat y ABI por arquitectura; no concluir garantía universal de fallback.

## L068-B — Reclamación de dirección: intentos y error

**Clasificación:** modificación efectiva del recorrido.

La reclamación mediante poll antes hacía hasta dos intentos del bucle y retornaba EINTR ante status ABORTED/TIMEOUT; ahora hasta tres, distingue OK y NACK, conserva salida si dirección física inválida, must_reconfigure o error de función. Sin OK/NACK tras el límite no reclama la dirección. No confundir intentos del bucle con número real de tramas ni invocar hardware inexistente.

**Evidencia:** [cec-adap.c · 6.18.66 · L1305-L1382](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/media/cec/core/cec-adap.c#L1305-L1382) · [cec-adap.c · 7.3.10 · L1342-L1410](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/cec/core/cec-adap.c#L1342-L1410).

**Verificación pendiente:** Ensayar OK/NACK, timeout, arbitraje, desconexión, cambio de dirección, callback y latencia; registrar el status real sin inferir un conteo físico.

## L068-C — LIP: catálogo y serialización

**Clasificación:** 9 mensajes y 11 operandos nuevos; helpers UAPI.

Se añaden nueve opcodes de Latency Indication Protocol (LIP, 0x50–0x58) y once valores HDR, 18 helpers inline de construcción/lectura; sin ioctl nuevo. Solicitud/respuesta de soporte, audio/video conjuntamente o por separado y actualización SQID. Longitudes mínimas dirigidas en tabla de recepción: 4,6,6,6,3,4,5,4,6; las extensiones de formato de audio se incluyen si el valor está entre 1 y 31: longitudes 6/7 o 3/4. Los lectores devuelven 0 si no se incluye extensión, no validan por sí mismos todos los campos. Recepción comprueba longitud mínima y dirección, no añade caso especial de longitud dependiente del formato; no garantizar validación completa ni respuesta por dispositivo. Los comentarios de otros mensajes CEC 2.0 se corrigen sin cambiar valor.

**Evidencia:** [cec.h · 6.18.66 · L1090-L1106](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/cec.h#L1090-L1106) · [cec.h · 7.3.10 · L1090-L1131](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/cec.h#L1090-L1131) · [cec-funcs.h · 7.3.10 · L1704-L1883](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/cec-funcs.h#L1704-L1883) · [cec-adap.c · 7.3.10 · L1125-L1137](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/cec/core/cec-adap.c#L1125-L1137) · [cec-adap.c · 7.3.10 · L1193-L1247](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/cec/core/cec-adap.c#L1193-L1247).

**Verificación pendiente:** Contrastar especificación externa, valores y unidades, versión, adopción por receptores, longitudes exactas/extendidas y mensajes malformados; no presumir soporte de hardware ni certificación HDMI.

## L068-D — LIP: ensayo local de helpers y SQID

**Clasificación:** incidencia reproducida de semántica C en espacio de usuario.

Ensayo C11 con GCC 14.2.0 x86-64 y cabeceras fijadas del destino: vectores focales de los nueve pares msg/ops, y 512 recorridos de extensión opcional (256 formatos en ambas solicitudes) pasan sus aserciones. UBSan reporta en cec_ops_report_lip_support y cec_ops_update_sqid, líneas 1735 y 1881, que desplazar por 24 los valores 254 y 135 no es representable en int; ambos provienen de promoción de byte antes de componer __u32. Las salidas observadas fueron correctas (fedcba98 y 87654321), pero ello no elimina la conducta indefinida bajo C11. Conservar código y salida exactos en manifiesto. No se envió ningún mensaje ni compiló/ejecutó kernel; no afirmar explotación ni impacto de firmware.

**Evidencia:** [cec-funcs.h · 7.3.10 · L1722-L1737](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/cec-funcs.h#L1722-L1737) · [cec-funcs.h · 7.3.10 · L1739-L1813](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/cec-funcs.h#L1739-L1813) · [cec-funcs.h · 7.3.10 · L1815-L1883](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/cec-funcs.h#L1815-L1883).

**Verificación pendiente:** Repetir con optimizaciones, GCC/Clang, arquitecturas y filtros; revisar conversión a tipo unsigned antes de desplazar; proponer contraste upstream sujeto a revisión humana sin cambiar fuentes.

## L068-E — Eventos de estado y pérdidas

**Clasificación:** modificación efectiva de admisión, cola y memoria.

STATE_CHANGE pasa de capacidad uno a tres por filehandle; LOST_MSGS conserva uno y acumula recuento al reservar nueva entrada. Desaparece core_events embebido; ahora todas las entradas se reservan dinámicamente, liberan en dequeue o cierre. Cuando se encola correctamente cambio a PA inválida se descartan estados anteriores y se marca DROPPED_EVENTS. En cola llena se descarta el más antiguo; si falla reserva, sólo se marca entrada anterior si existe. El flag de pérdida es preexistente. No afirmar que siempre se reciba el estado nuevo bajo presión de memoria.

**Evidencia:** [cec-adap.c · 6.18.66 · L79-L132](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/media/cec/core/cec-adap.c#L79-L132) · [cec-adap.c · 7.3.10 · L79-L155](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/cec/core/cec-adap.c#L79-L155) · [cec-api.c · 6.18.66 · L325-L355](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/media/cec/core/cec-api.c#L325-L355) · [cec-api.c · 7.3.10 · L325-L355](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/cec/core/cec-api.c#L325-L355) · [cec-api.c · 6.18.66 · L670-L685](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/media/cec/core/cec-api.c#L670-L685) · [cec-api.c · 7.3.10 · L668-L687](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/cec/core/cec-api.c#L668-L687) · [cec.h · 6.18.66 · L82-L108](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/media/cec.h#L82-L108) · [cec.h · 7.3.10 · L82-L107](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/media/cec.h#L82-L107) · [cec.h · 7.3.10 · L441-L459](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/cec.h#L441-L459).

**Verificación pendiente:** Ensayar orden, invalidación, pérdidas, acumulación, memoria agotada, poll, cierre y concurrencia; revisar coherencia del aviso de pérdida.

## L068-F — CEC: vida de adaptador, prueba y señal

**Clasificación:** cambios internos y superficie de diagnóstico condicionada.

Se crea diagnóstico de inyección de timeout en debugfs condicionado a CONFIG_DEBUG_FS; el estado del adaptador contabiliza una solicitud de prueba y omite la notificación de fin de transmisión en la rama focal, no un ioctl estable. Nombre cecN conservado mediante CEC_NAME, destruye mutexes en error y liberación. En pin, estado RX_START_BIT_HIGH se asigna tras comprobar duración, y se ajusta rx_toggle cuando pasa RX a TX por caso de arbitraje. No medir señal o sincronización. No se documentan instrucciones de uso de inyección; sólo alcance de diseño.

**Evidencia:** [cec-core.c · 6.18.66 · L205-L224](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/media/cec/core/cec-core.c#L205-L224) · [cec-core.c · 7.3.10 · L222-L256](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/cec/core/cec-core.c#L222-L256) · [cec-core.c · 7.3.10 · L270-L348](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/cec/core/cec-core.c#L270-L348) · [cec-core.c · 7.3.10 · L390-L403](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/cec/core/cec-core.c#L390-L403) · [cec-core.c · 7.3.10 · L427-L447](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/cec/core/cec-core.c#L427-L447) · [cec-adap.c · 7.3.10 · L629-L644](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/cec/core/cec-adap.c#L629-L644) · [cec.h · 7.3.10 · L282-L290](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/media/cec.h#L282-L290) · [cec-pin.c · 6.18.66 · L689-L720](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/media/cec/core/cec-pin.c#L689-L720) · [cec-pin.c · 7.3.10 · L689-L730](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/media/cec/core/cec-pin.c#L689-L730).

**Verificación pendiente:** Ensayar vida y teardown, configuración debugfs, timeout controlado, arbitraje y muestreo en banco; separar superficie diagnóstica de ABI normal.

## L068-Q — CEC: namespace y referencias generadas

**Clasificación:** cambio editorial de encabezado y exclusiones.

cec-header cambia título y añade TOC/avisos; excepciones 469→490 directivas: namespace CEC más 20 exclusiones de definiciones nuevas (9 opcodes y 11 operandos HDR). Ninguna directiva retirada ni duplicada en ambos. Las definiciones existen en cec.h, ignorar durante generación no significa retirarlas de UAPI. Correlacionar doc con L068-C/D; no render Sphinx.

**Evidencia:** [cec-header.rst · 6.18.66 · L1-L11](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/Documentation/userspace-api/media/cec/cec-header.rst#L1-L11) · [cec-header.rst · 7.3.10 · L1-L13](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/Documentation/userspace-api/media/cec/cec-header.rst#L1-L13) · [cec.h.rst.exceptions · 6.18.66 · L1-L10](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/Documentation/userspace-api/media/cec/cec.h.rst.exceptions#L1-L10) · [cec.h.rst.exceptions · 7.3.10 · L1-L10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/Documentation/userspace-api/media/cec/cec.h.rst.exceptions#L1-L10) · [cec.h.rst.exceptions · 6.18.66 · L515-L539](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/Documentation/userspace-api/media/cec/cec.h.rst.exceptions#L515-L539) · [cec.h.rst.exceptions · 7.3.10 · L518-L560](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/Documentation/userspace-api/media/cec/cec.h.rst.exceptions#L518-L560) · [cec.h · 7.3.10 · L1103-L1129](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/cec.h#L1103-L1129).

**Verificación pendiente:** Compilar manual, confirmar exposición de nuevos símbolos en documentación, referencias HTML y justificación de exclusiones; mantener diferencia entre catálogo y render.

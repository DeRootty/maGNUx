# RSEQ: documentación, ABI y registro

> [Índice semántico](README.md) · [Inicio de maGNUx](../../../../../README.md) · [Manifiesto 070](lote-070.json) · [Cruce man-pages](man-pages-lote-070.md)

**01-01-2027 · Linux 6.18.66 → 7.3.10.** Contraste estático focalizado y microensayo C de layout, no ejecución del kernel, syscalls, ioctl, hardware, Sphinx ni revisión textual integral. Acreditaciones previas sólo contextuales.

## L070-A — Documento nuevo y modos de registro

**Clasificación:** incorporación documental; contraste con evidencia previa.

El documento nuevo distingue el área de registro por hilo, consulta eficiente de IDs y extensión de turno. Su tabla separa legacy y V2 optimizado, dependiente de arquitectura: no toda inscripción con tamaño extendido es V2. La implementación condiciona V2 a CONFIG_GENERIC_IRQ_ENTRY y longitud superior a 32 tras validación; registro legado de 32 bytes permanece. El documento reconoce que las secuencias críticas e IDs tienen evidencia adicional en código/selftests. No se repite acreditación de L002/L010; se añade el contraste de la nueva documentación.

**Evidencia:** [rseq.rst · 7.3.10 · L1-L115](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/Documentation/userspace-api/rseq.rst#L1-L115) · [rseq.c · 7.3.10 · L415-L438](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/kernel/rseq.c#L415-L438) · [rseq.h · 7.3.10 · L5-L15](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/rseq.h#L5-L15) · [rseq.c · 6.18.66 · L519-L535](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/kernel/rseq.c#L519-L535).

**Verificación pendiente:** Contrastar configuraciones, arquitecturas, librerías, selftests, ejecución y expectativas históricas; no equiparar inscripción con V2.

## L070-B — Tamaño activo, alineación y layout

**Clasificación:** ampliación de ABI con preservación de prefijo.

Microensayo GCC 14.2.0 GNU11 x86-64: rseq pasa de sizeof 32/align 32/end 28 a sizeof 64/align 32/end 33. Se conservan offsets 0,4,8,16,20,24; slice_ctrl ocupa offset 28, tamaño 4; reservado offset 32. rseq_cs conserva 32/32. La alineación C de estructura no es la exigencia de registro: destino rseq_alloc_align redondea 33 a 64, como AT_RSEQ_ALIGN previamente contrastado en L010; acepta modo legado con alineación/tamaño 32. Flags nuevos: registro 2, disponibilidad 16, activación 32, no confundir campos de escritura. Sin prueba de ABI universal ni auxv real.

**Evidencia:** [rseq.h · 6.18.66 · L12-L65](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/rseq.h#L12-L65) · [rseq.h · 7.3.10 · L12-L99](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/rseq.h#L12-L99) · [rseq.h · 6.18.66 · L115-L157](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/rseq.h#L115-L157) · [rseq.h · 7.3.10 · L154-L210](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/rseq.h#L154-L210) · [rseq.c · 7.3.10 · L520-L561](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/kernel/rseq.c#L520-L561) · [rseq.h · 7.3.10 · L163-L173](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/rseq.h#L163-L173).

**Verificación pendiente:** Verificar auxv, layout y compat x32/i386 y otras arquitecturas; límites de longitud, asignación, consumidores de libc; no contar L010 dos veces.

## L070-C — Registro repetido, retirada y precondiciones

**Clasificación:** cambio de flags y compatibilidad focal.

La firma y el carácter por hilo se conservan; destino acepta DEFAULT_ON, rechaza bits ajenos y combinación con UNREGISTER, contempla EINVAL por dirección/longitud, EPERM por firma, EBUSY si ya registrado, EFAULT de acceso. A diferencia de la base, se inicializan flags, IDs y área adicional con precondición V2 y configuración; se limpia rseq_cs para no romper bibliotecas que reutilizan memoria. Un registro activo no es autorización para escribir campos de solo lectura.

**Evidencia:** [rseq.c · 6.18.66 · L474-L565](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/kernel/rseq.c#L474-L565) · [rseq.c · 7.3.10 · L415-L561](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/kernel/rseq.c#L415-L561) · [rseq.h · 7.3.10 · L19-L49](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/rseq.h#L19-L49).

**Verificación pendiente:** Ensayar registro, repetición, retirada, estados tras fallo de copia, ciclo de vida por fork/exec y accesos inválidos.

## L070-D — Identidad por CPU, reinicio y campos de solo lectura

**Clasificación:** optimización efectiva de actualización.

La tabla documental declara actualizaciones incondicionales de IDs en legado frente a actualización si cambian en V2 y chequeo condicionado de CS. El destino marca eventos user_irq/ids_changed, conserva ruta legacy y valida IDs de solo lectura en V2 o debug; error queda fatal y puede provocar SIGSEGV. La señal aborta CS del contexto interrumpido, legado fuerza IDs posteriores. membarrier(...RSEQ) se registra como garantía declarada del documento, no recorrido revalidado integralmente.

**Evidencia:** [rseq.rst · 7.3.10 · L53-L115](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/Documentation/userspace-api/rseq.rst#L53-L115) · [rseq.h · 7.3.10 · L29-L107](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/rseq.h#L29-L107) · [rseq.c · 7.3.10 · L253-L357](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/kernel/rseq.c#L253-L357) · [rseq_entry.h · 7.3.10 · L480-L555](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/rseq_entry.h#L480-L555) · [rseq_entry.h · 7.3.10 · L599-L646](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/rseq_entry.h#L599-L646) · [rseq.c · 6.18.66 · L25-L61](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/kernel/rseq.c#L25-L61).

**Verificación pendiente:** Contrastar membarrier, migración, TIF, salida a usuario, señal, debug, hipervisores y concurrencia; no afirmar cobertura de todos los llamantes.

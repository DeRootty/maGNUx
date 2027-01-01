# RSEQ: extensión de turno y cesión

> [Índice semántico](README.md) · [Inicio de maGNUx](../../../../../README.md) · [Manifiesto 070](lote-070.json) · [Cruce man-pages](man-pages-lote-070.md)

**01-01-2027 · Linux 6.18.66 → 7.3.10.** Contraste estático focalizado y microensayo C de layout, no ejecución del kernel, syscalls, ioctl, hardware, Sphinx ni revisión textual integral. Acreditaciones previas sólo contextuales.

## L070-E — Descubrimiento, activación y error prctl

**Clasificación:** contexto de L002 y discrepancia documental.

La nueva guía describe GET/SET y flags de estado, no una nueva operación distinta de L002. El código exige arg4/5 cero; GET arg3 cero; SET sólo bit ENABLE, con ENOTSUPP al estar deshabilitado globalmente o modo no V2, ENXIO sin registro, EFAULT/SIGSEGV por ciertos fallos de memoria/flags; el fallback si CONFIG_RSEQ_SLICE_EXTENSION ausente devuelve ENOTSUPP con independencia de GET/SET. La guía resume EINVAL como no disponible/argumentos y omite parte de estas condiciones. Mantener discrepancia y representación de ENOTSUPP sin equipararla a EOPNOTSUPP.

**Evidencia:** [rseq.rst · 7.3.10 · L125-L167](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/Documentation/userspace-api/rseq.rst#L125-L167) · [prctl.h · 7.3.10 · L389-L397](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/prctl.h#L389-L397) · [sys.c · 7.3.10 · L2890-L2894](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/kernel/sys.c#L2890-L2894) · [rseq.c · 7.3.10 · L746-L797](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/kernel/rseq.c#L746-L797) · [rseq.h · 7.3.10 · L193-L202](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/rseq.h#L193-L202) · [prctl.h · 6.18.66 · L385-L389](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/prctl.h#L385-L389).

**Verificación pendiente:** Probar matriz de configuración y errno observado, modo V1/V2, GET sin registro, estados y fallos; conservar L002.

## L070-F — Solicitud, concesión y revocación del turno

**Clasificación:** nuevo recorrido documentado y contraste focal.

El usuario solicita mediante request; granted es de sólo lectura y por kernel. El destino comprueba habilitación/retorno de interrupción, trabajo pendiente/grant anterior; puede revocar y limpia request al conceder. Expiración calculada con reloj monotónico; timer por CPU y cookie de tarea solicita reprogramación, no acredita latencia física. Debugfs acepta entre 5000 y 50000 ns, valor inicial 5000; boot puede desactivar globalmente. La carrera documentada al leer granted no queda eliminada por una operación atómica de usuario; separar permiso de concesión actual y planificación real.

**Evidencia:** [rseq.rst · 7.3.10 · L169-L216](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/Documentation/userspace-api/rseq.rst#L169-L216) · [rseq.h · 7.3.10 · L65-L99](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/rseq.h#L65-L99) · [rseq_entry.h · 7.3.10 · L128-L242](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/rseq_entry.h#L128-L242) · [rseq.c · 7.3.10 · L564-L650](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/kernel/rseq.c#L564-L650) · [rseq.c · 7.3.10 · L820-L889](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/kernel/rseq.c#L820-L889).

**Verificación pendiente:** Probar PREEMPT modelos, scheduler, temporizador, IRQ, invalidación, acceso debugfs y autoridad, efectos reales de latencias; no afirmar tiempo garantizado.

## L070-G — Cesión sin otros efectos y syscall de entrada

**Clasificación:** contextual L016; contrato retorno y revocación.

La tabla x86 conserva rseq 334 común/386 i386 e incorpora rseq_slice_yield 471 común/i386, ya registrada en L016. El destino marca trabajo de entrada al armar timer. Cualquier syscall en grant vigente puede provocar cancelación y reprogramación; la específica retorna 1 si cedió en la extensión registrada, 0 si no hubo grant vigente o se revocó, y limpia indicador yielded. No implica que el usuario controle planificación, ni una prueba de todos los entrypoints. La guía omite el retorno 0/1 al describir la cesión.

**Evidencia:** [syscall_64.tbl · 6.18.66 · L346-L346](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/arch/x86/entry/syscalls/syscall_64.tbl#L346-L346) · [syscall_64.tbl · 7.3.10 · L346-L346](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/arch/x86/entry/syscalls/syscall_64.tbl#L346-L346) · [syscall_32.tbl · 6.18.66 · L401-L401](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/arch/x86/entry/syscalls/syscall_32.tbl#L401-L401) · [syscall_32.tbl · 7.3.10 · L401-L401](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/arch/x86/entry/syscalls/syscall_32.tbl#L401-L401) · [syscall_64.tbl · 7.3.10 · L398-L398](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/arch/x86/entry/syscalls/syscall_64.tbl#L398-L398) · [syscall_32.tbl · 7.3.10 · L479-L479](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/arch/x86/entry/syscalls/syscall_32.tbl#L479-L479) · [rseq.c · 7.3.10 · L600-L629](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/kernel/rseq.c#L600-L629) · [rseq.c · 7.3.10 · L685-L744](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/kernel/rseq.c#L685-L744) · [rseq.c · 7.3.10 · L799-L818](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/kernel/rseq.c#L799-L818) · [rseq.rst · 7.3.10 · L189-L232](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/Documentation/userspace-api/rseq.rst#L189-L232).

**Verificación pendiente:** Ensayar syscall real, retorno/carrera, aborto por otra syscall, compat y configuración; conservar L016.

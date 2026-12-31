# KHO y Live Update: transición, compatibilidad y recuperación

**Lote 051 — Linux 6.18.66 → 7.3.10.** Cotejo estático de extremos fijados; [manifiesto](lote-051.json) · [índice](README.md) · [cruce man-pages](man-pages-lote-051.md).

El cambio de kernel y la conservación de estado seleccionada no acreditan persistencia general, operación física ni equivalencia de autoridad. No se ha ejecutado un kexec de prueba.

## L051-K — KHO: retirada del control manual de finalización y cambio de carga

**Clasificación:** retirada-de-control-y-cambio-de-admision.

En base, KHO `kho=on`, `kho_out.finalized`, `kho_finalize/kho_abort` y control debugfs `out/finalize` 0600 condicionan entrega FDT a kexec; pueden abortar finalización. En destino, el Kconfig permite `KEXEC_HANDOVER_ENABLE_DEFAULT`, sobreescribible por kho=off; la ruta `kho_fill_kimage` selecciona FDT saliente y scratch si habilitado y no KEXEC_TYPE_CRASH, sin condición finalized. Desaparece creación del fichero finalize y su handler de debugfs; permanecen inspecciones de scratch y blobs. El admin-guide destino elimina paso manual y describe carga in-kernel (no atribuir soporte KHO a todo cargador). Kconfig del perfil DEBUGFS mantiene descripción de finalizar/abortar: desajuste textual frente al nodo y guía contrastada. Debugfs no promete ABI estable ni debe confundirse con UAPI LUO.

**Evidencia:**
- `kernel/liveupdate/Kconfig`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/kernel/liveupdate/Kconfig) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/kernel/liveupdate/Kconfig)
- `kernel/liveupdate/kexec_handover.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/kernel/liveupdate/kexec_handover.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/kernel/liveupdate/kexec_handover.c)
- `kernel/liveupdate/kexec_handover_debugfs.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/kernel/liveupdate/kexec_handover_debugfs.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/kernel/liveupdate/kexec_handover_debugfs.c)
- `kernel/kexec_file.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/kernel/kexec_file.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/kernel/kexec_file.c)
- `Documentation/admin-guide/mm/kho.rst`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/Documentation/admin-guide/mm/kho.rst) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/Documentation/admin-guide/mm/kho.rst)
- `Documentation/core-api/kho/index.rst`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/Documentation/core-api/kho/index.rst) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/Documentation/core-api/kho/index.rst)

**Verificación pendiente:** Contrastar arranque con/sin KHO, valor por defecto, fdt/scratch y ruta KEXEC_TYPE_CRASH, depuración debugfs, loader y rechazo de falta de memoria; compatibilidad de automatismos anteriores y perfiles de arquitectura.

## L051-L — Transición kexec y serialización: admisión, reacción y rollback parcial

**Clasificación:** cambio-de-secuencia-y-restauracion.

`reboot` comprueba ns_capable del user namespace de PID y tramita reboot_pid_ns; la carga de imagen está condicionada por kexec_load_permitted (CAP_SYS_BOOT y habilitación/límites); firma/lockdown dependen de la ruta de carga y configuración, no de token LUO. En base `kernel_kexec` no llama LUO; en destino después de comprobar lock e imagen y antes de cambiar al kernel nuevo, si !preserve_context llama `liveupdate_reboot`. Si falla se devuelve error sin entrar en el salto; no se atribuye LUO al flujo KEXEC_JUMP. La serialización de sesiones escribe metadatos de fichero y nombre, usa bloques KHO reservados al alta, congelación por callback; ante error deshace callbacks en recorrido inverso y libera locks. En éxito mantiene bloqueado indefinidamente el rwsem global de serialización hasta transición (no equivale a congelar todos los procesos o todas las escrituras). FLB se serializa después. La restauración material depende de callbacks; no certificar transacción atómica completa por comentario ni afirmar rollback total de todas las propiedades.

**Evidencia:**
- `kernel/reboot.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/kernel/reboot.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/kernel/reboot.c)
- `kernel/kexec_core.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/kernel/kexec_core.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/kernel/kexec_core.c)
- `kernel/kexec_file.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/kernel/kexec_file.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/kernel/kexec_file.c)
- `kernel/liveupdate/luo_core.c`: [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/kernel/liveupdate/luo_core.c)
- `kernel/liveupdate/luo_session.c`: [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/kernel/liveupdate/luo_session.c)
- `kernel/liveupdate/luo_file.c`: [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/kernel/liveupdate/luo_file.c)
- `kernel/liveupdate/kho_block.c`: [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/kernel/liveupdate/kho_block.c)

**Verificación pendiente:** Probar permisos y namespaces, restricciones de carga/firma, ausencia de imagen/lock, freeze fallido, rollback y reintento, llamadas concurrentes, kexec sin preserve_context vs salto con contexto, aborto no normal; no atribuir autoridad maGNUx.

## L051-M — Contrato entre kernels, dependencias FLB y fallo de restitución

**Clasificación:** nueva-frontera-de-continuidad.

KHO intercambia FDT, páginas preservadas y scratch; no se incorpora toda memoria o estado de hardware. LUO registra entrada `LUO` y `luo-v5` (cabecera packed con liveupdate_num y punteros físicos a sesiones y FLB). Los registros conservan nombre de sesión, token, cadena compatible de handler y datos opacos; la versión debe coincidir y no se presume compatibilidad entre versiones arbitrarias. `luo_early_startup` comprueba tamaño y cadena y prepara estado incoming; el error temprano llama `luo_restore_fail` (panic en la definición cotejada), distinto de la deserialización de sesiones a primer open, que guarda error, devuelve EIO y deja recursos parciales sin deshacer completamente por diseño. `luo_file_deserialize_one` exige handler compatible registrado. FLB (objeto de duración compartida por ficheros) se referencia al preservar, serializa los de count positivo y restaura por compatibilidad y callback con estado; rollback/finish libera referencias en orden inverso. La metadata KHO de release previo y contador kexec de u32 es diagnóstica, no autenticación o sucesión soberana. La integración con systemd citada en documentación es ejemplo de un agente, no dependencia exigida por las fops, y no acredita integración SysVinit/xMETUpeD.

**Evidencia:**
- `include/linux/kho/abi/luo.h`: [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/kho/abi/luo.h)
- `include/linux/kho/abi/kexec_handover.h`: [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/kho/abi/kexec_handover.h)
- `kernel/liveupdate/kexec_handover.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/kernel/liveupdate/kexec_handover.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/kernel/liveupdate/kexec_handover.c)
- `Documentation/core-api/kho/index.rst`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/Documentation/core-api/kho/index.rst) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/Documentation/core-api/kho/index.rst)
- `Documentation/admin-guide/mm/kho.rst`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/Documentation/admin-guide/mm/kho.rst) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/Documentation/admin-guide/mm/kho.rst)
- `kernel/liveupdate/luo_core.c`: [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/kernel/liveupdate/luo_core.c)
- `kernel/liveupdate/luo_session.c`: [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/kernel/liveupdate/luo_session.c)
- `kernel/liveupdate/luo_file.c`: [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/kernel/liveupdate/luo_file.c)
- `kernel/liveupdate/luo_flb.c`: [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/kernel/liveupdate/luo_flb.c)
- `kernel/liveupdate/luo_internal.h`: [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/kernel/liveupdate/luo_internal.h)
- `Documentation/userspace-api/liveupdate.rst`: [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/Documentation/userspace-api/liveupdate.rst)

**Verificación pendiente:** Ensayar mismo ABI/versiones incompatibles, ausencia de handler, corrupción y límites de serialización, fallo temprano vs EIO y evidencia de recursos parciales, FLB compartido y orden de liberación, medición de memoria, continuidad de DMA/hardware y recuperación independiente; no afirmar seguridad efectiva.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->

# NTSYNC: rectificación de documentación, tiempo y vida de recursos

> [Índice semántico](README.md) · [Inicio de maGNUx](../../../../../README.md) · [Manifiesto 070](lote-070.json) · [Cruce man-pages](man-pages-lote-070.md)

**01-01-2027 · Linux 6.18.66 → 7.3.10.** Contraste estático focalizado y microensayo C de layout, no ejecución del kernel, syscalls, ioctl, hardware, Sphinx ni revisión textual integral. Acreditaciones previas sólo contextuales.

## L070-H — Estructuras y ocho nombres de ioctl

**Clasificación:** rectificación de documentación, no cambio UAPI.

La cabecera ntsync.h es bit a bit idéntica. La guía base invertía manual/signaled y situaba owner/index/alert/flags en orden distinto; destino corrige las dos declaraciones para seguir cabecera. También corrige ocho nombres de macro (SEM_RELEASE, EVENT_SET/RESET/PULSE, SEM_READ, MUTEX_READ, EVENT_READ, MUTEX_KILL). Microensayo x86-64 en ambas: event tamaño 8/align 4 manual=0 signaled=4; wait 40/8, count/index/flags/owner/alert/pad=16/20/24/28/32/36; WAIT_ANY 0xc0284e82, WAIT_ALL 0xc0284e83, CREATE_EVENT 0x40084e87 idénticos. No reproducir layouts erróneos en aplicaciones.

**Evidencia:** [ntsync.rst · 6.18.66 · L72-L100](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/Documentation/userspace-api/ntsync.rst#L72-L100) · [ntsync.rst · 7.3.10 · L72-L100](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/Documentation/userspace-api/ntsync.rst#L72-L100) · [ntsync.rst · 6.18.66 · L155-L165](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/Documentation/userspace-api/ntsync.rst#L155-L165) · [ntsync.rst · 7.3.10 · L155-L165](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/Documentation/userspace-api/ntsync.rst#L155-L165) · [ntsync.rst · 6.18.66 · L189-L263](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/Documentation/userspace-api/ntsync.rst#L189-L263) · [ntsync.rst · 7.3.10 · L189-L263](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/Documentation/userspace-api/ntsync.rst#L189-L263) · [ntsync.h · 6.18.66 · L1-L59](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/ntsync.h#L1-L59) · [ntsync.h · 7.3.10 · L1-L59](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/ntsync.h#L1-L59).

**Verificación pendiente:** Probar otras ABI, macros, consumidor que usó el texto antiguo y referencias Sphinx; no declarar cambio binario por corrección del manual.

## L070-I — Tiempo absoluto y namespace del llamante

**Clasificación:** aclaración documental de comportamiento preexistente.

El destino especifica reloj MONOTONIC en time namespace del llamante cuando falta NTSYNC_WAIT_REALTIME; ambas implementaciones convierten con timens_ktime_to_host, seleccionan CLOCK_REALTIME si flag, y timeout U64_MAX usa puntero NULL (sin timeout). La ruta schedule conserva comprobación de señal y estado señalado; no demuestra límites temporales ni todas las políticas de wait_any/all.

**Evidencia:** [ntsync.rst · 6.18.66 · L276-L289](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/Documentation/userspace-api/ntsync.rst#L276-L289) · [ntsync.rst · 7.3.10 · L276-L289](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/Documentation/userspace-api/ntsync.rst#L276-L289) · [ntsync.c · 6.18.66 · L838-L868](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/misc/ntsync.c#L838-L868) · [ntsync.c · 7.3.10 · L829-L859](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/misc/ntsync.c#L829-L859) · [ntsync.h · 6.18.66 · L28-L41](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/ntsync.h#L28-L41) · [ntsync.h · 7.3.10 · L28-L41](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/ntsync.h#L28-L41).

**Verificación pendiente:** Ejecutar pruebas en time namespace, tiempo vencido, infinito, señales, reloj REALTIME y esperas competidas; no afirmar equivalencia universal.

## L070-J — Reserva y publicación de descriptores

**Clasificación:** cambio interno focal, UAPI conservada.

El diff completo del controlador tiene cuatro bloques: kzalloc_obj para objeto y dispositivo, FD_PREPARE/fd_prepare_file/fd_publish sustituyen reserva, creación, rollback e instalación explícitas, kmalloc_flex para entradas de espera. Se conserva solicitud de O_CLOEXEC y anon inode O_RDWR; las comprobaciones de pad, flags, owner y límites de espera se mantienen. No se han cotejado macros/helpers de reserva/FD a fondo ni ejecutado errores; no concluir equivalencia de recursos.

**Evidencia:** [ntsync.c · 6.18.66 · L705-L740](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/misc/ntsync.c#L705-L740) · [ntsync.c · 7.3.10 · L704-L731](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/misc/ntsync.c#L704-L731) · [ntsync.c · 6.18.66 · L874-L910](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/misc/ntsync.c#L874-L910) · [ntsync.c · 7.3.10 · L865-L901](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/misc/ntsync.c#L865-L901) · [ntsync.c · 6.18.66 · L1160-L1177](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/misc/ntsync.c#L1160-L1177) · [ntsync.c · 7.3.10 · L1151-L1168](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/misc/ntsync.c#L1151-L1168).

**Verificación pendiente:** Contrastar macro FD_PREPARE, vida de fichero, limpieza, errores inyectados, concurrencia, seguridad y helpers de reserva; no probar mediante identidad UAPI.

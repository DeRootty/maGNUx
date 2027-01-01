# SyncLink GT/AC: retirada de la interfaz específica TTY/HDLC

**Lote 052 — Linux 6.18.66 → 7.3.10.** Contraste estático de extremos fijados; [manifiesto](lote-052.json) · [índice](README.md) · [cruce man-pages](man-pages-lote-052.md).

## L052-A — Retirada del proveedor SyncLink GT/AC

**Clasificación:** retirada de superficie específica.

En la base existe `include/uapi/linux/synclink.h` y `drivers/tty/synclink_gt.c` (configuración `SYNCLINK_GT`, objeto `synclink_gt.o`). El controlador registra una TTY con prefijo `ttySLG`, inicio de minor 64 y número major parametrizable (0 por defecto, asignación automática); no implica que todos esos nodos estén disponibles sin dispositivo, configuración y registro. El inventario diferencial demuestra la retirada de la cabecera; los listados fijados de `drivers/tty` y su Makefile/Kconfig corroboran la ausencia del proveedor en destino. El registro de números ioctl pierde la fila `'m' all linux/synclink.h conflict!`; esto no reserva ni libera universalmente toda la familia 'm'.

**Evidencia:** [6.18.66 · L279-L298](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/synclink.h#L279-L298); [6.18.66 · L3673-L3699](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/tty/synclink_gt.c#L3673-L3699); Kconfig [6.18.66 · L234-L243](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/tty/Kconfig#L234-L243) / [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/tty/Kconfig); Makefile [6.18.66 · L24](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/tty/Makefile#L24) / [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/tty/Makefile); registro [6.18.66 · L273](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/Documentation/userspace-api/ioctl/ioctl-number.rst#L273) / [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/Documentation/userspace-api/ioctl/ioctl-number.rst). La ausencia se acredita en el inventario y los listados, no por el 404 aislado.

**Verificación pendiente:** Disponibilidad de configuraciones y tarjetas concretas, inventarios /dev y estrategia de migración externa; no se examinó proveedor fuera del árbol.

## L052-B — ABI ioctl MGSL nativa y compatibilidad de 32 bits

**Clasificación:** retirada de contrato específico.

El espacio MGSL usa magia 'm'; `MGSL_PARAMS` contiene campos `unsigned long` (modo, velocidad de reloj y datos), además de campos de menor anchura: no es una representación portable entre ABIs por simple copia. `MGSL_IOCSPARAMS` y `MGSL_IOCGPARAMS` transfieren la estructura; el setter distingue `MGSL_MODE_BASE_CLOCK` del reemplazo del conjunto y llama a `program_hw`. El despachador separa algunas operaciones de espera/GPIO/sincronía de las realizadas bajo el mutex del puerto. Fallo de comprobación del dispositivo devuelve -ENODEV; un error TTY da -EIO salvo en la vía TIOCMIWAIT; punteros fallidos pueden dar -EFAULT, casos no despachados -ENOIOCTLCMD (interno). Los números 9 y 15 están declarados en la cabecera pero no aparecen como casos del despachador analizado: se preserva esta diferencia, no se presume implementación. Bajo CONFIG_COMPAT hay solicitudes PARAMS32 con conversión explícita de campos y `compat_ptr` en los comandos con puntero; otros se reenvían sin conversión de puntero. No se exporta una garantía de igualdad entre ABI nativa y compat de operaciones distintas.

**Evidencia:** [6.18.66 · L146-L170](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/synclink.h#L146-L170) y [6.18.66 · L278-L298](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/synclink.h#L278-L298); [6.18.66 · L958-L1029](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/tty/synclink_gt.c#L958-L1029), [6.18.66 · L1062-L1161](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/tty/synclink_gt.c#L1062-L1161), [6.18.66 · L2519-L2546](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/tty/synclink_gt.c#L2519-L2546).

**Verificación pendiente:** No calculados layouts y números ioctl por arquitectura mediante compilación; no equiparar macros debatidas con comandos realmente despachados ni fijar errno universal tras la retirada.

## L052-C — Eventos, esperas, GPIO y estado

**Clasificación:** retirada de contrato específico dependiente de hardware.

`MGSL_IOCWAITEVENT` recibe una máscara por puntero, comprueba los estados de señal y puede retornar inmediatamente; de no coincidir, captura contadores, habilita interrupciones de recepción cuando procede y espera de modo interrumpible. Cambios no solicitados no completan por sí mismos la espera; una reactivación sin cambios observados da -EIO. Al éxito copia la máscara resultante. `MGSL_IOCWAITGPIO` rechaza la falta de GPIO o máscara vacía después de excluir salidas, verifica coincidencia previa de al menos un pin seleccionado, o espera por condición; retorna estado y puede fallar en copia de usuario. Ambos caminos contemplan señales (-ERESTARTSYS interno). No generalizar a poll, a todas las TTY ni a cualquier controlador GPIO. Otras operaciones de GPIO, estado/estadísticas y XSYNC poseen despacho propio: las identificamos sin certificar todos sus caminos.

**Evidencia:** [6.18.66 · L287-L298](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/synclink.h#L287-L298); [6.18.66 · L2647-L2758](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/tty/synclink_gt.c#L2647-L2758), [6.18.66 · L2973-L3022](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/tty/synclink_gt.c#L2973-L3022).

**Verificación pendiente:** Sin hardware ni ensayo de carreras, señales, GPIO y resultados de syscall visibles; ERESTARTSYS es código interno y no errno público directo.

## L052-D — Personalidad HDLC de red, coexistencia TTY y autoridad

**Clasificación:** retirada del proveedor; no de HDLC general.

Bajo la combinación de configuración HDLC pertinente, el mismo proveedor puede registrar un dispositivo HDLC y ofrece `ndo_siocwandev`. `hdlcdev_ioctl` rechaza el acceso cuando el puerto TTY está abierto (-EBUSY); IF_GET_IFACE comunica IF_IFACE_SYNC_SERIAL y tamaño necesario (-ENOBUFS si insuficiente), copia datos (-EFAULT); IF_IFACE_SYNC_SERIAL exige `capable(CAP_NET_ADMIN)`, valida selección de reloj y loopback (-EINVAL) y reprograma el hardware si la interfaz de red está en uso. Otros tipos se delegan a `hdlc_ioctl`. La autoridad observada aquí corresponde al setter de red, no es afirmación de permiso universal de todos los ioctls MGSL. La pérdida de este proveedor no acredita retirada del contrato HDLC/TTY genérico: los tres encabezados contextuales consultados permanecen idénticos entre los extremos.

**Evidencia:** [6.18.66 · L81](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/tty/synclink_gt.c#L81) · [6.18.66 · L1521-L1611](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/tty/synclink_gt.c#L1521-L1611) · [6.18.66 · L1682](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/tty/synclink_gt.c#L1682) · [6.18.66 · L1724-L1745](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/tty/synclink_gt.c#L1724-L1745); contextos [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/hdlc.h) / [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/hdlc.h), [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/hdlc/ioctl.h) / [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/hdlc/ioctl.h), [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/tty.h) / [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/tty.h).

**Verificación pendiente:** No se prueba sustitución con otro adaptador, equivalencia del resto de proveedores, ni se afirma el alcance global de SIOCWANDEV.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->

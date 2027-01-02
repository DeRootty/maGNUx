# AMD PMF y Energy Model

> [Índice semántico](README.md) · [Inicio de maGNUx](../../../../../README.md) · [Manifiesto 075](lote-075.json) · [Cruce man-pages](man-pages-lote-075.md)

**02-01-2027 · Linux 6.18.66 → 7.3.10.** Contraste estático focalizado y microensayos C de cabeceras públicas, sin ejecutar kernel, netlink, ioctl, sysfs, firmware ni hardware.

## L075-A — AMD PMF: versionado por longitud

**Clasificación:** nuevo dispositivo de caracteres y consulta ioctl.

El dispositivo amdpmf_interface depende de AMD_PMF_UTIL_SUPPORT; error al registrar la interfaz no aborta probe. El ioctl codifica tamaño 8 (u64), no los 144 bytes de amd_pmf_info en la muestra x86-64. Primero lee 8 bytes, crea estructura a cero, rellena y copia min_t(size_t, user_size, sizeof(info)); size saliente es cantidad copiada, no tamaño completo disponible. No se exige longitud mínima: incluso si la longitud declarada es cero o menor que el propio campo, la lectura inicial requiere ocho bytes accesibles. Por ello la mención documental EINVAL por tamaño inválido requiere delimitación. ENOTTY para comando desconocido; EFAULT por copia. No extrapolar a compat32.

**Evidencia:** [amdpmf-interface · 7.3.10 · L1-L73](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/Documentation/ABI/testing/amdpmf-interface#L1-L73) · [amd-pmf.h · 7.3.10 · L21-L43](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/amd-pmf.h#L21-L43) · [amd-pmf.h · 7.3.10 · L177-L207](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/amd-pmf.h#L177-L207) · [util.c · 7.3.10 · L80-L109](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/platform/x86/amd/pmf/util.c#L80-L109) · [core.c · 7.3.10 · L550-L567](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/platform/x86/amd/pmf/core.c#L550-L567) · [Kconfig · 7.3.10 · L1-L42](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/platform/x86/amd/pmf/Kconfig#L1-L42) · [pmf.h · 7.3.10 · L1150-L1154](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/platform/x86/amd/pmf/pmf.h#L1150-L1154).

**Verificación pendiente:** Contrastar tamaños 0, pequeños y grandes, compat32 (conversión a size_t), headers instalados, registro fallido y manejo de errores; no ejecutar ioctl.

## L075-B — PMF: macro pública no autónoma

**Clasificación:** discrepancia reproducida de compilación focal.

Prueba C con cabeceras públicas de destino y auxiliares del host: estructura y número ioctl compilan, pero expandir AMD_PMF_FEAT_AUTO_MODE produce BIT no declarado e inicializador no constante. La cabecera incluye linux/bits.h; la variante UAPI de ambos cortes sólo declara __GENMASK, no BIT; variante interna tiene dependencias y macros privadas. Se conservan diagnóstico y fuente mínima, sin modificar Linux ni añadir shim. No es prueba de fallo de todo consumidor: herramientas pueden tener definiciones propias; falta headers_install real.

**Evidencia:** [amd-pmf.h · 7.3.10 · L17-L43](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/amd-pmf.h#L17-L43) · [bits.h · 6.18.66 · L1-L14](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/bits.h#L1-L14) · [bits.h · 7.3.10 · L1-L14](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/bits.h#L1-L14) · [bits.h · 7.3.10 · L1-L89](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/bits.h#L1-L89).

**Verificación pendiente:** Comprobar instalación de cabeceras, inclusión autónoma en consumidores C/C++, arquitectura y eventual corrección upstream.

## L075-C — PMF: datos, capacidad y vida del descriptor

**Clasificación:** nueva observación, no garantía de sincronía.

Los flags se componen de capacidades APMF y smart_pc_enabled; son datos declarados por proveedor, no prueba de ejecución de capacidades. Copia estados, térmica, actividad gráfica y BIOS desde tabla compartida y salida guardada. El trabajo TEE limpia y repuebla shbuf; metrics.c usa update_mutex para otro circuito de métricas; util.c protege sus operaciones con pmf_util_lock. No se acredita que todas las escrituras estén serializadas con la lectura ni frescura de cada dato. Open conserva puntero en private_data; unregister borra global antes de deinit. No consta aquí referencia individual a vida del dispositivo para fd ya abierto; no afirmar fallo reproducido. El ioctl focal no verifica una capacidad explícita; acceso sujeto a nodo y política del sistema.

**Evidencia:** [util.c · 7.3.10 · L23-L78](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/platform/x86/amd/pmf/util.c#L23-L78) · [util.c · 7.3.10 · L112-L154](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/platform/x86/amd/pmf/util.c#L112-L154) · [tee-if.c · 7.3.10 · L245-L280](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/platform/x86/amd/pmf/tee-if.c#L245-L280) · [tee-if.c · 7.3.10 · L624-L634](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/platform/x86/amd/pmf/tee-if.c#L624-L634) · [core.c · 7.3.10 · L569-L579](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/platform/x86/amd/pmf/core.c#L569-L579) · [metrics.c · 7.3.10 · L115-L143](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/platform/x86/amd/pmf/metrics.c#L115-L143) · [pmf.h · 7.3.10 · L995-L1055](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/platform/x86/amd/pmf/pmf.h#L995-L1055).

**Verificación pendiente:** Contrastar todos los escritores y unidades, estado sin TEE, lifetime tras unbind, exclusión y autorización efectiva; no asumir simultaneidad ni detección real.

## L075-D — Energy Model: dominios y tablas por Generic Netlink

**Clasificación:** nueva familia de consulta.

dev-energymodel versión 1: GET_PERF_DOMAINS admite consulta por ID (u32 obligatorio) y dump, GET_PERF_TABLE consulta por ID. Respuesta dominios identifica dominio, flags y CPUs; estado codifica rendimiento, frecuencia, potencia, coste y flags como u64. Tabla declara netnsok y parallel_ops, sin GENL_ADMIN_PERM en las operaciones focales; esto no acredita aislamiento de dominio ni permiso universal. Consulta calcula tamaño y luego rellena en dos recorridos con mutex de lista por recorrido; lectura tabla usa RCU. No hay instantánea interconsulta garantizada. Dump usa ctx.start de cb->args[0], pero no se aprecia actualización de cursor en callback o función focal: verificar continuación y EMSGSIZE, sin afirmar fallo observado.

**Evidencia:** [dev_energymodel.h · 7.3.10 · L1-L82](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/dev_energymodel.h#L1-L82) · [dev-energymodel.yaml · 7.3.10 · L1-L175](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/Documentation/netlink/specs/dev-energymodel.yaml#L1-L175) · [em_netlink_autogen.c · 7.3.10 · L1-L61](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/kernel/power/em_netlink_autogen.c#L1-L61) · [em_netlink_autogen.h · 7.3.10 · L1-L28](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/kernel/power/em_netlink_autogen.h#L1-L28) · [em_netlink.c · 7.3.10 · L49-L95](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/kernel/power/em_netlink.c#L49-L95) · [em_netlink.c · 7.3.10 · L123-L170](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/kernel/power/em_netlink.c#L123-L170) · [em_netlink.c · 7.3.10 · L196-L254](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/kernel/power/em_netlink.c#L196-L254) · [em_netlink.c · 7.3.10 · L280-L313](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/kernel/power/em_netlink.c#L280-L313) · [energy_model.c · 7.3.10 · L1016-L1052](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/kernel/power/energy_model.c#L1016-L1052).

**Verificación pendiente:** Contrastar registro, paginación, ID desaparecido/reutilizado, errores, permisos y namespaces con consultas no mutantes en entorno de ensayo.

## L075-E — Energy Model: unidades y notificación

**Clasificación:** modelo energético, eventos no durables.

Frecuencia en kHz; potencia del estado corresponde a una CPU o dispositivo, no necesariamente medición física actual. MICROWATTS y ARTIFICIAL distinguen escala; implementación exige uW salvo modelo artificial con get_cost. INEFFICIENT marca estado dominado en coste; SKIP_INEFFICIENCIES afecta estimación. Alta, actualización y baja producen tres eventos; alta/baja ligadas a lista, eventos envían por multicast event sólo si hay listeners en init_net, descartan ante falta de memoria o codificación y no consumen resultado multicast. No equivalen a registro garantizado ni abarcan toda política de scheduler.

**Evidencia:** [energy_model.h · 7.3.10 · L14-L40](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/energy_model.h#L14-L40) · [energy_model.h · 7.3.10 · L54-L102](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/energy_model.h#L54-L102) · [energy_model.c · 7.3.10 · L260-L280](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/kernel/power/energy_model.c#L260-L280) · [energy_model.c · 7.3.10 · L667-L687](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/kernel/power/energy_model.c#L667-L687) · [energy_model.c · 7.3.10 · L703-L731](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/kernel/power/energy_model.c#L703-L731) · [em_netlink.c · 7.3.10 · L317-L409](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/kernel/power/em_netlink.c#L317-L409) · [em_netlink.h · 7.3.10 · L1-L41](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/kernel/power/em_netlink.h#L1-L41) · [dev_energymodel.h · 7.3.10 · L20-L37](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/dev_energymodel.h#L20-L37).

**Verificación pendiente:** Verificar flags, fuentes de estimación, comportamiento con pérdida de eventos, namespaces, escala y actualización; no confundir con instrumento de medición.

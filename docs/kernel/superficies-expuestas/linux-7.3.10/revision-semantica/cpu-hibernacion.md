# CPU: diagnóstico, housekeeping e hibernación

> [Índice semántico](README.md) · [Inicio de maGNUx](../../../../../README.md) · [Manifiesto 075](lote-075.json) · [Cruce man-pages](man-pages-lote-075.md)

**02-01-2027 · Linux 6.18.66 → 7.3.10.** Contraste estático focalizado y microensayos C de cabeceras públicas, sin ejecutar kernel, netlink, ioctl, sysfs, firmware ni hardware.

## L075-J — CPPC perf_limited: diagnóstico filtrado

**Clasificación:** nuevo atributo RW con limpieza, no regulación.

Lee registro Performance Limited, pero filtra desired excursion cuando selección autónoma está habilitada; un cero no demuestra ausencia universal de throttling. Store limpia únicamente bits de máscara válida 0/1; cero devuelve éxito sin acceder. Lee y vuelve a escribir con bits seleccionados apagados: no es modificación de límite ni contador duradero, y puede coexistir con actualización de plataforma. Sólo ruta cppc-cpufreq, no todo driver de frecuencia.

**Evidencia:** [sysfs-devices-system-cpu · 7.3.10 · L330-L347](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/Documentation/ABI/testing/sysfs-devices-system-cpu#L330-L347) · [cppc_cpufreq.c · 7.3.10 · L1026-L1068](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/cpufreq/cppc_cpufreq.c#L1026-L1068) · [cppc_acpi.c · 7.3.10 · L2251-L2304](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/acpi/cppc_acpi.c#L2251-L2304).

**Verificación pendiente:** Contrastar formatos del macro RW, disponibilidad del registro, bits reservados, concurrencia firmware y limpieza; no modificar plataforma.

## L075-K — CPU housekeeping: máscara de ruido de kernel

**Clasificación:** nueva observación RO.

housekeeping muestra HK_TYPE_KERNEL_NOISE si habilitado, de lo contrario línea vacía, incluso si helper general puede devolver máscara possible. Difiere de isolated basado en HK_TYPE_DOMAIN_BOOT y de máscara dinámica de dominios; cambios de aislamiento no necesariamente se reflejan. Describe asignación de tareas de fondo con nohz_full/isolcpus=nohz, no certifica que las CPU aisladas carezcan de interrupciones ni jitter.

**Evidencia:** [sysfs-devices-system-cpu · 7.3.10 · L785-L794](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/Documentation/ABI/testing/sysfs-devices-system-cpu#L785-L794) · [cpu.c · 7.3.10 · L286-L314](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/base/cpu.c#L286-L314) · [isolation.c · 7.3.10 · L33-L78](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/kernel/sched/isolation.c#L33-L78) · [isolation.c · 7.3.10 · L135-L182](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/kernel/sched/isolation.c#L135-L182).

**Verificación pendiente:** Contrastar arquitectura, CPU hotplug, IRQ y parámetros de arranque, cpusets y máscaras; no prometer latencia.

## L075-L — Hibernación: número de hilos de compresión

**Clasificación:** nuevo sysfs y parámetro de arranque.

Default 3; compresión y descompresión calculan num_online_cpus menos uno y aplican clamp 1..valor configurado, antes de asignar recursos. Configuración no garantiza hilos desplegados ni rapidez; puede no haber compresión. Store usa unsigned long y sólo rechaza menor que 1 antes de asignar a unsigned int; en LP64 valores mayores que UINT_MAX pueden truncarse incluso a cero. Boot usa kstrtouint y restaura default si cero; show usa %d pese al unsigned. Son discrepancias estáticas del rango frente a mínimo documental, no resultado de ejecución de kernel.

**Evidencia:** [sysfs-power · 7.3.10 · L458-L472](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/Documentation/ABI/testing/sysfs-power#L458-L472) · [swap.c · 7.3.10 · L515-L525](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/kernel/power/swap.c#L515-L525) · [swap.c · 7.3.10 · L713-L725](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/kernel/power/swap.c#L713-L725) · [swap.c · 7.3.10 · L1216-L1228](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/kernel/power/swap.c#L1216-L1228) · [swap.c · 7.3.10 · L1658-L1720](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/kernel/power/swap.c#L1658-L1720) · [hibernate.c · 7.3.10 · L828-L842](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/kernel/power/hibernate.c#L828-L842) · [hibernate.c · 7.3.10 · L1033-L1044](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/kernel/power/hibernate.c#L1033-L1044).

**Verificación pendiente:** Verificar límites y formato, clamp inválido por truncamiento, concurrencia, asignación, algoritmo y compatibilidad en VM con imágenes descartables; no hibernar equipo.

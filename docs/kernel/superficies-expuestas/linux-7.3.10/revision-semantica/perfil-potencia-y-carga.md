# Perfiles de plataforma y suministro eléctrico

> [Índice semántico](README.md) · [Inicio de maGNUx](../../../../../README.md) · [Manifiesto 075](lote-075.json) · [Cruce man-pages](man-pages-lote-075.md)

**02-01-2027 · Linux 6.18.66 → 7.3.10.** Contraste estático focalizado y microensayos C de cabeceras públicas, sin ejecutar kernel, netlink, ioctl, sysfs, firmware ni hardware.

## L075-F — Perfil max-power y opciones agregadas

**Clasificación:** ampliación de vocabulario sysfs.

Nuevo perfil max-power, distinto de performance y custom. Enum y cadena del framework incorporados; operación por dispositivo delega al proveedor. Interfaz heredada intersecta elecciones (incluidas ocultas) de registrados, con filtrado especial para un dispositivo; store valida intersección y llama cada handler, sin rollback explícito de los ya aplicados si uno falla. Ciclo excluye max-power y custom y rechaza si estado actual es uno de ellos. El nombre no prueba disponibilidad de alimentación externa ni potencia obtenida; proveedores concretos pendientes.

**Evidencia:** [sysfs-class-platform-profile · 6.18.66 · L1-L48](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/Documentation/ABI/testing/sysfs-class-platform-profile#L1-L48) · [sysfs-class-platform-profile · 7.3.10 · L1-L50](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/Documentation/ABI/testing/sysfs-class-platform-profile#L1-L50) · [platform_profile.h · 6.18.66 · L1-L60](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/platform_profile.h#L1-L60) · [platform_profile.h · 7.3.10 · L1-L61](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/platform_profile.h#L1-L61) · [platform_profile.c · 7.3.10 · L40-L52](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/acpi/platform_profile.c#L40-L52) · [platform_profile.c · 7.3.10 · L230-L250](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/acpi/platform_profile.c#L230-L250) · [platform_profile.c · 7.3.10 · L281-L351](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/acpi/platform_profile.c#L281-L351) · [platform_profile.c · 7.3.10 · L433-L467](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/acpi/platform_profile.c#L433-L467) · [platform_profile.c · 7.3.10 · L510-L540](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/acpi/platform_profile.c#L510-L540).

**Verificación pendiente:** Contrastar proveedores, elecciones ocultas, alimentación, política de restauración y errores parciales; no activar perfiles.

## L075-G — Química y USB Power Delivery SPR AVS

**Clasificación:** etiquetas de clase ampliadas.

Se añaden PbAc, NiZn, RAM y ZnAr a tecnologías; no inferir que el helper genérico de device-chemistry reconozca las nuevas etiquetas (selección focal sigue hasta LiMn). Nuevos tipos PD_SPR_AVS y PD_PPS_SPR_AVS mapeados a cadenas y bitmap de TCPM; asignación depende de capacidades PPS y del estado SPR AVS de fuente asociada. Sysfs utiliza lista de tipos de proveedor y valor actual; una etiqueta de tipo/capacidad no prueba tensión, corriente o contrato activo concreto. No equivale a nueva syscall.

**Evidencia:** [sysfs-class-power · 7.3.10 · L522-L535](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/Documentation/ABI/testing/sysfs-class-power#L522-L535) · [sysfs-class-power · 7.3.10 · L670-L685](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/Documentation/ABI/testing/sysfs-class-power#L670-L685) · [power_supply.h · 7.3.10 · L79-L90](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/power_supply.h#L79-L90) · [power_supply.h · 7.3.10 · L208-L221](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/power_supply.h#L208-L221) · [power_supply_sysfs.c · 7.3.10 · L63-L75](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/power/supply/power_supply_sysfs.c#L63-L75) · [power_supply_sysfs.c · 7.3.10 · L120-L131](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/power/supply/power_supply_sysfs.c#L120-L131) · [power_supply_sysfs.c · 7.3.10 · L386-L390](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/power/supply/power_supply_sysfs.c#L386-L390) · [power_supply_core.c · 7.3.10 · L820-L834](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/power/supply/power_supply_core.c#L820-L834) · [tcpm.c · 7.3.10 · L4539-L4556](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/usb/typec/tcpm/tcpm.c#L4539-L4556) · [tcpm.c · 7.3.10 · L8801-L8814](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/usb/typec/tcpm/tcpm.c#L8801-L8814).

**Verificación pendiente:** Revisar todos los proveedores de nuevas químicas y negociación SPR AVS, unidades y estados; comprobar consumidores de strings.

## L075-H — BD71828: límite automático de entrada

**Clasificación:** nuevo atributo RW condicionado.

auto_dcin_limit lee bit de habilitación, no amperaje instantáneo. Store usa kstrtobool y update_bits, propagando error; visibilidad depende de regs->dcin_set. Lectura usa registro de descriptor, escritura constante BD71828_REG_DCIN_SET: preservar verificación de equivalencia para cada variante y no extrapolar. No se acredita control de límites físicos por software fuera de hardware compatible.

**Evidencia:** [sysfs-class-power-bd71828 · 7.3.10 · L1-L13](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/Documentation/ABI/testing/sysfs-class-power-bd71828#L1-L13) · [bd71828-power.c · 7.3.10 · L1105-L1154](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/power/supply/bd71828-power.c#L1105-L1154).

**Verificación pendiente:** Contrastar chips/registros, modelo de batería y permisos, interacción regulación; no alterar protección de carga.

## L075-I — RT9756: temporizador y modo de carga

**Clasificación:** dos atributos RW; discrepancia de valores.

Documentación lista ocho tiempos nominales en ms y cero como deshabilitado. Driver parsea entero decimal sin exigir coincidencia con lista y usa find_closest, por lo que valores intermedios se redondean. Secuencia de varias escrituras puede dejar estado parcial si una falla; no hay rollback explícito en esta ruta. Lectura obtiene habilitación y selector; no lectura de tiempo restante. operation_mode acepta bypass/div2 mediante coincidencia de cadena y escribe selector; no comprueba por sí sola el estado físico. No tratar temporizador o modo como tuning inocuo.

**Evidencia:** [sysfs-class-power-rt9756 · 7.3.10 · L1-L30](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/Documentation/ABI/testing/sysfs-class-power-rt9756#L1-L30) · [rt9756.c · 7.3.10 · L515-L617](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/power/supply/rt9756.c#L515-L617).

**Verificación pendiente:** Verificar redondeo, errores de regmap, límites y concurrencia con otro control, estado de carga y autoridad; sin modificar circuitos.

# AMD APML y HSMP: interfaces de plataforma

> [Índice semántico](README.md) · [Inicio de maGNUx](../../../../../README.md) · [Manifiesto 075](lote-075.json) · [Cruce man-pages](man-pages-lote-075.md)

**02-01-2027 · Linux 6.18.66 → 7.3.10.** Contraste estático focalizado y microensayos C de cabeceras públicas, sin ejecutar kernel, netlink, ioctl, sysfs, firmware ni hardware.

## L075-M — APML SB-TSI: nuevo ioctl y separación hwmon

**Clasificación:** nueva interfaz de registro de sensor.

Microensayo apml_tsi_xfer_msg 4/1 y pad offset 3; cuatro ioctl y estructuras SBRMI muestreados permanecen iguales. El ioctl TSI nuevo valida pad=0 y dirección booleana, transferencia serializada y ENODEV si detached; copia de vuelta sólo lectura exitosa. Nodo 0600; no se acredita acceso universal ni whitelist de registros en esta ruta. Driver I2C/I3C registra misc y auxiliar hwmon, referencia kref por descriptor, retirada marca detached. Hwmon antiguo suministraba temperatura por otra interfaz; ahora comparte helper de transferencia con control raw. Distinguir acceso de lectura/escritura de configuración segura del sensor.

**Evidencia:** [amd-apml.h · 6.18.66 · L1-L152](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/misc/amd-apml.h#L1-L152) · [amd-apml.h · 7.3.10 · L1-L175](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/misc/amd-apml.h#L1-L175) · [tsi-core.c · 7.3.10 · L89-L207](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/misc/amd-sbi/tsi-core.c#L89-L207) · [tsi.c · 7.3.10 · L45-L60](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/misc/amd-sbi/tsi.c#L45-L60) · [tsi.c · 7.3.10 · L99-L128](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/misc/amd-sbi/tsi.c#L99-L128) · [tsi.c · 7.3.10 · L175-L210](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/misc/amd-sbi/tsi.c#L175-L210) · [tsi-core.h · 7.3.10 · L1-L29](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/misc/amd-sbi/tsi-core.h#L1-L29) · [sbtsi_temp.c · 7.3.10 · L65-L95](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/hwmon/sbtsi_temp.c#L65-L95) · [sbtsi_temp.c · 6.18.66 · L1-L263](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/hwmon/sbtsi_temp.c#L1-L263).

**Verificación pendiente:** Validar I2C/I3C, lifecycle open/unbind, permisos, compat32, interacción hwmon, restricciones de registro y cambios fuera de banda; no ejecutar transferencias.

## L075-N — HSMP: comandos y naturaleza de respuesta

**Clasificación:** ampliación de tabla, compatibilidad de número no de semántica.

Microensayo compara descriptores: 12 IDs activos incorporados (dos antes reservados y diez al final); tres anteriores pasan SET a SET_GET y de cero a una palabra de respuesta; dirección DRAM de métricas pasa de dos a tres. hsmp_message 44/4, args offset 8, socket offset 40, ioctl común y tabla métrica 1404/4 sin cambio muestreado. Implementación exige num_args exacto y response_sz no mayor al descriptor (base exigía igualdad para SET/GET, ya usaba máximo para SET_GET). FD sólo lectura acepta GET y SET_GET marcado como consulta; sólo escritura rechaza consultas; ambos permiten ambos. Se sanea ID e índice antes de acceso. Los comandos definidos no acreditan firmware compatible ni disponibilidad de todos.

**Evidencia:** [amd_hsmp.h · 6.18.66 · L1-L477](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/arch/x86/include/uapi/asm/amd_hsmp.h#L1-L477) · [amd_hsmp.h · 7.3.10 · L1-L667](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/arch/x86/include/uapi/asm/amd_hsmp.h#L1-L667) · [hsmp.c · 6.18.66 · L169-L200](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/platform/x86/amd/hsmp/hsmp.c#L169-L200) · [hsmp.c · 7.3.10 · L185-L213](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/platform/x86/amd/hsmp/hsmp.c#L185-L213) · [hsmp.c · 7.3.10 · L341-L420](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/platform/x86/amd/hsmp/hsmp.c#L341-L420).

**Verificación pendiente:** Validar PPR y compatibilidad por protocolo, descriptor y modo fd, errores de firmware, consumidores históricos; no enviar comandos.

## L075-O — HSMP: telemetría de tamaño variable

**Clasificación:** nuevo ioctl con salida indirecta.

hsmp_telemetry_data 16/4 bajo pack(4), offsets 0/8/12/14; ioctl codifica escritura de request (16), pero salida va al puntero u64. Exige fd con lectura, reservado cero, socket/mapeo válidos y 0 < tamaño <= tabla; copia prefijo si menor, no escribe longitud de vuelta. rwsem protege lookup y lectura de tabla; mutex serializa fill-and-copy por socket, libera rwsem antes de copiar a usuario. Tamaño viene de tercera palabra firmware si no cero o sizeof tabla v6 en fallback. ACPI mantiene metrics_bin visible para v7+, read responde EOPNOTSUPP distinto de ausencia; ruta legacy plat declara tamaño fijo. No prueba coherencia total del firmware ni ABI completa 32-bit.

**Evidencia:** [amd_hsmp.h · 7.3.10 · L1-L667](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/arch/x86/include/uapi/asm/amd_hsmp.h#L1-L667) · [hsmp.c · 7.3.10 · L434-L539](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/platform/x86/amd/hsmp/hsmp.c#L434-L539) · [hsmp.c · 7.3.10 · L547-L591](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/platform/x86/amd/hsmp/hsmp.c#L547-L591) · [hsmp.c · 7.3.10 · L630-L683](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/platform/x86/amd/hsmp/hsmp.c#L630-L683) · [acpi.c · 7.3.10 · L273-L308](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/platform/x86/amd/hsmp/acpi.c#L273-L308) · [plat.c · 7.3.10 · L87-L107](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/platform/x86/amd/hsmp/plat.c#L87-L107) · [hsmp.h · 7.3.10 · L45-L57](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/platform/x86/amd/hsmp/hsmp.h#L45-L57).

**Verificación pendiente:** Revisar protocolos y tamaños firmware, mapeo/lifetime, privilegios y compat32, coherencia, carreras, errores de copia y compatibilidad de herramientas; sin hardware.

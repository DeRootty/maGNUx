# Credenciales, dumpability y estado de ejecución

> [Índice de revisión](README.md) · [Diferencial general](../README.md) · [Manifiesto del lote 009](lote-009.json)

**6.18.66 → 7.3.10**, revisiones `2c7bb1d0212c23234a9f85123eb7a36eecc76776` y `ea5adf2e9e933a41805de530979d773340ee0cc0`. Cotejo estático de contratos seleccionados. Las estructuras internas se citan como evidencia de efectos en las interfaces públicas, no constituyen una API pública por sí mismas. No se ha compilado ni ejecutado el kernel.

## 1. Estado que condiciona la autorización

Complemento de [ptrace (lote 008)](ptrace.md). Los valores públicos de PR_GET_DUMPABLE/PR_SET_DUMPABLE permanecen: 0 (OFF), 1 (OWNER), 2 (ROOT); PR_SET_DUMPABLE solo acepta 0 y 1 en ambos cortes. El estado pasa del mm al objeto task_exec_state, que incluye también una referencia al user namespace asociado a la ejecución. El estado se copia al crear una tarea sin CLONE_VM y se comparte por referencia con CLONE_VM. Exec prepara un nuevo estado y lo instala en la transición; would_dump puede seleccionar un antecesor del user namespace cuando el ejecutable no es legible. No debe identificarse incondicionalmente ese namespace con el de las credenciales presentes.

En commit_creds se mantiene la condición basada en cambios de euid, egid, fsuid, fsgid o !cred_cap_issubset(old,new); si hay mm se actualiza dumpability conforme a suid_dumpable, se limpia pdeath_signal y se conserva la barrera de ordenamiento de la transición. Cambia el destino de la actualización: task_exec_state en lugar del mm. Estos caminos afectan indirectamente a las syscalls de identidad que instalan credenciales y a PR_SET/GET_DUMPABLE, no implican una modificación de sus prototipos. El caso sin mm debe considerarse de manera separada: el estado de ejecución conserva información que anteriormente se obtenía del mm o de un fallback.

## 2. Comunicaciones y capacidades

La [cabecera UAPI de capacidades](capability.md) no introduce números nuevos por el diferencial editorial revisado. En security/commoncap.c se centraliza la comprobación de root representable en el namespace actual mediante vfsuid_root_in_currentns; equivalencia localizada de la prueba cotejada, no de toda la política. capable_noaudit aparece como helper interno de capacidad en init_user_ns; no es una syscall ni concede una capacidad nueva. Cambios del fundamento de autorización se observan en [setns](namespaces-visibilidad.md), [procfs](procfs.md) y [acceso entre procesos](acceso-entre-procesos.md). La numeración de CAP_* no basta para decidir qué operación está autorizada.

## 3. Coredump: ruta, estado y observación

- El valor de dumpability empleado para el formato %d se obtiene del nuevo estado/snapshot; se mantienen los valores numéricos. El filtro de regiones de volcado permanece asociado a las opciones del mm.
- En la ruta de volcado privilegiado a fichero, antes se abría desde la raíz de init_task.fs mediante file_open_root; ahora se emplea scoped_with_init_fs y filp_open. userspace_init_fs conserva una referencia al fs inicial del PID 1 de usuario y no es una garantía de seguimiento de cualquier posterior sustitución de fs por PID 1. Se requiere una ruta absoluta en la modalidad segura; no se presume equivalencia de resolución en todos los escenarios de raíz, montaje y carreras.
- Nueva traza coredump:coredump (sig y comm en include/trace/events/coredump.h); la llamada ocurre al iniciar el procedimiento de volcado tras sus comprobaciones preliminares y antes de resolver el nombre. Registrar este evento no acredita la creación de un fichero ni el éxito de un volcado por tubería. Disponibilidad condicionada a configuración de trazado y permisos de tracefs.

## 4. Validación pendiente

Contrastar cambios de identidad real/efectiva/fs, pérdida de conjuntos de capacidades, exec de binario no legible por el ejecutor, transición setuid/setgid, PR_GET/SET_DUMPABLE, fork y CLONE_VM, sin mm y namespace anidado. Verificar pdeath_signal y decisiones de los consumidores, con y sin LSM. Validar core_pattern, %d, filesystem de resolución, filtros, signo de fallo y correlación del evento con el resultado. No se declara seguridad adicional del conjunto ni se asignan anillos maGNUx.

**Adenda lote 010:** [exec e identidad](exec-identidad.md) y [ELF/coredump](elf-coredump.md) amplían los efectos de la transición, el contexto de limpieza, avisos y diferencias de identidad; mantienen pendientes las pruebas de ejecución.

## Fuentes primarias fijadas

- `kernel/cred.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/kernel/cred.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/kernel/cred.c)
- `kernel/sys.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/kernel/sys.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/kernel/sys.c)
- `kernel/fork.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/kernel/fork.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/kernel/fork.c)
- `kernel/exec_state.c`: 6.18.66: ruta ausente · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/kernel/exec_state.c)
- `include/linux/sched/exec_state.h`: 6.18.66: ruta ausente · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/sched/exec_state.h)
- `include/linux/sched/coredump.h`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/sched/coredump.h) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/sched/coredump.h)
- `fs/exec.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/fs/exec.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/exec.c)
- `security/commoncap.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/security/commoncap.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/security/commoncap.c)
- `kernel/capability.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/kernel/capability.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/kernel/capability.c)
- `include/uapi/linux/capability.h`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/capability.h) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/capability.h)
- `fs/coredump.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/fs/coredump.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/coredump.c)
- `include/trace/events/coredump.h`: 6.18.66: ruta ausente · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/trace/events/coredump.h)
- `include/linux/fs_struct.h`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/fs_struct.h) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/fs_struct.h)
- `fs/fs_struct.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/fs/fs_struct.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/fs_struct.c)

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->

# ptrace: estado de ejecución, dumpability, autoreap y cabecera x86

> [Índice de revisión](README.md) · [Diferencial general](../README.md) · [Evidencia lote 008](lote-008.json)

**Comparación:** Linux vanilla 6.18.66 → 7.3.10, commits `2c7bb1d0212c23234a9f85123eb7a36eecc76776` → `ea5adf2e9e933a41805de530979d773340ee0cc0`. Cotejo estático de contratos seleccionados; no prueba de ejecución, certificación de seguridad ni revisión exhaustiva de todas las arquitecturas. Las API internas se citan como evidencia y no se catalogan como API pública por sí solas.

## 1. La cabecera no basta

include/uapi/linux/ptrace.h conserva exactamente el blob `5f8ef615675230833e2f7895d09d32dbe6ea1288`. arch/x86/kernel/ptrace.c también tiene blob idéntico. Pero kernel/ptrace.c modifica el fundamento de comprobación de accesos.

En arch/x86/include/uapi/asm/ptrace-abi.h se mueve la condición __ASSEMBLER__ || __FRAME_OFFSETS para envolver los offsets de registros y FRAME_SIZE de ambas ramas de arquitectura. Antes los offsets i386 y FRAME_SIZE eran visibles también desde C sin esas macros; ahora no. Los valores cuando están definidos y los números PTRACE_* se conservan. Es cambio de superficie de inclusión C, no renumeración de peticiones ni prueba de modificación del frame real. Verificar compilación de consumidores directos de esas macros i386/amd64; no confundir cabecera UAPI instalada con símbolos de libc.

## 2. Autorización en cada acceso

| Comprobación | 6.18.66 | 7.3.10 |
|---|---|---|
| Acceso a memoria por ptracer registrado | tsk->ptrace, parent y estado dumpable de mm; capacidad en mm->user_ns | ptrace_parent(tsk)==current y estado dumpable de task_exec_state, o ptracer_capable en su user_ns |
| Comprobación dumpability en acceso inicial | mm y get_dumpable; fallback user_dumpable / init_user_ns si no hay mm | task_exec_state accesible con RCU; TASK_DUMPABLE_OWNER o capacidad en exec_state->user_ns |
| PR_GET/SET_DUMPABLE | Lee/modifica el estado en mm | Lee/modifica task_exec_state; admite los mismos modos de usuario OFF=0 y OWNER=1 que antes |

El nuevo objeto task_exec_state conserva dumpable y referencia al espacio de nombres de usuario, desacoplados de la presencia de mm. Se consulta bajo RCU, se copia para clone sin CLONE_VM y se comparte por referencia entre hermanos CLONE_VM conforme al nuevo código. El cambio en la fuente de decisión es relevante especialmente al desaparecer mm o cambiar estado de ejecución; no se afirma que todas las decisiones efectivas difieran. Se elimina el antiguo fallback directo a init_user_ns cuando no había mm en la comprobación dumpability revisada.

El nuevo ptracer_access_allowed hace comprobación ligera por acceso; no vuelve a ejecutar todos los hooks LSM ni pruebas de credenciales de attach. No significa que se eliminen las comprobaciones del attach: __ptrace_may_access conserva controles de credenciales y security_ptrace_access_check. Pérdida de dumpability y capacidades, estado sin mm, cambios de credenciales, ejecución concurrente, namespaces y accesos por arquitectura son escenarios separados. No certificar protección ni presumir permisos nuevos.

En ptrace_access_vm si no se autoriza el acceso devuelve 0 bytes; en peticiones de peek/poke la traducción a error depende del llamador. No asignar EPERM universalmente por esta función. La autorización del ptracer se basa también en credenciales registradas para ptrace según ptracer_capable; no sustituir por una prueba simplista de UID.

## 3. Autoreap y estado RSEQ

En ruta de desvinculación de proceso zombie trazado, para líder sin otros hilos cuyo padre real está en el grupo del trazador, se suma a la prueba ignoring_children la condición p->signal->autoreap; en tal caso se despierta al padre y marca EXIT_DEAD. Cambio asociado a [CLONE_AUTOREAP](procesos.md): posible modificación observable de la persistencia del zombie después de detach o salida de trazador. No extrapolar a todos los wait ni a todo padre. Pruebas pendientes.

PTRACE_GET_RSEQ_CONFIGURATION pasa a leer task->rseq.usrptr, len y sig del objeto RSEQ reorganizado, conserva campos públicos de pointer, size y signature en el código examinado. Es refactor de acceso; faltan pruebas con nuevas modalidades de RSEQ documentadas en [prctl](prctl.md). No se declara nueva petición PTRACE.

## 4. Matriz de verificación pendiente

Probar attach y accesos posteriores en tarea dumpable/no dumpable, cambio por PR_SET_DUMPABLE, transición exec, namespace de usuario distinto y con/sin capacidad apropiada, caso sin mm donde proceda, CLONE_VM y fork, credenciales del trazador y política LSM. Comprobar errores observables por tipo de petición y consumidores indirectos de ptrace_may_access (procfs, perf y otras interfaces) en un lote dedicado. Revisar detach y wait con autoreap y parent/tracer separados. Compilar ejemplos de macros x86 con y sin condiciones de preprocesador. No se ha cambiado el kernel ni aplicado una política de maGNUx.

**Adenda lote 009:** [credenciales y dumpability](credenciales-dumpability.md), [consumidores indirectos](acceso-entre-procesos.md) y [procfs](procfs.md) identifican controles locales y efectos adicionales; las pruebas de la matriz siguen pendientes.

## Fuentes primarias fijadas

- [include/uapi/linux/ptrace.h (6.18.66)](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/ptrace.h) · [include/uapi/linux/ptrace.h (7.3.10)](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/ptrace.h)
- [arch/x86/include/uapi/asm/ptrace-abi.h (6.18.66)](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/arch/x86/include/uapi/asm/ptrace-abi.h) · [arch/x86/include/uapi/asm/ptrace-abi.h (7.3.10)](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/arch/x86/include/uapi/asm/ptrace-abi.h)
- [kernel/ptrace.c (6.18.66)](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/kernel/ptrace.c) · [kernel/ptrace.c (7.3.10)](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/kernel/ptrace.c)
- [arch/x86/kernel/ptrace.c (6.18.66)](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/arch/x86/kernel/ptrace.c) · [arch/x86/kernel/ptrace.c (7.3.10)](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/arch/x86/kernel/ptrace.c)
- [include/linux/sched/exec_state.h (7.3.10)](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/sched/exec_state.h)
- [kernel/exec_state.c (7.3.10)](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/kernel/exec_state.c)
- [kernel/fork.c (6.18.66)](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/kernel/fork.c) · [kernel/fork.c (7.3.10)](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/kernel/fork.c)
- [fs/exec.c (6.18.66)](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/fs/exec.c) · [fs/exec.c (7.3.10)](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/exec.c)
- [kernel/sys.c (6.18.66)](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/kernel/sys.c) · [kernel/sys.c (7.3.10)](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/kernel/sys.c)
- [include/linux/sched/coredump.h (6.18.66)](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/sched/coredump.h) · [include/linux/sched/coredump.h (7.3.10)](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/sched/coredump.h)

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->

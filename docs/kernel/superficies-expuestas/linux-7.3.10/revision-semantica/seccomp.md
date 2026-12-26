# seccomp: equivalencia localizada y efecto de la nueva firma BPF

> [Índice de revisión](README.md) · [Diferencial general](../README.md) · [Evidencia lote 007](lote-007.json)

**Comparación:** Linux vanilla 6.18.66 → 7.3.10, commits `2c7bb1d0212c23234a9f85123eb7a36eecc76776` → `ea5adf2e9e933a41805de530979d773340ee0cc0`. Cotejo estático de contratos seleccionados; no prueba de ejecución ni certificación de seguridad. Las API internas son evidencia, no superficie pública.

## 1. UAPI y decisión de entrada

La cabecera include/uapi/linux/seccomp.h tiene el mismo blob `dbfc9b37fcaee47e0d9c0431abd32797a4a52d1d` en ambas revisiones. No se detecta por esta evidencia una nueva operación, flag o cambio de estructura pública. La revisión de kernel/seccomp.c identifica cambio de convención interna: de int __secure_computing y retornos de __seccomp_filter (0 permitir, -1 omitir) a bool __seccomp_permit_syscall y bool __seccomp_filter (true permitir, false omitir). La entrada común nueva prueba la negación del resultado booleano y retorna sin permiso de entrada cuando es falso. Se observan asimismo sustituciones de asignación de memoria por kzalloc_obj; no se identifica diferencia de semántica de usuario por esas sustituciones.

| Acción | 6.18.66 | 7.3.10 | Cotejo de rama |
|---|---|---|---|
| ALLOW / LOG | 0 | true | Conserva ejecución y registro cuando procede |
| ERRNO / TRAP | -1 | false | Conserva establecimiento de error/señal y omisión |
| TRACE | reevalúa después del trazador | reevalúa y devuelve booleano | Conserva reevaluación |
| USER_NOTIF | según decisión de notificación | según decisión de notificación | Misma decisión de permitir/omitir en rama revisada |
| KILL_THREAD / KILL_PROCESS | -1, manejos previos de terminación | false, manejos previos de terminación | Misma lógica observada |

Los caminos strict y PT_SUSPEND_SECCOMP conservan el sentido de permiso cuando no se termina el proceso. Se mantiene la precedencia de ptrace antes de seccomp en la ruta común observada; esa declaración no certifica todas las arquitecturas, auditoría o puntos de entrada. No se identifica ruptura de contrato en la porción cotejada; no se afirma equivalencia global ni seguridad demostrada.

## 2. Cambio indirecto por bpf()

La estructura seccomp_data ya dispone de args[6]. populate_seccomp_data recoge los argumentos de los registros usando syscall_get_arguments, antes de que la implementación bpf limpie BPF_COMMON_ATTRS. Un filtro sobre nr solamente no distingue comandos, y uno que compare cmd con un valor exacto puede rechazar justificadamente el comando con el bit añadido. La superficie a considerar incluye ahora los argumentos 3 y 4 (numeración desde 0) de bpf cuando el bit está activo; sin él se ignoran en el despacho aunque seccomp puede ver sus valores de registro. Filtros de la ABI antigua no quedan automáticamente actualizados. La política no debe deducir autorización para el comando ampliado de la conservación del número, ni considerar privilegios concedidos por el mero permiso del filtro.

Seccomp no inspecciona el contenido apuntado por uattr o uattr_common por el simple acceso a seccomp_data. La decisión basada en registro no sustituye validación de estructuras, permisos de BPF, LSM, ni las restricciones específicas de [io_uring](io-uring-restricciones.md). Los comandos y flags nuevos, incluidos los de mapas, requieren clasificación independiente. No se ha establecido una evasión de seccomp ni una nueva concesión automática de autoridad.

## 3. Verificación pendiente

Matriz de ALLOW/LOG/ERRNO/TRAP/TRACE/USER_NOTIF y strict por kernel y arquitectura, incluyendo modificación por ptrace en entorno aislado, regla sobre cmd exacto y regla explícita sobre el nuevo indicador para la operación diagnóstica, inspección de argumentos y contraste de resultados. La comparación se limita a fuentes; falta ejecución y revisión de integración con auditoría y ptrace.

## Fuentes primarias fijadas

- [include/uapi/linux/seccomp.h (6.18.66)](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/seccomp.h) · [include/uapi/linux/seccomp.h (7.3.10)](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/seccomp.h)
- [include/linux/seccomp.h (6.18.66)](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/seccomp.h) · [include/linux/seccomp.h (7.3.10)](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/seccomp.h)
- [kernel/seccomp.c (6.18.66)](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/kernel/seccomp.c) · [kernel/seccomp.c (7.3.10)](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/kernel/seccomp.c)
- [kernel/entry/common.c (6.18.66)](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/kernel/entry/common.c) · [kernel/entry/common.c (7.3.10)](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/kernel/entry/common.c)
- [include/linux/entry-common.h (6.18.66)](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/entry-common.h) · [include/linux/entry-common.h (7.3.10)](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/entry-common.h)
- [kernel/bpf/syscall.c (6.18.66)](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/kernel/bpf/syscall.c) · [kernel/bpf/syscall.c (7.3.10)](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/kernel/bpf/syscall.c)

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->

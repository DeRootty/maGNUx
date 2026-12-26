# Acceso entre procesos: consumidores del estado de ejecución

> [Índice de revisión](README.md) · [Diferencial general](../README.md) · [Manifiesto del lote 009](lote-009.json)

**6.18.66 → 7.3.10**, revisiones `2c7bb1d0212c23234a9f85123eb7a36eecc76776` y `ea5adf2e9e933a41805de530979d773340ee0cc0`. Cotejo estático de contratos seleccionados. Las estructuras internas se citan como evidencia de efectos en las interfaces públicas, no constituyen una API pública por sí mismas. No se ha compilado ni ejecutado el kernel.

## 1. Comprobaciones conservadas y fundamento modificado

La ruta __ptrace_may_access continúa evaluando credenciales y hooks LSM; su acceso al estado de dumpability y al namespace de ejecución ha cambiado (véase [ptrace](ptrace.md) y [credenciales](credenciales-dumpability.md)). Por tanto, un consumidor con blob idéntico no demuestra equivalencia de decisión final.

| Consumidor | Comprobación local en ambas revisiones | Denegación local / alcance |
|---|---|---|
| process_vm_readv / process_vm_writev | mm_access, PTRACE_MODE_ATTACH_REALCREDS; blob mm/process_vm_access.c idéntico | EACCES de mm_access traducido a EPERM; errores de memoria o ausencia de mm por separado |
| pidfd_getfd | __pidfd_fget, PTRACE_MODE_ATTACH_REALCREDS | EPERM si falla ptrace; EBADF/ESRCH en las rutas pertinentes de descriptor ausente/tarea en salida |
| kcmp | PTRACE_MODE_READ_REALCREDS sobre ambas tareas | EPERM si falla cualquiera; KCMP_FS se revisa aparte |
| setns(pidfd, flags) | validate_nsset, PTRACE_MODE_READ_REALCREDS | EPERM por esta decisión; siguen los controles por tipo de namespace |
| /proc/PID/mem | proc_mem_open, PTRACE_MODE_ATTACH_FSCREDS | EACCES de mm_access si no autorizado; otras condiciones pueden devolver otros resultados |
| /proc/PID/maps, smaps, pagemap | proc_mem_open, PTRACE_MODE_READ_FSCREDS | EACCES de mm_access en esta denegación; formatos y rendimiento no cubiertos por esta comprobación |
| /proc/PID/ns/* | PTRACE_MODE_READ_FSCREDS en la resolución del enlace | EACCES en esa comprobación; fs/proc/namespaces.c conserva blob |
| /proc/PID/{cwd,root,exe} | PTRACE_MODE_READ_FSCREDS al resolver/enlazar | EACCES por denegación; cwd y root se revisan aparte |
| /proc/PID/fdinfo | PTRACE_MODE_READ_FSCREDS y comprobaciones genéricas de permisos | No implica autorización global de lectura |
| hidepid en procfs | PTRACE_MODE_READ_FSCREDS en los modos aplicables; excepciones de grupo según configuración | Depende de modo, operación y filtros de visibilidad |

mm_access conserva la decisión examinada: acceso si mm es propio, comprobación ptrace o alternativa perfmon_capable para modo de lectura, no para ATTACH. La falta de mm se resuelve antes. Esta tabla identifica controles locales, no enumera todos los errno ni garantiza la misma autoridad efectiva. REALCREDS y FSCREDS deben mantenerse diferenciadas.

## 2. Vista de fs: KCMP_FS y procfs

7.3.10 distingue task->real_fs del fs de trabajo que el kernel puede sustituir temporalmente con scoped_with_init_fs. En KCMP_FS se comparan las referencias real_fs en vez de fs; /proc/PID/cwd y root usan real_fs del objetivo y /proc/PID/status toma Umask de real_fs. Ello evita identificar un contexto temporal interno como el contexto real de la tarea en las rutas examinadas. Sin sustitución de fs no se deduce diferencia observable. No se declara una equivalencia completa de kcmp, ni de todos los campos de status.

## 3. Pruebas de cruce

Probar cada consumidor con UID/GID equivalentes y distintos, REALCREDS/FSCREDS divergentes, dumpability 0/1/2 según configuración, CAP_SYS_PTRACE en namespace pertinente o no, CAP_PERFMON para las rutas de lectura, LSM y target en salida. Distinguir acceso a descriptor, memoria, nombres y metadatos. Para KCMP_FS comprobar CLONE_FS, separación de fs y contextos temporales; para procfs contrastar hidepid (incluidas excepciones), modos del montaje y symlinks. No se ha ejecutado esta matriz.

## Fuentes primarias fijadas

- `kernel/ptrace.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/kernel/ptrace.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/kernel/ptrace.c)
- `kernel/fork.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/kernel/fork.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/kernel/fork.c)
- `mm/process_vm_access.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/mm/process_vm_access.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/mm/process_vm_access.c)
- `kernel/pid.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/kernel/pid.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/kernel/pid.c)
- `kernel/kcmp.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/kernel/kcmp.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/kernel/kcmp.c)
- `kernel/nsproxy.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/kernel/nsproxy.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/kernel/nsproxy.c)
- `fs/proc/base.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/fs/proc/base.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/proc/base.c)
- `fs/proc/task_mmu.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/fs/proc/task_mmu.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/proc/task_mmu.c)
- `fs/proc/namespaces.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/fs/proc/namespaces.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/proc/namespaces.c)
- `fs/proc/fd.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/fs/proc/fd.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/proc/fd.c)
- `fs/proc/array.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/fs/proc/array.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/proc/array.c)
- `include/linux/fs_struct.h`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/fs_struct.h) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/fs_struct.h)
- `fs/fs_struct.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/fs/fs_struct.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/fs_struct.c)

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->

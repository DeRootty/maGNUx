# Control de sistema, hardware y observación
> [Volver a la guía de syscalls](README.md) · [Interfaz externa](../README.md) · [Manifiesto de fuentes](fuentes-man-pages.md)

**17-12-2026. Repertorio funcional en castellano asistido por IA.** Guía rápida de lectura para auditoría; las páginas completas se enlazan desde cada entrada con manual asociado. Números y destinos: tablas x86 del árbol Linux v6.18.66. Las declaraciones enlazadas proceden de cabeceras internas de la fuente y sirven solo para reconocer argumentos y tipos del punto de entrada; no son prototipos públicos en C ni instrucciones de ensamblador. Las variantes de una familia conservan cada nombre; las descripciones compartidas distinguen las variantes cuando corresponde.

Las menciones a errno y CAP_* se extraen del texto original de la página asociada (puede abarcar varias variantes, describir libc o citar capacidades por otros motivos); no prueban cada error, requisito o retorno en esta ABI o configuración. No se indican valores de retorno sin verificar. Sin destino explícito o sys_ni_syscall = entrada histórica/no operativa según la tabla, no funcionalidad acreditada. No se presupone autorización de xuped.

## _sysctl

Acceso binario histórico a parámetros del sistema; sustituido por interfaces como procfs.

- **Entradas de tabla:** [64 156](../original/arch/x86/entry/syscalls/syscall_64.tbl#L168) → `sys_ni_syscall`; [i386 149](../original/arch/x86/entry/syscalls/syscall_32.tbl#L164) → `sys_ni_syscall`.
- **Manual original 6.20:** [man/man2/sysctl.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/sysctl.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EACCES`, `EFAULT`, `ENOTDIR`, `EPERM`.
- **Declaración:** sin coincidencia directa en las tres cabeceras cotejadas; consultar destino de tabla y fuente aplicable.
- **[Manual completo en castellano (borrador automático)](manual-es/sysctl.md)**.

## bdflush

Interfaz antigua vinculada a escritura de búferes sucios; obsoleta/eliminada.

- **Entradas de tabla:** [i386 134](../original/arch/x86/entry/syscalls/syscall_32.tbl#L149) → `sys_ni_syscall`.
- **Manual original 6.20:** [man/man2/bdflush.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/bdflush.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `ENOSYS`.
- **Declaración:** sin coincidencia directa en las tres cabeceras cotejadas; consultar destino de tabla y fuente aplicable.
- **[Manual completo en castellano (borrador automático)](manual-es/bdflush.md)**.

## bpf

Opera sobre objetos, mapas, programas y otros recursos BPF según comando.

- **Entradas de tabla:** [common 321](../original/arch/x86/entry/syscalls/syscall_64.tbl#L333) → `sys_bpf`; [i386 357](../original/arch/x86/entry/syscalls/syscall_32.tbl#L372) → `sys_bpf`.
- **Manual original 6.20:** [man/man2/bpf.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/bpf.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EACCES`, `EAGAIN`, `EBADF`, `EFAULT`, `EINVAL`, `ENOENT`, `ENOMEM`, `EPERM`.
- **Capacidades mencionadas en la página (no requisitos exhaustivos):** `CAP_SYS_ADMIN`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:940`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L940) — `asmlinkage long sys_bpf(int cmd, union bpf_attr __user *attr, unsigned int size);`.
- **[Manual completo en castellano (borrador automático)](manual-es/bpf.md)**.

## create_module

Interfaz histórica para preparar un módulo cargable; eliminada.

- **Entradas de tabla:** [64 174](../original/arch/x86/entry/syscalls/syscall_64.tbl#L186) → sin destino explícito; [i386 127](../original/arch/x86/entry/syscalls/syscall_32.tbl#L142) → sin destino explícito.
- **Manual original 6.20:** [man/man2/create_module.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/create_module.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EEXIST`, `EFAULT`, `EINVAL`, `ENOMEM`, `ENOSYS`, `EPERM`.
- **Capacidades mencionadas en la página (no requisitos exhaustivos):** `CAP_SYS_MODULE`.
- **Declaración:** sin coincidencia directa en las tres cabeceras cotejadas; consultar destino de tabla y fuente aplicable.
- **[Manual completo en castellano (borrador automático)](manual-es/create_module.md)**.

## delete_module

Solicita descargar un módulo del kernel según condiciones e indicadores.

- **Entradas de tabla:** [common 176](../original/arch/x86/entry/syscalls/syscall_64.tbl#L188) → `sys_delete_module`; [i386 129](../original/arch/x86/entry/syscalls/syscall_32.tbl#L144) → `sys_delete_module`.
- **Manual original 6.20:** [man/man2/delete_module.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/delete_module.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EBUSY`, `EFAULT`, `ENOENT`, `EPERM`, `EWOULDBLOCK`.
- **Capacidades mencionadas en la página (no requisitos exhaustivos):** `CAP_SYS_MODULE`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:608`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L608) — `asmlinkage long sys_delete_module(const char __user *name_user, unsigned int flags);`.
- **[Manual completo en castellano (borrador automático)](manual-es/delete_module.md)**.

## finit_module

Solicita cargar un módulo del kernel desde memoria o descriptor, respectivamente.

- **Entradas de tabla:** [common 313](../original/arch/x86/entry/syscalls/syscall_64.tbl#L325) → `sys_finit_module`; [i386 350](../original/arch/x86/entry/syscalls/syscall_32.tbl#L365) → `sys_finit_module`.
- **Manual original 6.20:** [man/man2/init_module.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/init_module.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EBADF`, `EBADMSG`, `EBUSY`, `EEXIST`, `EFAULT`, `EFBIG`, `EINVAL`, `ENOEXEC`, `ENOKEY`, `ENOMEM`, `EOPNOTSUPP`, `EPERM`, `ETXTBSY`.
- **Capacidades mencionadas en la página (no requisitos exhaustivos):** `CAP_SYS_MODULE`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:924`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L924) — `asmlinkage long sys_finit_module(int fd, const char __user *uargs, int flags);`.
- **[Manual completo en castellano (borrador automático)](manual-es/init_module.md)**.

## get_kernel_syms

Interfaz histórica para obtener símbolos exportados del kernel/módulos; eliminada.

- **Entradas de tabla:** [64 177](../original/arch/x86/entry/syscalls/syscall_64.tbl#L189) → sin destino explícito; [i386 130](../original/arch/x86/entry/syscalls/syscall_32.tbl#L145) → sin destino explícito.
- **Manual original 6.20:** [man/man2/get_kernel_syms.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/get_kernel_syms.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `ENOSYS`.
- **Declaración:** sin coincidencia directa en las tres cabeceras cotejadas; consultar destino de tabla y fuente aplicable.
- **[Manual completo en castellano (borrador automático)](manual-es/get_kernel_syms.md)**.

## getrandom

Obtiene bytes aleatorios del kernel con condiciones regidas por indicadores.

- **Entradas de tabla:** [common 318](../original/arch/x86/entry/syscalls/syscall_64.tbl#L330) → `sys_getrandom`; [i386 355](../original/arch/x86/entry/syscalls/syscall_32.tbl#L370) → `sys_getrandom`.
- **Manual original 6.20:** [man/man2/getrandom.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/getrandom.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EAGAIN`, `EFAULT`, `EINTR`, `EINVAL`, `ENOSYS`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:937`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L937) — `asmlinkage long sys_getrandom(char __user *buf, size_t count, unsigned int flags);`.
- **[Manual completo en castellano (borrador automático)](manual-es/getrandom.md)**.

## init_module

Solicita cargar un módulo del kernel desde memoria o descriptor, respectivamente.

- **Entradas de tabla:** [common 175](../original/arch/x86/entry/syscalls/syscall_64.tbl#L187) → `sys_init_module`; [i386 128](../original/arch/x86/entry/syscalls/syscall_32.tbl#L143) → `sys_init_module`.
- **Manual original 6.20:** [man/man2/init_module.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/init_module.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EBADF`, `EBADMSG`, `EBUSY`, `EEXIST`, `EFAULT`, `EFBIG`, `EINVAL`, `ENOEXEC`, `ENOKEY`, `ENOMEM`, `EOPNOTSUPP`, `EPERM`, `ETXTBSY`.
- **Capacidades mencionadas en la página (no requisitos exhaustivos):** `CAP_SYS_MODULE`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:606`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L606) — `asmlinkage long sys_init_module(void __user *umod, unsigned long len, const char __user *uargs);`.
- **[Manual completo en castellano (borrador automático)](manual-es/init_module.md)**.

## ioperm

Configura permisos de acceso a puertos de E/S de x86.

- **Entradas de tabla:** [common 173](../original/arch/x86/entry/syscalls/syscall_64.tbl#L185) → `sys_ioperm`; [i386 101](../original/arch/x86/entry/syscalls/syscall_32.tbl#L116) → `sys_ioperm`.
- **Manual original 6.20:** [man/man2/ioperm.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/ioperm.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EINVAL`, `ENOMEM`, `EPERM`.
- **Capacidades mencionadas en la página (no requisitos exhaustivos):** `CAP_SYS_RAWIO`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:1008`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L1008) — `asmlinkage long sys_ioperm(unsigned long from, unsigned long num, int on);`.
- **[Manual completo en castellano (borrador automático)](manual-es/ioperm.md)**.

## iopl

Interfaz histórica de nivel de privilegio de E/S x86; semántica ha cambiado.

- **Entradas de tabla:** [common 172](../original/arch/x86/entry/syscalls/syscall_64.tbl#L184) → `sys_iopl`; [i386 110](../original/arch/x86/entry/syscalls/syscall_32.tbl#L125) → `sys_iopl`.
- **Manual original 6.20:** [man/man2/iopl.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/iopl.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EINVAL`, `ENOSYS`, `EPERM`.
- **Capacidades mencionadas en la página (no requisitos exhaustivos):** `CAP_SYS_RAWIO`.
- **Declaración:** sin coincidencia directa en las tres cabeceras cotejadas; consultar destino de tabla y fuente aplicable.
- **[Manual completo en castellano (borrador automático)](manual-es/iopl.md)**.

## kexec_file_load

Prepara otra imagen de kernel para ejecución posterior; la segunda usa descriptores de archivos.

- **Entradas de tabla:** [common 320](../original/arch/x86/entry/syscalls/syscall_64.tbl#L332) → `sys_kexec_file_load`.
- **Manual original 6.20:** [man/man2/kexec_load.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/kexec_load.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EADDRNOTAVAIL`, `EBADF`, `EBUSY`, `EINVAL`, `ENOEXEC`, `ENOMEM`, `EPERM`.
- **Capacidades mencionadas en la página (no requisitos exhaustivos):** `CAP_SYS_BOOT`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:1147`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L1147) — `asmlinkage long sys_kexec_file_load(int kernel_fd, int initrd_fd, unsigned long cmdline_len, const char __user *cmdline_ptr, unsigned long flags);`.
- **[Manual completo en castellano (borrador automático)](manual-es/kexec_load.md)**.

## kexec_load

Prepara otra imagen de kernel para ejecución posterior; la segunda usa descriptores de archivos.

- **Entradas de tabla:** [64 246](../original/arch/x86/entry/syscalls/syscall_64.tbl#L258) → `sys_kexec_load`; [x32 528](../original/arch/x86/entry/syscalls/syscall_64.tbl#L420) → `compat_sys_kexec_load`; [i386 283](../original/arch/x86/entry/syscalls/syscall_32.tbl#L298) → `sys_kexec_load`.
- **Manual original 6.20:** [man/man2/kexec_load.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/kexec_load.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EADDRNOTAVAIL`, `EBADF`, `EBUSY`, `EINVAL`, `ENOEXEC`, `ENOMEM`, `EPERM`.
- **Capacidades mencionadas en la página (no requisitos exhaustivos):** `CAP_SYS_BOOT`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:603`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L603) — `asmlinkage long sys_kexec_load(unsigned long entry, unsigned long nr_segments, struct kexec_segment __user *segments, unsigned long flags);`.
- **Declaración fuente (no API C de usuario):** [`include/linux/compat.h:689`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/compat.h#L689) — `asmlinkage long compat_sys_kexec_load(compat_ulong_t entry, compat_ulong_t nr_segments, struct compat_kexec_segment __user *, compat_ulong_t flags);`.
- **[Manual completo en castellano (borrador automático)](manual-es/kexec_load.md)**.

## nfsservctl

Interfaz histórica de control del servidor NFS del kernel; eliminada.

- **Entradas de tabla:** [64 180](../original/arch/x86/entry/syscalls/syscall_64.tbl#L192) → sin destino explícito; [i386 169](../original/arch/x86/entry/syscalls/syscall_32.tbl#L184) → sin destino explícito.
- **Manual original 6.20:** [man/man2/nfsservctl.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/nfsservctl.2?h=man-pages-6.20) — directa/remisión incluida.
- **Declaración:** sin coincidencia directa en las tres cabeceras cotejadas; consultar destino de tabla y fuente aplicable.
- **[Manual completo en castellano (borrador automático)](manual-es/nfsservctl.md)**.

## oldolduname

Consulta identificación del kernel y del sistema; incluye estructuras ABI anteriores.

- **Entradas de tabla:** [i386 59](../original/arch/x86/entry/syscalls/syscall_32.tbl#L74) → `sys_olduname`.
- **Manual original 6.20:** [man/man2/uname.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/uname.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EFAULT`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:1204`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L1204) — `asmlinkage long sys_olduname(struct oldold_utsname __user *);`.
- **[Manual completo en castellano (borrador automático)](manual-es/uname.md)**.

## olduname

Consulta identificación del kernel y del sistema; incluye estructuras ABI anteriores.

- **Entradas de tabla:** [i386 109](../original/arch/x86/entry/syscalls/syscall_32.tbl#L124) → `sys_uname`.
- **Manual original 6.20:** [man/man2/uname.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/uname.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EFAULT`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:1203`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L1203) — `asmlinkage long sys_uname(struct old_utsname __user *);`.
- **[Manual completo en castellano (borrador automático)](manual-es/uname.md)**.

## perf_event_open

Abre descriptor para eventos de monitorización de rendimiento.

- **Entradas de tabla:** [common 298](../original/arch/x86/entry/syscalls/syscall_64.tbl#L310) → `sys_perf_event_open`; [i386 336](../original/arch/x86/entry/syscalls/syscall_32.tbl#L351) → `sys_perf_event_open`.
- **Manual original 6.20:** [man/man2/perf_event_open.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/perf_event_open.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EACCES`, `EBADF`, `EBUSY`, `EFAULT`, `EINTR`, `EINVAL`, `EMFILE`, `ENODEV`, `ENOENT`, `ENOSPC`, `ENOSYS`, `EOPNOTSUPP`, `EOVERFLOW`, `EPERM`, `ESRCH`.
- **Capacidades mencionadas en la página (no requisitos exhaustivos):** `CAP_PERFMON`, `CAP_SYS_ADMIN`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:870`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L870) — `asmlinkage long sys_perf_event_open( struct perf_event_attr __user *attr_uptr, pid_t pid, int cpu, int group_fd, unsigned long flags);`.
- **[Manual completo en castellano (borrador automático)](manual-es/perf_event_open.md)**.

## query_module

Interfaz histórica para consultar información sobre módulos; eliminada.

- **Entradas de tabla:** [64 178](../original/arch/x86/entry/syscalls/syscall_64.tbl#L190) → sin destino explícito; [i386 167](../original/arch/x86/entry/syscalls/syscall_32.tbl#L182) → sin destino explícito.
- **Manual original 6.20:** [man/man2/query_module.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/query_module.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EFAULT`, `EINVAL`, `ENOENT`, `ENOSPC`, `ENOSYS`.
- **Declaración:** sin coincidencia directa en las tres cabeceras cotejadas; consultar destino de tabla y fuente aplicable.
- **[Manual completo en castellano (borrador automático)](manual-es/query_module.md)**.

## reboot

Solicita operaciones de reinicio, apagado u otras acciones de control bajo autorización; efecto dependiente del espacio de nombres PID.

- **Entradas de tabla:** [common 169](../original/arch/x86/entry/syscalls/syscall_64.tbl#L181) → `sys_reboot`; [i386 88](../original/arch/x86/entry/syscalls/syscall_32.tbl#L103) → `sys_reboot`.
- **Manual original 6.20:** [man/man2/reboot.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/reboot.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EFAULT`, `EINVAL`, `EPERM`.
- **Capacidades mencionadas en la página (no requisitos exhaustivos):** `CAP_SYS_BOOT`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:691`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L691) — `asmlinkage long sys_reboot(int magic1, int magic2, unsigned int cmd, void __user *arg);`.
- **[Traducción de la página completa](manual-es/reboot.md)**.

## setdomainname

Establece nombre de dominio NIS del espacio de nombres UTS.

- **Entradas de tabla:** [common 171](../original/arch/x86/entry/syscalls/syscall_64.tbl#L183) → `sys_setdomainname`; [i386 121](../original/arch/x86/entry/syscalls/syscall_32.tbl#L136) → `sys_setdomainname`.
- **Manual original 6.20:** [man/man2/getdomainname.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/getdomainname.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EFAULT`, `EINVAL`, `EPERM`.
- **Capacidades mencionadas en la página (no requisitos exhaustivos):** `CAP_SYS_ADMIN`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:712`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L712) — `asmlinkage long sys_setdomainname(char __user *name, int len);`.
- **[Manual completo en castellano (borrador automático)](manual-es/getdomainname.md)**.

## sethostname

Establece nombre de host del espacio de nombres UTS.

- **Entradas de tabla:** [common 170](../original/arch/x86/entry/syscalls/syscall_64.tbl#L182) → `sys_sethostname`; [i386 74](../original/arch/x86/entry/syscalls/syscall_32.tbl#L89) → `sys_sethostname`.
- **Manual original 6.20:** [man/man2/gethostname.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/gethostname.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EFAULT`, `EINVAL`, `ENAMETOOLONG`, `EPERM`.
- **Capacidades mencionadas en la página (no requisitos exhaustivos):** `CAP_SYS_ADMIN`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:711`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L711) — `asmlinkage long sys_sethostname(char __user *name, int len);`.
- **[Manual completo en castellano (borrador automático)](manual-es/gethostname.md)**.

## swapoff

Activa o desactiva archivo/dispositivo de intercambio de memoria.

- **Entradas de tabla:** [common 168](../original/arch/x86/entry/syscalls/syscall_64.tbl#L180) → `sys_swapoff`; [i386 115](../original/arch/x86/entry/syscalls/syscall_32.tbl#L130) → `sys_swapoff`.
- **Manual original 6.20:** [man/man2/swapon.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/swapon.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EBUSY`, `EINVAL`, `ENFILE`, `ENOENT`, `ENOMEM`, `EPERM`.
- **Capacidades mencionadas en la página (no requisitos exhaustivos):** `CAP_SYS_ADMIN`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:831`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L831) — `asmlinkage long sys_swapoff(const char __user *specialfile);`.
- **[Manual completo en castellano (borrador automático)](manual-es/swapon.md)**.

## swapon

Activa o desactiva archivo/dispositivo de intercambio de memoria.

- **Entradas de tabla:** [common 167](../original/arch/x86/entry/syscalls/syscall_64.tbl#L179) → `sys_swapon`; [i386 87](../original/arch/x86/entry/syscalls/syscall_32.tbl#L102) → `sys_swapon`.
- **Manual original 6.20:** [man/man2/swapon.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/swapon.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EBUSY`, `EINVAL`, `ENFILE`, `ENOENT`, `ENOMEM`, `EPERM`.
- **Capacidades mencionadas en la página (no requisitos exhaustivos):** `CAP_SYS_ADMIN`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:830`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L830) — `asmlinkage long sys_swapon(const char __user *specialfile, int swap_flags);`.
- **[Manual completo en castellano (borrador automático)](manual-es/swapon.md)**.

## sysinfo

Consulta información agregada de memoria, carga y procesos.

- **Entradas de tabla:** [common 99](../original/arch/x86/entry/syscalls/syscall_64.tbl#L111) → `sys_sysinfo`; [i386 116](../original/arch/x86/entry/syscalls/syscall_32.tbl#L131) → `sys_sysinfo`.
- **Manual original 6.20:** [man/man2/sysinfo.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/sysinfo.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EFAULT`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:735`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L735) — `asmlinkage long sys_sysinfo(struct sysinfo __user *info);`.
- **[Manual completo en castellano (borrador automático)](manual-es/sysinfo.md)**.

## syslog

Lee o controla el búfer de mensajes del kernel según comando, no confundir con syslog de libc.

- **Entradas de tabla:** [common 103](../original/arch/x86/entry/syscalls/syscall_64.tbl#L115) → `sys_syslog`; [i386 103](../original/arch/x86/entry/syscalls/syscall_32.tbl#L118) → `sys_syslog`.
- **Manual original 6.20:** [man/man2/syslog.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/syslog.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EINVAL`, `ENOSYS`, `EPERM`, `ERESTARTSYS`.
- **Capacidades mencionadas en la página (no requisitos exhaustivos):** `CAP_SYSLOG`, `CAP_SYS_ADMIN`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:643`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L643) — `asmlinkage long sys_syslog(int type, char __user *buf, int len);`.
- **[Manual completo en castellano (borrador automático)](manual-es/syslog.md)**.

## uname

Consulta identificación del kernel y del sistema; incluye estructuras ABI anteriores.

- **Entradas de tabla:** [common 63](../original/arch/x86/entry/syscalls/syscall_64.tbl#L75) → `sys_newuname`; [i386 122](../original/arch/x86/entry/syscalls/syscall_32.tbl#L137) → `sys_newuname`.
- **Manual original 6.20:** [man/man2/uname.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/uname.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EFAULT`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:710`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L710) — `asmlinkage long sys_newuname(struct new_utsname __user *name);`.
- **[Manual completo en castellano (borrador automático)](manual-es/uname.md)**.

## uprobe

Entradas asociadas al tratamiento de sondas de espacio de usuario y retorno; no se consideran API ordinaria de invocación.

- **Entradas de tabla:** [common 336](../original/arch/x86/entry/syscalls/syscall_64.tbl#L348) → `sys_uprobe`.
- **Manual:** no se halló página propia o remisión aplicable en man-pages 6.20. Consultar fuente fijada; pendiente descripción íntegra.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:1012`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L1012) — `asmlinkage long sys_uprobe(void);`.
- **Evidencia de la operación nueva/específica:** [`arch/x86/kernel/uprobes.c:818`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/arch/x86/kernel/uprobes.c#L818).

## uretprobe

Entradas asociadas al tratamiento de sondas de espacio de usuario y retorno; no se consideran API ordinaria de invocación.

- **Entradas de tabla:** [common 335](../original/arch/x86/entry/syscalls/syscall_64.tbl#L347) → `sys_uretprobe`.
- **Manual original 6.20:** [man/man2/uretprobe.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/uretprobe.2?h=man-pages-6.20) — directa/remisión incluida.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:1010`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L1010) — `asmlinkage long sys_uretprobe(void);`.
- **Evidencia de la operación nueva/específica:** [`arch/x86/kernel/uprobes.c:367`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/arch/x86/kernel/uprobes.c#L367).
- **[Manual completo en castellano (borrador automático)](manual-es/uretprobe.md)**.

## uselib

Carga biblioteca compartida mediante interfaz histórica condicionada a la configuración.

- **Entradas de tabla:** [64 134](../original/arch/x86/entry/syscalls/syscall_64.tbl#L146) → sin destino explícito; [i386 86](../original/arch/x86/entry/syscalls/syscall_32.tbl#L101) → `sys_uselib`.
- **Manual original 6.20:** [man/man2/uselib.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/uselib.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EACCES`, `ENFILE`, `ENOEXEC`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:1114`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L1114) — `asmlinkage long sys_uselib(const char __user *library);`.
- **[Manual completo en castellano (borrador automático)](manual-es/uselib.md)**.

## vhangup

Simula desconexión de la terminal controladora para revocar accesos anteriores.

- **Entradas de tabla:** [common 153](../original/arch/x86/entry/syscalls/syscall_64.tbl#L165) → `sys_vhangup`; [i386 111](../original/arch/x86/entry/syscalls/syscall_32.tbl#L126) → `sys_vhangup`.
- **Manual original 6.20:** [man/man2/vhangup.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/vhangup.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EPERM`.
- **Capacidades mencionadas en la página (no requisitos exhaustivos):** `CAP_SYS_TTY_CONFIG`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:472`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L472) — `asmlinkage long sys_vhangup(void);`.
- **[Manual completo en castellano (borrador automático)](manual-es/vhangup.md)**.

## vm86

Entrada x86 histórica al modo virtual 8086; su disponibilidad depende de arquitectura/configuración.

- **Entradas de tabla:** [i386 166](../original/arch/x86/entry/syscalls/syscall_32.tbl#L181) → `sys_vm86`.
- **Manual original 6.20:** [man/man2/vm86.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/vm86.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EFAULT`, `ENOSYS`, `EPERM`.
- **Declaración:** sin coincidencia directa en las tres cabeceras cotejadas; consultar destino de tabla y fuente aplicable.
- **[Manual completo en castellano (borrador automático)](manual-es/vm86.md)**.

## vm86old

Entrada x86 histórica al modo virtual 8086; su disponibilidad depende de arquitectura/configuración.

- **Entradas de tabla:** [i386 113](../original/arch/x86/entry/syscalls/syscall_32.tbl#L128) → `sys_vm86old`.
- **Manual original 6.20:** [man/man2/vm86.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/vm86.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EFAULT`, `ENOSYS`, `EPERM`.
- **Declaración:** sin coincidencia directa en las tres cabeceras cotejadas; consultar destino de tabla y fuente aplicable.
- **[Manual completo en castellano (borrador automático)](manual-es/vm86.md)**.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../README.md)

<!-- magnux:navigation:end -->

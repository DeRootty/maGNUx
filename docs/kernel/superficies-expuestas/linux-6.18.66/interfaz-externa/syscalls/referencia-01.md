# Procesos, hilos y planificación
> [Volver a la guía de syscalls](README.md) · [Interfaz externa](../README.md) · [Manifiesto de fuentes](fuentes-man-pages.md)

**17-12-2026. Repertorio funcional en castellano asistido por IA.** Guía rápida de lectura para auditoría; las páginas completas se enlazan desde cada entrada con manual asociado. Números y destinos: tablas x86 del árbol Linux v6.18.66. Las declaraciones enlazadas proceden de cabeceras internas de la fuente y sirven solo para reconocer argumentos y tipos del punto de entrada; no son prototipos públicos en C ni instrucciones de ensamblador. Las variantes de una familia conservan cada nombre; las descripciones compartidas distinguen las variantes cuando corresponde.

Las menciones a errno y CAP_* se extraen del texto original de la página asociada (puede abarcar varias variantes, describir libc o citar capacidades por otros motivos); no prueban cada error, requisito o retorno en esta ABI o configuración. No se indican valores de retorno sin verificar. Sin destino explícito o sys_ni_syscall = entrada histórica/no operativa según la tabla, no funcionalidad acreditada. No se presupone autorización de xuped.

## acct

Activa o desactiva el registro contable de procesos.

- **Entradas de tabla:** [common 163](../original/arch/x86/entry/syscalls/syscall_64.tbl#L175) → `sys_acct`; [i386 51](../original/arch/x86/entry/syscalls/syscall_32.tbl#L66) → `sys_acct`.
- **Manual original 6.20:** [man/man2/acct.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/acct.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EACCES`, `EFAULT`, `EISDIR`, `ELOOP`, `ENAMETOOLONG`, `ENFILE`, `ENOENT`, `ENOMEM`, `ENOSYS`, `ENOTDIR`, `EPERM`, `EROFS`, `EUSERS`.
- **Capacidades mencionadas en la página (no requisitos exhaustivos):** `CAP_SYS_PACCT`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:557`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L557) — `asmlinkage long sys_acct(const char __user *name);`.
- **[Manual completo en castellano (borrador automático)](manual-es/acct.md)**.

## arch_prctl

Consulta o establece atributos específicos de la arquitectura x86 según operación.

- **Entradas de tabla:** [common 158](../original/arch/x86/entry/syscalls/syscall_64.tbl#L170) → `sys_arch_prctl`; [i386 384](../original/arch/x86/entry/syscalls/syscall_32.tbl#L399) → `sys_arch_prctl`.
- **Manual original 6.20:** [man/man2/arch_prctl.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/arch_prctl.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EFAULT`, `EINVAL`, `ENODEV`, `EPERM`.
- **Declaración:** sin coincidencia directa en las tres cabeceras cotejadas; consultar destino de tabla y fuente aplicable.
- **[Manual completo en castellano (borrador automático)](manual-es/arch_prctl.md)**.

## clone

Crea una tarea; los indicadores especifican qué recursos comparte. clone3 recibe una estructura de argumentos extensible.

- **Entradas de tabla:** [common 56](../original/arch/x86/entry/syscalls/syscall_64.tbl#L68) → `sys_clone`; [i386 120](../original/arch/x86/entry/syscalls/syscall_32.tbl#L135) → `sys_clone`.
- **Manual original 6.20:** [man/man2/clone.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/clone.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EACCES`, `EAGAIN`, `EBUSY`, `EEXIST`, `EINVAL`, `ENOMEM`, `ENOSPC`, `EOPNOTSUPP`, `EPERM`, `ERESTARTNOINTR`, `EUSERS`.
- **Capacidades mencionadas en la página (no requisitos exhaustivos):** `CAP_CHECKPOINT_RESTORE`, `CAP_SETGID`, `CAP_SETUID`, `CAP_SYS_ADMIN`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:810`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L810) — `asmlinkage long sys_clone(unsigned long, unsigned long, int __user *, unsigned long, int __user *);`.
- **[Manual completo en castellano (borrador automático)](manual-es/clone.md)**.

## clone3

Crea una tarea; los indicadores especifican qué recursos comparte. clone3 recibe una estructura de argumentos extensible.

- **Entradas de tabla:** [common 435](../original/arch/x86/entry/syscalls/syscall_64.tbl#L362) → `sys_clone3`; [i386 435](../original/arch/x86/entry/syscalls/syscall_32.tbl#L443) → `sys_clone3`.
- **Manual original 6.20:** [man/man2/clone.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/clone.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EACCES`, `EAGAIN`, `EBUSY`, `EEXIST`, `EINVAL`, `ENOMEM`, `ENOSPC`, `EOPNOTSUPP`, `EPERM`, `ERESTARTNOINTR`, `EUSERS`.
- **Capacidades mencionadas en la página (no requisitos exhaustivos):** `CAP_CHECKPOINT_RESTORE`, `CAP_SETGID`, `CAP_SETUID`, `CAP_SYS_ADMIN`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:822`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L822) — `asmlinkage long sys_clone3(struct clone_args __user *uargs, size_t size);`.
- **[Manual completo en castellano (borrador automático)](manual-es/clone.md)**.

## execve

Reemplaza la imagen del programa del proceso actual mediante una ruta.

- **Entradas de tabla:** [64 59](../original/arch/x86/entry/syscalls/syscall_64.tbl#L71) → `sys_execve`; [x32 520](../original/arch/x86/entry/syscalls/syscall_64.tbl#L412) → `compat_sys_execve`; [i386 11](../original/arch/x86/entry/syscalls/syscall_32.tbl#L26) → `sys_execve`.
- **Manual original 6.20:** [man/man2/execve.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/execve.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EACCES`, `EAGAIN`, `EFAULT`, `EINVAL`, `EISDIR`, `ELIBBAD`, `ELOOP`, `EMFILE`, `ENAMETOOLONG`, `ENFILE`, `ENOENT`, `ENOEXEC`, `ENOMEM`, `ENOTDIR`, `EPERM`, `ETXTBSY`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:824`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L824) — `asmlinkage long sys_execve(const char __user *filename, const char __user *const __user *argv, const char __user *const __user *envp);`.
- **Declaración fuente (no API C de usuario):** [`include/linux/compat.h:765`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/compat.h#L765) — `asmlinkage long compat_sys_execve(const char __user *filename, const compat_uptr_t __user *argv, const compat_uptr_t __user *envp);`.
- **[Traducción de la página completa](manual-es/execve.md)**.

## execveat

Reemplaza la imagen del programa mediante una ruta relativa a un descriptor, o un descriptor según indicadores.

- **Entradas de tabla:** [64 322](../original/arch/x86/entry/syscalls/syscall_64.tbl#L334) → `sys_execveat`; [x32 545](../original/arch/x86/entry/syscalls/syscall_64.tbl#L437) → `compat_sys_execveat`; [i386 358](../original/arch/x86/entry/syscalls/syscall_32.tbl#L373) → `sys_execveat`.
- **Manual original 6.20:** [man/man2/execveat.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/execveat.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EINVAL`, `ELOOP`, `ENOENT`, `ENOTDIR`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:941`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L941) — `asmlinkage long sys_execveat(int dfd, const char __user *filename, const char __user *const __user *argv, const char __user *const __user *envp, int flags);`.
- **Declaración fuente (no API C de usuario):** [`include/linux/compat.h:788`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/compat.h#L788) — `asmlinkage long compat_sys_execveat(int dfd, const char __user *filename, const compat_uptr_t __user *argv, const compat_uptr_t __user *envp, int flags);`.
- **[Manual completo en castellano (borrador automático)](manual-es/execveat.md)**.

## exit

Termina el hilo invocante; no confundir con la envoltura de libc.

- **Entradas de tabla:** [common 60](../original/arch/x86/entry/syscalls/syscall_64.tbl#L72) → `sys_exit`; [i386 1](../original/arch/x86/entry/syscalls/syscall_32.tbl#L16) → `sys_exit`.
- **Manual original 6.20:** [man/man2/exit.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/exit.2?h=man-pages-6.20) — directa/remisión incluida.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:563`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L563) — `asmlinkage long sys_exit(int error_code);`.
- **[Manual completo en castellano (borrador automático)](manual-es/exit.md)**.

## exit_group

Termina todos los hilos del grupo de hilos.

- **Entradas de tabla:** [common 231](../original/arch/x86/entry/syscalls/syscall_64.tbl#L243) → `sys_exit_group`; [i386 252](../original/arch/x86/entry/syscalls/syscall_32.tbl#L267) → `sys_exit_group`.
- **Manual original 6.20:** [man/man2/exit_group.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/exit_group.2?h=man-pages-6.20) — directa/remisión incluida.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:564`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L564) — `asmlinkage long sys_exit_group(int error_code);`.
- **[Manual completo en castellano (borrador automático)](manual-es/exit_group.md)**.

## fork

Crea un proceso hijo con semántica de duplicación del padre.

- **Entradas de tabla:** [common 57](../original/arch/x86/entry/syscalls/syscall_64.tbl#L69) → `sys_fork`; [i386 2](../original/arch/x86/entry/syscalls/syscall_32.tbl#L17) → `sys_fork`.
- **Manual original 6.20:** [man/man2/fork.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/fork.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EAGAIN`, `ENOMEM`, `ENOSYS`, `ERESTARTNOINTR`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:1117`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L1117) — `asmlinkage long sys_fork(void);`.
- **[Traducción de la página completa](manual-es/fork.md)**.

## get_thread_area

Consulta o modifica información de almacenamiento local al hilo en x86.

- **Entradas de tabla:** [64 211](../original/arch/x86/entry/syscalls/syscall_64.tbl#L223) → sin destino explícito; [i386 244](../original/arch/x86/entry/syscalls/syscall_32.tbl#L259) → `sys_get_thread_area`.
- **Manual original 6.20:** [man/man2/set_thread_area.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/set_thread_area.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EFAULT`, `EINVAL`, `ENOSYS`, `ESRCH`.
- **Declaración:** sin coincidencia directa en las tres cabeceras cotejadas; consultar destino de tabla y fuente aplicable.
- **[Manual completo en castellano (borrador automático)](manual-es/set_thread_area.md)**.

## getcpu

Consulta CPU y nodo NUMA donde se ejecuta el hilo.

- **Entradas de tabla:** [common 309](../original/arch/x86/entry/syscalls/syscall_64.tbl#L321) → `sys_getcpu`; [i386 318](../original/arch/x86/entry/syscalls/syscall_32.tbl#L333) → `sys_getcpu`.
- **Manual original 6.20:** [man/man2/getcpu.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/getcpu.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EFAULT`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:721`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L721) — `asmlinkage long sys_getcpu(unsigned __user *cpu, unsigned __user *node, struct getcpu_cache __user *cache);`.
- **[Manual completo en castellano (borrador automático)](manual-es/getcpu.md)**.

## getpgid

Consulta el grupo de procesos; getpgrp consulta el propio.

- **Entradas de tabla:** [common 121](../original/arch/x86/entry/syscalls/syscall_64.tbl#L133) → `sys_getpgid`; [i386 132](../original/arch/x86/entry/syscalls/syscall_32.tbl#L147) → `sys_getpgid`.
- **Manual original 6.20:** [man/man2/setpgid.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/setpgid.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EACCES`, `EINVAL`, `EPERM`, `ESRCH`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:705`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L705) — `asmlinkage long sys_getpgid(pid_t pid);`.
- **[Manual completo en castellano (borrador automático)](manual-es/setpgid.md)**.

## getpgrp

Consulta el grupo de procesos; getpgrp consulta el propio.

- **Entradas de tabla:** [common 111](../original/arch/x86/entry/syscalls/syscall_64.tbl#L123) → `sys_getpgrp`; [i386 65](../original/arch/x86/entry/syscalls/syscall_32.tbl#L80) → `sys_getpgrp`.
- **Manual original 6.20:** [man/man2/setpgid.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/setpgid.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EACCES`, `EINVAL`, `EPERM`, `ESRCH`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:1080`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L1080) — `asmlinkage long sys_getpgrp(void);`.
- **[Manual completo en castellano (borrador automático)](manual-es/setpgid.md)**.

## getpid

Consulta el identificador de proceso propio o el del padre, respectivamente.

- **Entradas de tabla:** [common 39](../original/arch/x86/entry/syscalls/syscall_64.tbl#L51) → `sys_getpid`; [i386 20](../original/arch/x86/entry/syscalls/syscall_32.tbl#L35) → `sys_getpid`.
- **Manual original 6.20:** [man/man2/getpid.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/getpid.2?h=man-pages-6.20) — directa/remisión incluida.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:728`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L728) — `asmlinkage long sys_getpid(void);`.
- **[Manual completo en castellano (borrador automático)](manual-es/getpid.md)**.

## getppid

Consulta el identificador de proceso propio o el del padre, respectivamente.

- **Entradas de tabla:** [common 110](../original/arch/x86/entry/syscalls/syscall_64.tbl#L122) → `sys_getppid`; [i386 64](../original/arch/x86/entry/syscalls/syscall_32.tbl#L79) → `sys_getppid`.
- **Manual original 6.20:** [man/man2/getpid.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/getpid.2?h=man-pages-6.20) — directa/remisión incluida.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:729`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L729) — `asmlinkage long sys_getppid(void);`.
- **[Manual completo en castellano (borrador automático)](manual-es/getpid.md)**.

## getpriority

Consulta la prioridad nice del objetivo seleccionado.

- **Entradas de tabla:** [common 140](../original/arch/x86/entry/syscalls/syscall_64.tbl#L152) → `sys_getpriority`; [i386 96](../original/arch/x86/entry/syscalls/syscall_32.tbl#L111) → `sys_getpriority`.
- **Manual original 6.20:** [man/man2/getpriority.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/getpriority.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EACCES`, `EINVAL`, `EPERM`, `ESRCH`.
- **Capacidades mencionadas en la página (no requisitos exhaustivos):** `CAP_SYS_NICE`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:690`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L690) — `asmlinkage long sys_getpriority(int which, int who);`.
- **[Manual completo en castellano (borrador automático)](manual-es/getpriority.md)**.

## getrlimit

Consulta límites de recursos; ugetrlimit designa una variante histórica de ABI.

- **Entradas de tabla:** [common 97](../original/arch/x86/entry/syscalls/syscall_64.tbl#L109) → `sys_getrlimit`; [i386 76](../original/arch/x86/entry/syscalls/syscall_32.tbl#L91) → `sys_old_getrlimit`.
- **Manual original 6.20:** [man/man2/getrlimit.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/getrlimit.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EFAULT`, `EINVAL`, `EPERM`, `ESRCH`.
- **Capacidades mencionadas en la página (no requisitos exhaustivos):** `CAP_SYS_ADMIN`, `CAP_SYS_RESOURCE`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:713`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L713) — `asmlinkage long sys_getrlimit(unsigned int resource, struct rlimit __user *rlim);`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:1206`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L1206) — `asmlinkage long sys_old_getrlimit(unsigned int resource, struct rlimit __user *rlim);`.
- **[Manual completo en castellano (borrador automático)](manual-es/getrlimit.md)**.

## getrusage

Consulta consumo de recursos del invocante o de los procesos/hilos seleccionados.

- **Entradas de tabla:** [common 98](../original/arch/x86/entry/syscalls/syscall_64.tbl#L110) → `sys_getrusage`; [i386 77](../original/arch/x86/entry/syscalls/syscall_32.tbl#L92) → `sys_getrusage`.
- **Manual original 6.20:** [man/man2/getrusage.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/getrusage.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EFAULT`, `EINVAL`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:717`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L717) — `asmlinkage long sys_getrusage(int who, struct rusage __user *ru);`.
- **[Manual completo en castellano (borrador automático)](manual-es/getrusage.md)**.

## getsid

Consulta el identificador de sesión del proceso seleccionado.

- **Entradas de tabla:** [common 124](../original/arch/x86/entry/syscalls/syscall_64.tbl#L136) → `sys_getsid`; [i386 147](../original/arch/x86/entry/syscalls/syscall_32.tbl#L162) → `sys_getsid`.
- **Manual original 6.20:** [man/man2/getsid.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/getsid.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EPERM`, `ESRCH`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:706`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L706) — `asmlinkage long sys_getsid(pid_t pid);`.
- **[Manual completo en castellano (borrador automático)](manual-es/getsid.md)**.

## gettid

Consulta el identificador del hilo actual.

- **Entradas de tabla:** [common 186](../original/arch/x86/entry/syscalls/syscall_64.tbl#L198) → `sys_gettid`; [i386 224](../original/arch/x86/entry/syscalls/syscall_32.tbl#L239) → `sys_gettid`.
- **Manual original 6.20:** [man/man2/gettid.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/gettid.2?h=man-pages-6.20) — directa/remisión incluida.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:734`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L734) — `asmlinkage long sys_gettid(void);`.
- **[Manual completo en castellano (borrador automático)](manual-es/gettid.md)**.

## idle

Entrada histórica para llevar el proceso 0 a inactividad; no disponible como operación normal de usuario.

- **Entradas de tabla:** [i386 112](../original/arch/x86/entry/syscalls/syscall_32.tbl#L127) → sin destino explícito.
- **Manual original 6.20:** [man/man2/idle.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/idle.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EPERM`.
- **Declaración:** sin coincidencia directa en las tres cabeceras cotejadas; consultar destino de tabla y fuente aplicable.
- **[Manual completo en castellano (borrador automático)](manual-es/idle.md)**.

## ioprio_get

Establece o consulta clase y prioridad de E/S.

- **Entradas de tabla:** [common 252](../original/arch/x86/entry/syscalls/syscall_64.tbl#L264) → `sys_ioprio_get`; [i386 290](../original/arch/x86/entry/syscalls/syscall_32.tbl#L305) → `sys_ioprio_get`.
- **Manual original 6.20:** [man/man2/ioprio_set.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/ioprio_set.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EINVAL`, `EPERM`, `ESRCH`.
- **Capacidades mencionadas en la página (no requisitos exhaustivos):** `CAP_SYS_ADMIN`, `CAP_SYS_NICE`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:413`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L413) — `asmlinkage long sys_ioprio_get(int which, int who);`.
- **[Manual completo en castellano (borrador automático)](manual-es/ioprio_set.md)**.

## ioprio_set

Establece o consulta clase y prioridad de E/S.

- **Entradas de tabla:** [common 251](../original/arch/x86/entry/syscalls/syscall_64.tbl#L263) → `sys_ioprio_set`; [i386 289](../original/arch/x86/entry/syscalls/syscall_32.tbl#L304) → `sys_ioprio_set`.
- **Manual original 6.20:** [man/man2/ioprio_set.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/ioprio_set.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EINVAL`, `EPERM`, `ESRCH`.
- **Capacidades mencionadas en la página (no requisitos exhaustivos):** `CAP_SYS_ADMIN`, `CAP_SYS_NICE`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:412`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L412) — `asmlinkage long sys_ioprio_set(int which, int who, int ioprio);`.
- **[Manual completo en castellano (borrador automático)](manual-es/ioprio_set.md)**.

## kcmp

Compara recursos del kernel de dos procesos para saber si comparten el objeto seleccionado.

- **Entradas de tabla:** [common 312](../original/arch/x86/entry/syscalls/syscall_64.tbl#L324) → `sys_kcmp`; [i386 349](../original/arch/x86/entry/syscalls/syscall_32.tbl#L364) → `sys_kcmp`.
- **Manual original 6.20:** [man/man2/kcmp.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/kcmp.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EBADF`, `EFAULT`, `EINVAL`, `ENOENT`, `EPERM`, `ESRCH`.
- **Capacidades mencionadas en la página (no requisitos exhaustivos):** `CAP_SYS_PTRACE`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:922`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L922) — `asmlinkage long sys_kcmp(pid_t pid1, pid_t pid2, int type, unsigned long idx1, unsigned long idx2);`.
- **[Manual completo en castellano (borrador automático)](manual-es/kcmp.md)**.

## modify_ldt

Consulta o modifica la tabla local de descriptores del proceso; interfaz específica de x86.

- **Entradas de tabla:** [common 154](../original/arch/x86/entry/syscalls/syscall_64.tbl#L166) → `sys_modify_ldt`; [i386 123](../original/arch/x86/entry/syscalls/syscall_32.tbl#L138) → `sys_modify_ldt`.
- **Manual original 6.20:** [man/man2/modify_ldt.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/modify_ldt.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EFAULT`, `EINVAL`, `ENOSYS`.
- **Declaración:** sin coincidencia directa en las tres cabeceras cotejadas; consultar destino de tabla y fuente aplicable.
- **[Manual completo en castellano (borrador automático)](manual-es/modify_ldt.md)**.

## nice

Cambia la prioridad nice; nice ajusta la del invocante.

- **Entradas de tabla:** [i386 34](../original/arch/x86/entry/syscalls/syscall_32.tbl#L49) → `sys_nice`.
- **Manual original 6.20:** [man/man2/nice.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/nice.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EPERM`.
- **Capacidades mencionadas en la página (no requisitos exhaustivos):** `CAP_SYS_NICE`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:1144`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L1144) — `asmlinkage long sys_nice(int increment);`.
- **[Manual completo en castellano (borrador automático)](manual-es/nice.md)**.

## personality

Consulta o establece la personalidad de ejecución y sus indicadores.

- **Entradas de tabla:** [common 135](../original/arch/x86/entry/syscalls/syscall_64.tbl#L147) → `sys_personality`; [i386 136](../original/arch/x86/entry/syscalls/syscall_32.tbl#L151) → `sys_personality`.
- **Manual original 6.20:** [man/man2/personality.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/personality.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EINVAL`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:562`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L562) — `asmlinkage long sys_personality(unsigned int personality);`.
- **[Manual completo en castellano (borrador automático)](manual-es/personality.md)**.

## pidfd_getfd

Duplica en el invocante un descriptor abierto por la tarea referenciada.

- **Entradas de tabla:** [common 438](../original/arch/x86/entry/syscalls/syscall_64.tbl#L365) → `sys_pidfd_getfd`; [i386 438](../original/arch/x86/entry/syscalls/syscall_32.tbl#L446) → `sys_pidfd_getfd`.
- **Manual original 6.20:** [man/man2/pidfd_getfd.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/pidfd_getfd.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EBADF`, `EINVAL`, `EMFILE`, `ENFILE`, `EPERM`, `ESRCH`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:983`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L983) — `asmlinkage long sys_pidfd_getfd(int pidfd, int fd, unsigned int flags);`.
- **[Manual completo en castellano (borrador automático)](manual-es/pidfd_getfd.md)**.

## pidfd_open

Obtiene un descriptor que referencia a una tarea, sin depender únicamente del número PID.

- **Entradas de tabla:** [common 434](../original/arch/x86/entry/syscalls/syscall_64.tbl#L361) → `sys_pidfd_open`; [i386 434](../original/arch/x86/entry/syscalls/syscall_32.tbl#L442) → `sys_pidfd_open`.
- **Manual original 6.20:** [man/man2/pidfd_open.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/pidfd_open.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EINVAL`, `EMFILE`, `ENFILE`, `ENODEV`, `ENOMEM`, `ESRCH`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:907`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L907) — `asmlinkage long sys_pidfd_open(pid_t pid, unsigned int flags);`.
- **[Manual completo en castellano (borrador automático)](manual-es/pidfd_open.md)**.

## prctl

Consulta o modifica atributos de un proceso/hilo mediante un selector de operación.

- **Entradas de tabla:** [common 157](../original/arch/x86/entry/syscalls/syscall_64.tbl#L169) → `sys_prctl`; [i386 172](../original/arch/x86/entry/syscalls/syscall_32.tbl#L187) → `sys_prctl`.
- **Manual original 6.20:** [man/man2/prctl.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/prctl.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EINVAL`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:719`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L719) — `asmlinkage long sys_prctl(int option, unsigned long arg2, unsigned long arg3, unsigned long arg4, unsigned long arg5);`.
- **[Manual completo en castellano (borrador automático)](manual-es/prctl.md)**.

## prlimit64

Consulta y/o modifica límites de recursos de un proceso con valores de 64 bits.

- **Entradas de tabla:** [common 302](../original/arch/x86/entry/syscalls/syscall_64.tbl#L314) → `sys_prlimit64`; [i386 340](../original/arch/x86/entry/syscalls/syscall_32.tbl#L355) → `sys_prlimit64`.
- **Manual original 6.20:** [man/man2/getrlimit.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/getrlimit.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EFAULT`, `EINVAL`, `EPERM`, `ESRCH`.
- **Capacidades mencionadas en la página (no requisitos exhaustivos):** `CAP_SYS_ADMIN`, `CAP_SYS_RESOURCE`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:882`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L882) — `asmlinkage long sys_prlimit64(pid_t pid, unsigned int resource, const struct rlimit64 __user *new_rlim, struct rlimit64 __user *old_rlim);`.
- **[Manual completo en castellano (borrador automático)](manual-es/getrlimit.md)**.

## process_mrelease

Solicita liberar memoria de un proceso que está terminando, identificado por pidfd y sujeto a sus condiciones.

- **Entradas de tabla:** [common 448](../original/arch/x86/entry/syscalls/syscall_64.tbl#L375) → `sys_process_mrelease`; [i386 448](../original/arch/x86/entry/syscalls/syscall_32.tbl#L456) → `sys_process_mrelease`.
- **Manual:** no se halló página propia o remisión aplicable en man-pages 6.20. Consultar fuente fijada; pendiente descripción íntegra.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:844`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L844) — `asmlinkage long sys_process_mrelease(int pidfd, unsigned int flags);`.
- **Evidencia de la operación nueva/específica:** [`mm/oom_kill.c:1210`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/mm/oom_kill.c#L1210).

## ptrace

Observa o controla un proceso/hilo trazado según la petición y autorizaciones de trazado.

- **Entradas de tabla:** [64 101](../original/arch/x86/entry/syscalls/syscall_64.tbl#L113) → `sys_ptrace`; [x32 521](../original/arch/x86/entry/syscalls/syscall_64.tbl#L413) → `compat_sys_ptrace`; [i386 26](../original/arch/x86/entry/syscalls/syscall_32.tbl#L41) → `sys_ptrace`.
- **Manual original 6.20:** [man/man2/ptrace.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/ptrace.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EBUSY`, `EFAULT`, `EINVAL`, `EPERM`, `ESRCH`.
- **Capacidades mencionadas en la página (no requisitos exhaustivos):** `CAP_SYS_ADMIN`, `CAP_SYS_PTRACE`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:644`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L644) — `asmlinkage long sys_ptrace(long request, long pid, unsigned long addr, unsigned long data);`.
- **Declaración fuente (no API C de usuario):** [`include/linux/compat.h:696`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/compat.h#L696) — `asmlinkage long compat_sys_ptrace(compat_long_t request, compat_long_t pid, compat_long_t addr, compat_long_t data);`.
- **[Manual completo en castellano (borrador automático)](manual-es/ptrace.md)**.

## restart_syscall

Reanuda internamente determinadas llamadas tras interrupción por señal de parada; no es una operación ordinaria de aplicación.

- **Entradas de tabla:** [common 219](../original/arch/x86/entry/syscalls/syscall_64.tbl#L231) → `sys_restart_syscall`; [i386 0](../original/arch/x86/entry/syscalls/syscall_32.tbl#L15) → `sys_restart_syscall`.
- **Manual original 6.20:** [man/man2/restart_syscall.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/restart_syscall.2?h=man-pages-6.20) — directa/remisión incluida.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:664`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L664) — `asmlinkage long sys_restart_syscall(void);`.
- **[Manual completo en castellano (borrador automático)](manual-es/restart_syscall.md)**.

## rseq

Registra o anula el área de secuencias reiniciables de un hilo según sus indicadores.

- **Entradas de tabla:** [common 334](../original/arch/x86/entry/syscalls/syscall_64.tbl#L346) → `sys_rseq`; [i386 386](../original/arch/x86/entry/syscalls/syscall_32.tbl#L401) → `sys_rseq`.
- **Manual:** no se halló página propia o remisión aplicable en man-pages 6.20. Consultar fuente fijada; pendiente descripción íntegra.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:962`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L962) — `asmlinkage long sys_rseq(struct rseq __user *rseq, uint32_t rseq_len, int flags, uint32_t sig);`.
- **Evidencia de la operación nueva/específica:** [`kernel/rseq.c:474`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/kernel/rseq.c#L474).

## sched_get_priority_max

Consulta los extremos de prioridad estática para una política.

- **Entradas de tabla:** [common 146](../original/arch/x86/entry/syscalls/syscall_64.tbl#L158) → `sys_sched_get_priority_max`; [i386 159](../original/arch/x86/entry/syscalls/syscall_32.tbl#L174) → `sys_sched_get_priority_max`.
- **Manual original 6.20:** [man/man2/sched_get_priority_max.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/sched_get_priority_max.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EINVAL`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:658`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L658) — `asmlinkage long sys_sched_get_priority_max(int policy);`.
- **[Manual completo en castellano (borrador automático)](manual-es/sched_get_priority_max.md)**.

## sched_get_priority_min

Consulta los extremos de prioridad estática para una política.

- **Entradas de tabla:** [common 147](../original/arch/x86/entry/syscalls/syscall_64.tbl#L159) → `sys_sched_get_priority_min`; [i386 160](../original/arch/x86/entry/syscalls/syscall_32.tbl#L175) → `sys_sched_get_priority_min`.
- **Manual original 6.20:** [man/man2/sched_get_priority_max.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/sched_get_priority_max.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EINVAL`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:659`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L659) — `asmlinkage long sys_sched_get_priority_min(int policy);`.
- **[Manual completo en castellano (borrador automático)](manual-es/sched_get_priority_max.md)**.

## sched_getaffinity

Establece o consulta la máscara de CPU del hilo.

- **Entradas de tabla:** [common 204](../original/arch/x86/entry/syscalls/syscall_64.tbl#L216) → `sys_sched_getaffinity`; [i386 242](../original/arch/x86/entry/syscalls/syscall_32.tbl#L257) → `sys_sched_getaffinity`.
- **Manual original 6.20:** [man/man2/sched_setaffinity.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/sched_setaffinity.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EFAULT`, `EINVAL`, `EPERM`, `ESRCH`.
- **Capacidades mencionadas en la página (no requisitos exhaustivos):** `CAP_SYS_NICE`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:655`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L655) — `asmlinkage long sys_sched_getaffinity(pid_t pid, unsigned int len, unsigned long __user *user_mask_ptr);`.
- **[Manual completo en castellano (borrador automático)](manual-es/sched_setaffinity.md)**.

## sched_getattr

Establece o consulta política y atributos ampliados de planificación.

- **Entradas de tabla:** [common 315](../original/arch/x86/entry/syscalls/syscall_64.tbl#L327) → `sys_sched_getattr`; [i386 352](../original/arch/x86/entry/syscalls/syscall_32.tbl#L367) → `sys_sched_getattr`.
- **Manual original 6.20:** [man/man2/sched_setattr.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/sched_setattr.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EBUSY`, `EINVAL`, `EOPNOTSUPP`, `EPERM`, `ESRCH`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:928`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L928) — `asmlinkage long sys_sched_getattr(pid_t pid, struct sched_attr __user *attr, unsigned int size, unsigned int flags);`.
- **[Manual completo en castellano (borrador automático)](manual-es/sched_setattr.md)**.

## sched_getparam

Establece o consulta parámetros de planificación, respectivamente.

- **Entradas de tabla:** [common 143](../original/arch/x86/entry/syscalls/syscall_64.tbl#L155) → `sys_sched_getparam`; [i386 155](../original/arch/x86/entry/syscalls/syscall_32.tbl#L170) → `sys_sched_getparam`.
- **Manual original 6.20:** [man/man2/sched_setparam.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/sched_setparam.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EINVAL`, `EPERM`, `ESRCH`.
- **Capacidades mencionadas en la página (no requisitos exhaustivos):** `CAP_SYS_NICE`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:651`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L651) — `asmlinkage long sys_sched_getparam(pid_t pid, struct sched_param __user *param);`.
- **[Manual completo en castellano (borrador automático)](manual-es/sched_setparam.md)**.

## sched_getscheduler

Establece o consulta política de planificación, respectivamente.

- **Entradas de tabla:** [common 145](../original/arch/x86/entry/syscalls/syscall_64.tbl#L157) → `sys_sched_getscheduler`; [i386 157](../original/arch/x86/entry/syscalls/syscall_32.tbl#L172) → `sys_sched_getscheduler`.
- **Manual original 6.20:** [man/man2/sched_setscheduler.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/sched_setscheduler.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EINVAL`, `EPERM`, `ESRCH`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:650`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L650) — `asmlinkage long sys_sched_getscheduler(pid_t pid);`.
- **[Manual completo en castellano (borrador automático)](manual-es/sched_setscheduler.md)**.

## sched_rr_get_interval

Consulta el intervalo de turno SCHED_RR; variante temporal de 64 bits.

- **Entradas de tabla:** [common 148](../original/arch/x86/entry/syscalls/syscall_64.tbl#L160) → `sys_sched_rr_get_interval`; [i386 161](../original/arch/x86/entry/syscalls/syscall_32.tbl#L176) → `sys_sched_rr_get_interval_time32`.
- **Manual original 6.20:** [man/man2/sched_rr_get_interval.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/sched_rr_get_interval.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EFAULT`, `EINVAL`, `ENOSYS`, `ESRCH`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:660`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L660) — `asmlinkage long sys_sched_rr_get_interval(pid_t pid, struct __kernel_timespec __user *interval);`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:662`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L662) — `asmlinkage long sys_sched_rr_get_interval_time32(pid_t pid, struct old_timespec32 __user *interval);`.
- **[Manual completo en castellano (borrador automático)](manual-es/sched_rr_get_interval.md)**.

## sched_rr_get_interval_time64

Consulta el intervalo de turno SCHED_RR; variante temporal de 64 bits.

- **Entradas de tabla:** [i386 423](../original/arch/x86/entry/syscalls/syscall_32.tbl#L431) → `sys_sched_rr_get_interval`.
- **Manual original 6.20:** [man/man2/sched_rr_get_interval.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/sched_rr_get_interval.2?h=man-pages-6.20) — referencia de familia (no página nominal).
- **Códigos citados en ERRORS (familia):** `EFAULT`, `EINVAL`, `ENOSYS`, `ESRCH`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:660`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L660) — `asmlinkage long sys_sched_rr_get_interval(pid_t pid, struct __kernel_timespec __user *interval);`.
- **[Manual completo en castellano (borrador automático)](manual-es/sched_rr_get_interval.md)**.

## sched_setaffinity

Establece o consulta la máscara de CPU del hilo.

- **Entradas de tabla:** [common 203](../original/arch/x86/entry/syscalls/syscall_64.tbl#L215) → `sys_sched_setaffinity`; [i386 241](../original/arch/x86/entry/syscalls/syscall_32.tbl#L256) → `sys_sched_setaffinity`.
- **Manual original 6.20:** [man/man2/sched_setaffinity.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/sched_setaffinity.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EFAULT`, `EINVAL`, `EPERM`, `ESRCH`.
- **Capacidades mencionadas en la página (no requisitos exhaustivos):** `CAP_SYS_NICE`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:653`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L653) — `asmlinkage long sys_sched_setaffinity(pid_t pid, unsigned int len, unsigned long __user *user_mask_ptr);`.
- **[Manual completo en castellano (borrador automático)](manual-es/sched_setaffinity.md)**.

## sched_setattr

Establece o consulta política y atributos ampliados de planificación.

- **Entradas de tabla:** [common 314](../original/arch/x86/entry/syscalls/syscall_64.tbl#L326) → `sys_sched_setattr`; [i386 351](../original/arch/x86/entry/syscalls/syscall_32.tbl#L366) → `sys_sched_setattr`.
- **Manual original 6.20:** [man/man2/sched_setattr.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/sched_setattr.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EBUSY`, `EINVAL`, `EOPNOTSUPP`, `EPERM`, `ESRCH`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:925`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L925) — `asmlinkage long sys_sched_setattr(pid_t pid, struct sched_attr __user *attr, unsigned int flags);`.
- **[Manual completo en castellano (borrador automático)](manual-es/sched_setattr.md)**.

## sched_setparam

Establece o consulta parámetros de planificación, respectivamente.

- **Entradas de tabla:** [common 142](../original/arch/x86/entry/syscalls/syscall_64.tbl#L154) → `sys_sched_setparam`; [i386 154](../original/arch/x86/entry/syscalls/syscall_32.tbl#L169) → `sys_sched_setparam`.
- **Manual original 6.20:** [man/man2/sched_setparam.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/sched_setparam.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EINVAL`, `EPERM`, `ESRCH`.
- **Capacidades mencionadas en la página (no requisitos exhaustivos):** `CAP_SYS_NICE`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:646`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L646) — `asmlinkage long sys_sched_setparam(pid_t pid, struct sched_param __user *param);`.
- **[Manual completo en castellano (borrador automático)](manual-es/sched_setparam.md)**.

## sched_setscheduler

Establece o consulta política de planificación, respectivamente.

- **Entradas de tabla:** [common 144](../original/arch/x86/entry/syscalls/syscall_64.tbl#L156) → `sys_sched_setscheduler`; [i386 156](../original/arch/x86/entry/syscalls/syscall_32.tbl#L171) → `sys_sched_setscheduler`.
- **Manual original 6.20:** [man/man2/sched_setscheduler.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/sched_setscheduler.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EINVAL`, `EPERM`, `ESRCH`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:648`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L648) — `asmlinkage long sys_sched_setscheduler(pid_t pid, int policy, struct sched_param __user *param);`.
- **[Manual completo en castellano (borrador automático)](manual-es/sched_setscheduler.md)**.

## sched_yield

Cede voluntariamente el procesador al planificador.

- **Entradas de tabla:** [common 24](../original/arch/x86/entry/syscalls/syscall_64.tbl#L36) → `sys_sched_yield`; [i386 158](../original/arch/x86/entry/syscalls/syscall_32.tbl#L173) → `sys_sched_yield`.
- **Manual original 6.20:** [man/man2/sched_yield.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/sched_yield.2?h=man-pages-6.20) — directa/remisión incluida.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:657`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L657) — `asmlinkage long sys_sched_yield(void);`.
- **[Manual completo en castellano (borrador automático)](manual-es/sched_yield.md)**.

## set_thread_area

Consulta o modifica información de almacenamiento local al hilo en x86.

- **Entradas de tabla:** [64 205](../original/arch/x86/entry/syscalls/syscall_64.tbl#L217) → sin destino explícito; [i386 243](../original/arch/x86/entry/syscalls/syscall_32.tbl#L258) → `sys_set_thread_area`.
- **Manual original 6.20:** [man/man2/set_thread_area.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/set_thread_area.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EFAULT`, `EINVAL`, `ENOSYS`, `ESRCH`.
- **Declaración:** sin coincidencia directa en las tres cabeceras cotejadas; consultar destino de tabla y fuente aplicable.
- **[Manual completo en castellano (borrador automático)](manual-es/set_thread_area.md)**.

## set_tid_address

Registra la dirección de memoria que el kernel usa al limpiar el TID al salir el hilo; devuelve su TID.

- **Entradas de tabla:** [common 218](../original/arch/x86/entry/syscalls/syscall_64.tbl#L230) → `sys_set_tid_address`; [i386 258](../original/arch/x86/entry/syscalls/syscall_32.tbl#L273) → `sys_set_tid_address`.
- **Manual original 6.20:** [man/man2/set_tid_address.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/set_tid_address.2?h=man-pages-6.20) — directa/remisión incluida.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:568`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L568) — `asmlinkage long sys_set_tid_address(int __user *tidptr);`.
- **[Manual completo en castellano (borrador automático)](manual-es/set_tid_address.md)**.

## setns

Asocia el hilo a uno o más espacios de nombres según el descriptor y los indicadores.

- **Entradas de tabla:** [common 308](../original/arch/x86/entry/syscalls/syscall_64.tbl#L320) → `sys_setns`; [i386 346](../original/arch/x86/entry/syscalls/syscall_32.tbl#L361) → `sys_setns`.
- **Manual original 6.20:** [man/man2/setns.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/setns.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EBADF`, `EINVAL`, `ENOMEM`, `EPERM`, `ESRCH`.
- **Capacidades mencionadas en la página (no requisitos exhaustivos):** `CAP_SYS_ADMIN`, `CAP_SYS_CHROOT`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:906`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L906) — `asmlinkage long sys_setns(int fd, int nstype);`.
- **[Manual completo en castellano (borrador automático)](manual-es/setns.md)**.

## setpgid

Establece el grupo de procesos del proceso seleccionado.

- **Entradas de tabla:** [common 109](../original/arch/x86/entry/syscalls/syscall_64.tbl#L121) → `sys_setpgid`; [i386 57](../original/arch/x86/entry/syscalls/syscall_32.tbl#L72) → `sys_setpgid`.
- **Manual original 6.20:** [man/man2/setpgid.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/setpgid.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EACCES`, `EINVAL`, `EPERM`, `ESRCH`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:704`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L704) — `asmlinkage long sys_setpgid(pid_t pid, pid_t pgid);`.
- **[Manual completo en castellano (borrador automático)](manual-es/setpgid.md)**.

## setpriority

Cambia la prioridad nice; nice ajusta la del invocante.

- **Entradas de tabla:** [common 141](../original/arch/x86/entry/syscalls/syscall_64.tbl#L153) → `sys_setpriority`; [i386 97](../original/arch/x86/entry/syscalls/syscall_32.tbl#L112) → `sys_setpriority`.
- **Manual original 6.20:** [man/man2/getpriority.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/getpriority.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EACCES`, `EINVAL`, `EPERM`, `ESRCH`.
- **Capacidades mencionadas en la página (no requisitos exhaustivos):** `CAP_SYS_NICE`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:689`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L689) — `asmlinkage long sys_setpriority(int which, int who, int niceval);`.
- **[Manual completo en castellano (borrador automático)](manual-es/getpriority.md)**.

## setrlimit

Establece límites de recursos del proceso.

- **Entradas de tabla:** [common 160](../original/arch/x86/entry/syscalls/syscall_64.tbl#L172) → `sys_setrlimit`; [i386 75](../original/arch/x86/entry/syscalls/syscall_32.tbl#L90) → `sys_setrlimit`.
- **Manual original 6.20:** [man/man2/getrlimit.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/getrlimit.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EFAULT`, `EINVAL`, `EPERM`, `ESRCH`.
- **Capacidades mencionadas en la página (no requisitos exhaustivos):** `CAP_SYS_ADMIN`, `CAP_SYS_RESOURCE`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:715`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L715) — `asmlinkage long sys_setrlimit(unsigned int resource, struct rlimit __user *rlim);`.
- **[Manual completo en castellano (borrador automático)](manual-es/getrlimit.md)**.

## setsid

Crea una sesión y un grupo de procesos nuevos si se cumplen las condiciones.

- **Entradas de tabla:** [common 112](../original/arch/x86/entry/syscalls/syscall_64.tbl#L124) → `sys_setsid`; [i386 66](../original/arch/x86/entry/syscalls/syscall_32.tbl#L81) → `sys_setsid`.
- **Manual original 6.20:** [man/man2/setsid.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/setsid.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EPERM`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:707`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L707) — `asmlinkage long sys_setsid(void);`.
- **[Manual completo en castellano (borrador automático)](manual-es/setsid.md)**.

## times

Consulta tiempos acumulados de CPU y devuelve una referencia temporal en ticks.

- **Entradas de tabla:** [common 100](../original/arch/x86/entry/syscalls/syscall_64.tbl#L112) → `sys_times`; [i386 43](../original/arch/x86/entry/syscalls/syscall_32.tbl#L58) → `sys_times`.
- **Manual original 6.20:** [man/man2/times.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/times.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EFAULT`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:703`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L703) — `asmlinkage long sys_times(struct tms __user *tbuf);`.
- **[Manual completo en castellano (borrador automático)](manual-es/times.md)**.

## ugetrlimit

Consulta límites de recursos; ugetrlimit designa una variante histórica de ABI.

- **Entradas de tabla:** [i386 191](../original/arch/x86/entry/syscalls/syscall_32.tbl#L206) → `sys_getrlimit`.
- **Manual original 6.20:** [man/man2/getrlimit.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/getrlimit.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EFAULT`, `EINVAL`, `EPERM`, `ESRCH`.
- **Capacidades mencionadas en la página (no requisitos exhaustivos):** `CAP_SYS_ADMIN`, `CAP_SYS_RESOURCE`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:713`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L713) — `asmlinkage long sys_getrlimit(unsigned int resource, struct rlimit __user *rlim);`.
- **[Manual completo en castellano (borrador automático)](manual-es/getrlimit.md)**.

## unshare

Desasocia recursos hasta entonces compartidos, según indicadores.

- **Entradas de tabla:** [common 272](../original/arch/x86/entry/syscalls/syscall_64.tbl#L284) → `sys_unshare`; [i386 310](../original/arch/x86/entry/syscalls/syscall_32.tbl#L325) → `sys_unshare`.
- **Manual original 6.20:** [man/man2/unshare.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/unshare.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EINVAL`, `ENOMEM`, `ENOSPC`, `EPERM`, `EUSERS`.
- **Capacidades mencionadas en la página (no requisitos exhaustivos):** `CAP_SYS_ADMIN`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:569`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L569) — `asmlinkage long sys_unshare(unsigned long unshare_flags);`.
- **[Manual completo en castellano (borrador automático)](manual-es/unshare.md)**.

## vfork

Crea un hijo y suspende al padre hasta que el hijo ejecute otro programa o termine; comparte temporalmente el espacio de memoria.

- **Entradas de tabla:** [common 58](../original/arch/x86/entry/syscalls/syscall_64.tbl#L70) → `sys_vfork`; [i386 190](../original/arch/x86/entry/syscalls/syscall_32.tbl#L205) → `sys_vfork`.
- **Manual original 6.20:** [man/man2/vfork.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/vfork.2?h=man-pages-6.20) — directa/remisión incluida.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:1110`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L1110) — `asmlinkage long sys_vfork(void);`.
- **[Manual completo en castellano (borrador automático)](manual-es/vfork.md)**.

## wait4

Espera y obtiene estados de hijos: waitpid selecciona por PID/grupo; wait4 añade consumo de recursos; waitid selecciona por tipo de identificador y devuelve siginfo.

- **Entradas de tabla:** [common 61](../original/arch/x86/entry/syscalls/syscall_64.tbl#L73) → `sys_wait4`; [i386 114](../original/arch/x86/entry/syscalls/syscall_32.tbl#L129) → `sys_wait4`.
- **Manual original 6.20:** [man/man2/wait4.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/wait4.2?h=man-pages-6.20) — directa/remisión incluida.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:880`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L880) — `asmlinkage long sys_wait4(pid_t pid, int __user *stat_addr, int options, struct rusage __user *ru);`.
- **[Manual completo en castellano (borrador automático)](manual-es/wait4.md)**.

## waitid

Espera y obtiene estados de hijos: waitpid selecciona por PID/grupo; wait4 añade consumo de recursos; waitid selecciona por tipo de identificador y devuelve siginfo.

- **Entradas de tabla:** [64 247](../original/arch/x86/entry/syscalls/syscall_64.tbl#L259) → `sys_waitid`; [x32 529](../original/arch/x86/entry/syscalls/syscall_64.tbl#L421) → `compat_sys_waitid`; [i386 284](../original/arch/x86/entry/syscalls/syscall_32.tbl#L299) → `sys_waitid`.
- **Manual original 6.20:** [man/man2/wait.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/wait.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EAGAIN`, `ECHILD`, `EINTR`, `EINVAL`, `ESRCH`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:565`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L565) — `asmlinkage long sys_waitid(int which, pid_t pid, struct siginfo __user *infop, int options, struct rusage __user *ru);`.
- **Declaración fuente (no API C de usuario):** [`include/linux/compat.h:675`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/compat.h#L675) — `asmlinkage long compat_sys_waitid(int, compat_pid_t, struct compat_siginfo __user *, int, struct compat_rusage __user *);`.
- **[Traducción de la página completa](manual-es/wait.md)**.

## waitpid

Espera y obtiene estados de hijos: waitpid selecciona por PID/grupo; wait4 añade consumo de recursos; waitid selecciona por tipo de identificador y devuelve siginfo.

- **Entradas de tabla:** [i386 7](../original/arch/x86/entry/syscalls/syscall_32.tbl#L22) → `sys_waitpid`.
- **Manual original 6.20:** [man/man2/wait.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/wait.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EAGAIN`, `ECHILD`, `EINTR`, `EINVAL`, `ESRCH`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:1153`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L1153) — `asmlinkage long sys_waitpid(pid_t pid, int __user *stat_addr, int options);`.
- **[Traducción de la página completa](manual-es/wait.md)**.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../README.md)

<!-- magnux:navigation:end -->

# E/S asíncrona y multiplexación
> [Volver a la guía de syscalls](README.md) · [Interfaz externa](../README.md) · [Manifiesto de fuentes](fuentes-man-pages.md)

**17-12-2026. Repertorio funcional en castellano asistido por IA.** Guía rápida de lectura para auditoría; las páginas completas se enlazan desde cada entrada con manual asociado. Números y destinos: tablas x86 del árbol Linux v6.18.66. Las declaraciones enlazadas proceden de cabeceras internas de la fuente y sirven solo para reconocer argumentos y tipos del punto de entrada; no son prototipos públicos en C ni instrucciones de ensamblador. Las variantes de una familia conservan cada nombre; las descripciones compartidas distinguen las variantes cuando corresponde.

Las menciones a errno y CAP_* se extraen del texto original de la página asociada (puede abarcar varias variantes, describir libc o citar capacidades por otros motivos); no prueban cada error, requisito o retorno en esta ABI o configuración. No se indican valores de retorno sin verificar. Sin destino explícito o sys_ni_syscall = entrada histórica/no operativa según la tabla, no funcionalidad acreditada. No se presupone autorización de xuped.

## _newselect

Espera disponibilidad de descriptores; _newselect identifica variante histórica de argumentos separados.

- **Entradas de tabla:** [i386 142](../original/arch/x86/entry/syscalls/syscall_32.tbl#L157) → `sys_select`.
- **Manual original 6.20:** [man/man2/select.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/select.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EBADF`, `EINTR`, `EINVAL`, `ENOMEM`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:1103`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L1103) — `asmlinkage long sys_select(int n, fd_set __user *inp, fd_set __user *outp, fd_set __user *exp, struct __kernel_old_timeval __user *tvp);`.
- **[Manual completo en castellano (borrador automático)](manual-es/select.md)**.

## epoll_create

Crea instancia epoll; create1 admite indicadores.

- **Entradas de tabla:** [common 213](../original/arch/x86/entry/syscalls/syscall_64.tbl#L225) → `sys_epoll_create`; [i386 254](../original/arch/x86/entry/syscalls/syscall_32.tbl#L269) → `sys_epoll_create`.
- **Manual original 6.20:** [man/man2/epoll_create.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/epoll_create.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EINVAL`, `EMFILE`, `ENFILE`, `ENOMEM`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:1064`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L1064) — `asmlinkage long sys_epoll_create(int size);`.
- **[Manual completo en castellano (borrador automático)](manual-es/epoll_create.md)**.

## epoll_create1

Crea instancia epoll; create1 admite indicadores.

- **Entradas de tabla:** [common 291](../original/arch/x86/entry/syscalls/syscall_64.tbl#L303) → `sys_epoll_create1`; [i386 329](../original/arch/x86/entry/syscalls/syscall_32.tbl#L344) → `sys_epoll_create1`.
- **Manual original 6.20:** [man/man2/epoll_create.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/epoll_create.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EINVAL`, `EMFILE`, `ENFILE`, `ENOMEM`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:387`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L387) — `asmlinkage long sys_epoll_create1(int flags);`.
- **[Manual completo en castellano (borrador automático)](manual-es/epoll_create.md)**.

## epoll_ctl

Añade, modifica o retira registros epoll; nombre old corresponde a entrada histórica.

- **Entradas de tabla:** [common 233](../original/arch/x86/entry/syscalls/syscall_64.tbl#L245) → `sys_epoll_ctl`; [i386 255](../original/arch/x86/entry/syscalls/syscall_32.tbl#L270) → `sys_epoll_ctl`.
- **Manual original 6.20:** [man/man2/epoll_ctl.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/epoll_ctl.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EBADF`, `EEXIST`, `EINVAL`, `ELOOP`, `ENOENT`, `ENOMEM`, `ENOSPC`, `EPERM`.
- **Capacidades mencionadas en la página (no requisitos exhaustivos):** `CAP_BLOCK_SUSPEND`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:388`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L388) — `asmlinkage long sys_epoll_ctl(int epfd, int op, int fd, struct epoll_event __user *event);`.
- **[Manual completo en castellano (borrador automático)](manual-es/epoll_ctl.md)**.

## epoll_ctl_old

Añade, modifica o retira registros epoll; nombre old corresponde a entrada histórica.

- **Entradas de tabla:** [64 214](../original/arch/x86/entry/syscalls/syscall_64.tbl#L226) → sin destino explícito.
- **Manual original 6.20:** [man/man2/epoll_ctl.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/epoll_ctl.2?h=man-pages-6.20) — referencia de familia (no página nominal).
- **Códigos citados en ERRORS (familia):** `EBADF`, `EEXIST`, `EINVAL`, `ELOOP`, `ENOENT`, `ENOMEM`, `ENOSPC`, `EPERM`.
- **Capacidades mencionadas en la página (no requisitos exhaustivos):** `CAP_BLOCK_SUSPEND`.
- **Declaración:** sin coincidencia directa en las tres cabeceras cotejadas; consultar destino de tabla y fuente aplicable.
- **[Manual completo en castellano (borrador automático)](manual-es/epoll_ctl.md)**.

## epoll_pwait

Espera eventos epoll con máscara de señales temporal; pwait2 permite plazo de nanosegundos.

- **Entradas de tabla:** [common 281](../original/arch/x86/entry/syscalls/syscall_64.tbl#L293) → `sys_epoll_pwait`; [i386 319](../original/arch/x86/entry/syscalls/syscall_32.tbl#L334) → `sys_epoll_pwait`.
- **Manual original 6.20:** [man/man2/epoll_wait.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/epoll_wait.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EBADF`, `EFAULT`, `EINTR`, `EINVAL`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:390`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L390) — `asmlinkage long sys_epoll_pwait(int epfd, struct epoll_event __user *events, int maxevents, int timeout, const sigset_t __user *sigmask, size_t sigsetsize);`.
- **[Manual completo en castellano (borrador automático)](manual-es/epoll_wait.md)**.

## epoll_pwait2

Espera eventos epoll con máscara de señales temporal; pwait2 permite plazo de nanosegundos.

- **Entradas de tabla:** [common 441](../original/arch/x86/entry/syscalls/syscall_64.tbl#L368) → `sys_epoll_pwait2`; [i386 441](../original/arch/x86/entry/syscalls/syscall_32.tbl#L449) → `sys_epoll_pwait2`.
- **Manual original 6.20:** [man/man2/epoll_wait.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/epoll_wait.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EBADF`, `EFAULT`, `EINTR`, `EINVAL`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:394`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L394) — `asmlinkage long sys_epoll_pwait2(int epfd, struct epoll_event __user *events, int maxevents, const struct __kernel_timespec __user *timeout, const sigset_t __user *sigmask, size_t sigsetsize);`.
- **[Manual completo en castellano (borrador automático)](manual-es/epoll_wait.md)**.

## epoll_wait

Espera eventos epoll; nombre old corresponde a entrada histórica.

- **Entradas de tabla:** [common 232](../original/arch/x86/entry/syscalls/syscall_64.tbl#L244) → `sys_epoll_wait`; [i386 256](../original/arch/x86/entry/syscalls/syscall_32.tbl#L271) → `sys_epoll_wait`.
- **Manual original 6.20:** [man/man2/epoll_wait.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/epoll_wait.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EBADF`, `EFAULT`, `EINTR`, `EINVAL`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:1107`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L1107) — `asmlinkage long sys_epoll_wait(int epfd, struct epoll_event __user *events, int maxevents, int timeout);`.
- **[Manual completo en castellano (borrador automático)](manual-es/epoll_wait.md)**.

## epoll_wait_old

Espera eventos epoll; nombre old corresponde a entrada histórica.

- **Entradas de tabla:** [64 215](../original/arch/x86/entry/syscalls/syscall_64.tbl#L227) → sin destino explícito.
- **Manual original 6.20:** [man/man2/epoll_wait.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/epoll_wait.2?h=man-pages-6.20) — referencia de familia (no página nominal).
- **Códigos citados en ERRORS (familia):** `EBADF`, `EFAULT`, `EINTR`, `EINVAL`.
- **Declaración:** sin coincidencia directa en las tres cabeceras cotejadas; consultar destino de tabla y fuente aplicable.
- **[Manual completo en castellano (borrador automático)](manual-es/epoll_wait.md)**.

## io_cancel

Intenta cancelar una operación AIO.

- **Entradas de tabla:** [common 210](../original/arch/x86/entry/syscalls/syscall_64.tbl#L222) → `sys_io_cancel`; [i386 249](../original/arch/x86/entry/syscalls/syscall_32.tbl#L264) → `sys_io_cancel`.
- **Manual original 6.20:** [man/man2/io_cancel.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/io_cancel.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EAGAIN`, `EFAULT`, `EINVAL`, `ENOSYS`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:314`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L314) — `asmlinkage long sys_io_cancel(aio_context_t ctx_id, struct iocb __user *iocb, struct io_event __user *result);`.
- **[Manual completo en castellano (borrador automático)](manual-es/io_cancel.md)**.

## io_destroy

Destruye contexto de E/S asíncrona.

- **Entradas de tabla:** [common 207](../original/arch/x86/entry/syscalls/syscall_64.tbl#L219) → `sys_io_destroy`; [i386 246](../original/arch/x86/entry/syscalls/syscall_32.tbl#L261) → `sys_io_destroy`.
- **Manual original 6.20:** [man/man2/io_destroy.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/io_destroy.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EFAULT`, `EINVAL`, `ENOSYS`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:311`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L311) — `asmlinkage long sys_io_destroy(aio_context_t ctx);`.
- **[Manual completo en castellano (borrador automático)](manual-es/io_destroy.md)**.

## io_getevents

Recoge eventos completados del contexto AIO.

- **Entradas de tabla:** [common 208](../original/arch/x86/entry/syscalls/syscall_64.tbl#L220) → `sys_io_getevents`; [i386 247](../original/arch/x86/entry/syscalls/syscall_32.tbl#L262) → `sys_io_getevents_time32`.
- **Manual original 6.20:** [man/man2/io_getevents.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/io_getevents.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EFAULT`, `EINTR`, `EINVAL`, `ENOSYS`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:316`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L316) — `asmlinkage long sys_io_getevents(aio_context_t ctx_id, long min_nr, long nr, struct io_event __user *events, struct __kernel_timespec __user *timeout);`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:321`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L321) — `asmlinkage long sys_io_getevents_time32(__u32 ctx_id, __s32 min_nr, __s32 nr, struct io_event __user *events, struct old_timespec32 __user *timeout);`.
- **[Manual completo en castellano (borrador automático)](manual-es/io_getevents.md)**.

## io_pgetevents

Recoge eventos AIO con máscara de señales temporal; variante temporal de 64 bits.

- **Entradas de tabla:** [common 333](../original/arch/x86/entry/syscalls/syscall_64.tbl#L345) → `sys_io_pgetevents`; [i386 385](../original/arch/x86/entry/syscalls/syscall_32.tbl#L400) → `sys_io_pgetevents_time32`.
- **Manual:** no se halló página propia o remisión aplicable en man-pages 6.20. Consultar fuente fijada; pendiente descripción íntegra.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:326`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L326) — `asmlinkage long sys_io_pgetevents(aio_context_t ctx_id, long min_nr, long nr, struct io_event __user *events, struct __kernel_timespec __user *timeout, const struct __aio_sigset __user *sig);`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:332`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L332) — `asmlinkage long sys_io_pgetevents_time32(aio_context_t ctx_id, long min_nr, long nr, struct io_event __user *events, struct old_timespec32 __user *timeout, const struct __aio_sigset __user *sig);`.
- **Evidencia de la operación nueva/específica:** [`fs/aio.c:2293`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/fs/aio.c#L2293).

## io_pgetevents_time64

Recoge eventos AIO con máscara de señales temporal; variante temporal de 64 bits.

- **Entradas de tabla:** [i386 416](../original/arch/x86/entry/syscalls/syscall_32.tbl#L424) → `sys_io_pgetevents`.
- **Manual:** no se halló página propia o remisión aplicable en man-pages 6.20. Consultar fuente fijada; pendiente descripción íntegra.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:326`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L326) — `asmlinkage long sys_io_pgetevents(aio_context_t ctx_id, long min_nr, long nr, struct io_event __user *events, struct __kernel_timespec __user *timeout, const struct __aio_sigset __user *sig);`.
- **Evidencia de la operación nueva/específica:** [`fs/aio.c:2430`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/fs/aio.c#L2430).

## io_setup

Crea contexto de E/S asíncrona Linux AIO.

- **Entradas de tabla:** [64 206](../original/arch/x86/entry/syscalls/syscall_64.tbl#L218) → `sys_io_setup`; [x32 543](../original/arch/x86/entry/syscalls/syscall_64.tbl#L435) → `compat_sys_io_setup`; [i386 245](../original/arch/x86/entry/syscalls/syscall_32.tbl#L260) → `sys_io_setup`.
- **Manual original 6.20:** [man/man2/io_setup.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/io_setup.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EAGAIN`, `EFAULT`, `EINVAL`, `ENOMEM`, `ENOSYS`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:310`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L310) — `asmlinkage long sys_io_setup(unsigned nr_reqs, aio_context_t __user *ctx);`.
- **Declaración fuente (no API C de usuario):** [`include/linux/compat.h:573`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/compat.h#L573) — `asmlinkage long compat_sys_io_setup(unsigned nr_reqs, u32 __user *ctx32p);`.
- **[Manual completo en castellano (borrador automático)](manual-es/io_setup.md)**.

## io_submit

Presenta operaciones AIO para ejecución.

- **Entradas de tabla:** [64 209](../original/arch/x86/entry/syscalls/syscall_64.tbl#L221) → `sys_io_submit`; [x32 544](../original/arch/x86/entry/syscalls/syscall_64.tbl#L436) → `compat_sys_io_submit`; [i386 248](../original/arch/x86/entry/syscalls/syscall_32.tbl#L263) → `sys_io_submit`.
- **Manual original 6.20:** [man/man2/io_submit.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/io_submit.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EAGAIN`, `EBADF`, `EFAULT`, `EINVAL`, `ENOSYS`, `EPERM`.
- **Capacidades mencionadas en la página (no requisitos exhaustivos):** `CAP_SYS_ADMIN`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:312`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L312) — `asmlinkage long sys_io_submit(aio_context_t, long, struct iocb __user * __user *);`.
- **Declaración fuente (no API C de usuario):** [`include/linux/compat.h:574`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/compat.h#L574) — `asmlinkage long compat_sys_io_submit(compat_aio_context_t ctx_id, int nr, u32 __user *iocb);`.
- **[Manual completo en castellano (borrador automático)](manual-es/io_submit.md)**.

## io_uring_enter

Presenta peticiones y/o espera finalizaciones de io_uring según indicadores.

- **Entradas de tabla:** [common 426](../original/arch/x86/entry/syscalls/syscall_64.tbl#L353) → `sys_io_uring_enter`; [i386 426](../original/arch/x86/entry/syscalls/syscall_32.tbl#L434) → `sys_io_uring_enter`.
- **Manual:** no se halló página propia o remisión aplicable en man-pages 6.20. Consultar fuente fijada; pendiente descripción íntegra.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:340`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L340) — `asmlinkage long sys_io_uring_enter(unsigned int fd, u32 to_submit, u32 min_complete, u32 flags, const void __user *argp, size_t argsz);`.
- **Evidencia de la operación nueva/específica:** [`io_uring/io_uring.c:3423`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/io_uring/io_uring.c#L3423).

## io_uring_register

Registra o consulta recursos y configuración de io_uring según opcode.

- **Entradas de tabla:** [common 427](../original/arch/x86/entry/syscalls/syscall_64.tbl#L354) → `sys_io_uring_register`; [i386 427](../original/arch/x86/entry/syscalls/syscall_32.tbl#L435) → `sys_io_uring_register`.
- **Manual:** no se halló página propia o remisión aplicable en man-pages 6.20. Consultar fuente fijada; pendiente descripción íntegra.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:343`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L343) — `asmlinkage long sys_io_uring_register(unsigned int fd, unsigned int op, void __user *arg, unsigned int nr_args);`.
- **Evidencia de la operación nueva/específica:** [`io_uring/register.c:954`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/io_uring/register.c#L954).

## io_uring_setup

Crea anillos compartidos de envío y finalización de E/S y devuelve descriptor.

- **Entradas de tabla:** [common 425](../original/arch/x86/entry/syscalls/syscall_64.tbl#L352) → `sys_io_uring_setup`; [i386 425](../original/arch/x86/entry/syscalls/syscall_32.tbl#L433) → `sys_io_uring_setup`.
- **Manual:** no se halló página propia o remisión aplicable en man-pages 6.20. Consultar fuente fijada; pendiente descripción íntegra.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:338`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L338) — `asmlinkage long sys_io_uring_setup(u32 entries, struct io_uring_params __user *p);`.
- **Evidencia de la operación nueva/específica:** [`io_uring/io_uring.c:3937`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/io_uring/io_uring.c#L3937).

## poll

Espera eventos en una lista de descriptores.

- **Entradas de tabla:** [common 7](../original/arch/x86/entry/syscalls/syscall_64.tbl#L19) → `sys_poll`; [i386 168](../original/arch/x86/entry/syscalls/syscall_32.tbl#L183) → `sys_poll`.
- **Manual original 6.20:** [man/man2/poll.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/poll.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EFAULT`, `EINTR`, `EINVAL`, `ENOMEM`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:1105`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L1105) — `asmlinkage long sys_poll(struct pollfd __user *ufds, unsigned int nfds, int timeout);`.
- **[Manual completo en castellano (borrador automático)](manual-es/poll.md)**.

## ppoll

Espera eventos con máscara temporal de señales y plazo preciso; variante temporal de 64 bits.

- **Entradas de tabla:** [common 271](../original/arch/x86/entry/syscalls/syscall_64.tbl#L283) → `sys_ppoll`; [i386 309](../original/arch/x86/entry/syscalls/syscall_32.tbl#L324) → `sys_ppoll_time32`.
- **Manual original 6.20:** [man/man2/poll.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/poll.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EFAULT`, `EINTR`, `EINVAL`, `ENOMEM`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:511`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L511) — `asmlinkage long sys_ppoll(struct pollfd __user *, unsigned int, struct __kernel_timespec __user *, const sigset_t __user *, size_t);`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:514`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L514) — `asmlinkage long sys_ppoll_time32(struct pollfd __user *, unsigned int, struct old_timespec32 __user *, const sigset_t __user *, size_t);`.
- **[Manual completo en castellano (borrador automático)](manual-es/poll.md)**.

## ppoll_time64

Espera eventos con máscara temporal de señales y plazo preciso; variante temporal de 64 bits.

- **Entradas de tabla:** [i386 414](../original/arch/x86/entry/syscalls/syscall_32.tbl#L423) → `sys_ppoll`.
- **Manual original 6.20:** [man/man2/poll.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/poll.2?h=man-pages-6.20) — referencia de familia (no página nominal).
- **Códigos citados en ERRORS (familia):** `EFAULT`, `EINTR`, `EINVAL`, `ENOMEM`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:511`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L511) — `asmlinkage long sys_ppoll(struct pollfd __user *, unsigned int, struct __kernel_timespec __user *, const sigset_t __user *, size_t);`.
- **[Manual completo en castellano (borrador automático)](manual-es/poll.md)**.

## pselect6

Espera descriptores con máscara de señales temporal; variante cruda y variante temporal de 64 bits.

- **Entradas de tabla:** [common 270](../original/arch/x86/entry/syscalls/syscall_64.tbl#L282) → `sys_pselect6`; [i386 308](../original/arch/x86/entry/syscalls/syscall_32.tbl#L323) → `sys_pselect6_time32`.
- **Manual original 6.20:** [man/man2/select.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/select.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EBADF`, `EINTR`, `EINVAL`, `ENOMEM`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:505`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L505) — `asmlinkage long sys_pselect6(int, fd_set __user *, fd_set __user *, fd_set __user *, struct __kernel_timespec __user *, void __user *);`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:508`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L508) — `asmlinkage long sys_pselect6_time32(int, fd_set __user *, fd_set __user *, fd_set __user *, struct old_timespec32 __user *, void __user *);`.
- **[Manual completo en castellano (borrador automático)](manual-es/select.md)**.

## pselect6_time64

Espera descriptores con máscara de señales temporal; variante cruda y variante temporal de 64 bits.

- **Entradas de tabla:** [i386 413](../original/arch/x86/entry/syscalls/syscall_32.tbl#L422) → `sys_pselect6`.
- **Manual original 6.20:** [man/man2/select.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/select.2?h=man-pages-6.20) — referencia de familia (no página nominal).
- **Códigos citados en ERRORS (familia):** `EBADF`, `EINTR`, `EINVAL`, `ENOMEM`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:505`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L505) — `asmlinkage long sys_pselect6(int, fd_set __user *, fd_set __user *, fd_set __user *, struct __kernel_timespec __user *, void __user *);`.
- **[Manual completo en castellano (borrador automático)](manual-es/select.md)**.

## select

Espera disponibilidad de descriptores; _newselect identifica variante histórica de argumentos separados.

- **Entradas de tabla:** [common 23](../original/arch/x86/entry/syscalls/syscall_64.tbl#L35) → `sys_select`; [i386 82](../original/arch/x86/entry/syscalls/syscall_32.tbl#L97) → `sys_old_select`.
- **Manual original 6.20:** [man/man2/select.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/select.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EBADF`, `EINTR`, `EINVAL`, `ENOMEM`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:1103`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L1103) — `asmlinkage long sys_select(int n, fd_set __user *inp, fd_set __user *outp, fd_set __user *exp, struct __kernel_old_timeval __user *tvp);`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:1196`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L1196) — `asmlinkage long sys_old_select(struct sel_arg_struct __user *arg);`.
- **[Manual completo en castellano (borrador automático)](manual-es/select.md)**.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../README.md)

<!-- magnux:navigation:end -->

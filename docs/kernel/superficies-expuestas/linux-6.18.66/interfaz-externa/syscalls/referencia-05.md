# Memoria, sincronización e IPC
> [Volver a la guía de syscalls](README.md) · [Interfaz externa](../README.md) · [Manifiesto de fuentes](fuentes-man-pages.md)

**17-12-2026. Repertorio funcional en castellano asistido por IA.** Guía rápida de lectura para auditoría; las páginas completas se enlazan desde cada entrada con manual asociado. Números y destinos: tablas x86 del árbol Linux v6.18.66. Las declaraciones enlazadas proceden de cabeceras internas de la fuente y sirven solo para reconocer argumentos y tipos del punto de entrada; no son prototipos públicos en C ni instrucciones de ensamblador. Las variantes de una familia conservan cada nombre; las descripciones compartidas distinguen las variantes cuando corresponde.

Las menciones a errno y CAP_* se extraen del texto original de la página asociada (puede abarcar varias variantes, describir libc o citar capacidades por otros motivos); no prueban cada error, requisito o retorno en esta ABI o configuración. No se indican valores de retorno sin verificar. Sin destino explícito o sys_ni_syscall = entrada histórica/no operativa según la tabla, no funcionalidad acreditada. No se presupone autorización de xuped.

## brk

Solicita cambiar el final del segmento de datos del proceso.

- **Entradas de tabla:** [common 12](../original/arch/x86/entry/syscalls/syscall_64.tbl#L24) → `sys_brk`; [i386 45](../original/arch/x86/entry/syscalls/syscall_32.tbl#L60) → `sys_brk`.
- **Manual original 6.20:** [man/man2/brk.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/brk.2?h=man-pages-6.20) — directa/remisión incluida.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:793`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L793) — `asmlinkage long sys_brk(unsigned long brk);`.
- **[Manual completo en castellano (borrador automático)](manual-es/brk.md)**.

## eventfd

Crea descriptor de notificación basado en contador; eventfd2 admite indicadores.

- **Entradas de tabla:** [common 284](../original/arch/x86/entry/syscalls/syscall_64.tbl#L296) → `sys_eventfd`; [i386 323](../original/arch/x86/entry/syscalls/syscall_32.tbl#L338) → `sys_eventfd`.
- **Manual original 6.20:** [man/man2/eventfd.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/eventfd.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EINVAL`, `EMFILE`, `ENFILE`, `ENODEV`, `ENOMEM`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:1066`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L1066) — `asmlinkage long sys_eventfd(unsigned int count);`.
- **[Manual completo en castellano (borrador automático)](manual-es/eventfd.md)**.

## eventfd2

Crea descriptor de notificación basado en contador; eventfd2 admite indicadores.

- **Entradas de tabla:** [common 290](../original/arch/x86/entry/syscalls/syscall_64.tbl#L302) → `sys_eventfd2`; [i386 328](../original/arch/x86/entry/syscalls/syscall_32.tbl#L343) → `sys_eventfd2`.
- **Manual original 6.20:** [man/man2/eventfd.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/eventfd.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EINVAL`, `EMFILE`, `ENFILE`, `ENODEV`, `ENOMEM`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:386`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L386) — `asmlinkage long sys_eventfd2(unsigned int count, int flags);`.
- **[Manual completo en castellano (borrador automático)](manual-es/eventfd.md)**.

## futex

Ejecuta operaciones de sincronización futex según código; variante temporal de 64 bits.

- **Entradas de tabla:** [common 202](../original/arch/x86/entry/syscalls/syscall_64.tbl#L214) → `sys_futex`; [i386 240](../original/arch/x86/entry/syscalls/syscall_32.tbl#L255) → `sys_futex_time32`.
- **Manual original 6.20:** [man/man2/futex.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/futex.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EACCES`, `EFAULT`, `EINVAL`, `ENOSYS`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:570`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L570) — `asmlinkage long sys_futex(u32 __user *uaddr, int op, u32 val, const struct __kernel_timespec __user *utime, u32 __user *uaddr2, u32 val3);`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:573`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L573) — `asmlinkage long sys_futex_time32(u32 __user *uaddr, int op, u32 val, const struct old_timespec32 __user *utime, u32 __user *uaddr2, u32 val3);`.
- **[Manual completo en castellano (borrador automático)](manual-es/futex.md)**.

## futex_requeue

Reencola esperadores entre futex según sus parámetros.

- **Entradas de tabla:** [common 456](../original/arch/x86/entry/syscalls/syscall_64.tbl#L383) → `sys_futex_requeue`; [i386 456](../original/arch/x86/entry/syscalls/syscall_32.tbl#L464) → `sys_futex_requeue`.
- **Manual:** no se halló página propia o remisión aplicable en man-pages 6.20. Consultar fuente fijada; pendiente descripción íntegra.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:592`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L592) — `asmlinkage long sys_futex_requeue(struct futex_waitv __user *waiters, unsigned int flags, int nr_wake, int nr_requeue);`.
- **Evidencia de la operación nueva/específica:** [`kernel/futex/syscalls.c:442`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/kernel/futex/syscalls.c#L442).

## futex_time64

Ejecuta operaciones de sincronización futex según código; variante temporal de 64 bits.

- **Entradas de tabla:** [i386 422](../original/arch/x86/entry/syscalls/syscall_32.tbl#L430) → `sys_futex`.
- **Manual original 6.20:** [man/man2/futex.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/futex.2?h=man-pages-6.20) — referencia de familia (no página nominal).
- **Códigos citados en ERRORS (familia):** `EACCES`, `EFAULT`, `EINVAL`, `ENOSYS`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:570`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L570) — `asmlinkage long sys_futex(u32 __user *uaddr, int op, u32 val, const struct __kernel_timespec __user *utime, u32 __user *uaddr2, u32 val3);`.
- **[Manual completo en castellano (borrador automático)](manual-es/futex.md)**.

## futex_wait

Espera sobre un futex según valor, máscara, indicadores y tiempo.

- **Entradas de tabla:** [common 455](../original/arch/x86/entry/syscalls/syscall_64.tbl#L382) → `sys_futex_wait`; [i386 455](../original/arch/x86/entry/syscalls/syscall_32.tbl#L463) → `sys_futex_wait`.
- **Manual:** no se halló página propia o remisión aplicable en man-pages 6.20. Consultar fuente fijada; pendiente descripción íntegra.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:588`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L588) — `asmlinkage long sys_futex_wait(void __user *uaddr, unsigned long val, unsigned long mask, unsigned int flags, struct __kernel_timespec __user *timespec, clockid_t clockid);`.
- **Evidencia de la operación nueva/específica:** [`kernel/futex/syscalls.c:398`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/kernel/futex/syscalls.c#L398).

## futex_waitv

Espera que se despierte uno de los futex de un vector.

- **Entradas de tabla:** [common 449](../original/arch/x86/entry/syscalls/syscall_64.tbl#L376) → `sys_futex_waitv`; [i386 449](../original/arch/x86/entry/syscalls/syscall_32.tbl#L457) → `sys_futex_waitv`.
- **Manual original 6.20:** [man/man2/futex_waitv.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/futex_waitv.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EAGAIN`, `EFAULT`, `EINTR`, `EINVAL`, `ETIMEDOUT`, `EWOULDBLOCK`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:582`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L582) — `asmlinkage long sys_futex_waitv(struct futex_waitv __user *waiters, unsigned int nr_futexes, unsigned int flags, struct __kernel_timespec __user *timeout, clockid_t clockid);`.
- **[Manual completo en castellano (borrador automático)](manual-es/futex_waitv.md)**.

## futex_wake

Despierta esperadores de un futex según máscara y límite.

- **Entradas de tabla:** [common 454](../original/arch/x86/entry/syscalls/syscall_64.tbl#L381) → `sys_futex_wake`; [i386 454](../original/arch/x86/entry/syscalls/syscall_32.tbl#L462) → `sys_futex_wake`.
- **Manual:** no se halló página propia o remisión aplicable en man-pages 6.20. Consultar fuente fijada; pendiente descripción íntegra.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:586`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L586) — `asmlinkage long sys_futex_wake(void __user *uaddr, unsigned long mask, int nr, unsigned int flags);`.
- **Evidencia de la operación nueva/específica:** [`kernel/futex/syscalls.c:366`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/kernel/futex/syscalls.c#L366).

## get_mempolicy

Establece o consulta política NUMA del hilo.

- **Entradas de tabla:** [common 239](../original/arch/x86/entry/syscalls/syscall_64.tbl#L251) → `sys_get_mempolicy`; [i386 275](../original/arch/x86/entry/syscalls/syscall_32.tbl#L290) → `sys_get_mempolicy`.
- **Manual original 6.20:** [man/man2/get_mempolicy.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/get_mempolicy.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EFAULT`, `EINVAL`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:854`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L854) — `asmlinkage long sys_get_mempolicy(int __user *policy, unsigned long __user *nmask, unsigned long maxnode, unsigned long addr, unsigned long flags);`.
- **[Manual completo en castellano (borrador automático)](manual-es/get_mempolicy.md)**.

## get_robust_list

Consulta o registra lista de futex robustos para tratamiento al terminar el hilo.

- **Entradas de tabla:** [64 274](../original/arch/x86/entry/syscalls/syscall_64.tbl#L286) → `sys_get_robust_list`; [x32 531](../original/arch/x86/entry/syscalls/syscall_64.tbl#L423) → `compat_sys_get_robust_list`; [i386 312](../original/arch/x86/entry/syscalls/syscall_32.tbl#L327) → `sys_get_robust_list`.
- **Manual original 6.20:** [man/man2/get_robust_list.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/get_robust_list.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EFAULT`, `EINVAL`, `EPERM`, `ESRCH`.
- **Capacidades mencionadas en la página (no requisitos exhaustivos):** `CAP_SYS_PTRACE`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:576`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L576) — `asmlinkage long sys_get_robust_list(int pid, struct robust_list_head __user * __user *head_ptr, size_t __user *len_ptr);`.
- **Declaración fuente (no API C de usuario):** [`include/linux/compat.h:681`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/compat.h#L681) — `asmlinkage long compat_sys_get_robust_list(int pid, compat_uptr_t __user *head_ptr, compat_size_t __user *len_ptr);`.
- **[Manual completo en castellano (borrador automático)](manual-es/get_robust_list.md)**.

## ipc

Multiplexa operaciones IPC System V en ABI histórica.

- **Entradas de tabla:** [i386 117](../original/arch/x86/entry/syscalls/syscall_32.tbl#L132) → `sys_ipc`.
- **Manual original 6.20:** [man/man2/ipc.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/ipc.2?h=man-pages-6.20) — directa/remisión incluida.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:1210`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L1210) — `asmlinkage long sys_ipc(unsigned int call, int first, unsigned long second, unsigned long third, void __user *ptr, long fifth);`.
- **[Manual completo en castellano (borrador automático)](manual-es/ipc.md)**.

## madvise

Comunica política o consejo de uso para un rango de memoria.

- **Entradas de tabla:** [common 28](../original/arch/x86/entry/syscalls/syscall_64.tbl#L40) → `sys_madvise`; [i386 219](../original/arch/x86/entry/syscalls/syscall_32.tbl#L234) → `sys_madvise`.
- **Manual original 6.20:** [man/man2/madvise.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/madvise.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EACCES`, `EAGAIN`, `EBADF`, `EBUSY`, `EFAULT`, `EHWPOISON`, `EINVAL`, `ENOMEM`, `EPERM`.
- **Capacidades mencionadas en la página (no requisitos exhaustivos):** `CAP_SYS_ADMIN`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:841`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L841) — `asmlinkage long sys_madvise(unsigned long start, size_t len, int behavior);`.
- **[Manual completo en castellano (borrador automático)](manual-es/madvise.md)**.

## map_shadow_stack

Crea mapeo de pila sombra para protección de retornos según arquitectura e indicadores.

- **Entradas de tabla:** [common 453](../original/arch/x86/entry/syscalls/syscall_64.tbl#L380) → `sys_map_shadow_stack`; [i386 453](../original/arch/x86/entry/syscalls/syscall_32.tbl#L461) → `sys_map_shadow_stack`.
- **Manual:** no se halló página propia o remisión aplicable en man-pages 6.20. Consultar fuente fijada; pendiente descripción íntegra.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:996`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L996) — `asmlinkage long sys_map_shadow_stack(unsigned long addr, unsigned long size, unsigned int flags);`.
- **Evidencia de la operación nueva/específica:** [`arch/x86/kernel/shstk.c:550`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/arch/x86/kernel/shstk.c#L550).

## mbind

Establece política NUMA de un rango de memoria.

- **Entradas de tabla:** [common 237](../original/arch/x86/entry/syscalls/syscall_64.tbl#L249) → `sys_mbind`; [i386 274](../original/arch/x86/entry/syscalls/syscall_32.tbl#L289) → `sys_mbind`.
- **Manual original 6.20:** [man/man2/mbind.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/mbind.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EFAULT`, `EINVAL`, `ENOMEM`, `EPERM`.
- **Capacidades mencionadas en la página (no requisitos exhaustivos):** `CAP_SYS_NICE`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:849`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L849) — `asmlinkage long sys_mbind(unsigned long start, unsigned long len, unsigned long mode, const unsigned long __user *nmask, unsigned long maxnode, unsigned flags);`.
- **[Manual completo en castellano (borrador automático)](manual-es/mbind.md)**.

## membarrier

Ordena barreras de memoria a hilos según comando y ámbito.

- **Entradas de tabla:** [common 324](../original/arch/x86/entry/syscalls/syscall_64.tbl#L336) → `sys_membarrier`; [i386 375](../original/arch/x86/entry/syscalls/syscall_32.tbl#L390) → `sys_membarrier`.
- **Manual original 6.20:** [man/man2/membarrier.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/membarrier.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EINVAL`, `ENOSYS`, `EPERM`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:945`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L945) — `asmlinkage long sys_membarrier(int cmd, unsigned int flags, int cpu_id);`.
- **[Manual completo en castellano (borrador automático)](manual-es/membarrier.md)**.

## memfd_create

Crea archivo anónimo respaldado por memoria con descriptor.

- **Entradas de tabla:** [common 319](../original/arch/x86/entry/syscalls/syscall_64.tbl#L331) → `sys_memfd_create`; [i386 356](../original/arch/x86/entry/syscalls/syscall_32.tbl#L371) → `sys_memfd_create`.
- **Manual original 6.20:** [man/man2/memfd_create.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/memfd_create.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EFAULT`, `EINVAL`, `EMFILE`, `ENFILE`, `ENOMEM`, `EPERM`.
- **Capacidades mencionadas en la página (no requisitos exhaustivos):** `CAP_IPC_LOCK`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:939`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L939) — `asmlinkage long sys_memfd_create(const char __user *uname_ptr, unsigned int flags);`.
- **[Manual completo en castellano (borrador automático)](manual-es/memfd_create.md)**.

## memfd_secret

Crea descriptor para mapear memoria secreta con restricciones específicas.

- **Entradas de tabla:** [common 447](../original/arch/x86/entry/syscalls/syscall_64.tbl#L374) → `sys_memfd_secret`; [i386 447](../original/arch/x86/entry/syscalls/syscall_32.tbl#L455) → `sys_memfd_secret`.
- **Manual original 6.20:** [man/man2/memfd_secret.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/memfd_secret.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EINVAL`, `EMFILE`, `ENFILE`, `ENOMEM`, `ENOSYS`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:989`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L989) — `asmlinkage long sys_memfd_secret(unsigned int flags);`.
- **[Manual completo en castellano (borrador automático)](manual-es/memfd_secret.md)**.

## migrate_pages

Solicita migrar páginas de un proceso entre conjuntos de nodos NUMA.

- **Entradas de tabla:** [common 256](../original/arch/x86/entry/syscalls/syscall_64.tbl#L268) → `sys_migrate_pages`; [i386 294](../original/arch/x86/entry/syscalls/syscall_32.tbl#L309) → `sys_migrate_pages`.
- **Manual original 6.20:** [man/man2/migrate_pages.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/migrate_pages.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EFAULT`, `EINVAL`, `EPERM`, `ESRCH`.
- **Capacidades mencionadas en la página (no requisitos exhaustivos):** `CAP_SYS_NICE`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:860`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L860) — `asmlinkage long sys_migrate_pages(pid_t pid, unsigned long maxnode, const unsigned long __user *from, const unsigned long __user *to);`.
- **[Manual completo en castellano (borrador automático)](manual-es/migrate_pages.md)**.

## mincore

Consulta residencia de páginas de un rango.

- **Entradas de tabla:** [common 27](../original/arch/x86/entry/syscalls/syscall_64.tbl#L39) → `sys_mincore`; [i386 218](../original/arch/x86/entry/syscalls/syscall_32.tbl#L233) → `sys_mincore`.
- **Manual original 6.20:** [man/man2/mincore.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/mincore.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EAGAIN`, `EFAULT`, `EINVAL`, `ENOMEM`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:839`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L839) — `asmlinkage long sys_mincore(unsigned long start, size_t len, unsigned char __user * vec);`.
- **[Manual completo en castellano (borrador automático)](manual-es/mincore.md)**.

## mlock

Bloquea páginas de un rango en memoria; mlock2 admite indicadores.

- **Entradas de tabla:** [common 149](../original/arch/x86/entry/syscalls/syscall_64.tbl#L161) → `sys_mlock`; [i386 150](../original/arch/x86/entry/syscalls/syscall_32.tbl#L165) → `sys_mlock`.
- **Manual original 6.20:** [man/man2/mlock.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/mlock.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EAGAIN`, `EINVAL`, `ENOMEM`, `EPERM`.
- **Capacidades mencionadas en la página (no requisitos exhaustivos):** `CAP_IPC_LOCK`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:835`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L835) — `asmlinkage long sys_mlock(unsigned long start, size_t len);`.
- **[Manual completo en castellano (borrador automático)](manual-es/mlock.md)**.

## mlock2

Bloquea páginas de un rango en memoria; mlock2 admite indicadores.

- **Entradas de tabla:** [common 325](../original/arch/x86/entry/syscalls/syscall_64.tbl#L337) → `sys_mlock2`; [i386 376](../original/arch/x86/entry/syscalls/syscall_32.tbl#L391) → `sys_mlock2`.
- **Manual original 6.20:** [man/man2/mlock.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/mlock.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EAGAIN`, `EINVAL`, `ENOMEM`, `EPERM`.
- **Capacidades mencionadas en la página (no requisitos exhaustivos):** `CAP_IPC_LOCK`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:946`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L946) — `asmlinkage long sys_mlock2(unsigned long start, size_t len, int flags);`.
- **[Manual completo en castellano (borrador automático)](manual-es/mlock.md)**.

## mlockall

Bloquea o desbloquea las páginas del espacio de direcciones según la operación.

- **Entradas de tabla:** [common 151](../original/arch/x86/entry/syscalls/syscall_64.tbl#L163) → `sys_mlockall`; [i386 152](../original/arch/x86/entry/syscalls/syscall_32.tbl#L167) → `sys_mlockall`.
- **Manual original 6.20:** [man/man2/mlock.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/mlock.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EAGAIN`, `EINVAL`, `ENOMEM`, `EPERM`.
- **Capacidades mencionadas en la página (no requisitos exhaustivos):** `CAP_IPC_LOCK`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:837`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L837) — `asmlinkage long sys_mlockall(int flags);`.
- **[Manual completo en castellano (borrador automático)](manual-es/mlock.md)**.

## mmap

Crea mapeo de memoria de archivo, dispositivo o anónimo; mmap2 usa desplazamiento en unidades de ABI.

- **Entradas de tabla:** [common 9](../original/arch/x86/entry/syscalls/syscall_64.tbl#L21) → `sys_mmap`; [i386 90](../original/arch/x86/entry/syscalls/syscall_32.tbl#L105) → `sys_old_mmap`.
- **Manual original 6.20:** [man/man2/mmap.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/mmap.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EACCES`, `EAGAIN`, `EBADF`, `EEXIST`, `EINVAL`, `ENFILE`, `ENODEV`, `ENOEXEC`, `ENOMEM`, `EOVERFLOW`, `EPERM`, `ETXTBSY`.
- **Capacidades mencionadas en la página (no requisitos exhaustivos):** `CAP_IPC_LOCK`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:1217`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L1217) — `asmlinkage long sys_old_mmap(struct mmap_arg_struct __user *arg);`.
- **[Manual completo en castellano (borrador automático)](manual-es/mmap.md)**.

## mmap2

Crea mapeo de memoria de archivo, dispositivo o anónimo; mmap2 usa desplazamiento en unidades de ABI.

- **Entradas de tabla:** [i386 192](../original/arch/x86/entry/syscalls/syscall_32.tbl#L207) → `sys_mmap_pgoff`.
- **Manual original 6.20:** [man/man2/mmap2.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/mmap2.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EFAULT`, `EINVAL`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:1214`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L1214) — `asmlinkage long sys_mmap_pgoff(unsigned long addr, unsigned long len, unsigned long prot, unsigned long flags, unsigned long fd, unsigned long pgoff);`.
- **[Manual completo en castellano (borrador automático)](manual-es/mmap2.md)**.

## move_pages

Consulta ubicación o mueve páginas individuales entre nodos NUMA.

- **Entradas de tabla:** [64 279](../original/arch/x86/entry/syscalls/syscall_64.tbl#L291) → `sys_move_pages`; [x32 533](../original/arch/x86/entry/syscalls/syscall_64.tbl#L425) → `sys_move_pages`; [i386 317](../original/arch/x86/entry/syscalls/syscall_32.tbl#L332) → `sys_move_pages`.
- **Manual original 6.20:** [man/man2/move_pages.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/move_pages.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EACCES`, `EFAULT`, `EINVAL`, `ENODEV`, `EPERM`, `ESRCH`.
- **Capacidades mencionadas en la página (no requisitos exhaustivos):** `CAP_SYS_NICE`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:863`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L863) — `asmlinkage long sys_move_pages(pid_t pid, unsigned long nr_pages, const void __user * __user *pages, const int __user *nodes, int __user *status, int flags);`.
- **[Manual completo en castellano (borrador automático)](manual-es/move_pages.md)**.

## mprotect

Modifica protecciones de un rango; pkey_mprotect añade clave de protección.

- **Entradas de tabla:** [common 10](../original/arch/x86/entry/syscalls/syscall_64.tbl#L22) → `sys_mprotect`; [i386 125](../original/arch/x86/entry/syscalls/syscall_32.tbl#L140) → `sys_mprotect`.
- **Manual original 6.20:** [man/man2/mprotect.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/mprotect.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EACCES`, `EFAULT`, `EINVAL`, `ENOMEM`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:832`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L832) — `asmlinkage long sys_mprotect(unsigned long start, size_t len, unsigned long prot);`.
- **[Manual completo en castellano (borrador automático)](manual-es/mprotect.md)**.

## mq_getsetattr

Consulta y/o establece atributos de una cola POSIX.

- **Entradas de tabla:** [common 245](../original/arch/x86/entry/syscalls/syscall_64.tbl#L257) → `sys_mq_getsetattr`; [i386 282](../original/arch/x86/entry/syscalls/syscall_32.tbl#L297) → `sys_mq_getsetattr`.
- **Manual original 6.20:** [man/man2/mq_getsetattr.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/mq_getsetattr.2?h=man-pages-6.20) — directa/remisión incluida.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:741`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L741) — `asmlinkage long sys_mq_getsetattr(mqd_t mqdes, const struct mq_attr __user *mqstat, struct mq_attr __user *omqstat);`.
- **[Manual completo en castellano (borrador automático)](manual-es/mq_getsetattr.md)**.

## mq_notify

Registra o retira notificación de llegada a una cola POSIX.

- **Entradas de tabla:** [64 244](../original/arch/x86/entry/syscalls/syscall_64.tbl#L256) → `sys_mq_notify`; [x32 527](../original/arch/x86/entry/syscalls/syscall_64.tbl#L419) → `compat_sys_mq_notify`; [i386 281](../original/arch/x86/entry/syscalls/syscall_32.tbl#L296) → `sys_mq_notify`.
- **Manual original 6.20:** [man/man3/mq_notify.3](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man3/mq_notify.3?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EBADF`, `EBUSY`, `EINVAL`, `ENOMEM`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:740`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L740) — `asmlinkage long sys_mq_notify(mqd_t mqdes, const struct sigevent __user *notification);`.
- **Declaración fuente (no API C de usuario):** [`include/linux/compat.h:742`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/compat.h#L742) — `asmlinkage long compat_sys_mq_notify(mqd_t mqdes, const struct compat_sigevent __user *u_notification);`.
- **[Manual completo en castellano (borrador automático)](manual-es/mq_notify.md)**.

## mq_open

Abre o crea una cola de mensajes POSIX.

- **Entradas de tabla:** [common 240](../original/arch/x86/entry/syscalls/syscall_64.tbl#L252) → `sys_mq_open`; [i386 277](../original/arch/x86/entry/syscalls/syscall_32.tbl#L292) → `sys_mq_open`.
- **Manual original 6.20:** [man/man3/mq_open.3](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man3/mq_open.3?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EACCES`, `EEXIST`, `EINVAL`, `EMFILE`, `ENAMETOOLONG`, `ENFILE`, `ENOENT`, `ENOMEM`, `ENOSPC`.
- **Capacidades mencionadas en la página (no requisitos exhaustivos):** `CAP_SYS_RESOURCE`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:736`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L736) — `asmlinkage long sys_mq_open(const char __user *name, int oflag, umode_t mode, struct mq_attr __user *attr);`.
- **[Manual completo en castellano (borrador automático)](manual-es/mq_open.md)**.

## mq_timedreceive

Recibe mensaje con plazo opcional de cola POSIX; variante temporal de 64 bits.

- **Entradas de tabla:** [common 243](../original/arch/x86/entry/syscalls/syscall_64.tbl#L255) → `sys_mq_timedreceive`; [i386 280](../original/arch/x86/entry/syscalls/syscall_32.tbl#L295) → `sys_mq_timedreceive_time32`.
- **Manual original 6.20:** [man/man3/mq_receive.3](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man3/mq_receive.3?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EAGAIN`, `EBADF`, `EINTR`, `EINVAL`, `EMSGSIZE`, `ETIMEDOUT`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:739`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L739) — `asmlinkage long sys_mq_timedreceive(mqd_t mqdes, char __user *msg_ptr, size_t msg_len, unsigned int __user *msg_prio, const struct __kernel_timespec __user *abs_timeout);`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:742`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L742) — `asmlinkage long sys_mq_timedreceive_time32(mqd_t mqdes, char __user *u_msg_ptr, unsigned int msg_len, unsigned int __user *u_msg_prio, const struct old_timespec32 __user *u_abs_timeout);`.
- **[Manual completo en castellano (borrador automático)](manual-es/mq_receive.md)**.

## mq_timedreceive_time64

Recibe mensaje con plazo opcional de cola POSIX; variante temporal de 64 bits.

- **Entradas de tabla:** [i386 419](../original/arch/x86/entry/syscalls/syscall_32.tbl#L427) → `sys_mq_timedreceive`.
- **Manual original 6.20:** [man/man3/mq_receive.3](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man3/mq_receive.3?h=man-pages-6.20) — referencia de familia (no página nominal).
- **Códigos citados en ERRORS (familia):** `EAGAIN`, `EBADF`, `EINTR`, `EINVAL`, `EMSGSIZE`, `ETIMEDOUT`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:739`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L739) — `asmlinkage long sys_mq_timedreceive(mqd_t mqdes, char __user *msg_ptr, size_t msg_len, unsigned int __user *msg_prio, const struct __kernel_timespec __user *abs_timeout);`.
- **[Manual completo en castellano (borrador automático)](manual-es/mq_receive.md)**.

## mq_timedsend

Envía mensaje con prioridad y plazo opcional a una cola POSIX; variante temporal de 64 bits.

- **Entradas de tabla:** [common 242](../original/arch/x86/entry/syscalls/syscall_64.tbl#L254) → `sys_mq_timedsend`; [i386 279](../original/arch/x86/entry/syscalls/syscall_32.tbl#L294) → `sys_mq_timedsend_time32`.
- **Manual original 6.20:** [man/man3/mq_send.3](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man3/mq_send.3?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EAGAIN`, `EBADF`, `EINTR`, `EINVAL`, `EMSGSIZE`, `ETIMEDOUT`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:738`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L738) — `asmlinkage long sys_mq_timedsend(mqd_t mqdes, const char __user *msg_ptr, size_t msg_len, unsigned int msg_prio, const struct __kernel_timespec __user *abs_timeout);`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:746`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L746) — `asmlinkage long sys_mq_timedsend_time32(mqd_t mqdes, const char __user *u_msg_ptr, unsigned int msg_len, unsigned int msg_prio, const struct old_timespec32 __user *u_abs_timeout);`.
- **[Manual completo en castellano (borrador automático)](manual-es/mq_send.md)**.

## mq_timedsend_time64

Envía mensaje con prioridad y plazo opcional a una cola POSIX; variante temporal de 64 bits.

- **Entradas de tabla:** [i386 418](../original/arch/x86/entry/syscalls/syscall_32.tbl#L426) → `sys_mq_timedsend`.
- **Manual original 6.20:** [man/man3/mq_send.3](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man3/mq_send.3?h=man-pages-6.20) — referencia de familia (no página nominal).
- **Códigos citados en ERRORS (familia):** `EAGAIN`, `EBADF`, `EINTR`, `EINVAL`, `EMSGSIZE`, `ETIMEDOUT`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:738`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L738) — `asmlinkage long sys_mq_timedsend(mqd_t mqdes, const char __user *msg_ptr, size_t msg_len, unsigned int msg_prio, const struct __kernel_timespec __user *abs_timeout);`.
- **[Manual completo en castellano (borrador automático)](manual-es/mq_send.md)**.

## mq_unlink

Elimina nombre de cola de mensajes POSIX.

- **Entradas de tabla:** [common 241](../original/arch/x86/entry/syscalls/syscall_64.tbl#L253) → `sys_mq_unlink`; [i386 278](../original/arch/x86/entry/syscalls/syscall_32.tbl#L293) → `sys_mq_unlink`.
- **Manual original 6.20:** [man/man3/mq_unlink.3](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man3/mq_unlink.3?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EACCES`, `ENAMETOOLONG`, `ENOENT`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:737`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L737) — `asmlinkage long sys_mq_unlink(const char __user *name);`.
- **[Manual completo en castellano (borrador automático)](manual-es/mq_unlink.md)**.

## mremap

Cambia tamaño y/o ubicación de un mapeo de memoria.

- **Entradas de tabla:** [common 25](../original/arch/x86/entry/syscalls/syscall_64.tbl#L37) → `sys_mremap`; [i386 163](../original/arch/x86/entry/syscalls/syscall_32.tbl#L178) → `sys_mremap`.
- **Manual original 6.20:** [man/man2/mremap.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/mremap.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EAGAIN`, `EFAULT`, `EINVAL`, `ENOMEM`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:795`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L795) — `asmlinkage long sys_mremap(unsigned long addr, unsigned long old_len, unsigned long new_len, unsigned long flags, unsigned long new_addr);`.
- **[Manual completo en castellano (borrador automático)](manual-es/mremap.md)**.

## mseal

Sella mapeos de memoria para impedir determinadas modificaciones posteriores.

- **Entradas de tabla:** [common 462](../original/arch/x86/entry/syscalls/syscall_64.tbl#L389) → `sys_mseal`; [i386 462](../original/arch/x86/entry/syscalls/syscall_32.tbl#L470) → `sys_mseal`.
- **Manual:** no se halló página propia o remisión aplicable en man-pages 6.20. Consultar fuente fijada; pendiente descripción íntegra.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:848`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L848) — `asmlinkage long sys_mseal(unsigned long start, size_t len, unsigned long flags);`.
- **Evidencia de la operación nueva/específica:** [`mm/mseal.c:187`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/mm/mseal.c#L187).

## msgctl

Controla cola de mensajes System V según comando.

- **Entradas de tabla:** [common 71](../original/arch/x86/entry/syscalls/syscall_64.tbl#L83) → `sys_msgctl`; [i386 402](../original/arch/x86/entry/syscalls/syscall_32.tbl#L411) → `sys_msgctl`.
- **Manual original 6.20:** [man/man2/msgctl.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/msgctl.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EACCES`, `EFAULT`, `EIDRM`, `EINVAL`, `EPERM`.
- **Capacidades mencionadas en la página (no requisitos exhaustivos):** `CAP_IPC_OWNER`, `CAP_SYS_ADMIN`, `CAP_SYS_RESOURCE`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:752`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L752) — `asmlinkage long sys_msgctl(int msqid, int cmd, struct msqid_ds __user *buf);`.
- **[Manual completo en castellano (borrador automático)](manual-es/msgctl.md)**.

## msgget

Obtiene o crea una cola de mensajes System V.

- **Entradas de tabla:** [common 68](../original/arch/x86/entry/syscalls/syscall_64.tbl#L80) → `sys_msgget`; [i386 399](../original/arch/x86/entry/syscalls/syscall_32.tbl#L408) → `sys_msgget`.
- **Manual original 6.20:** [man/man2/msgget.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/msgget.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EACCES`, `EEXIST`, `ENOENT`, `ENOMEM`, `ENOSPC`.
- **Capacidades mencionadas en la página (no requisitos exhaustivos):** `CAP_IPC_OWNER`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:750`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L750) — `asmlinkage long sys_msgget(key_t key, int msgflg);`.
- **[Manual completo en castellano (borrador automático)](manual-es/msgget.md)**.

## msgrcv

Recibe un mensaje seleccionado de cola System V.

- **Entradas de tabla:** [common 70](../original/arch/x86/entry/syscalls/syscall_64.tbl#L82) → `sys_msgrcv`; [i386 401](../original/arch/x86/entry/syscalls/syscall_32.tbl#L410) → `sys_msgrcv`.
- **Manual original 6.20:** [man/man2/msgop.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/msgop.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EACCES`, `EAGAIN`, `EFAULT`, `EIDRM`, `EINTR`, `EINVAL`, `ENOMEM`, `ENOMSG`, `ENOSYS`.
- **Capacidades mencionadas en la página (no requisitos exhaustivos):** `CAP_IPC_OWNER`, `CAP_SYS_RESOURCE`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:753`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L753) — `asmlinkage long sys_msgrcv(int msqid, struct msgbuf __user *msgp, size_t msgsz, long msgtyp, int msgflg);`.
- **[Manual completo en castellano (borrador automático)](manual-es/msgop.md)**.

## msgsnd

Envía un mensaje a cola System V.

- **Entradas de tabla:** [common 69](../original/arch/x86/entry/syscalls/syscall_64.tbl#L81) → `sys_msgsnd`; [i386 400](../original/arch/x86/entry/syscalls/syscall_32.tbl#L409) → `sys_msgsnd`.
- **Manual original 6.20:** [man/man2/msgop.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/msgop.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EACCES`, `EAGAIN`, `EFAULT`, `EIDRM`, `EINTR`, `EINVAL`, `ENOMEM`, `ENOMSG`, `ENOSYS`.
- **Capacidades mencionadas en la página (no requisitos exhaustivos):** `CAP_IPC_OWNER`, `CAP_SYS_RESOURCE`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:755`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L755) — `asmlinkage long sys_msgsnd(int msqid, struct msgbuf __user *msgp, size_t msgsz, int msgflg);`.
- **[Manual completo en castellano (borrador automático)](manual-es/msgop.md)**.

## msync

Sincroniza cambios de memoria mapeada con su archivo según indicadores.

- **Entradas de tabla:** [common 26](../original/arch/x86/entry/syscalls/syscall_64.tbl#L38) → `sys_msync`; [i386 144](../original/arch/x86/entry/syscalls/syscall_32.tbl#L159) → `sys_msync`.
- **Manual original 6.20:** [man/man2/msync.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/msync.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EBUSY`, `EINVAL`, `ENOMEM`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:834`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L834) — `asmlinkage long sys_msync(unsigned long start, size_t len, int flags);`.
- **[Manual completo en castellano (borrador automático)](manual-es/msync.md)**.

## munlock

Desbloquea páginas de un rango.

- **Entradas de tabla:** [common 150](../original/arch/x86/entry/syscalls/syscall_64.tbl#L162) → `sys_munlock`; [i386 151](../original/arch/x86/entry/syscalls/syscall_32.tbl#L166) → `sys_munlock`.
- **Manual original 6.20:** [man/man2/mlock.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/mlock.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EAGAIN`, `EINVAL`, `ENOMEM`, `EPERM`.
- **Capacidades mencionadas en la página (no requisitos exhaustivos):** `CAP_IPC_LOCK`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:836`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L836) — `asmlinkage long sys_munlock(unsigned long start, size_t len);`.
- **[Manual completo en castellano (borrador automático)](manual-es/mlock.md)**.

## munlockall

Bloquea o desbloquea las páginas del espacio de direcciones según la operación.

- **Entradas de tabla:** [common 152](../original/arch/x86/entry/syscalls/syscall_64.tbl#L164) → `sys_munlockall`; [i386 153](../original/arch/x86/entry/syscalls/syscall_32.tbl#L168) → `sys_munlockall`.
- **Manual original 6.20:** [man/man2/mlock.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/mlock.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EAGAIN`, `EINVAL`, `ENOMEM`, `EPERM`.
- **Capacidades mencionadas en la página (no requisitos exhaustivos):** `CAP_IPC_LOCK`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:838`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L838) — `asmlinkage long sys_munlockall(void);`.
- **[Manual completo en castellano (borrador automático)](manual-es/mlock.md)**.

## munmap

Elimina mapeos del rango de direcciones.

- **Entradas de tabla:** [common 11](../original/arch/x86/entry/syscalls/syscall_64.tbl#L23) → `sys_munmap`; [i386 91](../original/arch/x86/entry/syscalls/syscall_32.tbl#L106) → `sys_munmap`.
- **Manual original 6.20:** [man/man2/mmap.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/mmap.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EACCES`, `EAGAIN`, `EBADF`, `EEXIST`, `EINVAL`, `ENFILE`, `ENODEV`, `ENOEXEC`, `ENOMEM`, `EOVERFLOW`, `EPERM`, `ETXTBSY`.
- **Capacidades mencionadas en la página (no requisitos exhaustivos):** `CAP_IPC_LOCK`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:794`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L794) — `asmlinkage long sys_munmap(unsigned long addr, size_t len);`.
- **[Manual completo en castellano (borrador automático)](manual-es/mmap.md)**.

## pipe

Crea tubería y sus dos descriptores; pipe2 admite indicadores.

- **Entradas de tabla:** [common 22](../original/arch/x86/entry/syscalls/syscall_64.tbl#L34) → `sys_pipe`; [i386 42](../original/arch/x86/entry/syscalls/syscall_32.tbl#L57) → `sys_pipe`.
- **Manual original 6.20:** [man/man2/pipe.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/pipe.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EFAULT`, `EINVAL`, `EMFILE`, `ENFILE`, `ENOPKG`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:1062`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L1062) — `asmlinkage long sys_pipe(int __user *fildes);`.
- **[Manual completo en castellano (borrador automático)](manual-es/pipe.md)**.

## pipe2

Crea tubería y sus dos descriptores; pipe2 admite indicadores.

- **Entradas de tabla:** [common 293](../original/arch/x86/entry/syscalls/syscall_64.tbl#L305) → `sys_pipe2`; [i386 331](../original/arch/x86/entry/syscalls/syscall_32.tbl#L346) → `sys_pipe2`.
- **Manual original 6.20:** [man/man2/pipe.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/pipe.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EFAULT`, `EINVAL`, `EMFILE`, `ENFILE`, `ENOPKG`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:473`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L473) — `asmlinkage long sys_pipe2(int __user *fildes, int flags);`.
- **[Manual completo en castellano (borrador automático)](manual-es/pipe.md)**.

## pkey_alloc

Reserva o libera una clave de protección de memoria.

- **Entradas de tabla:** [common 330](../original/arch/x86/entry/syscalls/syscall_64.tbl#L342) → `sys_pkey_alloc`; [i386 381](../original/arch/x86/entry/syscalls/syscall_32.tbl#L396) → `sys_pkey_alloc`.
- **Manual original 6.20:** [man/man2/pkey_alloc.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/pkey_alloc.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EINVAL`, `ENOSPC`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:958`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L958) — `asmlinkage long sys_pkey_alloc(unsigned long flags, unsigned long init_val);`.
- **[Manual completo en castellano (borrador automático)](manual-es/pkey_alloc.md)**.

## pkey_free

Reserva o libera una clave de protección de memoria.

- **Entradas de tabla:** [common 331](../original/arch/x86/entry/syscalls/syscall_64.tbl#L343) → `sys_pkey_free`; [i386 382](../original/arch/x86/entry/syscalls/syscall_32.tbl#L397) → `sys_pkey_free`.
- **Manual original 6.20:** [man/man2/pkey_alloc.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/pkey_alloc.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EINVAL`, `ENOSPC`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:959`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L959) — `asmlinkage long sys_pkey_free(int pkey);`.
- **[Manual completo en castellano (borrador automático)](manual-es/pkey_alloc.md)**.

## pkey_mprotect

Modifica protecciones de un rango; pkey_mprotect añade clave de protección.

- **Entradas de tabla:** [common 329](../original/arch/x86/entry/syscalls/syscall_64.tbl#L341) → `sys_pkey_mprotect`; [i386 380](../original/arch/x86/entry/syscalls/syscall_32.tbl#L395) → `sys_pkey_mprotect`.
- **Manual original 6.20:** [man/man2/mprotect.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/mprotect.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EACCES`, `EFAULT`, `EINVAL`, `ENOMEM`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:956`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L956) — `asmlinkage long sys_pkey_mprotect(unsigned long start, size_t len, unsigned long prot, int pkey);`.
- **[Manual completo en castellano (borrador automático)](manual-es/mprotect.md)**.

## process_madvise

Aplica consejos de memoria a rangos de un proceso mediante pidfd.

- **Entradas de tabla:** [common 440](../original/arch/x86/entry/syscalls/syscall_64.tbl#L367) → `sys_process_madvise`; [i386 440](../original/arch/x86/entry/syscalls/syscall_32.tbl#L448) → `sys_process_madvise`.
- **Manual original 6.20:** [man/man2/process_madvise.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/process_madvise.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EBADF`, `EFAULT`, `EINVAL`, `ENOMEM`, `EPERM`, `ESRCH`.
- **Capacidades mencionadas en la página (no requisitos exhaustivos):** `CAP_SYS_NICE`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:842`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L842) — `asmlinkage long sys_process_madvise(int pidfd, const struct iovec __user *vec, size_t vlen, int behavior, unsigned int flags);`.
- **[Manual completo en castellano (borrador automático)](manual-es/process_madvise.md)**.

## process_vm_readv

Transfiere datos entre espacios de direcciones de procesos en sentido de lectura o escritura.

- **Entradas de tabla:** [64 310](../original/arch/x86/entry/syscalls/syscall_64.tbl#L322) → `sys_process_vm_readv`; [x32 539](../original/arch/x86/entry/syscalls/syscall_64.tbl#L431) → `sys_process_vm_readv`; [i386 347](../original/arch/x86/entry/syscalls/syscall_32.tbl#L362) → `sys_process_vm_readv`.
- **Manual original 6.20:** [man/man2/process_vm_readv.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/process_vm_readv.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EFAULT`, `EINVAL`, `ENOMEM`, `EPERM`, `ESRCH`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:910`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L910) — `asmlinkage long sys_process_vm_readv(pid_t pid, const struct iovec __user *lvec, unsigned long liovcnt, const struct iovec __user *rvec, unsigned long riovcnt, unsigned long flags);`.
- **[Manual completo en castellano (borrador automático)](manual-es/process_vm_readv.md)**.

## process_vm_writev

Transfiere datos entre espacios de direcciones de procesos en sentido de lectura o escritura.

- **Entradas de tabla:** [64 311](../original/arch/x86/entry/syscalls/syscall_64.tbl#L323) → `sys_process_vm_writev`; [x32 540](../original/arch/x86/entry/syscalls/syscall_64.tbl#L432) → `sys_process_vm_writev`; [i386 348](../original/arch/x86/entry/syscalls/syscall_32.tbl#L363) → `sys_process_vm_writev`.
- **Manual original 6.20:** [man/man2/process_vm_readv.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/process_vm_readv.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EFAULT`, `EINVAL`, `ENOMEM`, `EPERM`, `ESRCH`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:916`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L916) — `asmlinkage long sys_process_vm_writev(pid_t pid, const struct iovec __user *lvec, unsigned long liovcnt, const struct iovec __user *rvec, unsigned long riovcnt, unsigned long flags);`.
- **[Manual completo en castellano (borrador automático)](manual-es/process_vm_readv.md)**.

## remap_file_pages

Interfaz histórica que reorganiza páginas de un mapeo de archivo.

- **Entradas de tabla:** [common 216](../original/arch/x86/entry/syscalls/syscall_64.tbl#L228) → `sys_remap_file_pages`; [i386 257](../original/arch/x86/entry/syscalls/syscall_32.tbl#L272) → `sys_remap_file_pages`.
- **Manual original 6.20:** [man/man2/remap_file_pages.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/remap_file_pages.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EINVAL`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:845`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L845) — `asmlinkage long sys_remap_file_pages(unsigned long start, unsigned long size, unsigned long prot, unsigned long pgoff, unsigned long flags);`.
- **[Manual completo en castellano (borrador automático)](manual-es/remap_file_pages.md)**.

## semctl

Opera sobre conjunto de semáforos System V según comando.

- **Entradas de tabla:** [common 66](../original/arch/x86/entry/syscalls/syscall_64.tbl#L78) → `sys_semctl`; [i386 394](../original/arch/x86/entry/syscalls/syscall_32.tbl#L403) → `sys_semctl`.
- **Manual original 6.20:** [man/man2/semctl.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/semctl.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EACCES`, `EFAULT`, `EIDRM`, `EINVAL`, `EPERM`, `ERANGE`.
- **Capacidades mencionadas en la página (no requisitos exhaustivos):** `CAP_IPC_OWNER`, `CAP_SYS_ADMIN`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:758`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L758) — `asmlinkage long sys_semctl(int semid, int semnum, int cmd, unsigned long arg);`.
- **[Manual completo en castellano (borrador automático)](manual-es/semctl.md)**.

## semget

Obtiene o crea conjunto de semáforos System V.

- **Entradas de tabla:** [common 64](../original/arch/x86/entry/syscalls/syscall_64.tbl#L76) → `sys_semget`; [i386 393](../original/arch/x86/entry/syscalls/syscall_32.tbl#L402) → `sys_semget`.
- **Manual original 6.20:** [man/man2/semget.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/semget.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EACCES`, `EEXIST`, `EIDRM`, `EINVAL`, `ENOENT`, `ENOMEM`, `ENOSPC`.
- **Capacidades mencionadas en la página (no requisitos exhaustivos):** `CAP_IPC_OWNER`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:757`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L757) — `asmlinkage long sys_semget(key_t key, int nsems, int semflg);`.
- **[Manual completo en castellano (borrador automático)](manual-es/semget.md)**.

## semop

Ejecuta vector de operaciones sobre semáforos System V; variantes temporizadas con ABI temporal ampliada.

- **Entradas de tabla:** [common 65](../original/arch/x86/entry/syscalls/syscall_64.tbl#L77) → `sys_semop`.
- **Manual original 6.20:** [man/man2/semop.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/semop.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EACCES`, `EAGAIN`, `EFAULT`, `EFBIG`, `EIDRM`, `EINTR`, `EINVAL`, `ENOMEM`, `ERANGE`.
- **Capacidades mencionadas en la página (no requisitos exhaustivos):** `CAP_IPC_OWNER`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:766`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L766) — `asmlinkage long sys_semop(int semid, struct sembuf __user *sops, unsigned nsops);`.
- **[Manual completo en castellano (borrador automático)](manual-es/semop.md)**.

## semtimedop

Ejecuta vector de operaciones sobre semáforos System V; variantes temporizadas con ABI temporal ampliada.

- **Entradas de tabla:** [common 220](../original/arch/x86/entry/syscalls/syscall_64.tbl#L232) → `sys_semtimedop`.
- **Manual original 6.20:** [man/man2/semop.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/semop.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EACCES`, `EAGAIN`, `EFAULT`, `EFBIG`, `EIDRM`, `EINTR`, `EINVAL`, `ENOMEM`, `ERANGE`.
- **Capacidades mencionadas en la página (no requisitos exhaustivos):** `CAP_IPC_OWNER`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:760`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L760) — `asmlinkage long sys_semtimedop(int semid, struct sembuf __user *sops, unsigned nsops, const struct __kernel_timespec __user *timeout);`.
- **[Manual completo en castellano (borrador automático)](manual-es/semop.md)**.

## semtimedop_time64

Ejecuta vector de operaciones sobre semáforos System V; variantes temporizadas con ABI temporal ampliada.

- **Entradas de tabla:** [i386 420](../original/arch/x86/entry/syscalls/syscall_32.tbl#L428) → `sys_semtimedop`.
- **Manual original 6.20:** [man/man2/semop.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/semop.2?h=man-pages-6.20) — referencia de familia (no página nominal).
- **Códigos citados en ERRORS (familia):** `EACCES`, `EAGAIN`, `EFAULT`, `EFBIG`, `EIDRM`, `EINTR`, `EINVAL`, `ENOMEM`, `ERANGE`.
- **Capacidades mencionadas en la página (no requisitos exhaustivos):** `CAP_IPC_OWNER`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:760`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L760) — `asmlinkage long sys_semtimedop(int semid, struct sembuf __user *sops, unsigned nsops, const struct __kernel_timespec __user *timeout);`.
- **[Manual completo en castellano (borrador automático)](manual-es/semop.md)**.

## set_mempolicy

Establece o consulta política NUMA del hilo.

- **Entradas de tabla:** [common 238](../original/arch/x86/entry/syscalls/syscall_64.tbl#L250) → `sys_set_mempolicy`; [i386 276](../original/arch/x86/entry/syscalls/syscall_32.tbl#L291) → `sys_set_mempolicy`.
- **Manual original 6.20:** [man/man2/set_mempolicy.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/set_mempolicy.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EFAULT`, `EINVAL`, `ENOMEM`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:858`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L858) — `asmlinkage long sys_set_mempolicy(int mode, const unsigned long __user *nmask, unsigned long maxnode);`.
- **[Manual completo en castellano (borrador automático)](manual-es/set_mempolicy.md)**.

## set_mempolicy_home_node

Establece nodo preferente de origen para rangos con política NUMA compatible.

- **Entradas de tabla:** [common 450](../original/arch/x86/entry/syscalls/syscall_64.tbl#L377) → `sys_set_mempolicy_home_node`; [i386 450](../original/arch/x86/entry/syscalls/syscall_32.tbl#L458) → `sys_set_mempolicy_home_node`.
- **Manual:** no se halló página propia o remisión aplicable en man-pages 6.20. Consultar fuente fijada; pendiente descripción íntegra.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:990`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L990) — `asmlinkage long sys_set_mempolicy_home_node(unsigned long start, unsigned long len, unsigned long home_node, unsigned long flags);`.
- **Evidencia de la operación nueva/específica:** [`mm/mempolicy.c:1690`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/mm/mempolicy.c#L1690).

## set_robust_list

Consulta o registra lista de futex robustos para tratamiento al terminar el hilo.

- **Entradas de tabla:** [64 273](../original/arch/x86/entry/syscalls/syscall_64.tbl#L285) → `sys_set_robust_list`; [x32 530](../original/arch/x86/entry/syscalls/syscall_64.tbl#L422) → `compat_sys_set_robust_list`; [i386 311](../original/arch/x86/entry/syscalls/syscall_32.tbl#L326) → `sys_set_robust_list`.
- **Manual original 6.20:** [man/man2/get_robust_list.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/get_robust_list.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EFAULT`, `EINVAL`, `EPERM`, `ESRCH`.
- **Capacidades mencionadas en la página (no requisitos exhaustivos):** `CAP_SYS_PTRACE`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:579`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L579) — `asmlinkage long sys_set_robust_list(struct robust_list_head __user *head, size_t len);`.
- **Declaración fuente (no API C de usuario):** [`include/linux/compat.h:678`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/compat.h#L678) — `asmlinkage long compat_sys_set_robust_list(struct compat_robust_list_head __user *head, compat_size_t len);`.
- **[Manual completo en castellano (borrador automático)](manual-es/get_robust_list.md)**.

## shmat

Asocia segmento de memoria compartida a una dirección o lo desasocia, respectivamente.

- **Entradas de tabla:** [common 30](../original/arch/x86/entry/syscalls/syscall_64.tbl#L42) → `sys_shmat`; [i386 397](../original/arch/x86/entry/syscalls/syscall_32.tbl#L406) → `sys_shmat`.
- **Manual original 6.20:** [man/man2/shmop.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/shmop.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EACCES`, `EIDRM`, `EINVAL`, `ENOMEM`.
- **Capacidades mencionadas en la página (no requisitos exhaustivos):** `CAP_IPC_OWNER`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:771`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L771) — `asmlinkage long sys_shmat(int shmid, char __user *shmaddr, int shmflg);`.
- **[Manual completo en castellano (borrador automático)](manual-es/shmop.md)**.

## shmctl

Controla segmento de memoria compartida System V según comando.

- **Entradas de tabla:** [common 31](../original/arch/x86/entry/syscalls/syscall_64.tbl#L43) → `sys_shmctl`; [i386 396](../original/arch/x86/entry/syscalls/syscall_32.tbl#L405) → `sys_shmctl`.
- **Manual original 6.20:** [man/man2/shmctl.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/shmctl.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EACCES`, `EFAULT`, `EIDRM`, `EINVAL`, `ENOMEM`, `EOVERFLOW`, `EPERM`.
- **Capacidades mencionadas en la página (no requisitos exhaustivos):** `CAP_IPC_LOCK`, `CAP_IPC_OWNER`, `CAP_SYS_ADMIN`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:770`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L770) — `asmlinkage long sys_shmctl(int shmid, int cmd, struct shmid_ds __user *buf);`.
- **[Manual completo en castellano (borrador automático)](manual-es/shmctl.md)**.

## shmdt

Asocia segmento de memoria compartida a una dirección o lo desasocia, respectivamente.

- **Entradas de tabla:** [common 67](../original/arch/x86/entry/syscalls/syscall_64.tbl#L79) → `sys_shmdt`; [i386 398](../original/arch/x86/entry/syscalls/syscall_32.tbl#L407) → `sys_shmdt`.
- **Manual original 6.20:** [man/man2/shmop.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/shmop.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EACCES`, `EIDRM`, `EINVAL`, `ENOMEM`.
- **Capacidades mencionadas en la página (no requisitos exhaustivos):** `CAP_IPC_OWNER`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:772`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L772) — `asmlinkage long sys_shmdt(char __user *shmaddr);`.
- **[Manual completo en castellano (borrador automático)](manual-es/shmop.md)**.

## shmget

Obtiene o crea segmento de memoria compartida System V.

- **Entradas de tabla:** [common 29](../original/arch/x86/entry/syscalls/syscall_64.tbl#L41) → `sys_shmget`; [i386 395](../original/arch/x86/entry/syscalls/syscall_32.tbl#L404) → `sys_shmget`.
- **Manual original 6.20:** [man/man2/shmget.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/shmget.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EACCES`, `EEXIST`, `EINVAL`, `ENFILE`, `ENOENT`, `ENOMEM`, `ENOSPC`, `EPERM`.
- **Capacidades mencionadas en la página (no requisitos exhaustivos):** `CAP_IPC_LOCK`, `CAP_IPC_OWNER`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:768`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L768) — `asmlinkage long sys_shmget(key_t key, size_t size, int flag);`.
- **[Manual completo en castellano (borrador automático)](manual-es/shmget.md)**.

## userfaultfd

Crea descriptor para gestionar determinados fallos de página desde espacio de usuario.

- **Entradas de tabla:** [common 323](../original/arch/x86/entry/syscalls/syscall_64.tbl#L335) → `sys_userfaultfd`; [i386 374](../original/arch/x86/entry/syscalls/syscall_32.tbl#L389) → `sys_userfaultfd`.
- **Manual original 6.20:** [man/man2/userfaultfd.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/userfaultfd.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EINVAL`, `EMFILE`, `ENFILE`, `ENOMEM`, `EPERM`.
- **Capacidades mencionadas en la página (no requisitos exhaustivos):** `CAP_SYS_PTRACE`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:944`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L944) — `asmlinkage long sys_userfaultfd(int flags);`.
- **[Manual completo en castellano (borrador automático)](manual-es/userfaultfd.md)**.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../README.md)

<!-- magnux:navigation:end -->

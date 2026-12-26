# Archivos, directorios, metadatos y montaje
> [Volver a la guía de syscalls](README.md) · [Interfaz externa](../README.md) · [Manifiesto de fuentes](fuentes-man-pages.md)

**17-12-2026. Repertorio funcional en castellano asistido por IA.** Guía rápida de lectura para auditoría; las páginas completas se enlazan desde cada entrada con manual asociado. Números y destinos: tablas x86 del árbol Linux v6.18.66. Las declaraciones enlazadas proceden de cabeceras internas de la fuente y sirven solo para reconocer argumentos y tipos del punto de entrada; no son prototipos públicos en C ni instrucciones de ensamblador. Las variantes de una familia conservan cada nombre; las descripciones compartidas distinguen las variantes cuando corresponde.

Las menciones a errno y CAP_* se extraen del texto original de la página asociada (puede abarcar varias variantes, describir libc o citar capacidades por otros motivos); no prueban cada error, requisito o retorno en esta ABI o configuración. No se indican valores de retorno sin verificar. Sin destino explícito o sys_ni_syscall = entrada histórica/no operativa según la tabla, no funcionalidad acreditada. No se presupone autorización de xuped.

## _llseek

Reposiciona el desplazamiento de lectura/escritura; _llseek es la interfaz histórica de desplazamiento ampliado.

- **Entradas de tabla:** [i386 140](../original/arch/x86/entry/syscalls/syscall_32.tbl#L155) → `sys_llseek`.
- **Manual original 6.20:** [man/man2/_llseek.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/_llseek.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EBADF`, `EFAULT`, `EINVAL`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:481`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L481) — `asmlinkage long sys_llseek(unsigned int fd, unsigned long offset_high, unsigned long offset_low, loff_t __user *result, unsigned int whence);`.
- **[Manual completo en castellano (borrador automático)](manual-es/_llseek.md)**.

## access

Comprueba accesibilidad de ruta; faccessat usa base de directorio y faccessat2 acepta indicadores en la syscall.

- **Entradas de tabla:** [common 21](../original/arch/x86/entry/syscalls/syscall_64.tbl#L33) → `sys_access`; [i386 33](../original/arch/x86/entry/syscalls/syscall_32.tbl#L48) → `sys_access`.
- **Manual original 6.20:** [man/man2/access.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/access.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EACCES`, `EBADF`, `EFAULT`, `EINVAL`, `ELOOP`, `ENAMETOOLONG`, `ENOENT`, `ENOMEM`, `ENOTDIR`, `EPERM`, `EROFS`, `ETXTBSY`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:1050`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L1050) — `asmlinkage long sys_access(const char __user *filename, int mode);`.
- **[Manual completo en castellano (borrador automático)](manual-es/access.md)**.

## cachestat

Consulta estadísticas de caché de páginas relativas a un rango de archivo.

- **Entradas de tabla:** [common 451](../original/arch/x86/entry/syscalls/syscall_64.tbl#L378) → `sys_cachestat`; [i386 451](../original/arch/x86/entry/syscalls/syscall_32.tbl#L459) → `sys_cachestat`.
- **Manual original 6.20:** [man/man2/cachestat.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/cachestat.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EBADF`, `EFAULT`, `EINVAL`, `EOPNOTSUPP`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:993`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L993) — `asmlinkage long sys_cachestat(unsigned int fd, struct cachestat_range __user *cstat_range, struct cachestat __user *cstat, unsigned int flags);`.
- **[Manual completo en castellano (borrador automático)](manual-es/cachestat.md)**.

## chdir

Cambia directorio actual mediante ruta o descriptor, respectivamente.

- **Entradas de tabla:** [common 80](../original/arch/x86/entry/syscalls/syscall_64.tbl#L92) → `sys_chdir`; [i386 12](../original/arch/x86/entry/syscalls/syscall_32.tbl#L27) → `sys_chdir`.
- **Manual original 6.20:** [man/man2/chdir.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/chdir.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EACCES`, `EBADF`, `EFAULT`, `ELOOP`, `ENAMETOOLONG`, `ENOENT`, `ENOMEM`, `ENOTDIR`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:454`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L454) — `asmlinkage long sys_chdir(const char __user *filename);`.
- **[Manual completo en castellano (borrador automático)](manual-es/chdir.md)**.

## chmod

Modifica bits de modo por ruta.

- **Entradas de tabla:** [common 90](../original/arch/x86/entry/syscalls/syscall_64.tbl#L102) → `sys_chmod`; [i386 15](../original/arch/x86/entry/syscalls/syscall_32.tbl#L30) → `sys_chmod`.
- **Manual original 6.20:** [man/man2/chmod.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/chmod.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EACCES`, `EBADF`, `EFAULT`, `EINVAL`, `ELOOP`, `ENAMETOOLONG`, `ENOENT`, `ENOMEM`, `ENOTDIR`, `ENOTSUP`, `EPERM`, `EROFS`.
- **Capacidades mencionadas en la página (no requisitos exhaustivos):** `CAP_FOWNER`, `CAP_FSETID`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:1043`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L1043) — `asmlinkage long sys_chmod(const char __user *filename, umode_t mode);`.
- **[Manual completo en castellano (borrador automático)](manual-es/chmod.md)**.

## chown

Cambia propietario/grupo por ruta siguiendo enlace; incluye variante histórica ampliada.

- **Entradas de tabla:** [common 92](../original/arch/x86/entry/syscalls/syscall_64.tbl#L104) → `sys_chown`; [i386 182](../original/arch/x86/entry/syscalls/syscall_32.tbl#L197) → `sys_chown16`.
- **Manual original 6.20:** [man/man2/chown.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/chown.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EACCES`, `EBADF`, `EFAULT`, `EINVAL`, `ELOOP`, `ENAMETOOLONG`, `ENOENT`, `ENOMEM`, `ENOTDIR`, `EPERM`, `EROFS`.
- **Capacidades mencionadas en la página (no requisitos exhaustivos):** `CAP_CHOWN`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:1044`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L1044) — `asmlinkage long sys_chown(const char __user *filename, uid_t user, gid_t group);`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:1157`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L1157) — `asmlinkage long sys_chown16(const char __user *filename, old_uid_t user, old_gid_t group);`.
- **[Manual completo en castellano (borrador automático)](manual-es/chown.md)**.

## chown32

Cambia propietario/grupo por ruta siguiendo enlace; incluye variante histórica ampliada.

- **Entradas de tabla:** [i386 212](../original/arch/x86/entry/syscalls/syscall_32.tbl#L227) → `sys_chown`.
- **Manual original 6.20:** [man/man2/chown.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/chown.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EACCES`, `EBADF`, `EFAULT`, `EINVAL`, `ELOOP`, `ENAMETOOLONG`, `ENOENT`, `ENOMEM`, `ENOTDIR`, `EPERM`, `EROFS`.
- **Capacidades mencionadas en la página (no requisitos exhaustivos):** `CAP_CHOWN`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:1044`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L1044) — `asmlinkage long sys_chown(const char __user *filename, uid_t user, gid_t group);`.
- **[Manual completo en castellano (borrador automático)](manual-es/chown.md)**.

## chroot

Cambia la raíz de resolución de rutas del proceso; no constituye por sí misma aislamiento.

- **Entradas de tabla:** [common 161](../original/arch/x86/entry/syscalls/syscall_64.tbl#L173) → `sys_chroot`; [i386 61](../original/arch/x86/entry/syscalls/syscall_32.tbl#L76) → `sys_chroot`.
- **Manual original 6.20:** [man/man2/chroot.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/chroot.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EACCES`, `EFAULT`, `ELOOP`, `ENAMETOOLONG`, `ENOENT`, `ENOMEM`, `ENOTDIR`, `EPERM`.
- **Capacidades mencionadas en la página (no requisitos exhaustivos):** `CAP_SYS_CHROOT`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:456`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L456) — `asmlinkage long sys_chroot(const char __user *filename);`.
- **[Manual completo en castellano (borrador automático)](manual-es/chroot.md)**.

## close

Cierra un descriptor.

- **Entradas de tabla:** [common 3](../original/arch/x86/entry/syscalls/syscall_64.tbl#L15) → `sys_close`; [i386 6](../original/arch/x86/entry/syscalls/syscall_32.tbl#L21) → `sys_close`.
- **Manual original 6.20:** [man/man2/close.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/close.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EBADF`, `EDQUOT`, `EINTR`, `ENOSPC`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:469`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L469) — `asmlinkage long sys_close(unsigned int fd);`.
- **[Manual completo en castellano (borrador automático)](manual-es/close.md)**.

## close_range

Cierra o marca close-on-exec para un rango de descriptores según indicadores.

- **Entradas de tabla:** [common 436](../original/arch/x86/entry/syscalls/syscall_64.tbl#L363) → `sys_close_range`; [i386 436](../original/arch/x86/entry/syscalls/syscall_32.tbl#L444) → `sys_close_range`.
- **Manual original 6.20:** [man/man2/close_range.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/close_range.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EINVAL`, `EMFILE`, `ENOMEM`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:470`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L470) — `asmlinkage long sys_close_range(unsigned int fd, unsigned int max_fd, unsigned int flags);`.
- **[Manual completo en castellano (borrador automático)](manual-es/close_range.md)**.

## copy_file_range

Copia un rango entre archivos con desplazamientos opcionales.

- **Entradas de tabla:** [common 326](../original/arch/x86/entry/syscalls/syscall_64.tbl#L338) → `sys_copy_file_range`; [i386 377](../original/arch/x86/entry/syscalls/syscall_32.tbl#L392) → `sys_copy_file_range`.
- **Manual original 6.20:** [man/man2/copy_file_range.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/copy_file_range.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EBADF`, `EFBIG`, `EINVAL`, `EISDIR`, `ENOMEM`, `ENOSPC`, `EOPNOTSUPP`, `EOVERFLOW`, `EPERM`, `ETXTBSY`, `EXDEV`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:947`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L947) — `asmlinkage long sys_copy_file_range(int fd_in, loff_t __user *off_in, int fd_out, loff_t __user *off_out, size_t len, unsigned int flags);`.
- **[Manual completo en castellano (borrador automático)](manual-es/copy_file_range.md)**.

## creat

Abre y opcionalmente crea archivos: open usa ruta, openat base de directorio, openat2 estructura de opciones y creat es forma histórica de creación/truncado.

- **Entradas de tabla:** [common 85](../original/arch/x86/entry/syscalls/syscall_64.tbl#L97) → `sys_creat`; [i386 8](../original/arch/x86/entry/syscalls/syscall_32.tbl#L23) → `sys_creat`.
- **Manual original 6.20:** [man/man2/open.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/open.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EACCES`, `EBADF`, `EBUSY`, `EDQUOT`, `EEXIST`, `EFAULT`, `EFBIG`, `EINTR`, `EINVAL`, `EISDIR`, `ELOOP`, `EMFILE`, `ENAMETOOLONG`, `ENFILE`, `ENODEV`, `ENOENT`, `ENOMEM`, `ENOSPC`, `ENOTDIR`, `ENXIO`, `EOPNOTSUPP`, `EOVERFLOW`, `EPERM`, `EROFS`, `ETXTBSY`, `EWOULDBLOCK`.
- **Capacidades mencionadas en la página (no requisitos exhaustivos):** `CAP_DAC_READ_SEARCH`, `CAP_FOWNER`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:1099`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L1099) — `asmlinkage long sys_creat(const char __user *pathname, umode_t mode);`.
- **[Manual completo en castellano (borrador automático)](manual-es/open.md)**.

## dup

Duplica un descriptor: dup asigna uno libre; dup2/dup3 seleccionan destino y dup3 admite indicadores.

- **Entradas de tabla:** [common 32](../original/arch/x86/entry/syscalls/syscall_64.tbl#L44) → `sys_dup`; [i386 41](../original/arch/x86/entry/syscalls/syscall_32.tbl#L56) → `sys_dup`.
- **Manual original 6.20:** [man/man2/dup.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/dup.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EBADF`, `EBUSY`, `EINTR`, `EINVAL`, `EMFILE`, `ENOMEM`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:399`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L399) — `asmlinkage long sys_dup(unsigned int fildes);`.
- **[Manual completo en castellano (borrador automático)](manual-es/dup.md)**.

## dup2

Duplica un descriptor: dup asigna uno libre; dup2/dup3 seleccionan destino y dup3 admite indicadores.

- **Entradas de tabla:** [common 33](../original/arch/x86/entry/syscalls/syscall_64.tbl#L45) → `sys_dup2`; [i386 63](../original/arch/x86/entry/syscalls/syscall_32.tbl#L78) → `sys_dup2`.
- **Manual original 6.20:** [man/man2/dup.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/dup.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EBADF`, `EBUSY`, `EINTR`, `EINVAL`, `EMFILE`, `ENOMEM`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:1063`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L1063) — `asmlinkage long sys_dup2(unsigned int oldfd, unsigned int newfd);`.
- **[Manual completo en castellano (borrador automático)](manual-es/dup.md)**.

## dup3

Duplica un descriptor: dup asigna uno libre; dup2/dup3 seleccionan destino y dup3 admite indicadores.

- **Entradas de tabla:** [common 292](../original/arch/x86/entry/syscalls/syscall_64.tbl#L304) → `sys_dup3`; [i386 330](../original/arch/x86/entry/syscalls/syscall_32.tbl#L345) → `sys_dup3`.
- **Manual original 6.20:** [man/man2/dup.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/dup.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EBADF`, `EBUSY`, `EINTR`, `EINVAL`, `EMFILE`, `ENOMEM`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:400`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L400) — `asmlinkage long sys_dup3(unsigned int oldfd, unsigned int newfd, int flags);`.
- **[Manual completo en castellano (borrador automático)](manual-es/dup.md)**.

## faccessat

Comprueba accesibilidad de ruta; faccessat usa base de directorio y faccessat2 acepta indicadores en la syscall.

- **Entradas de tabla:** [common 269](../original/arch/x86/entry/syscalls/syscall_64.tbl#L281) → `sys_faccessat`; [i386 307](../original/arch/x86/entry/syscalls/syscall_32.tbl#L322) → `sys_faccessat`.
- **Manual original 6.20:** [man/man2/access.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/access.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EACCES`, `EBADF`, `EFAULT`, `EINVAL`, `ELOOP`, `ENAMETOOLONG`, `ENOENT`, `ENOMEM`, `ENOTDIR`, `EPERM`, `EROFS`, `ETXTBSY`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:451`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L451) — `asmlinkage long sys_faccessat(int dfd, const char __user *filename, int mode);`.
- **[Manual completo en castellano (borrador automático)](manual-es/access.md)**.

## faccessat2

Comprueba accesibilidad de ruta; faccessat usa base de directorio y faccessat2 acepta indicadores en la syscall.

- **Entradas de tabla:** [common 439](../original/arch/x86/entry/syscalls/syscall_64.tbl#L366) → `sys_faccessat2`; [i386 439](../original/arch/x86/entry/syscalls/syscall_32.tbl#L447) → `sys_faccessat2`.
- **Manual original 6.20:** [man/man2/access.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/access.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EACCES`, `EBADF`, `EFAULT`, `EINVAL`, `ELOOP`, `ENAMETOOLONG`, `ENOENT`, `ENOMEM`, `ENOTDIR`, `EPERM`, `EROFS`, `ETXTBSY`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:452`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L452) — `asmlinkage long sys_faccessat2(int dfd, const char __user *filename, int mode, int flags);`.
- **[Manual completo en castellano (borrador automático)](manual-es/access.md)**.

## fadvise64

Comunica al kernel el patrón esperado de acceso a un archivo; variantes de ABI para desplazamiento y longitud.

- **Entradas de tabla:** [common 221](../original/arch/x86/entry/syscalls/syscall_64.tbl#L233) → `sys_fadvise64`; [i386 250](../original/arch/x86/entry/syscalls/syscall_32.tbl#L265) → `sys_ia32_fadvise64`.
- **Manual original 6.20:** [man/man2/posix_fadvise.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/posix_fadvise.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EBADF`, `EINVAL`, `ESPIPE`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:1076`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L1076) — `asmlinkage long sys_fadvise64(int fd, loff_t offset, size_t len, int advice);`.
- **[Manual completo en castellano (borrador automático)](manual-es/posix_fadvise.md)**.

## fadvise64_64

Comunica al kernel el patrón esperado de acceso a un archivo; variantes de ABI para desplazamiento y longitud.

- **Entradas de tabla:** [i386 272](../original/arch/x86/entry/syscalls/syscall_32.tbl#L287) → `sys_ia32_fadvise64_64`.
- **Manual original 6.20:** [man/man2/posix_fadvise.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/posix_fadvise.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EBADF`, `EINVAL`, `ESPIPE`.
- **Declaración:** sin coincidencia directa en las tres cabeceras cotejadas; consultar destino de tabla y fuente aplicable.
- **[Manual completo en castellano (borrador automático)](manual-es/posix_fadvise.md)**.

## fallocate

Manipula espacio asignado y rangos de un archivo según indicadores.

- **Entradas de tabla:** [common 285](../original/arch/x86/entry/syscalls/syscall_64.tbl#L297) → `sys_fallocate`; [i386 324](../original/arch/x86/entry/syscalls/syscall_32.tbl#L339) → `sys_ia32_fallocate`.
- **Manual original 6.20:** [man/man2/fallocate.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/fallocate.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EBADF`, `EFBIG`, `EINTR`, `EINVAL`, `ENODEV`, `ENOSPC`, `ENOSYS`, `EOPNOTSUPP`, `EPERM`, `ESPIPE`, `ETXTBSY`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:450`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L450) — `asmlinkage long sys_fallocate(int fd, int mode, loff_t offset, loff_t len);`.
- **[Manual completo en castellano (borrador automático)](manual-es/fallocate.md)**.

## fanotify_init

Crea grupo fanotify con parámetros de notificación y permiso.

- **Entradas de tabla:** [common 300](../original/arch/x86/entry/syscalls/syscall_64.tbl#L312) → `sys_fanotify_init`; [i386 338](../original/arch/x86/entry/syscalls/syscall_32.tbl#L353) → `sys_fanotify_init`.
- **Manual original 6.20:** [man/man2/fanotify_init.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/fanotify_init.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EINVAL`, `EMFILE`, `ENOMEM`, `ENOSYS`, `EPERM`.
- **Capacidades mencionadas en la página (no requisitos exhaustivos):** `CAP_AUDIT_WRITE`, `CAP_SYS_ADMIN`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:885`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L885) — `asmlinkage long sys_fanotify_init(unsigned int flags, unsigned int event_f_flags);`.
- **[Manual completo en castellano (borrador automático)](manual-es/fanotify_init.md)**.

## fanotify_mark

Añade, retira o modifica una marca fanotify según indicadores.

- **Entradas de tabla:** [common 301](../original/arch/x86/entry/syscalls/syscall_64.tbl#L313) → `sys_fanotify_mark`; [i386 339](../original/arch/x86/entry/syscalls/syscall_32.tbl#L354) → `sys_fanotify_mark`.
- **Manual original 6.20:** [man/man2/fanotify_mark.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/fanotify_mark.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EBADF`, `EEXIST`, `EINVAL`, `EISDIR`, `ENODEV`, `ENOENT`, `ENOMEM`, `ENOSPC`, `ENOSYS`, `ENOTDIR`, `EOPNOTSUPP`, `EPERM`, `EXDEV`.
- **Capacidades mencionadas en la página (no requisitos exhaustivos):** `CAP_SYS_ADMIN`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:887`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L887) — `asmlinkage long sys_fanotify_mark(int fanotify_fd, unsigned int flags, unsigned int mask_1, unsigned int mask_2, int dfd, const char __user * pathname);`.
- **[Manual completo en castellano (borrador automático)](manual-es/fanotify_mark.md)**.

## fchdir

Cambia directorio actual mediante ruta o descriptor, respectivamente.

- **Entradas de tabla:** [common 81](../original/arch/x86/entry/syscalls/syscall_64.tbl#L93) → `sys_fchdir`; [i386 133](../original/arch/x86/entry/syscalls/syscall_32.tbl#L148) → `sys_fchdir`.
- **Manual original 6.20:** [man/man2/chdir.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/chdir.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EACCES`, `EBADF`, `EFAULT`, `ELOOP`, `ENAMETOOLONG`, `ENOENT`, `ENOMEM`, `ENOTDIR`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:455`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L455) — `asmlinkage long sys_fchdir(unsigned int fd);`.
- **[Manual completo en castellano (borrador automático)](manual-es/chdir.md)**.

## fchmod

Modifica bits de modo por descriptor.

- **Entradas de tabla:** [common 91](../original/arch/x86/entry/syscalls/syscall_64.tbl#L103) → `sys_fchmod`; [i386 94](../original/arch/x86/entry/syscalls/syscall_32.tbl#L109) → `sys_fchmod`.
- **Manual original 6.20:** [man/man2/chmod.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/chmod.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EACCES`, `EBADF`, `EFAULT`, `EINVAL`, `ELOOP`, `ENAMETOOLONG`, `ENOENT`, `ENOMEM`, `ENOTDIR`, `ENOTSUP`, `EPERM`, `EROFS`.
- **Capacidades mencionadas en la página (no requisitos exhaustivos):** `CAP_FOWNER`, `CAP_FSETID`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:457`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L457) — `asmlinkage long sys_fchmod(unsigned int fd, umode_t mode);`.
- **[Manual completo en castellano (borrador automático)](manual-es/chmod.md)**.

## fchmodat

Modifica modo por ruta relativa a directorio; la segunda syscall acepta indicadores.

- **Entradas de tabla:** [common 268](../original/arch/x86/entry/syscalls/syscall_64.tbl#L280) → `sys_fchmodat`; [i386 306](../original/arch/x86/entry/syscalls/syscall_32.tbl#L321) → `sys_fchmodat`.
- **Manual original 6.20:** [man/man2/chmod.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/chmod.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EACCES`, `EBADF`, `EFAULT`, `EINVAL`, `ELOOP`, `ENAMETOOLONG`, `ENOENT`, `ENOMEM`, `ENOTDIR`, `ENOTSUP`, `EPERM`, `EROFS`.
- **Capacidades mencionadas en la página (no requisitos exhaustivos):** `CAP_FOWNER`, `CAP_FSETID`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:458`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L458) — `asmlinkage long sys_fchmodat(int dfd, const char __user *filename, umode_t mode);`.
- **[Manual completo en castellano (borrador automático)](manual-es/chmod.md)**.

## fchmodat2

Modifica modo por ruta relativa a directorio; la segunda syscall acepta indicadores.

- **Entradas de tabla:** [common 452](../original/arch/x86/entry/syscalls/syscall_64.tbl#L379) → `sys_fchmodat2`; [i386 452](../original/arch/x86/entry/syscalls/syscall_32.tbl#L460) → `sys_fchmodat2`.
- **Manual original 6.20:** [man/man2/chmod.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/chmod.2?h=man-pages-6.20) — referencia de familia (no página nominal).
- **Códigos citados en ERRORS (familia):** `EACCES`, `EBADF`, `EFAULT`, `EINVAL`, `ELOOP`, `ENAMETOOLONG`, `ENOENT`, `ENOMEM`, `ENOTDIR`, `ENOTSUP`, `EPERM`, `EROFS`.
- **Capacidades mencionadas en la página (no requisitos exhaustivos):** `CAP_FOWNER`, `CAP_FSETID`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:460`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L460) — `asmlinkage long sys_fchmodat2(int dfd, const char __user *filename, umode_t mode, unsigned int flags);`.
- **Evidencia de la operación nueva/específica:** [`fs/open.c:707`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/fs/open.c#L707).
- **[Manual completo en castellano (borrador automático)](manual-es/chmod.md)**.

## fchown

Cambia propietario/grupo por descriptor; incluye variante histórica ampliada.

- **Entradas de tabla:** [common 93](../original/arch/x86/entry/syscalls/syscall_64.tbl#L105) → `sys_fchown`; [i386 95](../original/arch/x86/entry/syscalls/syscall_32.tbl#L110) → `sys_fchown16`.
- **Manual original 6.20:** [man/man2/chown.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/chown.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EACCES`, `EBADF`, `EFAULT`, `EINVAL`, `ELOOP`, `ENAMETOOLONG`, `ENOENT`, `ENOMEM`, `ENOTDIR`, `EPERM`, `EROFS`.
- **Capacidades mencionadas en la página (no requisitos exhaustivos):** `CAP_CHOWN`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:464`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L464) — `asmlinkage long sys_fchown(unsigned int fd, uid_t user, gid_t group);`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:1161`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L1161) — `asmlinkage long sys_fchown16(unsigned int fd, old_uid_t user, old_gid_t group);`.
- **[Manual completo en castellano (borrador automático)](manual-es/chown.md)**.

## fchown32

Cambia propietario/grupo por descriptor; incluye variante histórica ampliada.

- **Entradas de tabla:** [i386 207](../original/arch/x86/entry/syscalls/syscall_32.tbl#L222) → `sys_fchown`.
- **Manual original 6.20:** [man/man2/chown.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/chown.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EACCES`, `EBADF`, `EFAULT`, `EINVAL`, `ELOOP`, `ENAMETOOLONG`, `ENOENT`, `ENOMEM`, `ENOTDIR`, `EPERM`, `EROFS`.
- **Capacidades mencionadas en la página (no requisitos exhaustivos):** `CAP_CHOWN`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:464`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L464) — `asmlinkage long sys_fchown(unsigned int fd, uid_t user, gid_t group);`.
- **[Manual completo en castellano (borrador automático)](manual-es/chown.md)**.

## fchownat

Cambia propietario/grupo por ruta relativa a descriptor y según indicadores.

- **Entradas de tabla:** [common 260](../original/arch/x86/entry/syscalls/syscall_64.tbl#L272) → `sys_fchownat`; [i386 298](../original/arch/x86/entry/syscalls/syscall_32.tbl#L313) → `sys_fchownat`.
- **Manual original 6.20:** [man/man2/chown.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/chown.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EACCES`, `EBADF`, `EFAULT`, `EINVAL`, `ELOOP`, `ENAMETOOLONG`, `ENOENT`, `ENOMEM`, `ENOTDIR`, `EPERM`, `EROFS`.
- **Capacidades mencionadas en la página (no requisitos exhaustivos):** `CAP_CHOWN`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:462`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L462) — `asmlinkage long sys_fchownat(int dfd, const char __user *filename, uid_t user, gid_t group, int flag);`.
- **[Manual completo en castellano (borrador automático)](manual-es/chown.md)**.

## fcntl

Opera sobre descriptores y sus propiedades o bloqueos según comando; variante histórica para estructuras ampliadas.

- **Entradas de tabla:** [common 72](../original/arch/x86/entry/syscalls/syscall_64.tbl#L84) → `sys_fcntl`; [i386 55](../original/arch/x86/entry/syscalls/syscall_32.tbl#L70) → `sys_fcntl`.
- **Manual original 6.20:** [man/man2/fcntl.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/fcntl.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EACCES`, `EAGAIN`, `EBADF`, `EINVAL`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:401`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L401) — `asmlinkage long sys_fcntl(unsigned int fd, unsigned int cmd, unsigned long arg);`.
- **[Manual completo en castellano (borrador automático)](manual-es/fcntl.md)**.

## fcntl64

Opera sobre descriptores y sus propiedades o bloqueos según comando; variante histórica para estructuras ampliadas.

- **Entradas de tabla:** [i386 221](../original/arch/x86/entry/syscalls/syscall_32.tbl#L236) → `sys_fcntl64`.
- **Manual original 6.20:** [man/man2/fcntl.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/fcntl.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EACCES`, `EAGAIN`, `EBADF`, `EINVAL`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:403`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L403) — `asmlinkage long sys_fcntl64(unsigned int fd, unsigned int cmd, unsigned long arg);`.
- **[Manual completo en castellano (borrador automático)](manual-es/fcntl.md)**.

## fdatasync

Sincroniza archivo: fsync incluye metadatos asociados; fdatasync los necesarios para recuperar los datos.

- **Entradas de tabla:** [common 75](../original/arch/x86/entry/syscalls/syscall_64.tbl#L87) → `sys_fdatasync`; [i386 148](../original/arch/x86/entry/syscalls/syscall_32.tbl#L163) → `sys_fdatasync`.
- **Manual original 6.20:** [man/man2/fsync.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/fsync.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EBADF`, `EDQUOT`, `EINTR`, `EINVAL`, `ENOSPC`, `EROFS`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:536`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L536) — `asmlinkage long sys_fdatasync(unsigned int fd);`.
- **[Manual completo en castellano (borrador automático)](manual-es/fsync.md)**.

## fgetxattr

Lee valor de atributo extendido: ruta siguiendo enlace, sin seguirlo, descriptor, o variante relativa con indicadores.

- **Entradas de tabla:** [common 193](../original/arch/x86/entry/syscalls/syscall_64.tbl#L205) → `sys_fgetxattr`; [i386 231](../original/arch/x86/entry/syscalls/syscall_32.tbl#L246) → `sys_fgetxattr`.
- **Manual original 6.20:** [man/man2/getxattr.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/getxattr.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `ENODATA`, `ENOTSUP`, `ERANGE`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:361`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L361) — `asmlinkage long sys_fgetxattr(int fd, const char __user *name, void __user *value, size_t size);`.
- **[Manual completo en castellano (borrador automático)](manual-es/getxattr.md)**.

## file_getattr

Consulta o modifica atributos de archivo mediante la interfaz file_attr y los parámetros de ruta e indicadores.

- **Entradas de tabla:** [common 468](../original/arch/x86/entry/syscalls/syscall_64.tbl#L395) → `sys_file_getattr`; [i386 468](../original/arch/x86/entry/syscalls/syscall_32.tbl#L476) → `sys_file_getattr`.
- **Manual:** no se halló página propia o remisión aplicable en man-pages 6.20. Consultar fuente fijada; pendiente descripción íntegra.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:379`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L379) — `asmlinkage long sys_file_getattr(int dfd, const char __user *filename, struct file_attr __user *attr, size_t usize, unsigned int at_flags);`.
- **Evidencia de la operación nueva/específica:** [`fs/file_attr.c:374`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/fs/file_attr.c#L374).

## file_setattr

Consulta o modifica atributos de archivo mediante la interfaz file_attr y los parámetros de ruta e indicadores.

- **Entradas de tabla:** [common 469](../original/arch/x86/entry/syscalls/syscall_64.tbl#L396) → `sys_file_setattr`; [i386 469](../original/arch/x86/entry/syscalls/syscall_32.tbl#L477) → `sys_file_setattr`.
- **Manual:** no se halló página propia o remisión aplicable en man-pages 6.20. Consultar fuente fijada; pendiente descripción íntegra.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:382`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L382) — `asmlinkage long sys_file_setattr(int dfd, const char __user *filename, struct file_attr __user *attr, size_t usize, unsigned int at_flags);`.
- **Evidencia de la operación nueva/específica:** [`fs/file_attr.c:431`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/fs/file_attr.c#L431).

## flistxattr

Enumera nombres de atributos extendidos; variantes por ruta, enlace, descriptor o forma relativa.

- **Entradas de tabla:** [common 196](../original/arch/x86/entry/syscalls/syscall_64.tbl#L208) → `sys_flistxattr`; [i386 234](../original/arch/x86/entry/syscalls/syscall_32.tbl#L249) → `sys_flistxattr`.
- **Manual original 6.20:** [man/man2/listxattr.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/listxattr.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `ENOTSUP`, `ERANGE`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:370`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L370) — `asmlinkage long sys_flistxattr(int fd, char __user *list, size_t size);`.
- **[Manual completo en castellano (borrador automático)](manual-es/listxattr.md)**.

## flock

Aplica o elimina un bloqueo consultivo sobre una descripción de archivo abierta.

- **Entradas de tabla:** [common 73](../original/arch/x86/entry/syscalls/syscall_64.tbl#L85) → `sys_flock`; [i386 143](../original/arch/x86/entry/syscalls/syscall_32.tbl#L158) → `sys_flock`.
- **Manual original 6.20:** [man/man2/flock.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/flock.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EBADF`, `EINTR`, `EINVAL`, `ENOLCK`, `EWOULDBLOCK`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:414`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L414) — `asmlinkage long sys_flock(unsigned int fd, unsigned int cmd);`.
- **[Manual completo en castellano (borrador automático)](manual-es/flock.md)**.

## fremovexattr

Borra atributo extendido; variantes por ruta, enlace, descriptor o forma relativa.

- **Entradas de tabla:** [common 199](../original/arch/x86/entry/syscalls/syscall_64.tbl#L211) → `sys_fremovexattr`; [i386 237](../original/arch/x86/entry/syscalls/syscall_32.tbl#L252) → `sys_fremovexattr`.
- **Manual original 6.20:** [man/man2/removexattr.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/removexattr.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `ENODATA`, `ENOTSUP`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:378`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L378) — `asmlinkage long sys_fremovexattr(int fd, const char __user *name);`.
- **[Manual completo en castellano (borrador automático)](manual-es/removexattr.md)**.

## fsconfig

Envía parámetros o comandos a un contexto de sistema de archivos.

- **Entradas de tabla:** [common 431](../original/arch/x86/entry/syscalls/syscall_64.tbl#L358) → `sys_fsconfig`; [i386 431](../original/arch/x86/entry/syscalls/syscall_32.tbl#L439) → `sys_fsconfig`.
- **Manual original 6.20:** [man/man2/fsconfig.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/fsconfig.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EACCES`, `EBADF`, `EBUSY`, `EFAULT`, `EINVAL`, `ELOOP`, `ENAMETOOLONG`, `ENOENT`, `ENOMEM`, `ENOTBLK`, `ENOTDIR`, `ENXIO`, `EOPNOTSUPP`, `EPERM`.
- **Capacidades mencionadas en la página (no requisitos exhaustivos):** `CAP_SYS_ADMIN`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:976`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L976) — `asmlinkage long sys_fsconfig(int fs_fd, unsigned int cmd, const char __user *key, const void __user *value, int aux);`.
- **[Manual completo en castellano (borrador automático)](manual-es/fsconfig.md)**.

## fsetxattr

Establece atributo extendido; las variantes seleccionan ruta, enlace, descriptor o forma relativa con indicadores.

- **Entradas de tabla:** [common 190](../original/arch/x86/entry/syscalls/syscall_64.tbl#L202) → `sys_fsetxattr`; [i386 228](../original/arch/x86/entry/syscalls/syscall_32.tbl#L243) → `sys_fsetxattr`.
- **Manual original 6.20:** [man/man2/setxattr.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/setxattr.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EDQUOT`, `EEXIST`, `ENODATA`, `ENOSPC`, `ENOTSUP`, `EPERM`, `ERANGE`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:352`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L352) — `asmlinkage long sys_fsetxattr(int fd, const char __user *name, const void __user *value, size_t size, int flags);`.
- **[Manual completo en castellano (borrador automático)](manual-es/setxattr.md)**.

## fsmount

Crea objeto de montaje a partir de un contexto configurado.

- **Entradas de tabla:** [common 432](../original/arch/x86/entry/syscalls/syscall_64.tbl#L359) → `sys_fsmount`; [i386 432](../original/arch/x86/entry/syscalls/syscall_32.tbl#L440) → `sys_fsmount`.
- **Manual original 6.20:** [man/man2/fsmount.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/fsmount.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EBUSY`, `EINVAL`, `EMFILE`, `ENFILE`, `ENOMEM`, `ENOSPC`, `EPERM`.
- **Capacidades mencionadas en la página (no requisitos exhaustivos):** `CAP_SYS_ADMIN`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:978`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L978) — `asmlinkage long sys_fsmount(int fs_fd, unsigned int flags, unsigned int ms_flags);`.
- **[Manual completo en castellano (borrador automático)](manual-es/fsmount.md)**.

## fsopen

Abre contexto para configurar un sistema de archivos.

- **Entradas de tabla:** [common 430](../original/arch/x86/entry/syscalls/syscall_64.tbl#L357) → `sys_fsopen`; [i386 430](../original/arch/x86/entry/syscalls/syscall_32.tbl#L438) → `sys_fsopen`.
- **Manual original 6.20:** [man/man2/fsopen.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/fsopen.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EFAULT`, `EINVAL`, `EMFILE`, `ENFILE`, `ENODEV`, `ENOMEM`, `EPERM`.
- **Capacidades mencionadas en la página (no requisitos exhaustivos):** `CAP_SYS_ADMIN`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:975`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L975) — `asmlinkage long sys_fsopen(const char __user *fs_name, unsigned int flags);`.
- **[Manual completo en castellano (borrador automático)](manual-es/fsopen.md)**.

## fspick

Selecciona sistema de archivos existente para reconfiguración.

- **Entradas de tabla:** [common 433](../original/arch/x86/entry/syscalls/syscall_64.tbl#L360) → `sys_fspick`; [i386 433](../original/arch/x86/entry/syscalls/syscall_32.tbl#L441) → `sys_fspick`.
- **Manual original 6.20:** [man/man2/fspick.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/fspick.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EACCES`, `EBADF`, `EFAULT`, `EINVAL`, `ELOOP`, `EMFILE`, `ENAMETOOLONG`, `ENFILE`, `ENOENT`, `ENOMEM`, `ENOTDIR`, `EPERM`.
- **Capacidades mencionadas en la página (no requisitos exhaustivos):** `CAP_SYS_ADMIN`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:979`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L979) — `asmlinkage long sys_fspick(int dfd, const char __user *path, unsigned int flags);`.
- **[Manual completo en castellano (borrador automático)](manual-es/fspick.md)**.

## fstat

Consulta metadatos por descriptor; incluye estructuras ABI históricas.

- **Entradas de tabla:** [common 5](../original/arch/x86/entry/syscalls/syscall_64.tbl#L17) → `sys_newfstat`; [i386 108](../original/arch/x86/entry/syscalls/syscall_32.tbl#L123) → `sys_newfstat`.
- **Manual original 6.20:** [man/man2/stat.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/stat.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EACCES`, `EBADF`, `EFAULT`, `EINVAL`, `ELOOP`, `ENAMETOOLONG`, `ENOENT`, `ENOMEM`, `ENOTDIR`, `EOVERFLOW`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:528`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L528) — `asmlinkage long sys_newfstat(unsigned int fd, struct stat __user *statbuf);`.
- **[Manual completo en castellano (borrador automático)](manual-es/stat.md)**.

## fstat64

Consulta metadatos por descriptor; incluye estructuras ABI históricas.

- **Entradas de tabla:** [i386 197](../original/arch/x86/entry/syscalls/syscall_32.tbl#L212) → `sys_fstat64`.
- **Manual original 6.20:** [man/man2/stat.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/stat.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EACCES`, `EBADF`, `EFAULT`, `EINVAL`, `ELOOP`, `ENAMETOOLONG`, `ENOENT`, `ENOMEM`, `ENOTDIR`, `EOVERFLOW`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:530`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L530) — `asmlinkage long sys_fstat64(unsigned long fd, struct stat64 __user *statbuf);`.
- **[Manual completo en castellano (borrador automático)](manual-es/stat.md)**.

## fstatat64

Consulta metadatos relativos a directorio; indicadores controlan enlaces y ruta vacía.

- **Entradas de tabla:** [i386 300](../original/arch/x86/entry/syscalls/syscall_32.tbl#L315) → `sys_fstatat64`.
- **Manual original 6.20:** [man/man2/stat.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/stat.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EACCES`, `EBADF`, `EFAULT`, `EINVAL`, `ELOOP`, `ENAMETOOLONG`, `ENOENT`, `ENOMEM`, `ENOTDIR`, `EOVERFLOW`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:531`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L531) — `asmlinkage long sys_fstatat64(int dfd, const char __user *filename, struct stat64 __user *statbuf, int flag);`.
- **[Manual completo en castellano (borrador automático)](manual-es/stat.md)**.

## fstatfs

Consulta estadísticas del sistema de archivos por descriptor; variante ampliada.

- **Entradas de tabla:** [common 138](../original/arch/x86/entry/syscalls/syscall_64.tbl#L150) → `sys_fstatfs`; [i386 100](../original/arch/x86/entry/syscalls/syscall_32.tbl#L115) → `sys_fstatfs`.
- **Manual original 6.20:** [man/man2/statfs.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/statfs.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EACCES`, `EBADF`, `EFAULT`, `EINTR`, `ELOOP`, `ENAMETOOLONG`, `ENOENT`, `ENOMEM`, `ENOSYS`, `ENOTDIR`, `EOVERFLOW`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:435`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L435) — `asmlinkage long sys_fstatfs(unsigned int fd, struct statfs __user *buf);`.
- **[Manual completo en castellano (borrador automático)](manual-es/statfs.md)**.

## fstatfs64

Consulta estadísticas del sistema de archivos por descriptor; variante ampliada.

- **Entradas de tabla:** [i386 269](../original/arch/x86/entry/syscalls/syscall_32.tbl#L284) → `sys_fstatfs64`.
- **Manual original 6.20:** [man/man2/statfs.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/statfs.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EACCES`, `EBADF`, `EFAULT`, `EINTR`, `ELOOP`, `ENAMETOOLONG`, `ENOENT`, `ENOMEM`, `ENOSYS`, `ENOTDIR`, `EOVERFLOW`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:436`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L436) — `asmlinkage long sys_fstatfs64(unsigned int fd, size_t sz, struct statfs64 __user *buf);`.
- **[Manual completo en castellano (borrador automático)](manual-es/statfs.md)**.

## fsync

Sincroniza archivo: fsync incluye metadatos asociados; fdatasync los necesarios para recuperar los datos.

- **Entradas de tabla:** [common 74](../original/arch/x86/entry/syscalls/syscall_64.tbl#L86) → `sys_fsync`; [i386 118](../original/arch/x86/entry/syscalls/syscall_32.tbl#L133) → `sys_fsync`.
- **Manual original 6.20:** [man/man2/fsync.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/fsync.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EBADF`, `EDQUOT`, `EINTR`, `EINVAL`, `ENOSPC`, `EROFS`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:535`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L535) — `asmlinkage long sys_fsync(unsigned int fd);`.
- **[Manual completo en castellano (borrador automático)](manual-es/fsync.md)**.

## ftruncate

Cambia tamaño de archivo por descriptor; variante histórica de longitud ampliada.

- **Entradas de tabla:** [common 77](../original/arch/x86/entry/syscalls/syscall_64.tbl#L89) → `sys_ftruncate`; [i386 93](../original/arch/x86/entry/syscalls/syscall_32.tbl#L108) → `sys_ftruncate`.
- **Manual original 6.20:** [man/man2/truncate.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/truncate.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EACCES`, `EBADF`, `EFAULT`, `EFBIG`, `EINTR`, `EINVAL`, `EISDIR`, `ELOOP`, `ENAMETOOLONG`, `ENOENT`, `ENOSPC`, `ENOTDIR`, `EPERM`, `EROFS`, `ETXTBSY`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:445`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L445) — `asmlinkage long sys_ftruncate(unsigned int fd, off_t length);`.
- **[Manual completo en castellano (borrador automático)](manual-es/truncate.md)**.

## ftruncate64

Cambia tamaño de archivo por descriptor; variante histórica de longitud ampliada.

- **Entradas de tabla:** [i386 194](../original/arch/x86/entry/syscalls/syscall_32.tbl#L209) → `sys_ia32_ftruncate64`.
- **Manual original 6.20:** [man/man2/truncate.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/truncate.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EACCES`, `EBADF`, `EFAULT`, `EFBIG`, `EINTR`, `EINVAL`, `EISDIR`, `ELOOP`, `ENAMETOOLONG`, `ENOENT`, `ENOSPC`, `ENOTDIR`, `EPERM`, `EROFS`, `ETXTBSY`.
- **Declaración:** sin coincidencia directa en las tres cabeceras cotejadas; consultar destino de tabla y fuente aplicable.
- **[Manual completo en castellano (borrador automático)](manual-es/truncate.md)**.

## futimesat

Modifica marcas temporales por ruta relativa a descriptor, interfaz histórica.

- **Entradas de tabla:** [common 261](../original/arch/x86/entry/syscalls/syscall_64.tbl#L273) → `sys_futimesat`; [i386 299](../original/arch/x86/entry/syscalls/syscall_32.tbl#L314) → `sys_futimesat_time32`.
- **Manual original 6.20:** [man/man2/futimesat.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/futimesat.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EBADF`, `ENOTDIR`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:1089`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L1089) — `asmlinkage long sys_futimesat(int dfd, const char __user *filename, struct __kernel_old_timeval __user *utimes);`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:1092`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L1092) — `asmlinkage long sys_futimesat_time32(unsigned int dfd, const char __user *filename, struct old_timeval32 __user *t);`.
- **[Manual completo en castellano (borrador automático)](manual-es/futimesat.md)**.

## getcwd

Obtiene la ruta del directorio actual; la syscall cruda y la biblioteca difieren en retorno.

- **Entradas de tabla:** [common 79](../original/arch/x86/entry/syscalls/syscall_64.tbl#L91) → `sys_getcwd`; [i386 183](../original/arch/x86/entry/syscalls/syscall_32.tbl#L198) → `sys_getcwd`.
- **Manual original 6.20:** [man/man3/getcwd.3](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man3/getcwd.3?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EACCES`, `EFAULT`, `EINVAL`, `ENAMETOOLONG`, `ENOENT`, `ENOMEM`, `ERANGE`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:385`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L385) — `asmlinkage long sys_getcwd(char __user *buf, unsigned long size);`.
- **[Manual completo en castellano (borrador automático)](manual-es/getcwd.md)**.

## getdents

Lee entradas de directorio en búfer; la segunda usa estructura ampliada.

- **Entradas de tabla:** [common 78](../original/arch/x86/entry/syscalls/syscall_64.tbl#L90) → `sys_getdents`; [i386 141](../original/arch/x86/entry/syscalls/syscall_32.tbl#L156) → `sys_getdents`.
- **Manual original 6.20:** [man/man2/getdents.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/getdents.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EBADF`, `EFAULT`, `EINVAL`, `ENOENT`, `ENOTDIR`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:1100`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L1100) — `asmlinkage long sys_getdents(unsigned int fd, struct linux_dirent __user *dirent, unsigned int count);`.
- **[Manual completo en castellano (borrador automático)](manual-es/getdents.md)**.

## getdents64

Lee entradas de directorio en búfer; la segunda usa estructura ampliada.

- **Entradas de tabla:** [common 217](../original/arch/x86/entry/syscalls/syscall_64.tbl#L229) → `sys_getdents64`; [i386 220](../original/arch/x86/entry/syscalls/syscall_32.tbl#L235) → `sys_getdents64`.
- **Manual original 6.20:** [man/man2/getdents.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/getdents.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EBADF`, `EFAULT`, `EINVAL`, `ENOENT`, `ENOTDIR`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:478`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L478) — `asmlinkage long sys_getdents64(unsigned int fd, struct linux_dirent64 __user *dirent, unsigned int count);`.
- **[Manual completo en castellano (borrador automático)](manual-es/getdents.md)**.

## getxattr

Lee valor de atributo extendido: ruta siguiendo enlace, sin seguirlo, descriptor, o variante relativa con indicadores.

- **Entradas de tabla:** [common 191](../original/arch/x86/entry/syscalls/syscall_64.tbl#L203) → `sys_getxattr`; [i386 229](../original/arch/x86/entry/syscalls/syscall_32.tbl#L244) → `sys_getxattr`.
- **Manual original 6.20:** [man/man2/getxattr.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/getxattr.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `ENODATA`, `ENOTSUP`, `ERANGE`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:354`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L354) — `asmlinkage long sys_getxattr(const char __user *path, const char __user *name, void __user *value, size_t size);`.
- **[Manual completo en castellano (borrador automático)](manual-es/getxattr.md)**.

## getxattrat

Lee valor de atributo extendido: ruta siguiendo enlace, sin seguirlo, descriptor, o variante relativa con indicadores.

- **Entradas de tabla:** [common 464](../original/arch/x86/entry/syscalls/syscall_64.tbl#L391) → `sys_getxattrat`; [i386 464](../original/arch/x86/entry/syscalls/syscall_32.tbl#L472) → `sys_getxattrat`.
- **Manual:** no se halló página propia o remisión aplicable en man-pages 6.20. Consultar fuente fijada; pendiente descripción íntegra.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:356`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L356) — `asmlinkage long sys_getxattrat(int dfd, const char __user *path, unsigned int at_flags, const char __user *name, struct xattr_args __user *args, size_t size);`.
- **Evidencia de la operación nueva/específica:** [`fs/xattr.c:863`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/fs/xattr.c#L863).

## inotify_add_watch

Añade o modifica vigilancia inotify sobre una ruta.

- **Entradas de tabla:** [common 254](../original/arch/x86/entry/syscalls/syscall_64.tbl#L266) → `sys_inotify_add_watch`; [i386 292](../original/arch/x86/entry/syscalls/syscall_32.tbl#L307) → `sys_inotify_add_watch`.
- **Manual original 6.20:** [man/man2/inotify_add_watch.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/inotify_add_watch.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EACCES`, `EBADF`, `EEXIST`, `EFAULT`, `EINVAL`, `ENAMETOOLONG`, `ENOENT`, `ENOMEM`, `ENOSPC`, `ENOTDIR`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:407`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L407) — `asmlinkage long sys_inotify_add_watch(int fd, const char __user *path, u32 mask);`.
- **[Manual completo en castellano (borrador automático)](manual-es/inotify_add_watch.md)**.

## inotify_init

Crea instancia inotify; init1 admite indicadores.

- **Entradas de tabla:** [common 253](../original/arch/x86/entry/syscalls/syscall_64.tbl#L265) → `sys_inotify_init`; [i386 291](../original/arch/x86/entry/syscalls/syscall_32.tbl#L306) → `sys_inotify_init`.
- **Manual original 6.20:** [man/man2/inotify_init.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/inotify_init.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EINVAL`, `EMFILE`, `ENFILE`, `ENOMEM`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:1065`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L1065) — `asmlinkage long sys_inotify_init(void);`.
- **[Manual completo en castellano (borrador automático)](manual-es/inotify_init.md)**.

## inotify_init1

Crea instancia inotify; init1 admite indicadores.

- **Entradas de tabla:** [common 294](../original/arch/x86/entry/syscalls/syscall_64.tbl#L306) → `sys_inotify_init1`; [i386 332](../original/arch/x86/entry/syscalls/syscall_32.tbl#L347) → `sys_inotify_init1`.
- **Manual original 6.20:** [man/man2/inotify_init.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/inotify_init.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EINVAL`, `EMFILE`, `ENFILE`, `ENOMEM`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:406`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L406) — `asmlinkage long sys_inotify_init1(int flags);`.
- **[Manual completo en castellano (borrador automático)](manual-es/inotify_init.md)**.

## inotify_rm_watch

Retira una vigilancia inotify.

- **Entradas de tabla:** [common 255](../original/arch/x86/entry/syscalls/syscall_64.tbl#L267) → `sys_inotify_rm_watch`; [i386 293](../original/arch/x86/entry/syscalls/syscall_32.tbl#L308) → `sys_inotify_rm_watch`.
- **Manual original 6.20:** [man/man2/inotify_rm_watch.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/inotify_rm_watch.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EBADF`, `EINVAL`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:409`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L409) — `asmlinkage long sys_inotify_rm_watch(int fd, __s32 wd);`.
- **[Manual completo en castellano (borrador automático)](manual-es/inotify_rm_watch.md)**.

## ioctl

Opera sobre un objeto por descriptor mediante un código dependiente de su tipo; requiere catálogo por suboperación.

- **Entradas de tabla:** [64 16](../original/arch/x86/entry/syscalls/syscall_64.tbl#L28) → `sys_ioctl`; [x32 514](../original/arch/x86/entry/syscalls/syscall_64.tbl#L406) → `compat_sys_ioctl`; [i386 54](../original/arch/x86/entry/syscalls/syscall_32.tbl#L69) → `sys_ioctl`.
- **Manual original 6.20:** [man/man2/ioctl.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/ioctl.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EBADF`, `EFAULT`, `EINVAL`, `ENOTTY`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:410`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L410) — `asmlinkage long sys_ioctl(unsigned int fd, unsigned int cmd, unsigned long arg);`.
- **Declaración fuente (no API C de usuario):** [`include/linux/compat.h:603`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/compat.h#L603) — `asmlinkage long compat_sys_ioctl(unsigned int fd, unsigned int cmd, compat_ulong_t arg);`.
- **[Traducción de la página completa](manual-es/ioctl.md)**.

## lchown

Cambia propietario/grupo sin seguir enlace simbólico final; incluye variante histórica ampliada.

- **Entradas de tabla:** [common 94](../original/arch/x86/entry/syscalls/syscall_64.tbl#L106) → `sys_lchown`; [i386 16](../original/arch/x86/entry/syscalls/syscall_32.tbl#L31) → `sys_lchown16`.
- **Manual original 6.20:** [man/man2/chown.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/chown.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EACCES`, `EBADF`, `EFAULT`, `EINVAL`, `ELOOP`, `ENAMETOOLONG`, `ENOENT`, `ENOMEM`, `ENOTDIR`, `EPERM`, `EROFS`.
- **Capacidades mencionadas en la página (no requisitos exhaustivos):** `CAP_CHOWN`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:1048`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L1048) — `asmlinkage long sys_lchown(const char __user *filename, uid_t user, gid_t group);`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:1159`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L1159) — `asmlinkage long sys_lchown16(const char __user *filename, old_uid_t user, old_gid_t group);`.
- **[Manual completo en castellano (borrador automático)](manual-es/chown.md)**.

## lchown32

Cambia propietario/grupo sin seguir enlace simbólico final; incluye variante histórica ampliada.

- **Entradas de tabla:** [i386 198](../original/arch/x86/entry/syscalls/syscall_32.tbl#L213) → `sys_lchown`.
- **Manual original 6.20:** [man/man2/chown.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/chown.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EACCES`, `EBADF`, `EFAULT`, `EINVAL`, `ELOOP`, `ENAMETOOLONG`, `ENOENT`, `ENOMEM`, `ENOTDIR`, `EPERM`, `EROFS`.
- **Capacidades mencionadas en la página (no requisitos exhaustivos):** `CAP_CHOWN`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:1048`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L1048) — `asmlinkage long sys_lchown(const char __user *filename, uid_t user, gid_t group);`.
- **[Manual completo en castellano (borrador automático)](manual-es/chown.md)**.

## lgetxattr

Lee valor de atributo extendido: ruta siguiendo enlace, sin seguirlo, descriptor, o variante relativa con indicadores.

- **Entradas de tabla:** [common 192](../original/arch/x86/entry/syscalls/syscall_64.tbl#L204) → `sys_lgetxattr`; [i386 230](../original/arch/x86/entry/syscalls/syscall_32.tbl#L245) → `sys_lgetxattr`.
- **Manual original 6.20:** [man/man2/getxattr.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/getxattr.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `ENODATA`, `ENOTSUP`, `ERANGE`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:359`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L359) — `asmlinkage long sys_lgetxattr(const char __user *path, const char __user *name, void __user *value, size_t size);`.
- **[Manual completo en castellano (borrador automático)](manual-es/getxattr.md)**.

## link

Crea un enlace duro; linkat permite bases relativas y opciones.

- **Entradas de tabla:** [common 86](../original/arch/x86/entry/syscalls/syscall_64.tbl#L98) → `sys_link`; [i386 9](../original/arch/x86/entry/syscalls/syscall_32.tbl#L24) → `sys_link`.
- **Manual original 6.20:** [man/man2/link.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/link.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EACCES`, `EBADF`, `EDQUOT`, `EEXIST`, `EFAULT`, `EINVAL`, `ELOOP`, `EMLINK`, `ENAMETOOLONG`, `ENOENT`, `ENOMEM`, `ENOSPC`, `ENOTDIR`, `EPERM`, `EROFS`, `EXDEV`.
- **Capacidades mencionadas en la página (no requisitos exhaustivos):** `CAP_DAC_READ_SEARCH`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:1038`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L1038) — `asmlinkage long sys_link(const char __user *oldname, const char __user *newname);`.
- **[Manual completo en castellano (borrador automático)](manual-es/link.md)**.

## linkat

Crea un enlace duro; linkat permite bases relativas y opciones.

- **Entradas de tabla:** [common 265](../original/arch/x86/entry/syscalls/syscall_64.tbl#L277) → `sys_linkat`; [i386 303](../original/arch/x86/entry/syscalls/syscall_32.tbl#L318) → `sys_linkat`.
- **Manual original 6.20:** [man/man2/link.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/link.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EACCES`, `EBADF`, `EDQUOT`, `EEXIST`, `EFAULT`, `EINVAL`, `ELOOP`, `EMLINK`, `ENAMETOOLONG`, `ENOENT`, `ENOMEM`, `ENOSPC`, `ENOTDIR`, `EPERM`, `EROFS`, `EXDEV`.
- **Capacidades mencionadas en la página (no requisitos exhaustivos):** `CAP_DAC_READ_SEARCH`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:421`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L421) — `asmlinkage long sys_linkat(int olddfd, const char __user *oldname, int newdfd, const char __user *newname, int flags);`.
- **[Manual completo en castellano (borrador automático)](manual-es/link.md)**.

## listmount

Enumera identificadores de montajes según selección.

- **Entradas de tabla:** [common 458](../original/arch/x86/entry/syscalls/syscall_64.tbl#L385) → `sys_listmount`; [i386 458](../original/arch/x86/entry/syscalls/syscall_32.tbl#L466) → `sys_listmount`.
- **Manual original 6.20:** [man/man2/listmount.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/listmount.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EFAULT`, `EINVAL`, `ENOENT`, `ENOMEM`, `EPERM`.
- **Capacidades mencionadas en la página (no requisitos exhaustivos):** `CAP_SYS_ADMIN`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:441`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L441) — `asmlinkage long sys_listmount(const struct mnt_id_req __user *req, u64 __user *mnt_ids, size_t nr_mnt_ids, unsigned int flags);`.
- **[Manual completo en castellano (borrador automático)](manual-es/listmount.md)**.

## listxattr

Enumera nombres de atributos extendidos; variantes por ruta, enlace, descriptor o forma relativa.

- **Entradas de tabla:** [common 194](../original/arch/x86/entry/syscalls/syscall_64.tbl#L206) → `sys_listxattr`; [i386 232](../original/arch/x86/entry/syscalls/syscall_32.tbl#L247) → `sys_listxattr`.
- **Manual original 6.20:** [man/man2/listxattr.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/listxattr.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `ENOTSUP`, `ERANGE`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:363`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L363) — `asmlinkage long sys_listxattr(const char __user *path, char __user *list, size_t size);`.
- **[Manual completo en castellano (borrador automático)](manual-es/listxattr.md)**.

## listxattrat

Enumera nombres de atributos extendidos; variantes por ruta, enlace, descriptor o forma relativa.

- **Entradas de tabla:** [common 465](../original/arch/x86/entry/syscalls/syscall_64.tbl#L392) → `sys_listxattrat`; [i386 465](../original/arch/x86/entry/syscalls/syscall_32.tbl#L473) → `sys_listxattrat`.
- **Manual:** no se halló página propia o remisión aplicable en man-pages 6.20. Consultar fuente fijada; pendiente descripción íntegra.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:365`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L365) — `asmlinkage long sys_listxattrat(int dfd, const char __user *path, unsigned int at_flags, char __user *list, size_t size);`.
- **Evidencia de la operación nueva/específica:** [`fs/xattr.c:991`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/fs/xattr.c#L991).

## llistxattr

Enumera nombres de atributos extendidos; variantes por ruta, enlace, descriptor o forma relativa.

- **Entradas de tabla:** [common 195](../original/arch/x86/entry/syscalls/syscall_64.tbl#L207) → `sys_llistxattr`; [i386 233](../original/arch/x86/entry/syscalls/syscall_32.tbl#L248) → `sys_llistxattr`.
- **Manual original 6.20:** [man/man2/listxattr.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/listxattr.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `ENOTSUP`, `ERANGE`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:368`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L368) — `asmlinkage long sys_llistxattr(const char __user *path, char __user *list, size_t size);`.
- **[Manual completo en castellano (borrador automático)](manual-es/listxattr.md)**.

## lookup_dcookie

Traduce cookie de directorio a ruta; interfaz histórica de perfilado.

- **Entradas de tabla:** [common 212](../original/arch/x86/entry/syscalls/syscall_64.tbl#L224) → sin destino explícito; [i386 253](../original/arch/x86/entry/syscalls/syscall_32.tbl#L268) → sin destino explícito.
- **Manual original 6.20:** [man/man2/lookup_dcookie.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/lookup_dcookie.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EFAULT`, `EINVAL`, `ENAMETOOLONG`, `ENOMEM`, `EPERM`, `ERANGE`.
- **Capacidades mencionadas en la página (no requisitos exhaustivos):** `CAP_SYS_ADMIN`.
- **Declaración:** sin coincidencia directa en las tres cabeceras cotejadas; consultar destino de tabla y fuente aplicable.
- **[Manual completo en castellano (borrador automático)](manual-es/lookup_dcookie.md)**.

## lremovexattr

Borra atributo extendido; variantes por ruta, enlace, descriptor o forma relativa.

- **Entradas de tabla:** [common 198](../original/arch/x86/entry/syscalls/syscall_64.tbl#L210) → `sys_lremovexattr`; [i386 236](../original/arch/x86/entry/syscalls/syscall_32.tbl#L251) → `sys_lremovexattr`.
- **Manual original 6.20:** [man/man2/removexattr.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/removexattr.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `ENODATA`, `ENOTSUP`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:376`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L376) — `asmlinkage long sys_lremovexattr(const char __user *path, const char __user *name);`.
- **[Manual completo en castellano (borrador automático)](manual-es/removexattr.md)**.

## lseek

Reposiciona el desplazamiento de lectura/escritura; _llseek es la interfaz histórica de desplazamiento ampliado.

- **Entradas de tabla:** [common 8](../original/arch/x86/entry/syscalls/syscall_64.tbl#L20) → `sys_lseek`; [i386 19](../original/arch/x86/entry/syscalls/syscall_32.tbl#L34) → `sys_lseek`.
- **Manual original 6.20:** [man/man2/lseek.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/lseek.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EBADF`, `EINVAL`, `ENXIO`, `EOVERFLOW`, `ESPIPE`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:484`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L484) — `asmlinkage long sys_lseek(unsigned int fd, off_t offset, unsigned int whence);`.
- **[Manual completo en castellano (borrador automático)](manual-es/lseek.md)**.

## lsetxattr

Establece atributo extendido; las variantes seleccionan ruta, enlace, descriptor o forma relativa con indicadores.

- **Entradas de tabla:** [common 189](../original/arch/x86/entry/syscalls/syscall_64.tbl#L201) → `sys_lsetxattr`; [i386 227](../original/arch/x86/entry/syscalls/syscall_32.tbl#L242) → `sys_lsetxattr`.
- **Manual original 6.20:** [man/man2/setxattr.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/setxattr.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EDQUOT`, `EEXIST`, `ENODATA`, `ENOSPC`, `ENOTSUP`, `EPERM`, `ERANGE`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:350`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L350) — `asmlinkage long sys_lsetxattr(const char __user *path, const char __user *name, const void __user *value, size_t size, int flags);`.
- **[Manual completo en castellano (borrador automático)](manual-es/setxattr.md)**.

## lstat

Consulta metadatos del enlace simbólico final sin seguirlo; incluye estructuras ABI históricas.

- **Entradas de tabla:** [common 6](../original/arch/x86/entry/syscalls/syscall_64.tbl#L18) → `sys_newlstat`; [i386 107](../original/arch/x86/entry/syscalls/syscall_32.tbl#L122) → `sys_newlstat`.
- **Manual original 6.20:** [man/man2/stat.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/stat.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EACCES`, `EBADF`, `EFAULT`, `EINVAL`, `ELOOP`, `ENAMETOOLONG`, `ENOENT`, `ENOMEM`, `ENOTDIR`, `EOVERFLOW`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:1074`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L1074) — `asmlinkage long sys_newlstat(const char __user *filename, struct stat __user *statbuf);`.
- **[Manual completo en castellano (borrador automático)](manual-es/stat.md)**.

## lstat64

Consulta metadatos del enlace simbólico final sin seguirlo; incluye estructuras ABI históricas.

- **Entradas de tabla:** [i386 196](../original/arch/x86/entry/syscalls/syscall_32.tbl#L211) → `sys_lstat64`.
- **Manual original 6.20:** [man/man2/stat.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/stat.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EACCES`, `EBADF`, `EFAULT`, `EINVAL`, `ELOOP`, `ENAMETOOLONG`, `ENOENT`, `ENOMEM`, `ENOTDIR`, `EOVERFLOW`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:1057`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L1057) — `asmlinkage long sys_lstat64(const char __user *filename, struct stat64 __user *statbuf);`.
- **[Manual completo en castellano (borrador automático)](manual-es/stat.md)**.

## mkdir

Crea directorios; mkdirat permite base relativa a un descriptor.

- **Entradas de tabla:** [common 83](../original/arch/x86/entry/syscalls/syscall_64.tbl#L95) → `sys_mkdir`; [i386 39](../original/arch/x86/entry/syscalls/syscall_32.tbl#L54) → `sys_mkdir`.
- **Manual original 6.20:** [man/man2/mkdir.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/mkdir.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EACCES`, `EBADF`, `EDQUOT`, `EEXIST`, `EFAULT`, `EINVAL`, `ELOOP`, `EMLINK`, `ENAMETOOLONG`, `ENOENT`, `ENOMEM`, `ENOSPC`, `ENOTDIR`, `EOVERFLOW`, `EPERM`, `EROFS`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:1046`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L1046) — `asmlinkage long sys_mkdir(const char __user *pathname, umode_t mode);`.
- **[Manual completo en castellano (borrador automático)](manual-es/mkdir.md)**.

## mkdirat

Crea directorios; mkdirat permite base relativa a un descriptor.

- **Entradas de tabla:** [common 258](../original/arch/x86/entry/syscalls/syscall_64.tbl#L270) → `sys_mkdirat`; [i386 296](../original/arch/x86/entry/syscalls/syscall_32.tbl#L311) → `sys_mkdirat`.
- **Manual original 6.20:** [man/man2/mkdir.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/mkdir.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EACCES`, `EBADF`, `EDQUOT`, `EEXIST`, `EFAULT`, `EINVAL`, `ELOOP`, `EMLINK`, `ENAMETOOLONG`, `ENOENT`, `ENOMEM`, `ENOSPC`, `ENOTDIR`, `EOVERFLOW`, `EPERM`, `EROFS`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:417`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L417) — `asmlinkage long sys_mkdirat(int dfd, const char __user * pathname, umode_t mode);`.
- **[Manual completo en castellano (borrador automático)](manual-es/mkdir.md)**.

## mknod

Crea un nodo de archivo según tipo y modo (incluido dispositivo cuando se autoriza); variante at relativa.

- **Entradas de tabla:** [common 133](../original/arch/x86/entry/syscalls/syscall_64.tbl#L145) → `sys_mknod`; [i386 14](../original/arch/x86/entry/syscalls/syscall_32.tbl#L29) → `sys_mknod`.
- **Manual original 6.20:** [man/man2/mknod.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/mknod.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EACCES`, `EBADF`, `EDQUOT`, `EEXIST`, `EFAULT`, `EINVAL`, `ELOOP`, `ENAMETOOLONG`, `ENOENT`, `ENOMEM`, `ENOSPC`, `ENOTDIR`, `EPERM`, `EROFS`.
- **Capacidades mencionadas en la página (no requisitos exhaustivos):** `CAP_MKNOD`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:1041`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L1041) — `asmlinkage long sys_mknod(const char __user *filename, umode_t mode, unsigned dev);`.
- **[Manual completo en castellano (borrador automático)](manual-es/mknod.md)**.

## mknodat

Crea un nodo de archivo según tipo y modo (incluido dispositivo cuando se autoriza); variante at relativa.

- **Entradas de tabla:** [common 259](../original/arch/x86/entry/syscalls/syscall_64.tbl#L271) → `sys_mknodat`; [i386 297](../original/arch/x86/entry/syscalls/syscall_32.tbl#L312) → `sys_mknodat`.
- **Manual original 6.20:** [man/man2/mknod.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/mknod.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EACCES`, `EBADF`, `EDQUOT`, `EEXIST`, `EFAULT`, `EINVAL`, `ELOOP`, `ENAMETOOLONG`, `ENOENT`, `ENOMEM`, `ENOSPC`, `ENOTDIR`, `EPERM`, `EROFS`.
- **Capacidades mencionadas en la página (no requisitos exhaustivos):** `CAP_MKNOD`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:415`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L415) — `asmlinkage long sys_mknodat(int dfd, const char __user * filename, umode_t mode, unsigned dev);`.
- **[Manual completo en castellano (borrador automático)](manual-es/mknod.md)**.

## mount

Crea, modifica, mueve o enlaza montajes según indicadores, origen, destino y tipo.

- **Entradas de tabla:** [common 165](../original/arch/x86/entry/syscalls/syscall_64.tbl#L177) → `sys_mount`; [i386 21](../original/arch/x86/entry/syscalls/syscall_32.tbl#L36) → `sys_mount`.
- **Manual original 6.20:** [man/man2/mount.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/mount.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EACCES`, `EBUSY`, `EFAULT`, `EINVAL`, `ELOOP`, `EMFILE`, `ENAMETOOLONG`, `ENODEV`, `ENOENT`, `ENOMEM`, `ENOSPC`, `ENOTBLK`, `ENOTDIR`, `ENXIO`, `EPERM`, `EROFS`.
- **Capacidades mencionadas en la página (no requisitos exhaustivos):** `CAP_DAC_OVERRIDE`, `CAP_SYS_ADMIN`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:426`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L426) — `asmlinkage long sys_mount(char __user *dev_name, char __user *dir_name, char __user *type, unsigned long flags, void __user *data);`.
- **[Traducción de la página completa](manual-es/mount.md)**.

## mount_setattr

Modifica atributos de un montaje o árbol de montajes.

- **Entradas de tabla:** [common 442](../original/arch/x86/entry/syscalls/syscall_64.tbl#L369) → `sys_mount_setattr`; [i386 442](../original/arch/x86/entry/syscalls/syscall_32.tbl#L450) → `sys_mount_setattr`.
- **Manual original 6.20:** [man/man2/mount_setattr.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/mount_setattr.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EBADF`, `EBUSY`, `EINVAL`, `ENOENT`, `ENOMEM`, `ENOSPC`, `EPERM`.
- **Capacidades mencionadas en la página (no requisitos exhaustivos):** `CAP_SYS_ADMIN`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:972`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L972) — `asmlinkage long sys_mount_setattr(int dfd, const char __user *path, unsigned int flags, struct mount_attr __user *uattr, size_t usize);`.
- **[Manual completo en castellano (borrador automático)](manual-es/mount_setattr.md)**.

## move_mount

Mueve o adjunta un objeto de montaje.

- **Entradas de tabla:** [common 429](../original/arch/x86/entry/syscalls/syscall_64.tbl#L356) → `sys_move_mount`; [i386 429](../original/arch/x86/entry/syscalls/syscall_32.tbl#L437) → `sys_move_mount`.
- **Manual original 6.20:** [man/man2/move_mount.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/move_mount.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EACCES`, `EBADF`, `EFAULT`, `EINVAL`, `ELOOP`, `ENAMETOOLONG`, `ENOENT`, `ENOMEM`, `ENOTDIR`, `EPERM`.
- **Capacidades mencionadas en la página (no requisitos exhaustivos):** `CAP_SYS_ADMIN`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:969`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L969) — `asmlinkage long sys_move_mount(int from_dfd, const char __user *from_path, int to_dfd, const char __user *to_path, unsigned int ms_flags);`.
- **[Manual completo en castellano (borrador automático)](manual-es/move_mount.md)**.

## name_to_handle_at

Obtiene identificador opaco de archivo y referencia de montaje desde una ruta.

- **Entradas de tabla:** [common 303](../original/arch/x86/entry/syscalls/syscall_64.tbl#L315) → `sys_name_to_handle_at`; [i386 341](../original/arch/x86/entry/syscalls/syscall_32.tbl#L356) → `sys_name_to_handle_at`.
- **Manual original 6.20:** [man/man2/open_by_handle_at.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/open_by_handle_at.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EBADF`, `EFAULT`, `EINVAL`, `ELOOP`, `ENOENT`, `ENOTDIR`, `EOPNOTSUPP`, `EOVERFLOW`, `EPERM`, `ESTALE`.
- **Capacidades mencionadas en la página (no requisitos exhaustivos):** `CAP_DAC_READ_SEARCH`, `CAP_SYS_ADMIN`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:895`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L895) — `asmlinkage long sys_name_to_handle_at(int dfd, const char __user *name, struct file_handle __user *handle, void __user *mnt_id, int flag);`.
- **[Manual completo en castellano (borrador automático)](manual-es/open_by_handle_at.md)**.

## newfstatat

Consulta metadatos relativos a directorio; indicadores controlan enlaces y ruta vacía.

- **Entradas de tabla:** [common 262](../original/arch/x86/entry/syscalls/syscall_64.tbl#L274) → `sys_newfstatat`.
- **Manual original 6.20:** [man/man2/stat.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/stat.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EACCES`, `EBADF`, `EFAULT`, `EINVAL`, `ELOOP`, `ENAMETOOLONG`, `ENOENT`, `ENOMEM`, `ENOTDIR`, `EOVERFLOW`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:526`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L526) — `asmlinkage long sys_newfstatat(int dfd, const char __user *filename, struct stat __user *statbuf, int flag);`.
- **[Manual completo en castellano (borrador automático)](manual-es/stat.md)**.

## oldfstat

Consulta metadatos por descriptor; incluye estructuras ABI históricas.

- **Entradas de tabla:** [i386 28](../original/arch/x86/entry/syscalls/syscall_32.tbl#L43) → `sys_fstat`.
- **Manual original 6.20:** [man/man2/stat.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/stat.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EACCES`, `EBADF`, `EFAULT`, `EINVAL`, `ELOOP`, `ENAMETOOLONG`, `ENOENT`, `ENOMEM`, `ENOTDIR`, `EOVERFLOW`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:1190`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L1190) — `asmlinkage long sys_fstat(unsigned int fd, struct __old_kernel_stat __user *statbuf);`.
- **[Manual completo en castellano (borrador automático)](manual-es/stat.md)**.

## oldlstat

Consulta metadatos del enlace simbólico final sin seguirlo; incluye estructuras ABI históricas.

- **Entradas de tabla:** [i386 84](../original/arch/x86/entry/syscalls/syscall_32.tbl#L99) → `sys_lstat`.
- **Manual original 6.20:** [man/man2/stat.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/stat.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EACCES`, `EBADF`, `EFAULT`, `EINVAL`, `ELOOP`, `ENAMETOOLONG`, `ENOENT`, `ENOMEM`, `ENOTDIR`, `EOVERFLOW`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:1188`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L1188) — `asmlinkage long sys_lstat(const char __user *filename, struct __old_kernel_stat __user *statbuf);`.
- **[Manual completo en castellano (borrador automático)](manual-es/stat.md)**.

## oldstat

Consulta metadatos por ruta siguiendo enlace final; incluye estructuras ABI históricas.

- **Entradas de tabla:** [i386 18](../original/arch/x86/entry/syscalls/syscall_32.tbl#L33) → `sys_stat`.
- **Manual original 6.20:** [man/man2/stat.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/stat.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EACCES`, `EBADF`, `EFAULT`, `EINVAL`, `ELOOP`, `ENAMETOOLONG`, `ENOENT`, `ENOMEM`, `ENOTDIR`, `EOVERFLOW`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:1186`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L1186) — `asmlinkage long sys_stat(const char __user *filename, struct __old_kernel_stat __user *statbuf);`.
- **[Manual completo en castellano (borrador automático)](manual-es/stat.md)**.

## open

Abre y opcionalmente crea archivos: open usa ruta, openat base de directorio, openat2 estructura de opciones y creat es forma histórica de creación/truncado.

- **Entradas de tabla:** [common 2](../original/arch/x86/entry/syscalls/syscall_64.tbl#L14) → `sys_open`; [i386 5](../original/arch/x86/entry/syscalls/syscall_32.tbl#L20) → `sys_open`.
- **Manual original 6.20:** [man/man2/open.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/open.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EACCES`, `EBADF`, `EBUSY`, `EDQUOT`, `EEXIST`, `EFAULT`, `EFBIG`, `EINTR`, `EINVAL`, `EISDIR`, `ELOOP`, `EMFILE`, `ENAMETOOLONG`, `ENFILE`, `ENODEV`, `ENOENT`, `ENOMEM`, `ENOSPC`, `ENOTDIR`, `ENXIO`, `EOPNOTSUPP`, `EOVERFLOW`, `EPERM`, `EROFS`, `ETXTBSY`, `EWOULDBLOCK`.
- **Capacidades mencionadas en la página (no requisitos exhaustivos):** `CAP_DAC_READ_SEARCH`, `CAP_FOWNER`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:1036`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L1036) — `asmlinkage long sys_open(const char __user *filename, int flags, umode_t mode);`.
- **[Manual completo en castellano (borrador automático)](manual-es/open.md)**.

## open_by_handle_at

Abre archivo mediante identificador opaco y descriptor de montaje; sujeto a autorización.

- **Entradas de tabla:** [common 304](../original/arch/x86/entry/syscalls/syscall_64.tbl#L316) → `sys_open_by_handle_at`; [i386 342](../original/arch/x86/entry/syscalls/syscall_32.tbl#L357) → `sys_open_by_handle_at`.
- **Manual original 6.20:** [man/man2/open_by_handle_at.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/open_by_handle_at.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EBADF`, `EFAULT`, `EINVAL`, `ELOOP`, `ENOENT`, `ENOTDIR`, `EOPNOTSUPP`, `EOVERFLOW`, `EPERM`, `ESTALE`.
- **Capacidades mencionadas en la página (no requisitos exhaustivos):** `CAP_DAC_READ_SEARCH`, `CAP_SYS_ADMIN`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:898`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L898) — `asmlinkage long sys_open_by_handle_at(int mountdirfd, struct file_handle __user *handle, int flags);`.
- **[Manual completo en castellano (borrador automático)](manual-es/open_by_handle_at.md)**.

## open_tree

Obtiene descriptor de un árbol de montaje; open_tree_attr incorpora atributos según la nueva interfaz.

- **Entradas de tabla:** [common 428](../original/arch/x86/entry/syscalls/syscall_64.tbl#L355) → `sys_open_tree`; [i386 428](../original/arch/x86/entry/syscalls/syscall_32.tbl#L436) → `sys_open_tree`.
- **Manual original 6.20:** [man/man2/open_tree.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/open_tree.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EACCES`, `EBADF`, `EFAULT`, `EINVAL`, `ELOOP`, `EMFILE`, `ENAMETOOLONG`, `ENFILE`, `ENOENT`, `ENOMEM`, `ENOSPC`, `ENOTDIR`, `EPERM`.
- **Capacidades mencionadas en la página (no requisitos exhaustivos):** `CAP_SYS_ADMIN`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:964`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L964) — `asmlinkage long sys_open_tree(int dfd, const char __user *path, unsigned flags);`.
- **[Manual completo en castellano (borrador automático)](manual-es/open_tree.md)**.

## open_tree_attr

Obtiene descriptor de un árbol de montaje; open_tree_attr incorpora atributos según la nueva interfaz.

- **Entradas de tabla:** [common 467](../original/arch/x86/entry/syscalls/syscall_64.tbl#L394) → `sys_open_tree_attr`; [i386 467](../original/arch/x86/entry/syscalls/syscall_32.tbl#L475) → `sys_open_tree_attr`.
- **Manual original 6.20:** [man/man2/open_tree.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/open_tree.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EACCES`, `EBADF`, `EFAULT`, `EINVAL`, `ELOOP`, `EMFILE`, `ENAMETOOLONG`, `ENFILE`, `ENOENT`, `ENOMEM`, `ENOSPC`, `ENOTDIR`, `EPERM`.
- **Capacidades mencionadas en la página (no requisitos exhaustivos):** `CAP_SYS_ADMIN`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:965`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L965) — `asmlinkage long sys_open_tree_attr(int dfd, const char __user *path, unsigned flags, struct mount_attr __user *uattr, size_t usize);`.
- **Evidencia de la operación nueva/específica:** [`fs/namespace.c:5147`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/fs/namespace.c#L5147).
- **[Manual completo en castellano (borrador automático)](manual-es/open_tree.md)**.

## openat

Abre y opcionalmente crea archivos: open usa ruta, openat base de directorio, openat2 estructura de opciones y creat es forma histórica de creación/truncado.

- **Entradas de tabla:** [common 257](../original/arch/x86/entry/syscalls/syscall_64.tbl#L269) → `sys_openat`; [i386 295](../original/arch/x86/entry/syscalls/syscall_32.tbl#L310) → `sys_openat`.
- **Manual original 6.20:** [man/man2/open.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/open.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EACCES`, `EBADF`, `EBUSY`, `EDQUOT`, `EEXIST`, `EFAULT`, `EFBIG`, `EINTR`, `EINVAL`, `EISDIR`, `ELOOP`, `EMFILE`, `ENAMETOOLONG`, `ENFILE`, `ENODEV`, `ENOENT`, `ENOMEM`, `ENOSPC`, `ENOTDIR`, `ENXIO`, `EOPNOTSUPP`, `EOVERFLOW`, `EPERM`, `EROFS`, `ETXTBSY`, `EWOULDBLOCK`.
- **Capacidades mencionadas en la página (no requisitos exhaustivos):** `CAP_DAC_READ_SEARCH`, `CAP_FOWNER`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:465`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L465) — `asmlinkage long sys_openat(int dfd, const char __user *filename, int flags, umode_t mode);`.
- **[Manual completo en castellano (borrador automático)](manual-es/open.md)**.

## openat2

Abre y opcionalmente crea archivos: open usa ruta, openat base de directorio, openat2 estructura de opciones y creat es forma histórica de creación/truncado.

- **Entradas de tabla:** [common 437](../original/arch/x86/entry/syscalls/syscall_64.tbl#L364) → `sys_openat2`; [i386 437](../original/arch/x86/entry/syscalls/syscall_32.tbl#L445) → `sys_openat2`.
- **Manual original 6.20:** [man/man2/openat2.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/openat2.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EAGAIN`, `EINVAL`, `ELOOP`, `EXDEV`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:467`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L467) — `asmlinkage long sys_openat2(int dfd, const char __user *filename, struct open_how __user *how, size_t size);`.
- **[Manual completo en castellano (borrador automático)](manual-es/openat2.md)**.

## pivot_root

Cambia el montaje raíz del espacio de nombres y reubica la raíz anterior.

- **Entradas de tabla:** [common 155](../original/arch/x86/entry/syscalls/syscall_64.tbl#L167) → `sys_pivot_root`; [i386 217](../original/arch/x86/entry/syscalls/syscall_32.tbl#L232) → `sys_pivot_root`.
- **Manual original 6.20:** [man/man2/pivot_root.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/pivot_root.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EBUSY`, `EINVAL`, `ENOTDIR`, `EPERM`.
- **Capacidades mencionadas en la página (no requisitos exhaustivos):** `CAP_SYS_ADMIN`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:429`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L429) — `asmlinkage long sys_pivot_root(const char __user *new_root, const char __user *put_old);`.
- **[Manual completo en castellano (borrador automático)](manual-es/pivot_root.md)**.

## pread64

Lee o escribe en un desplazamiento explícito sin modificar el desplazamiento del archivo abierto.

- **Entradas de tabla:** [common 17](../original/arch/x86/entry/syscalls/syscall_64.tbl#L29) → `sys_pread64`; [i386 180](../original/arch/x86/entry/syscalls/syscall_32.tbl#L195) → `sys_ia32_pread64`.
- **Manual original 6.20:** [man/man2/pread.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/pread.2?h=man-pages-6.20) — directa/remisión incluida.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:495`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L495) — `asmlinkage long sys_pread64(unsigned int fd, char __user *buf, size_t count, loff_t pos);`.
- **[Manual completo en castellano (borrador automático)](manual-es/pread.md)**.

## preadv

Lee o escribe vectores de búferes en un desplazamiento explícito.

- **Entradas de tabla:** [64 295](../original/arch/x86/entry/syscalls/syscall_64.tbl#L307) → `sys_preadv`; [x32 534](../original/arch/x86/entry/syscalls/syscall_64.tbl#L426) → `compat_sys_preadv64`; [i386 333](../original/arch/x86/entry/syscalls/syscall_32.tbl#L348) → `sys_preadv`.
- **Manual original 6.20:** [man/man2/readv.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/readv.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EINVAL`, `EOPNOTSUPP`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:499`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L499) — `asmlinkage long sys_preadv(unsigned long fd, const struct iovec __user *vec, unsigned long vlen, unsigned long pos_l, unsigned long pos_h);`.
- **Declaración fuente (no API C de usuario):** [`include/linux/compat.h:631`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/compat.h#L631) — `asmlinkage long compat_sys_preadv64(unsigned long fd, const struct iovec __user *vec, unsigned long vlen, loff_t pos);`.
- **[Manual completo en castellano (borrador automático)](manual-es/readv.md)**.

## preadv2

Versiones vectoriales de lectura/escritura posicional con indicadores adicionales.

- **Entradas de tabla:** [64 327](../original/arch/x86/entry/syscalls/syscall_64.tbl#L339) → `sys_preadv2`; [x32 546](../original/arch/x86/entry/syscalls/syscall_64.tbl#L438) → `compat_sys_preadv64v2`; [i386 378](../original/arch/x86/entry/syscalls/syscall_32.tbl#L393) → `sys_preadv2`.
- **Manual original 6.20:** [man/man2/readv.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/readv.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EINVAL`, `EOPNOTSUPP`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:950`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L950) — `asmlinkage long sys_preadv2(unsigned long fd, const struct iovec __user *vec, unsigned long vlen, unsigned long pos_l, unsigned long pos_h, rwf_t flags);`.
- **Declaración fuente (no API C de usuario):** [`include/linux/compat.h:798`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/compat.h#L798) — `asmlinkage long compat_sys_preadv64v2(unsigned long fd, const struct iovec __user *vec, unsigned long vlen, loff_t pos, rwf_t flags);`.
- **[Manual completo en castellano (borrador automático)](manual-es/readv.md)**.

## pwrite64

Lee o escribe en un desplazamiento explícito sin modificar el desplazamiento del archivo abierto.

- **Entradas de tabla:** [common 18](../original/arch/x86/entry/syscalls/syscall_64.tbl#L30) → `sys_pwrite64`; [i386 181](../original/arch/x86/entry/syscalls/syscall_32.tbl#L196) → `sys_ia32_pwrite64`.
- **Manual original 6.20:** [man/man2/pread.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/pread.2?h=man-pages-6.20) — directa/remisión incluida.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:497`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L497) — `asmlinkage long sys_pwrite64(unsigned int fd, const char __user *buf, size_t count, loff_t pos);`.
- **[Manual completo en castellano (borrador automático)](manual-es/pread.md)**.

## pwritev

Lee o escribe vectores de búferes en un desplazamiento explícito.

- **Entradas de tabla:** [64 296](../original/arch/x86/entry/syscalls/syscall_64.tbl#L308) → `sys_pwritev`; [x32 535](../original/arch/x86/entry/syscalls/syscall_64.tbl#L427) → `compat_sys_pwritev64`; [i386 334](../original/arch/x86/entry/syscalls/syscall_32.tbl#L349) → `sys_pwritev`.
- **Manual original 6.20:** [man/man2/readv.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/readv.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EINVAL`, `EOPNOTSUPP`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:501`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L501) — `asmlinkage long sys_pwritev(unsigned long fd, const struct iovec __user *vec, unsigned long vlen, unsigned long pos_l, unsigned long pos_h);`.
- **Declaración fuente (no API C de usuario):** [`include/linux/compat.h:637`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/compat.h#L637) — `asmlinkage long compat_sys_pwritev64(unsigned long fd, const struct iovec __user *vec, unsigned long vlen, loff_t pos);`.
- **[Manual completo en castellano (borrador automático)](manual-es/readv.md)**.

## pwritev2

Versiones vectoriales de lectura/escritura posicional con indicadores adicionales.

- **Entradas de tabla:** [64 328](../original/arch/x86/entry/syscalls/syscall_64.tbl#L340) → `sys_pwritev2`; [x32 547](../original/arch/x86/entry/syscalls/syscall_64.tbl#L439) → `compat_sys_pwritev64v2`; [i386 379](../original/arch/x86/entry/syscalls/syscall_32.tbl#L394) → `sys_pwritev2`.
- **Manual original 6.20:** [man/man2/readv.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/readv.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EINVAL`, `EOPNOTSUPP`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:953`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L953) — `asmlinkage long sys_pwritev2(unsigned long fd, const struct iovec __user *vec, unsigned long vlen, unsigned long pos_l, unsigned long pos_h, rwf_t flags);`.
- **Declaración fuente (no API C de usuario):** [`include/linux/compat.h:804`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/compat.h#L804) — `asmlinkage long compat_sys_pwritev64v2(unsigned long fd, const struct iovec __user *vec, unsigned long vlen, loff_t pos, rwf_t flags);`.
- **[Manual completo en castellano (borrador automático)](manual-es/readv.md)**.

## quotactl

Gestiona cuotas de almacenamiento mediante comando; segunda variante por descriptor.

- **Entradas de tabla:** [common 179](../original/arch/x86/entry/syscalls/syscall_64.tbl#L191) → `sys_quotactl`; [i386 131](../original/arch/x86/entry/syscalls/syscall_32.tbl#L146) → `sys_quotactl`.
- **Manual original 6.20:** [man/man2/quotactl.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/quotactl.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EFAULT`, `EINVAL`, `ENOENT`, `ENOSYS`, `ENOTBLK`, `EPERM`, `ESRCH`.
- **Capacidades mencionadas en la página (no requisitos exhaustivos):** `CAP_SYS_ADMIN`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:474`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L474) — `asmlinkage long sys_quotactl(unsigned int cmd, const char __user *special, qid_t id, void __user *addr);`.
- **[Manual completo en castellano (borrador automático)](manual-es/quotactl.md)**.

## quotactl_fd

Gestiona cuotas de almacenamiento mediante comando; segunda variante por descriptor.

- **Entradas de tabla:** [common 443](../original/arch/x86/entry/syscalls/syscall_64.tbl#L370) → `sys_quotactl_fd`; [i386 443](../original/arch/x86/entry/syscalls/syscall_32.tbl#L451) → `sys_quotactl_fd`.
- **Manual original 6.20:** [man/man2/quotactl.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/quotactl.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EFAULT`, `EINVAL`, `ENOENT`, `ENOSYS`, `ENOTBLK`, `EPERM`, `ESRCH`.
- **Capacidades mencionadas en la página (no requisitos exhaustivos):** `CAP_SYS_ADMIN`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:476`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L476) — `asmlinkage long sys_quotactl_fd(unsigned int fd, unsigned int cmd, qid_t id, void __user *addr);`.
- **[Manual completo en castellano (borrador automático)](manual-es/quotactl.md)**.

## read

Lee bytes desde un descriptor hacia un búfer.

- **Entradas de tabla:** [common 0](../original/arch/x86/entry/syscalls/syscall_64.tbl#L12) → `sys_read`; [i386 3](../original/arch/x86/entry/syscalls/syscall_32.tbl#L18) → `sys_read`.
- **Manual original 6.20:** [man/man2/read.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/read.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EAGAIN`, `EBADF`, `EFAULT`, `EINTR`, `EINVAL`, `EISDIR`, `EWOULDBLOCK`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:486`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L486) — `asmlinkage long sys_read(unsigned int fd, char __user *buf, size_t count);`.
- **[Manual completo en castellano (borrador automático)](manual-es/read.md)**.

## readahead

Solicita lectura anticipada de datos de un archivo hacia la caché de páginas.

- **Entradas de tabla:** [common 187](../original/arch/x86/entry/syscalls/syscall_64.tbl#L199) → `sys_readahead`; [i386 225](../original/arch/x86/entry/syscalls/syscall_32.tbl#L240) → `sys_ia32_readahead`.
- **Manual original 6.20:** [man/man2/readahead.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/readahead.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EBADF`, `EINVAL`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:792`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L792) — `asmlinkage long sys_readahead(int fd, loff_t offset, size_t count);`.
- **[Manual completo en castellano (borrador automático)](manual-es/readahead.md)**.

## readdir

Lee una entrada de directorio mediante la interfaz histórica; no confundir con readdir de libc.

- **Entradas de tabla:** [i386 89](../original/arch/x86/entry/syscalls/syscall_32.tbl#L104) → `sys_old_readdir`.
- **Manual original 6.20:** [man/man2/readdir.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/readdir.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EBADF`, `EFAULT`, `EINVAL`, `ENOENT`, `ENOTDIR`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:1199`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L1199) — `asmlinkage long sys_old_readdir(unsigned int, struct old_linux_dirent __user *, unsigned int);`.
- **[Manual completo en castellano (borrador automático)](manual-es/readdir.md)**.

## readlink

Lee contenido de enlace simbólico sin resolverlo; readlinkat permite base relativa.

- **Entradas de tabla:** [common 89](../original/arch/x86/entry/syscalls/syscall_64.tbl#L101) → `sys_readlink`; [i386 85](../original/arch/x86/entry/syscalls/syscall_32.tbl#L100) → `sys_readlink`.
- **Manual original 6.20:** [man/man2/readlink.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/readlink.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EACCES`, `EBADF`, `EFAULT`, `EINVAL`, `ELOOP`, `ENAMETOOLONG`, `ENOENT`, `ENOMEM`, `ENOTDIR`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:1192`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L1192) — `asmlinkage long sys_readlink(const char __user *path, char __user *buf, int bufsiz);`.
- **[Manual completo en castellano (borrador automático)](manual-es/readlink.md)**.

## readlinkat

Lee contenido de enlace simbólico sin resolverlo; readlinkat permite base relativa.

- **Entradas de tabla:** [common 267](../original/arch/x86/entry/syscalls/syscall_64.tbl#L279) → `sys_readlinkat`; [i386 305](../original/arch/x86/entry/syscalls/syscall_32.tbl#L320) → `sys_readlinkat`.
- **Manual original 6.20:** [man/man2/readlink.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/readlink.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EACCES`, `EBADF`, `EFAULT`, `EINVAL`, `ELOOP`, `ENAMETOOLONG`, `ENOENT`, `ENOMEM`, `ENOTDIR`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:524`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L524) — `asmlinkage long sys_readlinkat(int dfd, const char __user *path, char __user *buf, int bufsiz);`.
- **[Manual completo en castellano (borrador automático)](manual-es/readlink.md)**.

## readv

Lee o escribe usando un vector de búferes, respectivamente.

- **Entradas de tabla:** [64 19](../original/arch/x86/entry/syscalls/syscall_64.tbl#L31) → `sys_readv`; [x32 515](../original/arch/x86/entry/syscalls/syscall_64.tbl#L407) → `sys_readv`; [i386 145](../original/arch/x86/entry/syscalls/syscall_32.tbl#L160) → `sys_readv`.
- **Manual original 6.20:** [man/man2/readv.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/readv.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EINVAL`, `EOPNOTSUPP`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:489`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L489) — `asmlinkage long sys_readv(unsigned long fd, const struct iovec __user *vec, unsigned long vlen);`.
- **[Manual completo en castellano (borrador automático)](manual-es/readv.md)**.

## removexattr

Borra atributo extendido; variantes por ruta, enlace, descriptor o forma relativa.

- **Entradas de tabla:** [common 197](../original/arch/x86/entry/syscalls/syscall_64.tbl#L209) → `sys_removexattr`; [i386 235](../original/arch/x86/entry/syscalls/syscall_32.tbl#L250) → `sys_removexattr`.
- **Manual original 6.20:** [man/man2/removexattr.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/removexattr.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `ENODATA`, `ENOTSUP`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:371`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L371) — `asmlinkage long sys_removexattr(const char __user *path, const char __user *name);`.
- **[Manual completo en castellano (borrador automático)](manual-es/removexattr.md)**.

## removexattrat

Borra atributo extendido; variantes por ruta, enlace, descriptor o forma relativa.

- **Entradas de tabla:** [common 466](../original/arch/x86/entry/syscalls/syscall_64.tbl#L393) → `sys_removexattrat`; [i386 466](../original/arch/x86/entry/syscalls/syscall_32.tbl#L474) → `sys_removexattrat`.
- **Manual:** no se halló página propia o remisión aplicable en man-pages 6.20. Consultar fuente fijada; pendiente descripción íntegra.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:373`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L373) — `asmlinkage long sys_removexattrat(int dfd, const char __user *path, unsigned int at_flags, const char __user *name);`.
- **Evidencia de la operación nueva/específica:** [`fs/xattr.c:1091`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/fs/xattr.c#L1091).

## rename

Cambia nombre o ubicación; variantes at permiten bases relativas y renameat2 indicadores adicionales.

- **Entradas de tabla:** [common 82](../original/arch/x86/entry/syscalls/syscall_64.tbl#L94) → `sys_rename`; [i386 38](../original/arch/x86/entry/syscalls/syscall_32.tbl#L53) → `sys_rename`.
- **Manual original 6.20:** [man/man2/rename.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/rename.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EACCES`, `EBADF`, `EBUSY`, `EDQUOT`, `EEXIST`, `EFAULT`, `EINVAL`, `EISDIR`, `ELOOP`, `EMLINK`, `ENAMETOOLONG`, `ENOENT`, `ENOMEM`, `ENOSPC`, `ENOTDIR`, `ENOTEMPTY`, `EPERM`, `EROFS`, `EXDEV`.
- **Capacidades mencionadas en la página (no requisitos exhaustivos):** `CAP_FOWNER`, `CAP_MKNOD`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:1051`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L1051) — `asmlinkage long sys_rename(const char __user *oldname, const char __user *newname);`.
- **[Manual completo en castellano (borrador automático)](manual-es/rename.md)**.

## renameat

Cambia nombre o ubicación; variantes at permiten bases relativas y renameat2 indicadores adicionales.

- **Entradas de tabla:** [common 264](../original/arch/x86/entry/syscalls/syscall_64.tbl#L276) → `sys_renameat`; [i386 302](../original/arch/x86/entry/syscalls/syscall_32.tbl#L317) → `sys_renameat`.
- **Manual original 6.20:** [man/man2/rename.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/rename.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EACCES`, `EBADF`, `EBUSY`, `EDQUOT`, `EEXIST`, `EFAULT`, `EINVAL`, `EISDIR`, `ELOOP`, `EMLINK`, `ENAMETOOLONG`, `ENOENT`, `ENOMEM`, `ENOSPC`, `ENOTDIR`, `ENOTEMPTY`, `EPERM`, `EROFS`, `EXDEV`.
- **Capacidades mencionadas en la página (no requisitos exhaustivos):** `CAP_FOWNER`, `CAP_MKNOD`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:423`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L423) — `asmlinkage long sys_renameat(int olddfd, const char __user * oldname, int newdfd, const char __user * newname);`.
- **[Manual completo en castellano (borrador automático)](manual-es/rename.md)**.

## renameat2

Cambia nombre o ubicación; variantes at permiten bases relativas y renameat2 indicadores adicionales.

- **Entradas de tabla:** [common 316](../original/arch/x86/entry/syscalls/syscall_64.tbl#L328) → `sys_renameat2`; [i386 353](../original/arch/x86/entry/syscalls/syscall_32.tbl#L368) → `sys_renameat2`.
- **Manual original 6.20:** [man/man2/rename.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/rename.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EACCES`, `EBADF`, `EBUSY`, `EDQUOT`, `EEXIST`, `EFAULT`, `EINVAL`, `EISDIR`, `ELOOP`, `EMLINK`, `ENAMETOOLONG`, `ENOENT`, `ENOMEM`, `ENOSPC`, `ENOTDIR`, `ENOTEMPTY`, `EPERM`, `EROFS`, `EXDEV`.
- **Capacidades mencionadas en la página (no requisitos exhaustivos):** `CAP_FOWNER`, `CAP_MKNOD`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:932`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L932) — `asmlinkage long sys_renameat2(int olddfd, const char __user *oldname, int newdfd, const char __user *newname, unsigned int flags);`.
- **[Manual completo en castellano (borrador automático)](manual-es/rename.md)**.

## rmdir

Elimina un directorio vacío.

- **Entradas de tabla:** [common 84](../original/arch/x86/entry/syscalls/syscall_64.tbl#L96) → `sys_rmdir`; [i386 40](../original/arch/x86/entry/syscalls/syscall_32.tbl#L55) → `sys_rmdir`.
- **Manual original 6.20:** [man/man2/rmdir.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/rmdir.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EACCES`, `EBUSY`, `EEXIST`, `EFAULT`, `EINVAL`, `ELOOP`, `ENAMETOOLONG`, `ENOENT`, `ENOMEM`, `ENOTDIR`, `ENOTEMPTY`, `EPERM`, `EROFS`.
- **Capacidades mencionadas en la página (no requisitos exhaustivos):** `CAP_FOWNER`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:1047`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L1047) — `asmlinkage long sys_rmdir(const char __user *pathname);`.
- **[Manual completo en castellano (borrador automático)](manual-es/rmdir.md)**.

## sendfile

Transfiere datos entre descriptores; variante histórica con desplazamiento de 64 bits.

- **Entradas de tabla:** [common 40](../original/arch/x86/entry/syscalls/syscall_64.tbl#L52) → `sys_sendfile64`; [i386 187](../original/arch/x86/entry/syscalls/syscall_32.tbl#L202) → `sys_sendfile`.
- **Manual original 6.20:** [man/man2/sendfile.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/sendfile.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EAGAIN`, `EBADF`, `EFAULT`, `EINVAL`, `ENOMEM`, `EOVERFLOW`, `ESPIPE`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:503`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L503) — `asmlinkage long sys_sendfile64(int out_fd, int in_fd, loff_t __user *offset, size_t count);`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:1070`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L1070) — `asmlinkage long sys_sendfile(int out_fd, int in_fd, off_t __user *offset, size_t count);`.
- **[Manual completo en castellano (borrador automático)](manual-es/sendfile.md)**.

## sendfile64

Transfiere datos entre descriptores; variante histórica con desplazamiento de 64 bits.

- **Entradas de tabla:** [i386 239](../original/arch/x86/entry/syscalls/syscall_32.tbl#L254) → `sys_sendfile64`.
- **Manual original 6.20:** [man/man2/sendfile.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/sendfile.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EAGAIN`, `EBADF`, `EFAULT`, `EINVAL`, `ENOMEM`, `EOVERFLOW`, `ESPIPE`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:503`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L503) — `asmlinkage long sys_sendfile64(int out_fd, int in_fd, loff_t __user *offset, size_t count);`.
- **[Manual completo en castellano (borrador automático)](manual-es/sendfile.md)**.

## setxattr

Establece atributo extendido; las variantes seleccionan ruta, enlace, descriptor o forma relativa con indicadores.

- **Entradas de tabla:** [common 188](../original/arch/x86/entry/syscalls/syscall_64.tbl#L200) → `sys_setxattr`; [i386 226](../original/arch/x86/entry/syscalls/syscall_32.tbl#L241) → `sys_setxattr`.
- **Manual original 6.20:** [man/man2/setxattr.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/setxattr.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EDQUOT`, `EEXIST`, `ENODATA`, `ENOSPC`, `ENOTSUP`, `EPERM`, `ERANGE`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:345`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L345) — `asmlinkage long sys_setxattr(const char __user *path, const char __user *name, const void __user *value, size_t size, int flags);`.
- **[Manual completo en castellano (borrador automático)](manual-es/setxattr.md)**.

## setxattrat

Establece atributo extendido; las variantes seleccionan ruta, enlace, descriptor o forma relativa con indicadores.

- **Entradas de tabla:** [common 463](../original/arch/x86/entry/syscalls/syscall_64.tbl#L390) → `sys_setxattrat`; [i386 463](../original/arch/x86/entry/syscalls/syscall_32.tbl#L471) → `sys_setxattrat`.
- **Manual:** no se halló página propia o remisión aplicable en man-pages 6.20. Consultar fuente fijada; pendiente descripción íntegra.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:347`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L347) — `asmlinkage long sys_setxattrat(int dfd, const char __user *path, unsigned int at_flags, const char __user *name, const struct xattr_args __user *args, size_t size);`.
- **Evidencia de la operación nueva/específica:** [`fs/xattr.c:719`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/fs/xattr.c#L719).

## splice

Transfiere datos entre descriptores cuando al menos uno es una tubería.

- **Entradas de tabla:** [common 275](../original/arch/x86/entry/syscalls/syscall_64.tbl#L287) → `sys_splice`; [i386 313](../original/arch/x86/entry/syscalls/syscall_32.tbl#L328) → `sys_splice`.
- **Manual original 6.20:** [man/man2/splice.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/splice.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EAGAIN`, `EBADF`, `EINVAL`, `ENOMEM`, `ESPIPE`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:520`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L520) — `asmlinkage long sys_splice(int fd_in, loff_t __user *off_in, int fd_out, loff_t __user *off_out, size_t len, unsigned int flags);`.
- **[Manual completo en castellano (borrador automático)](manual-es/splice.md)**.

## stat

Consulta metadatos por ruta siguiendo enlace final; incluye estructuras ABI históricas.

- **Entradas de tabla:** [common 4](../original/arch/x86/entry/syscalls/syscall_64.tbl#L16) → `sys_newstat`; [i386 106](../original/arch/x86/entry/syscalls/syscall_32.tbl#L121) → `sys_newstat`.
- **Manual original 6.20:** [man/man2/stat.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/stat.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EACCES`, `EBADF`, `EFAULT`, `EINVAL`, `ELOOP`, `ENAMETOOLONG`, `ENOENT`, `ENOMEM`, `ENOTDIR`, `EOVERFLOW`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:1072`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L1072) — `asmlinkage long sys_newstat(const char __user *filename, struct stat __user *statbuf);`.
- **[Manual completo en castellano (borrador automático)](manual-es/stat.md)**.

## stat64

Consulta metadatos por ruta siguiendo enlace final; incluye estructuras ABI históricas.

- **Entradas de tabla:** [i386 195](../original/arch/x86/entry/syscalls/syscall_32.tbl#L210) → `sys_stat64`.
- **Manual original 6.20:** [man/man2/stat.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/stat.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EACCES`, `EBADF`, `EFAULT`, `EINVAL`, `ELOOP`, `ENAMETOOLONG`, `ENOENT`, `ENOMEM`, `ENOTDIR`, `EOVERFLOW`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:1055`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L1055) — `asmlinkage long sys_stat64(const char __user *filename, struct stat64 __user *statbuf);`.
- **[Manual completo en castellano (borrador automático)](manual-es/stat.md)**.

## statfs

Consulta estadísticas del sistema de archivos por ruta; variante ampliada.

- **Entradas de tabla:** [common 137](../original/arch/x86/entry/syscalls/syscall_64.tbl#L149) → `sys_statfs`; [i386 99](../original/arch/x86/entry/syscalls/syscall_32.tbl#L114) → `sys_statfs`.
- **Manual original 6.20:** [man/man2/statfs.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/statfs.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EACCES`, `EBADF`, `EFAULT`, `EINTR`, `ELOOP`, `ENAMETOOLONG`, `ENOENT`, `ENOMEM`, `ENOSYS`, `ENOTDIR`, `EOVERFLOW`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:431`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L431) — `asmlinkage long sys_statfs(const char __user * path, struct statfs __user *buf);`.
- **[Manual completo en castellano (borrador automático)](manual-es/statfs.md)**.

## statfs64

Consulta estadísticas del sistema de archivos por ruta; variante ampliada.

- **Entradas de tabla:** [i386 268](../original/arch/x86/entry/syscalls/syscall_32.tbl#L283) → `sys_statfs64`.
- **Manual original 6.20:** [man/man2/statfs.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/statfs.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EACCES`, `EBADF`, `EFAULT`, `EINTR`, `ELOOP`, `ENAMETOOLONG`, `ENOENT`, `ENOMEM`, `ENOSYS`, `ENOTDIR`, `EOVERFLOW`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:433`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L433) — `asmlinkage long sys_statfs64(const char __user *path, size_t sz, struct statfs64 __user *buf);`.
- **[Manual completo en castellano (borrador automático)](manual-es/statfs.md)**.

## statmount

Consulta atributos de un montaje.

- **Entradas de tabla:** [common 457](../original/arch/x86/entry/syscalls/syscall_64.tbl#L384) → `sys_statmount`; [i386 457](../original/arch/x86/entry/syscalls/syscall_32.tbl#L465) → `sys_statmount`.
- **Manual original 6.20:** [man/man2/statmount.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/statmount.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EBADF`, `EFAULT`, `EINVAL`, `ENOENT`, `ENOMEM`, `EOVERFLOW`, `EPERM`.
- **Capacidades mencionadas en la página (no requisitos exhaustivos):** `CAP_SYS_ADMIN`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:438`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L438) — `asmlinkage long sys_statmount(const struct mnt_id_req __user *req, struct statmount __user *buf, size_t bufsize, unsigned int flags);`.
- **[Manual completo en castellano (borrador automático)](manual-es/statmount.md)**.

## statx

Consulta metadatos ampliados con máscara de campos e indicadores.

- **Entradas de tabla:** [common 332](../original/arch/x86/entry/syscalls/syscall_64.tbl#L344) → `sys_statx`; [i386 383](../original/arch/x86/entry/syscalls/syscall_32.tbl#L398) → `sys_statx`.
- **Manual original 6.20:** [man/man2/statx.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/statx.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EACCES`, `EBADF`, `EFAULT`, `EINVAL`, `ELOOP`, `ENAMETOOLONG`, `ENOENT`, `ENOMEM`, `ENOTDIR`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:960`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L960) — `asmlinkage long sys_statx(int dfd, const char __user *path, unsigned flags, unsigned mask, struct statx __user *buffer);`.
- **[Manual completo en castellano (borrador automático)](manual-es/statx.md)**.

## symlink

Crea un enlace simbólico; symlinkat resuelve el destino de creación relativo a descriptor.

- **Entradas de tabla:** [common 88](../original/arch/x86/entry/syscalls/syscall_64.tbl#L100) → `sys_symlink`; [i386 83](../original/arch/x86/entry/syscalls/syscall_32.tbl#L98) → `sys_symlink`.
- **Manual original 6.20:** [man/man2/symlink.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/symlink.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EACCES`, `EBADF`, `EDQUOT`, `EEXIST`, `EFAULT`, `ELOOP`, `ENAMETOOLONG`, `ENOENT`, `ENOMEM`, `ENOSPC`, `ENOTDIR`, `EPERM`, `EROFS`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:1053`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L1053) — `asmlinkage long sys_symlink(const char __user *old, const char __user *new);`.
- **[Manual completo en castellano (borrador automático)](manual-es/symlink.md)**.

## symlinkat

Crea un enlace simbólico; symlinkat resuelve el destino de creación relativo a descriptor.

- **Entradas de tabla:** [common 266](../original/arch/x86/entry/syscalls/syscall_64.tbl#L278) → `sys_symlinkat`; [i386 304](../original/arch/x86/entry/syscalls/syscall_32.tbl#L319) → `sys_symlinkat`.
- **Manual original 6.20:** [man/man2/symlink.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/symlink.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EACCES`, `EBADF`, `EDQUOT`, `EEXIST`, `EFAULT`, `ELOOP`, `ENAMETOOLONG`, `ENOENT`, `ENOMEM`, `ENOSPC`, `ENOTDIR`, `EPERM`, `EROFS`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:419`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L419) — `asmlinkage long sys_symlinkat(const char __user * oldname, int newdfd, const char __user * newname);`.
- **[Manual completo en castellano (borrador automático)](manual-es/symlink.md)**.

## sync

Solicita persistencia de datos y metadatos pendientes de los sistemas de archivos.

- **Entradas de tabla:** [common 162](../original/arch/x86/entry/syscalls/syscall_64.tbl#L174) → `sys_sync`; [i386 36](../original/arch/x86/entry/syscalls/syscall_32.tbl#L51) → `sys_sync`.
- **Manual original 6.20:** [man/man2/sync.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/sync.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EBADF`, `EDQUOT`, `ENOSPC`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:534`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L534) — `asmlinkage long sys_sync(void);`.
- **[Manual completo en castellano (borrador automático)](manual-es/sync.md)**.

## sync_file_range

Inicia o espera escritura de un rango de archivo según indicadores; no equivale por sí sola a garantizar persistencia.

- **Entradas de tabla:** [common 277](../original/arch/x86/entry/syscalls/syscall_64.tbl#L289) → `sys_sync_file_range`; [i386 314](../original/arch/x86/entry/syscalls/syscall_32.tbl#L329) → `sys_ia32_sync_file_range`.
- **Manual original 6.20:** [man/man2/sync_file_range.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/sync_file_range.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EBADF`, `EINVAL`, `ENOMEM`, `ENOSPC`, `ESPIPE`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:539`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L539) — `asmlinkage long sys_sync_file_range(int fd, loff_t offset, loff_t nbytes, unsigned int flags);`.
- **[Manual completo en castellano (borrador automático)](manual-es/sync_file_range.md)**.

## syncfs

Solicita sincronización del sistema de archivos del descriptor.

- **Entradas de tabla:** [common 306](../original/arch/x86/entry/syscalls/syscall_64.tbl#L318) → `sys_syncfs`; [i386 344](../original/arch/x86/entry/syscalls/syscall_32.tbl#L359) → `sys_syncfs`.
- **Manual original 6.20:** [man/man2/sync.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/sync.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EBADF`, `EDQUOT`, `ENOSPC`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:905`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L905) — `asmlinkage long sys_syncfs(int fd);`.
- **[Manual completo en castellano (borrador automático)](manual-es/sync.md)**.

## sysfs

Interfaz histórica que consulta tipos de sistemas de archivos; no confundir con el montaje sysfs.

- **Entradas de tabla:** [common 139](../original/arch/x86/entry/syscalls/syscall_64.tbl#L151) → `sys_sysfs`; [i386 135](../original/arch/x86/entry/syscalls/syscall_32.tbl#L150) → `sys_sysfs`.
- **Manual original 6.20:** [man/man2/sysfs.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/sysfs.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EFAULT`, `EINVAL`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:1115`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L1115) — `asmlinkage long sys_sysfs(int option, unsigned long arg1, unsigned long arg2);`.
- **[Manual completo en castellano (borrador automático)](manual-es/sysfs.md)**.

## tee

Duplica datos de una tubería en otra sin consumir la fuente.

- **Entradas de tabla:** [common 276](../original/arch/x86/entry/syscalls/syscall_64.tbl#L288) → `sys_tee`; [i386 315](../original/arch/x86/entry/syscalls/syscall_32.tbl#L330) → `sys_tee`.
- **Manual original 6.20:** [man/man2/tee.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/tee.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EAGAIN`, `EINVAL`, `ENOMEM`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:523`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L523) — `asmlinkage long sys_tee(int fdin, int fdout, size_t len, unsigned int flags);`.
- **[Manual completo en castellano (borrador automático)](manual-es/tee.md)**.

## truncate

Cambia tamaño de archivo por ruta; variante histórica de longitud ampliada.

- **Entradas de tabla:** [common 76](../original/arch/x86/entry/syscalls/syscall_64.tbl#L88) → `sys_truncate`; [i386 92](../original/arch/x86/entry/syscalls/syscall_32.tbl#L107) → `sys_truncate`.
- **Manual original 6.20:** [man/man2/truncate.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/truncate.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EACCES`, `EBADF`, `EFAULT`, `EFBIG`, `EINTR`, `EINVAL`, `EISDIR`, `ELOOP`, `ENAMETOOLONG`, `ENOENT`, `ENOSPC`, `ENOTDIR`, `EPERM`, `EROFS`, `ETXTBSY`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:444`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L444) — `asmlinkage long sys_truncate(const char __user *path, long length);`.
- **[Manual completo en castellano (borrador automático)](manual-es/truncate.md)**.

## truncate64

Cambia tamaño de archivo por ruta; variante histórica de longitud ampliada.

- **Entradas de tabla:** [i386 193](../original/arch/x86/entry/syscalls/syscall_32.tbl#L208) → `sys_ia32_truncate64`.
- **Manual original 6.20:** [man/man2/truncate.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/truncate.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EACCES`, `EBADF`, `EFAULT`, `EFBIG`, `EINTR`, `EINVAL`, `EISDIR`, `ELOOP`, `ENAMETOOLONG`, `ENOENT`, `ENOSPC`, `ENOTDIR`, `EPERM`, `EROFS`, `ETXTBSY`.
- **Declaración:** sin coincidencia directa en las tres cabeceras cotejadas; consultar destino de tabla y fuente aplicable.
- **[Manual completo en castellano (borrador automático)](manual-es/truncate.md)**.

## umask

Configura máscara que limita permisos de creación; devuelve su valor anterior.

- **Entradas de tabla:** [common 95](../original/arch/x86/entry/syscalls/syscall_64.tbl#L107) → `sys_umask`; [i386 60](../original/arch/x86/entry/syscalls/syscall_32.tbl#L75) → `sys_umask`.
- **Manual original 6.20:** [man/man2/umask.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/umask.2?h=man-pages-6.20) — directa/remisión incluida.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:718`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L718) — `asmlinkage long sys_umask(int mask);`.
- **[Manual completo en castellano (borrador automático)](manual-es/umask.md)**.

## umount

Desmonta un sistema de archivos; umount2 acepta indicadores.

- **Entradas de tabla:** [i386 22](../original/arch/x86/entry/syscalls/syscall_32.tbl#L37) → `sys_oldumount`.
- **Manual original 6.20:** [man/man2/umount.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/umount.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EAGAIN`, `EBUSY`, `EFAULT`, `EINVAL`, `ENAMETOOLONG`, `ENOENT`, `ENOMEM`, `EPERM`.
- **Capacidades mencionadas en la página (no requisitos exhaustivos):** `CAP_SYS_ADMIN`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:1113`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L1113) — `asmlinkage long sys_oldumount(char __user *name);`.
- **[Manual completo en castellano (borrador automático)](manual-es/umount.md)**.

## umount2

Desmonta un sistema de archivos; umount2 acepta indicadores.

- **Entradas de tabla:** [common 166](../original/arch/x86/entry/syscalls/syscall_64.tbl#L178) → `sys_umount`; [i386 52](../original/arch/x86/entry/syscalls/syscall_32.tbl#L67) → `sys_umount`.
- **Manual original 6.20:** [man/man2/umount.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/umount.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EAGAIN`, `EBUSY`, `EFAULT`, `EINVAL`, `ENAMETOOLONG`, `ENOENT`, `ENOMEM`, `EPERM`.
- **Capacidades mencionadas en la página (no requisitos exhaustivos):** `CAP_SYS_ADMIN`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:425`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L425) — `asmlinkage long sys_umount(char __user *name, int flags);`.
- **[Manual completo en castellano (borrador automático)](manual-es/umount.md)**.

## unlink

Elimina nombre de archivo; unlinkat admite base relativa y eliminación de directorio con indicador.

- **Entradas de tabla:** [common 87](../original/arch/x86/entry/syscalls/syscall_64.tbl#L99) → `sys_unlink`; [i386 10](../original/arch/x86/entry/syscalls/syscall_32.tbl#L25) → `sys_unlink`.
- **Manual original 6.20:** [man/man2/unlink.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/unlink.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EACCES`, `EBADF`, `EBUSY`, `EFAULT`, `EINVAL`, `EISDIR`, `ELOOP`, `ENAMETOOLONG`, `ENOENT`, `ENOMEM`, `ENOTDIR`, `EPERM`, `EROFS`.
- **Capacidades mencionadas en la página (no requisitos exhaustivos):** `CAP_FOWNER`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:1040`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L1040) — `asmlinkage long sys_unlink(const char __user *pathname);`.
- **[Manual completo en castellano (borrador automático)](manual-es/unlink.md)**.

## unlinkat

Elimina nombre de archivo; unlinkat admite base relativa y eliminación de directorio con indicador.

- **Entradas de tabla:** [common 263](../original/arch/x86/entry/syscalls/syscall_64.tbl#L275) → `sys_unlinkat`; [i386 301](../original/arch/x86/entry/syscalls/syscall_32.tbl#L316) → `sys_unlinkat`.
- **Manual original 6.20:** [man/man2/unlink.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/unlink.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EACCES`, `EBADF`, `EBUSY`, `EFAULT`, `EINVAL`, `EISDIR`, `ELOOP`, `ENAMETOOLONG`, `ENOENT`, `ENOMEM`, `ENOTDIR`, `EPERM`, `EROFS`.
- **Capacidades mencionadas en la página (no requisitos exhaustivos):** `CAP_FOWNER`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:418`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L418) — `asmlinkage long sys_unlinkat(int dfd, const char __user * pathname, int flag);`.
- **[Manual completo en castellano (borrador automático)](manual-es/unlink.md)**.

## ustat

Interfaz histórica de estadísticas de sistema de archivos por dispositivo.

- **Entradas de tabla:** [common 136](../original/arch/x86/entry/syscalls/syscall_64.tbl#L148) → `sys_ustat`; [i386 62](../original/arch/x86/entry/syscalls/syscall_32.tbl#L77) → `sys_ustat`.
- **Manual original 6.20:** [man/man2/ustat.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/ustat.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EFAULT`, `EINVAL`, `ENOSYS`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:1109`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L1109) — `asmlinkage long sys_ustat(unsigned dev, struct ustat __user *ubuf);`.
- **[Manual completo en castellano (borrador automático)](manual-es/ustat.md)**.

## utime

Modifica marcas de acceso y modificación mediante formatos temporales históricos.

- **Entradas de tabla:** [common 132](../original/arch/x86/entry/syscalls/syscall_64.tbl#L144) → `sys_utime`; [i386 30](../original/arch/x86/entry/syscalls/syscall_32.tbl#L45) → `sys_utime32`.
- **Manual original 6.20:** [man/man2/utime.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/utime.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EACCES`, `EFAULT`, `ENOENT`, `EPERM`, `EROFS`.
- **Capacidades mencionadas en la página (no requisitos exhaustivos):** `CAP_DAC_OVERRIDE`, `CAP_FOWNER`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:1085`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L1085) — `asmlinkage long sys_utime(char __user *filename, struct utimbuf __user *times);`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:1095`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L1095) — `asmlinkage long sys_utime32(const char __user *filename, struct old_utimbuf32 __user *t);`.
- **[Manual completo en castellano (borrador automático)](manual-es/utime.md)**.

## utimensat

Modifica marcas temporales con precisión de nanosegundos por ruta relativa; variante temporal de 64 bits.

- **Entradas de tabla:** [common 280](../original/arch/x86/entry/syscalls/syscall_64.tbl#L292) → `sys_utimensat`; [i386 320](../original/arch/x86/entry/syscalls/syscall_32.tbl#L335) → `sys_utimensat_time32`.
- **Manual original 6.20:** [man/man2/utimensat.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/utimensat.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EACCES`, `EBADF`, `EFAULT`, `EINVAL`, `ELOOP`, `ENAMETOOLONG`, `ENOENT`, `ENOTDIR`, `EPERM`, `EROFS`, `ESRCH`.
- **Capacidades mencionadas en la página (no requisitos exhaustivos):** `CAP_DAC_OVERRIDE`, `CAP_FOWNER`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:551`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L551) — `asmlinkage long sys_utimensat(int dfd, const char __user *filename, struct __kernel_timespec __user *utimes, int flags);`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:554`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L554) — `asmlinkage long sys_utimensat_time32(unsigned int dfd, const char __user *filename, struct old_timespec32 __user *t, int flags);`.
- **[Manual completo en castellano (borrador automático)](manual-es/utimensat.md)**.

## utimensat_time64

Modifica marcas temporales con precisión de nanosegundos por ruta relativa; variante temporal de 64 bits.

- **Entradas de tabla:** [i386 412](../original/arch/x86/entry/syscalls/syscall_32.tbl#L421) → `sys_utimensat`.
- **Manual original 6.20:** [man/man2/utimensat.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/utimensat.2?h=man-pages-6.20) — referencia de familia (no página nominal).
- **Códigos citados en ERRORS (familia):** `EACCES`, `EBADF`, `EFAULT`, `EINVAL`, `ELOOP`, `ENAMETOOLONG`, `ENOENT`, `ENOTDIR`, `EPERM`, `EROFS`, `ESRCH`.
- **Capacidades mencionadas en la página (no requisitos exhaustivos):** `CAP_DAC_OVERRIDE`, `CAP_FOWNER`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:551`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L551) — `asmlinkage long sys_utimensat(int dfd, const char __user *filename, struct __kernel_timespec __user *utimes, int flags);`.
- **[Manual completo en castellano (borrador automático)](manual-es/utimensat.md)**.

## utimes

Modifica marcas de acceso y modificación mediante formatos temporales históricos.

- **Entradas de tabla:** [common 235](../original/arch/x86/entry/syscalls/syscall_64.tbl#L247) → `sys_utimes`; [i386 271](../original/arch/x86/entry/syscalls/syscall_32.tbl#L286) → `sys_utimes_time32`.
- **Manual original 6.20:** [man/man2/utime.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/utime.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EACCES`, `EFAULT`, `ENOENT`, `EPERM`, `EROFS`.
- **Capacidades mencionadas en la página (no requisitos exhaustivos):** `CAP_DAC_OVERRIDE`, `CAP_FOWNER`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:1087`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L1087) — `asmlinkage long sys_utimes(char __user *filename, struct __kernel_old_timeval __user *utimes);`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:1097`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L1097) — `asmlinkage long sys_utimes_time32(const char __user *filename, struct old_timeval32 __user *t);`.
- **[Manual completo en castellano (borrador automático)](manual-es/utime.md)**.

## vmsplice

Transfiere datos entre un vector de memoria de usuario y una tubería.

- **Entradas de tabla:** [64 278](../original/arch/x86/entry/syscalls/syscall_64.tbl#L290) → `sys_vmsplice`; [x32 532](../original/arch/x86/entry/syscalls/syscall_64.tbl#L424) → `sys_vmsplice`; [i386 316](../original/arch/x86/entry/syscalls/syscall_32.tbl#L331) → `sys_vmsplice`.
- **Manual original 6.20:** [man/man2/vmsplice.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/vmsplice.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EAGAIN`, `EBADF`, `EINVAL`, `ENOMEM`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:518`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L518) — `asmlinkage long sys_vmsplice(int fd, const struct iovec __user *iov, unsigned long nr_segs, unsigned int flags);`.
- **[Manual completo en castellano (borrador automático)](manual-es/vmsplice.md)**.

## write

Escribe bytes desde un búfer hacia un descriptor.

- **Entradas de tabla:** [common 1](../original/arch/x86/entry/syscalls/syscall_64.tbl#L13) → `sys_write`; [i386 4](../original/arch/x86/entry/syscalls/syscall_32.tbl#L19) → `sys_write`.
- **Manual original 6.20:** [man/man2/write.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/write.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EAGAIN`, `EBADF`, `EDESTADDRREQ`, `EDQUOT`, `EFAULT`, `EFBIG`, `EINTR`, `EINVAL`, `ENOSPC`, `EPERM`, `EPIPE`, `EWOULDBLOCK`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:487`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L487) — `asmlinkage long sys_write(unsigned int fd, const char __user *buf, size_t count);`.
- **[Manual completo en castellano (borrador automático)](manual-es/write.md)**.

## writev

Lee o escribe usando un vector de búferes, respectivamente.

- **Entradas de tabla:** [64 20](../original/arch/x86/entry/syscalls/syscall_64.tbl#L32) → `sys_writev`; [x32 516](../original/arch/x86/entry/syscalls/syscall_64.tbl#L408) → `sys_writev`; [i386 146](../original/arch/x86/entry/syscalls/syscall_32.tbl#L161) → `sys_writev`.
- **Manual original 6.20:** [man/man2/readv.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/readv.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EINVAL`, `EOPNOTSUPP`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:492`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L492) — `asmlinkage long sys_writev(unsigned long fd, const struct iovec __user *vec, unsigned long vlen);`.
- **[Manual completo en castellano (borrador automático)](manual-es/readv.md)**.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../README.md)

<!-- magnux:navigation:end -->

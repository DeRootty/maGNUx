# Redes y sockets
> [Volver a la guía de syscalls](README.md) · [Interfaz externa](../README.md) · [Manifiesto de fuentes](fuentes-man-pages.md)

**17-12-2026. Repertorio funcional en castellano asistido por IA.** Guía rápida de lectura para auditoría; las páginas completas se enlazan desde cada entrada con manual asociado. Números y destinos: tablas x86 del árbol Linux v6.18.66. Las declaraciones enlazadas proceden de cabeceras internas de la fuente y sirven solo para reconocer argumentos y tipos del punto de entrada; no son prototipos públicos en C ni instrucciones de ensamblador. Las variantes de una familia conservan cada nombre; las descripciones compartidas distinguen las variantes cuando corresponde.

Las menciones a errno y CAP_* se extraen del texto original de la página asociada (puede abarcar varias variantes, describir libc o citar capacidades por otros motivos); no prueban cada error, requisito o retorno en esta ABI o configuración. No se indican valores de retorno sin verificar. Sin destino explícito o sys_ni_syscall = entrada histórica/no operativa según la tabla, no funcionalidad acreditada. No se presupone autorización de xuped.

## accept

Acepta conexión de socket en escucha y crea descriptor; accept4 admite indicadores.

- **Entradas de tabla:** [common 43](../original/arch/x86/entry/syscalls/syscall_64.tbl#L55) → `sys_accept`.
- **Manual original 6.20:** [man/man2/accept.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/accept.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EAGAIN`, `EBADF`, `ECONNABORTED`, `EFAULT`, `EINTR`, `EINVAL`, `EMFILE`, `ENFILE`, `ENOBUFS`, `ENOMEM`, `ENOSR`, `ENOTSOCK`, `EOPNOTSUPP`, `EPERM`, `EPROTO`, `EPROTONOSUPPORT`, `ERESTARTSYS`, `ESOCKTNOSUPPORT`, `ETIMEDOUT`, `EWOULDBLOCK`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:777`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L777) — `asmlinkage long sys_accept(int, struct sockaddr __user *, int __user *);`.
- **[Manual completo en castellano (borrador automático)](manual-es/accept.md)**.

## accept4

Acepta conexión de socket en escucha y crea descriptor; accept4 admite indicadores.

- **Entradas de tabla:** [common 288](../original/arch/x86/entry/syscalls/syscall_64.tbl#L300) → `sys_accept4`; [i386 364](../original/arch/x86/entry/syscalls/syscall_32.tbl#L379) → `sys_accept4`.
- **Manual original 6.20:** [man/man2/accept.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/accept.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EAGAIN`, `EBADF`, `ECONNABORTED`, `EFAULT`, `EINTR`, `EINVAL`, `EMFILE`, `ENFILE`, `ENOBUFS`, `ENOMEM`, `ENOSR`, `ENOTSOCK`, `EOPNOTSUPP`, `EPERM`, `EPROTO`, `EPROTONOSUPPORT`, `ERESTARTSYS`, `ESOCKTNOSUPPORT`, `ETIMEDOUT`, `EWOULDBLOCK`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:873`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L873) — `asmlinkage long sys_accept4(int, struct sockaddr __user *, int __user *, int);`.
- **[Manual completo en castellano (borrador automático)](manual-es/accept.md)**.

## bind

Asocia un socket a una dirección local.

- **Entradas de tabla:** [common 49](../original/arch/x86/entry/syscalls/syscall_64.tbl#L61) → `sys_bind`; [i386 361](../original/arch/x86/entry/syscalls/syscall_32.tbl#L376) → `sys_bind`.
- **Manual original 6.20:** [man/man2/bind.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/bind.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EACCES`, `EADDRINUSE`, `EADDRNOTAVAIL`, `EBADF`, `EFAULT`, `EINVAL`, `ELOOP`, `ENAMETOOLONG`, `ENOENT`, `ENOMEM`, `ENOTDIR`, `ENOTSOCK`, `EROFS`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:775`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L775) — `asmlinkage long sys_bind(int, struct sockaddr __user *, int);`.
- **[Manual completo en castellano (borrador automático)](manual-es/bind.md)**.

## connect

Inicia conexión o establece destino según tipo de socket.

- **Entradas de tabla:** [common 42](../original/arch/x86/entry/syscalls/syscall_64.tbl#L54) → `sys_connect`; [i386 362](../original/arch/x86/entry/syscalls/syscall_32.tbl#L377) → `sys_connect`.
- **Manual original 6.20:** [man/man2/connect.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/connect.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EACCES`, `EADDRINUSE`, `EADDRNOTAVAIL`, `EAFNOSUPPORT`, `EAGAIN`, `EALREADY`, `EBADF`, `ECONNREFUSED`, `EFAULT`, `EINPROGRESS`, `EINTR`, `EISCONN`, `ENETUNREACH`, `ENOTSOCK`, `EPERM`, `EPROTOTYPE`, `ETIMEDOUT`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:778`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L778) — `asmlinkage long sys_connect(int, struct sockaddr __user *, int);`.
- **[Manual completo en castellano (borrador automático)](manual-es/connect.md)**.

## getpeername

Consulta dirección del extremo remoto conectado.

- **Entradas de tabla:** [common 52](../original/arch/x86/entry/syscalls/syscall_64.tbl#L64) → `sys_getpeername`; [i386 368](../original/arch/x86/entry/syscalls/syscall_32.tbl#L383) → `sys_getpeername`.
- **Manual original 6.20:** [man/man2/getpeername.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/getpeername.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EBADF`, `EFAULT`, `EINVAL`, `ENOBUFS`, `ENOTCONN`, `ENOTSOCK`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:780`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L780) — `asmlinkage long sys_getpeername(int, struct sockaddr __user *, int __user *);`.
- **[Manual completo en castellano (borrador automático)](manual-es/getpeername.md)**.

## getsockname

Consulta dirección local del socket.

- **Entradas de tabla:** [common 51](../original/arch/x86/entry/syscalls/syscall_64.tbl#L63) → `sys_getsockname`; [i386 367](../original/arch/x86/entry/syscalls/syscall_32.tbl#L382) → `sys_getsockname`.
- **Manual original 6.20:** [man/man2/getsockname.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/getsockname.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EBADF`, `EFAULT`, `EINVAL`, `ENOBUFS`, `ENOTSOCK`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:779`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L779) — `asmlinkage long sys_getsockname(int, struct sockaddr __user *, int __user *);`.
- **[Manual completo en castellano (borrador automático)](manual-es/getsockname.md)**.

## getsockopt

Consulta o establece opciones de socket por nivel y código.

- **Entradas de tabla:** [64 55](../original/arch/x86/entry/syscalls/syscall_64.tbl#L67) → `sys_getsockopt`; [x32 542](../original/arch/x86/entry/syscalls/syscall_64.tbl#L434) → `sys_getsockopt`; [i386 365](../original/arch/x86/entry/syscalls/syscall_32.tbl#L380) → `sys_getsockopt`.
- **Manual original 6.20:** [man/man2/getsockopt.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/getsockopt.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EBADF`, `EFAULT`, `EINVAL`, `ENOPROTOOPT`, `ENOTSOCK`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:787`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L787) — `asmlinkage long sys_getsockopt(int fd, int level, int optname, char __user *optval, int __user *optlen);`.
- **[Manual completo en castellano (borrador automático)](manual-es/getsockopt.md)**.

## listen

Pone socket orientado a conexión en estado de escucha.

- **Entradas de tabla:** [common 50](../original/arch/x86/entry/syscalls/syscall_64.tbl#L62) → `sys_listen`; [i386 363](../original/arch/x86/entry/syscalls/syscall_32.tbl#L378) → `sys_listen`.
- **Manual original 6.20:** [man/man2/listen.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/listen.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EADDRINUSE`, `EBADF`, `ENOTSOCK`, `EOPNOTSUPP`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:776`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L776) — `asmlinkage long sys_listen(int, int);`.
- **[Manual completo en castellano (borrador automático)](manual-es/listen.md)**.

## recvfrom

Recibe datos y opcionalmente dirección del remitente.

- **Entradas de tabla:** [64 45](../original/arch/x86/entry/syscalls/syscall_64.tbl#L57) → `sys_recvfrom`; [x32 517](../original/arch/x86/entry/syscalls/syscall_64.tbl#L409) → `compat_sys_recvfrom`; [i386 371](../original/arch/x86/entry/syscalls/syscall_32.tbl#L386) → `sys_recvfrom`.
- **Manual original 6.20:** [man/man2/recv.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/recv.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EAGAIN`, `EBADF`, `ECONNREFUSED`, `EFAULT`, `EINTR`, `EINVAL`, `ENOMEM`, `ENOTCONN`, `ENOTSOCK`, `EWOULDBLOCK`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:783`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L783) — `asmlinkage long sys_recvfrom(int, void __user *, size_t, unsigned, struct sockaddr __user *, int __user *);`.
- **Declaración fuente (no API C de usuario):** [`include/linux/compat.h:755`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/compat.h#L755) — `asmlinkage long compat_sys_recvfrom(int fd, void __user *buf, compat_size_t len, unsigned flags, struct sockaddr __user *addr, int __user *addrlen);`.
- **[Manual completo en castellano (borrador automático)](manual-es/recv.md)**.

## recvmmsg

Envía o recibe múltiples mensajes por llamada; variante de recepción con tiempo ampliado.

- **Entradas de tabla:** [64 299](../original/arch/x86/entry/syscalls/syscall_64.tbl#L311) → `sys_recvmmsg`; [x32 537](../original/arch/x86/entry/syscalls/syscall_64.tbl#L429) → `compat_sys_recvmmsg_time64`; [i386 337](../original/arch/x86/entry/syscalls/syscall_32.tbl#L352) → `sys_recvmmsg_time32`.
- **Manual original 6.20:** [man/man2/recvmmsg.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/recvmmsg.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EINVAL`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:874`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L874) — `asmlinkage long sys_recvmmsg(int fd, struct mmsghdr __user *msg, unsigned int vlen, unsigned flags, struct __kernel_timespec __user *timeout);`.
- **Declaración fuente (no API C de usuario):** [`include/linux/compat.h:772`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/compat.h#L772) — `asmlinkage long compat_sys_recvmmsg_time64(int fd, struct compat_mmsghdr __user *mmsg, unsigned vlen, unsigned int flags, struct __kernel_timespec __user *timeout);`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:877`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L877) — `asmlinkage long sys_recvmmsg_time32(int fd, struct mmsghdr __user *msg, unsigned int vlen, unsigned flags, struct old_timespec32 __user *timeout);`.
- **[Manual completo en castellano (borrador automático)](manual-es/recvmmsg.md)**.

## recvmmsg_time64

Envía o recibe múltiples mensajes por llamada; variante de recepción con tiempo ampliado.

- **Entradas de tabla:** [i386 417](../original/arch/x86/entry/syscalls/syscall_32.tbl#L425) → `sys_recvmmsg`.
- **Manual original 6.20:** [man/man2/recvmmsg.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/recvmmsg.2?h=man-pages-6.20) — referencia de familia (no página nominal).
- **Códigos citados en ERRORS (familia):** `EINVAL`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:874`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L874) — `asmlinkage long sys_recvmmsg(int fd, struct mmsghdr __user *msg, unsigned int vlen, unsigned flags, struct __kernel_timespec __user *timeout);`.
- **[Manual completo en castellano (borrador automático)](manual-es/recvmmsg.md)**.

## recvmsg

Envía o recibe mensajes de socket con vector y datos auxiliares.

- **Entradas de tabla:** [64 47](../original/arch/x86/entry/syscalls/syscall_64.tbl#L59) → `sys_recvmsg`; [x32 519](../original/arch/x86/entry/syscalls/syscall_64.tbl#L411) → `compat_sys_recvmsg`; [i386 372](../original/arch/x86/entry/syscalls/syscall_32.tbl#L387) → `sys_recvmsg`.
- **Manual original 6.20:** [man/man2/recv.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/recv.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EAGAIN`, `EBADF`, `ECONNREFUSED`, `EFAULT`, `EINTR`, `EINVAL`, `ENOMEM`, `ENOTCONN`, `ENOTSOCK`, `EWOULDBLOCK`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:791`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L791) — `asmlinkage long sys_recvmsg(int fd, struct user_msghdr __user *msg, unsigned flags);`.
- **Declaración fuente (no API C de usuario):** [`include/linux/compat.h:760`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/compat.h#L760) — `asmlinkage long compat_sys_recvmsg(int fd, struct compat_msghdr __user *msg, unsigned int flags);`.
- **[Manual completo en castellano (borrador automático)](manual-es/recv.md)**.

## sendmmsg

Envía o recibe múltiples mensajes por llamada; variante de recepción con tiempo ampliado.

- **Entradas de tabla:** [64 307](../original/arch/x86/entry/syscalls/syscall_64.tbl#L319) → `sys_sendmmsg`; [x32 538](../original/arch/x86/entry/syscalls/syscall_64.tbl#L430) → `compat_sys_sendmmsg`; [i386 345](../original/arch/x86/entry/syscalls/syscall_32.tbl#L360) → `sys_sendmmsg`.
- **Manual original 6.20:** [man/man2/sendmmsg.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/sendmmsg.2?h=man-pages-6.20) — directa/remisión incluida.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:908`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L908) — `asmlinkage long sys_sendmmsg(int fd, struct mmsghdr __user *msg, unsigned int vlen, unsigned flags);`.
- **Declaración fuente (no API C de usuario):** [`include/linux/compat.h:786`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/compat.h#L786) — `asmlinkage long compat_sys_sendmmsg(int fd, struct compat_mmsghdr __user *mmsg, unsigned vlen, unsigned int flags);`.
- **[Manual completo en castellano (borrador automático)](manual-es/sendmmsg.md)**.

## sendmsg

Envía o recibe mensajes de socket con vector y datos auxiliares.

- **Entradas de tabla:** [64 46](../original/arch/x86/entry/syscalls/syscall_64.tbl#L58) → `sys_sendmsg`; [x32 518](../original/arch/x86/entry/syscalls/syscall_64.tbl#L410) → `compat_sys_sendmsg`; [i386 370](../original/arch/x86/entry/syscalls/syscall_32.tbl#L385) → `sys_sendmsg`.
- **Manual original 6.20:** [man/man2/send.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/send.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EACCES`, `EAGAIN`, `EALREADY`, `EBADF`, `ECONNRESET`, `EDESTADDRREQ`, `EFAULT`, `EINTR`, `EINVAL`, `EISCONN`, `EMSGSIZE`, `ENOBUFS`, `ENOMEM`, `ENOTCONN`, `ENOTSOCK`, `EOPNOTSUPP`, `EPIPE`, `EWOULDBLOCK`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:790`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L790) — `asmlinkage long sys_sendmsg(int fd, struct user_msghdr __user *msg, unsigned flags);`.
- **Declaración fuente (no API C de usuario):** [`include/linux/compat.h:758`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/compat.h#L758) — `asmlinkage long compat_sys_sendmsg(int fd, struct compat_msghdr __user *msg, unsigned flags);`.
- **[Manual completo en castellano (borrador automático)](manual-es/send.md)**.

## sendto

Envía datos indicando opcionalmente dirección de destino.

- **Entradas de tabla:** [common 44](../original/arch/x86/entry/syscalls/syscall_64.tbl#L56) → `sys_sendto`; [i386 369](../original/arch/x86/entry/syscalls/syscall_32.tbl#L384) → `sys_sendto`.
- **Manual original 6.20:** [man/man2/send.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/send.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EACCES`, `EAGAIN`, `EALREADY`, `EBADF`, `ECONNRESET`, `EDESTADDRREQ`, `EFAULT`, `EINTR`, `EINVAL`, `EISCONN`, `EMSGSIZE`, `ENOBUFS`, `ENOMEM`, `ENOTCONN`, `ENOTSOCK`, `EOPNOTSUPP`, `EPIPE`, `EWOULDBLOCK`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:781`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L781) — `asmlinkage long sys_sendto(int, void __user *, size_t, unsigned, struct sockaddr __user *, int);`.
- **[Manual completo en castellano (borrador automático)](manual-es/send.md)**.

## setsockopt

Consulta o establece opciones de socket por nivel y código.

- **Entradas de tabla:** [64 54](../original/arch/x86/entry/syscalls/syscall_64.tbl#L66) → `sys_setsockopt`; [x32 541](../original/arch/x86/entry/syscalls/syscall_64.tbl#L433) → `sys_setsockopt`; [i386 366](../original/arch/x86/entry/syscalls/syscall_32.tbl#L381) → `sys_setsockopt`.
- **Manual original 6.20:** [man/man2/getsockopt.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/getsockopt.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EBADF`, `EFAULT`, `EINVAL`, `ENOPROTOOPT`, `ENOTSOCK`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:785`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L785) — `asmlinkage long sys_setsockopt(int fd, int level, int optname, char __user *optval, int optlen);`.
- **[Manual completo en castellano (borrador automático)](manual-es/getsockopt.md)**.

## shutdown

Deshabilita recepciones, envíos o ambos en la comunicación del socket.

- **Entradas de tabla:** [common 48](../original/arch/x86/entry/syscalls/syscall_64.tbl#L60) → `sys_shutdown`; [i386 373](../original/arch/x86/entry/syscalls/syscall_32.tbl#L388) → `sys_shutdown`.
- **Manual original 6.20:** [man/man2/shutdown.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/shutdown.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EBADF`, `EINVAL`, `ENOTCONN`, `ENOTSOCK`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:789`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L789) — `asmlinkage long sys_shutdown(int, int);`.
- **[Manual completo en castellano (borrador automático)](manual-es/shutdown.md)**.

## socket

Crea un extremo de comunicación según dominio, tipo y protocolo.

- **Entradas de tabla:** [common 41](../original/arch/x86/entry/syscalls/syscall_64.tbl#L53) → `sys_socket`; [i386 359](../original/arch/x86/entry/syscalls/syscall_32.tbl#L374) → `sys_socket`.
- **Manual original 6.20:** [man/man2/socket.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/socket.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EACCES`, `EAFNOSUPPORT`, `EINVAL`, `EMFILE`, `ENFILE`, `ENOBUFS`, `ENOMEM`, `EPROTONOSUPPORT`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:773`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L773) — `asmlinkage long sys_socket(int, int, int);`.
- **[Manual completo en castellano (borrador automático)](manual-es/socket.md)**.

## socketcall

Multiplexa operaciones de socket por selector en ABI histórica.

- **Entradas de tabla:** [i386 102](../original/arch/x86/entry/syscalls/syscall_32.tbl#L117) → `sys_socketcall`.
- **Manual original 6.20:** [man/man2/socketcall.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/socketcall.2?h=man-pages-6.20) — directa/remisión incluida.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:1183`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L1183) — `asmlinkage long sys_socketcall(int call, unsigned long __user *args);`.
- **[Manual completo en castellano (borrador automático)](manual-es/socketcall.md)**.

## socketpair

Crea un par conectado de sockets.

- **Entradas de tabla:** [common 53](../original/arch/x86/entry/syscalls/syscall_64.tbl#L65) → `sys_socketpair`; [i386 360](../original/arch/x86/entry/syscalls/syscall_32.tbl#L375) → `sys_socketpair`.
- **Manual original 6.20:** [man/man2/socketpair.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/socketpair.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EAFNOSUPPORT`, `EFAULT`, `EMFILE`, `ENFILE`, `EOPNOTSUPP`, `EPROTONOSUPPORT`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:774`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L774) — `asmlinkage long sys_socketpair(int, int, int, int __user *);`.
- **[Manual completo en castellano (borrador automático)](manual-es/socketpair.md)**.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../README.md)

<!-- magnux:navigation:end -->

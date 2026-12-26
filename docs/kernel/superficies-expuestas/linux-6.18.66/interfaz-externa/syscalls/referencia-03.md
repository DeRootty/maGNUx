# Señales y temporización
> [Volver a la guía de syscalls](README.md) · [Interfaz externa](../README.md) · [Manifiesto de fuentes](fuentes-man-pages.md)

**17-12-2026. Repertorio funcional en castellano asistido por IA.** Guía rápida de lectura para auditoría; las páginas completas se enlazan desde cada entrada con manual asociado. Números y destinos: tablas x86 del árbol Linux v6.18.66. Las declaraciones enlazadas proceden de cabeceras internas de la fuente y sirven solo para reconocer argumentos y tipos del punto de entrada; no son prototipos públicos en C ni instrucciones de ensamblador. Las variantes de una familia conservan cada nombre; las descripciones compartidas distinguen las variantes cuando corresponde.

Las menciones a errno y CAP_* se extraen del texto original de la página asociada (puede abarcar varias variantes, describir libc o citar capacidades por otros motivos); no prueban cada error, requisito o retorno en esta ABI o configuración. No se indican valores de retorno sin verificar. Sin destino explícito o sys_ni_syscall = entrada histórica/no operativa según la tabla, no funcionalidad acreditada. No se presupone autorización de xuped.

## adjtimex

Consulta o ajusta parámetros del reloj; clock_adjtime selecciona reloj y la variante 64 amplía tiempos.

- **Entradas de tabla:** [common 159](../original/arch/x86/entry/syscalls/syscall_64.tbl#L171) → `sys_adjtimex`; [i386 124](../original/arch/x86/entry/syscalls/syscall_32.tbl#L139) → `sys_adjtimex_time32`.
- **Manual original 6.20:** [man/man2/adjtimex.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/adjtimex.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EFAULT`, `EINVAL`, `ENODEV`, `EOPNOTSUPP`, `EPERM`.
- **Capacidades mencionadas en la página (no requisitos exhaustivos):** `CAP_SYS_TIME`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:726`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L726) — `asmlinkage long sys_adjtimex(struct __kernel_timex __user *txc_p);`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:727`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L727) — `asmlinkage long sys_adjtimex_time32(struct old_timex32 __user *txc_p);`.
- **[Manual completo en castellano (borrador automático)](manual-es/adjtimex.md)**.

## alarm

Programa una señal SIGALRM tras un intervalo y cancela la anterior.

- **Entradas de tabla:** [common 37](../original/arch/x86/entry/syscalls/syscall_64.tbl#L49) → `sys_alarm`; [i386 27](../original/arch/x86/entry/syscalls/syscall_32.tbl#L42) → `sys_alarm`.
- **Manual original 6.20:** [man/man2/alarm.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/alarm.2?h=man-pages-6.20) — directa/remisión incluida.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:1079`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L1079) — `asmlinkage long sys_alarm(unsigned int seconds);`.
- **[Manual completo en castellano (borrador automático)](manual-es/alarm.md)**.

## clock_adjtime

Consulta o ajusta parámetros del reloj; clock_adjtime selecciona reloj y la variante 64 amplía tiempos.

- **Entradas de tabla:** [common 305](../original/arch/x86/entry/syscalls/syscall_64.tbl#L317) → `sys_clock_adjtime`; [i386 343](../original/arch/x86/entry/syscalls/syscall_32.tbl#L358) → `sys_clock_adjtime32`.
- **Manual original 6.20:** [man/man2/adjtimex.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/adjtimex.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EFAULT`, `EINVAL`, `ENODEV`, `EOPNOTSUPP`, `EPERM`.
- **Capacidades mencionadas en la página (no requisitos exhaustivos):** `CAP_SYS_TIME`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:901`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L901) — `asmlinkage long sys_clock_adjtime(clockid_t which_clock, struct __kernel_timex __user *tx);`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:903`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L903) — `asmlinkage long sys_clock_adjtime32(clockid_t which_clock, struct old_timex32 __user *tx);`.
- **[Manual completo en castellano (borrador automático)](manual-es/adjtimex.md)**.

## clock_adjtime64

Consulta o ajusta parámetros del reloj; clock_adjtime selecciona reloj y la variante 64 amplía tiempos.

- **Entradas de tabla:** [i386 405](../original/arch/x86/entry/syscalls/syscall_32.tbl#L414) → `sys_clock_adjtime`.
- **Manual original 6.20:** [man/man2/adjtimex.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/adjtimex.2?h=man-pages-6.20) — referencia de familia (no página nominal).
- **Códigos citados en ERRORS (familia):** `EFAULT`, `EINVAL`, `ENODEV`, `EOPNOTSUPP`, `EPERM`.
- **Capacidades mencionadas en la página (no requisitos exhaustivos):** `CAP_SYS_TIME`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:901`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L901) — `asmlinkage long sys_clock_adjtime(clockid_t which_clock, struct __kernel_timex __user *tx);`.
- **[Manual completo en castellano (borrador automático)](manual-es/adjtimex.md)**.

## clock_getres

Consulta resolución del reloj elegido; variante temporal de 64 bits.

- **Entradas de tabla:** [common 229](../original/arch/x86/entry/syscalls/syscall_64.tbl#L241) → `sys_clock_getres`; [i386 266](../original/arch/x86/entry/syscalls/syscall_32.tbl#L281) → `sys_clock_getres_time32`.
- **Manual original 6.20:** [man/man2/clock_getres.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/clock_getres.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EACCES`, `EFAULT`, `EINVAL`, `ENODEV`, `ENOTSUP`, `EOVERFLOW`, `EPERM`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:624`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L624) — `asmlinkage long sys_clock_getres(clockid_t which_clock, struct __kernel_timespec __user *tp);`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:638`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L638) — `asmlinkage long sys_clock_getres_time32(clockid_t which_clock, struct old_timespec32 __user *tp);`.
- **[Manual completo en castellano (borrador automático)](manual-es/clock_getres.md)**.

## clock_getres_time64

Consulta resolución del reloj elegido; variante temporal de 64 bits.

- **Entradas de tabla:** [i386 406](../original/arch/x86/entry/syscalls/syscall_32.tbl#L415) → `sys_clock_getres`.
- **Manual original 6.20:** [man/man2/clock_getres.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/clock_getres.2?h=man-pages-6.20) — referencia de familia (no página nominal).
- **Códigos citados en ERRORS (familia):** `EACCES`, `EFAULT`, `EINVAL`, `ENODEV`, `ENOTSUP`, `EOVERFLOW`, `EPERM`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:624`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L624) — `asmlinkage long sys_clock_getres(clockid_t which_clock, struct __kernel_timespec __user *tp);`.
- **[Manual completo en castellano (borrador automático)](manual-es/clock_getres.md)**.

## clock_gettime

Consulta hora de un reloj; variante temporal de 64 bits.

- **Entradas de tabla:** [common 228](../original/arch/x86/entry/syscalls/syscall_64.tbl#L240) → `sys_clock_gettime`; [i386 265](../original/arch/x86/entry/syscalls/syscall_32.tbl#L280) → `sys_clock_gettime32`.
- **Manual original 6.20:** [man/man2/clock_getres.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/clock_getres.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EACCES`, `EFAULT`, `EINVAL`, `ENODEV`, `ENOTSUP`, `EOVERFLOW`, `EPERM`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:622`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L622) — `asmlinkage long sys_clock_gettime(clockid_t which_clock, struct __kernel_timespec __user *tp);`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:636`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L636) — `asmlinkage long sys_clock_gettime32(clockid_t which_clock, struct old_timespec32 __user *tp);`.
- **[Manual completo en castellano (borrador automático)](manual-es/clock_getres.md)**.

## clock_gettime64

Consulta hora de un reloj; variante temporal de 64 bits.

- **Entradas de tabla:** [i386 403](../original/arch/x86/entry/syscalls/syscall_32.tbl#L412) → `sys_clock_gettime`.
- **Manual original 6.20:** [man/man2/clock_getres.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/clock_getres.2?h=man-pages-6.20) — referencia de familia (no página nominal).
- **Códigos citados en ERRORS (familia):** `EACCES`, `EFAULT`, `EINVAL`, `ENODEV`, `ENOTSUP`, `EOVERFLOW`, `EPERM`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:622`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L622) — `asmlinkage long sys_clock_gettime(clockid_t which_clock, struct __kernel_timespec __user *tp);`.
- **[Manual completo en castellano (borrador automático)](manual-es/clock_getres.md)**.

## clock_nanosleep

Suspende usando reloj e intervalo absoluto o relativo; variante temporal de 64 bits.

- **Entradas de tabla:** [common 230](../original/arch/x86/entry/syscalls/syscall_64.tbl#L242) → `sys_clock_nanosleep`; [i386 267](../original/arch/x86/entry/syscalls/syscall_32.tbl#L282) → `sys_clock_nanosleep_time32`.
- **Manual original 6.20:** [man/man2/clock_nanosleep.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/clock_nanosleep.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EFAULT`, `EINTR`, `EINVAL`, `ENOTSUP`.
- **Capacidades mencionadas en la página (no requisitos exhaustivos):** `CAP_WAKE_ALARM`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:626`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L626) — `asmlinkage long sys_clock_nanosleep(clockid_t which_clock, int flags, const struct __kernel_timespec __user *rqtp, struct __kernel_timespec __user *rmtp);`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:640`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L640) — `asmlinkage long sys_clock_nanosleep_time32(clockid_t which_clock, int flags, struct old_timespec32 __user *rqtp, struct old_timespec32 __user *rmtp);`.
- **[Manual completo en castellano (borrador automático)](manual-es/clock_nanosleep.md)**.

## clock_nanosleep_time64

Suspende usando reloj e intervalo absoluto o relativo; variante temporal de 64 bits.

- **Entradas de tabla:** [i386 407](../original/arch/x86/entry/syscalls/syscall_32.tbl#L416) → `sys_clock_nanosleep`.
- **Manual original 6.20:** [man/man2/clock_nanosleep.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/clock_nanosleep.2?h=man-pages-6.20) — referencia de familia (no página nominal).
- **Códigos citados en ERRORS (familia):** `EFAULT`, `EINTR`, `EINVAL`, `ENOTSUP`.
- **Capacidades mencionadas en la página (no requisitos exhaustivos):** `CAP_WAKE_ALARM`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:626`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L626) — `asmlinkage long sys_clock_nanosleep(clockid_t which_clock, int flags, const struct __kernel_timespec __user *rqtp, struct __kernel_timespec __user *rmtp);`.
- **[Manual completo en castellano (borrador automático)](manual-es/clock_nanosleep.md)**.

## clock_settime

Ajusta un reloj configurable según autorización; variante temporal de 64 bits.

- **Entradas de tabla:** [common 227](../original/arch/x86/entry/syscalls/syscall_64.tbl#L239) → `sys_clock_settime`; [i386 264](../original/arch/x86/entry/syscalls/syscall_32.tbl#L279) → `sys_clock_settime32`.
- **Manual original 6.20:** [man/man2/clock_getres.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/clock_getres.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EACCES`, `EFAULT`, `EINVAL`, `ENODEV`, `ENOTSUP`, `EOVERFLOW`, `EPERM`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:620`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L620) — `asmlinkage long sys_clock_settime(clockid_t which_clock, const struct __kernel_timespec __user *tp);`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:634`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L634) — `asmlinkage long sys_clock_settime32(clockid_t which_clock, struct old_timespec32 __user *tp);`.
- **[Manual completo en castellano (borrador automático)](manual-es/clock_getres.md)**.

## clock_settime64

Ajusta un reloj configurable según autorización; variante temporal de 64 bits.

- **Entradas de tabla:** [i386 404](../original/arch/x86/entry/syscalls/syscall_32.tbl#L413) → `sys_clock_settime`.
- **Manual original 6.20:** [man/man2/clock_getres.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/clock_getres.2?h=man-pages-6.20) — referencia de familia (no página nominal).
- **Códigos citados en ERRORS (familia):** `EACCES`, `EFAULT`, `EINVAL`, `ENODEV`, `ENOTSUP`, `EOVERFLOW`, `EPERM`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:620`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L620) — `asmlinkage long sys_clock_settime(clockid_t which_clock, const struct __kernel_timespec __user *tp);`.
- **[Manual completo en castellano (borrador automático)](manual-es/clock_getres.md)**.

## getitimer

Consulta o configura temporizadores de intervalo, respectivamente.

- **Entradas de tabla:** [common 36](../original/arch/x86/entry/syscalls/syscall_64.tbl#L48) → `sys_getitimer`; [i386 105](../original/arch/x86/entry/syscalls/syscall_32.tbl#L120) → `sys_getitimer`.
- **Manual original 6.20:** [man/man2/getitimer.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/getitimer.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EFAULT`, `EINVAL`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:599`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L599) — `asmlinkage long sys_getitimer(int which, struct __kernel_old_itimerval __user *value);`.
- **[Manual completo en castellano (borrador automático)](manual-es/getitimer.md)**.

## gettimeofday

Consulta tiempo de pared y, en la ABI histórica, información de zona horaria.

- **Entradas de tabla:** [common 96](../original/arch/x86/entry/syscalls/syscall_64.tbl#L108) → `sys_gettimeofday`; [i386 78](../original/arch/x86/entry/syscalls/syscall_32.tbl#L93) → `sys_gettimeofday`.
- **Manual original 6.20:** [man/man2/gettimeofday.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/gettimeofday.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EFAULT`, `EINVAL`, `EPERM`.
- **Capacidades mencionadas en la página (no requisitos exhaustivos):** `CAP_SYS_TIME`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:722`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L722) — `asmlinkage long sys_gettimeofday(struct __kernel_old_timeval __user *tv, struct timezone __user *tz);`.
- **[Manual completo en castellano (borrador automático)](manual-es/gettimeofday.md)**.

## kill

Solicita enviar una señal a un proceso o grupo; la señal cero comprueba existencia y autorización.

- **Entradas de tabla:** [common 62](../original/arch/x86/entry/syscalls/syscall_64.tbl#L74) → `sys_kill`; [i386 37](../original/arch/x86/entry/syscalls/syscall_32.tbl#L52) → `sys_kill`.
- **Manual original 6.20:** [man/man2/kill.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/kill.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EINVAL`, `EPERM`, `ESRCH`.
- **Capacidades mencionadas en la página (no requisitos exhaustivos):** `CAP_KILL`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:665`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L665) — `asmlinkage long sys_kill(pid_t pid, int sig);`.
- **[Traducción de la página completa](manual-es/kill.md)**.

## nanosleep

Suspende durante un intervalo con resolución de nanosegundos.

- **Entradas de tabla:** [common 35](../original/arch/x86/entry/syscalls/syscall_64.tbl#L47) → `sys_nanosleep`; [i386 162](../original/arch/x86/entry/syscalls/syscall_32.tbl#L177) → `sys_nanosleep_time32`.
- **Manual original 6.20:** [man/man2/nanosleep.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/nanosleep.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EFAULT`, `EINTR`, `EINVAL`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:595`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L595) — `asmlinkage long sys_nanosleep(struct __kernel_timespec __user *rqtp, struct __kernel_timespec __user *rmtp);`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:597`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L597) — `asmlinkage long sys_nanosleep_time32(struct old_timespec32 __user *rqtp, struct old_timespec32 __user *rmtp);`.
- **[Manual completo en castellano (borrador automático)](manual-es/nanosleep.md)**.

## pause

Suspende hasta una señal que provoque la ejecución de un manejador o terminación.

- **Entradas de tabla:** [common 34](../original/arch/x86/entry/syscalls/syscall_64.tbl#L46) → `sys_pause`; [i386 29](../original/arch/x86/entry/syscalls/syscall_32.tbl#L44) → `sys_pause`.
- **Manual original 6.20:** [man/man2/pause.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/pause.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EINTR`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:1081`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L1081) — `asmlinkage long sys_pause(void);`.
- **[Manual completo en castellano (borrador automático)](manual-es/pause.md)**.

## pidfd_send_signal

Envía señal a la tarea referenciada por descriptor PID según sus condiciones.

- **Entradas de tabla:** [common 424](../original/arch/x86/entry/syscalls/syscall_64.tbl#L351) → `sys_pidfd_send_signal`; [i386 424](../original/arch/x86/entry/syscalls/syscall_32.tbl#L432) → `sys_pidfd_send_signal`.
- **Manual original 6.20:** [man/man2/pidfd_send_signal.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/pidfd_send_signal.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EBADF`, `EINVAL`, `EPERM`, `ESRCH`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:980`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L980) — `asmlinkage long sys_pidfd_send_signal(int pidfd, int sig, siginfo_t __user *info, unsigned int flags);`.
- **[Manual completo en castellano (borrador automático)](manual-es/pidfd_send_signal.md)**.

## rt_sigaction

Consulta o instala disposición de señal; rt_sigaction admite el conjunto ampliado.

- **Entradas de tabla:** [64 13](../original/arch/x86/entry/syscalls/syscall_64.tbl#L25) → `sys_rt_sigaction`; [x32 512](../original/arch/x86/entry/syscalls/syscall_64.tbl#L404) → `compat_sys_rt_sigaction`; [i386 174](../original/arch/x86/entry/syscalls/syscall_32.tbl#L189) → `sys_rt_sigaction`.
- **Manual original 6.20:** [man/man2/sigaction.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/sigaction.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EFAULT`, `EINVAL`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:672`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L672) — `asmlinkage long sys_rt_sigaction(int, const struct sigaction __user *, struct sigaction __user *, size_t);`.
- **Declaración fuente (no API C de usuario):** [`include/linux/compat.h:709`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/compat.h#L709) — `asmlinkage long compat_sys_rt_sigaction(int, const struct compat_sigaction __user *, struct compat_sigaction __user *, compat_size_t);`.
- **[Manual completo en castellano (borrador automático)](manual-es/sigaction.md)**.

## rt_sigpending

Consulta señales pendientes; variante rt de conjunto ampliado.

- **Entradas de tabla:** [64 127](../original/arch/x86/entry/syscalls/syscall_64.tbl#L139) → `sys_rt_sigpending`; [x32 522](../original/arch/x86/entry/syscalls/syscall_64.tbl#L414) → `compat_sys_rt_sigpending`; [i386 176](../original/arch/x86/entry/syscalls/syscall_32.tbl#L191) → `sys_rt_sigpending`.
- **Manual original 6.20:** [man/man2/sigpending.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/sigpending.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EFAULT`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:679`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L679) — `asmlinkage long sys_rt_sigpending(sigset_t __user *set, size_t sigsetsize);`.
- **Declaración fuente (no API C de usuario):** [`include/linux/compat.h:717`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/compat.h#L717) — `asmlinkage long compat_sys_rt_sigpending(compat_sigset_t __user *uset, compat_size_t sigsetsize);`.
- **[Manual completo en castellano (borrador automático)](manual-es/sigpending.md)**.

## rt_sigprocmask

Consulta o modifica máscara de señales bloqueadas; variante rt de conjunto ampliado.

- **Entradas de tabla:** [common 14](../original/arch/x86/entry/syscalls/syscall_64.tbl#L26) → `sys_rt_sigprocmask`; [i386 175](../original/arch/x86/entry/syscalls/syscall_32.tbl#L190) → `sys_rt_sigprocmask`.
- **Manual original 6.20:** [man/man2/sigprocmask.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/sigprocmask.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EFAULT`, `EINVAL`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:677`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L677) — `asmlinkage long sys_rt_sigprocmask(int how, sigset_t __user *set, sigset_t __user *oset, size_t sigsetsize);`.
- **[Manual completo en castellano (borrador automático)](manual-es/sigprocmask.md)**.

## rt_sigqueueinfo

Encola una señal con información; la segunda variante identifica grupo de hilos y TID.

- **Entradas de tabla:** [64 129](../original/arch/x86/entry/syscalls/syscall_64.tbl#L141) → `sys_rt_sigqueueinfo`; [x32 524](../original/arch/x86/entry/syscalls/syscall_64.tbl#L416) → `compat_sys_rt_sigqueueinfo`; [i386 178](../original/arch/x86/entry/syscalls/syscall_32.tbl#L193) → `sys_rt_sigqueueinfo`.
- **Manual original 6.20:** [man/man2/rt_sigqueueinfo.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/rt_sigqueueinfo.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EAGAIN`, `EINVAL`, `EPERM`, `ESRCH`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:688`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L688) — `asmlinkage long sys_rt_sigqueueinfo(pid_t pid, int sig, siginfo_t __user *uinfo);`.
- **Declaración fuente (no API C de usuario):** [`include/linux/compat.h:725`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/compat.h#L725) — `asmlinkage long compat_sys_rt_sigqueueinfo(compat_pid_t pid, int sig, struct compat_siginfo __user *uinfo);`.
- **[Manual completo en castellano (borrador automático)](manual-es/rt_sigqueueinfo.md)**.

## rt_sigreturn

Restaura contexto al regresar de un manejador de señales; variante rt ampliada.

- **Entradas de tabla:** [64 15](../original/arch/x86/entry/syscalls/syscall_64.tbl#L27) → `sys_rt_sigreturn`; [x32 513](../original/arch/x86/entry/syscalls/syscall_64.tbl#L405) → `compat_sys_x32_rt_sigreturn`; [i386 173](../original/arch/x86/entry/syscalls/syscall_32.tbl#L188) → `sys_rt_sigreturn`.
- **Manual original 6.20:** [man/man2/sigreturn.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/sigreturn.2?h=man-pages-6.20) — directa/remisión incluida.
- **Declaración:** sin coincidencia directa en las tres cabeceras cotejadas; consultar destino de tabla y fuente aplicable.
- **[Manual completo en castellano (borrador automático)](manual-es/sigreturn.md)**.

## rt_sigsuspend

Suspende temporalmente con una máscara de señales; variante rt ampliada.

- **Entradas de tabla:** [common 130](../original/arch/x86/entry/syscalls/syscall_64.tbl#L142) → `sys_rt_sigsuspend`; [i386 179](../original/arch/x86/entry/syscalls/syscall_32.tbl#L194) → `sys_rt_sigsuspend`.
- **Manual original 6.20:** [man/man2/sigsuspend.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/sigsuspend.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EFAULT`, `EINTR`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:670`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L670) — `asmlinkage long sys_rt_sigsuspend(sigset_t __user *unewset, size_t sigsetsize);`.
- **[Manual completo en castellano (borrador automático)](manual-es/sigsuspend.md)**.

## rt_sigtimedwait

Espera síncronamente señales seleccionadas con un plazo opcional; variante temporal de 64 bits.

- **Entradas de tabla:** [64 128](../original/arch/x86/entry/syscalls/syscall_64.tbl#L140) → `sys_rt_sigtimedwait`; [x32 523](../original/arch/x86/entry/syscalls/syscall_64.tbl#L415) → `compat_sys_rt_sigtimedwait_time64`; [i386 177](../original/arch/x86/entry/syscalls/syscall_32.tbl#L192) → `sys_rt_sigtimedwait_time32`.
- **Manual original 6.20:** [man/man2/sigwaitinfo.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/sigwaitinfo.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EAGAIN`, `EINTR`, `EINVAL`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:680`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L680) — `asmlinkage long sys_rt_sigtimedwait(const sigset_t __user *uthese, siginfo_t __user *uinfo, const struct __kernel_timespec __user *uts, size_t sigsetsize);`.
- **Declaración fuente (no API C de usuario):** [`include/linux/compat.h:722`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/compat.h#L722) — `asmlinkage long compat_sys_rt_sigtimedwait_time64(compat_sigset_t __user *uthese, struct compat_siginfo __user *uinfo, struct __kernel_timespec __user *uts, compat_size_t sigsetsize);`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:684`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L684) — `asmlinkage long sys_rt_sigtimedwait_time32(const sigset_t __user *uthese, siginfo_t __user *uinfo, const struct old_timespec32 __user *uts, size_t sigsetsize);`.
- **[Manual completo en castellano (borrador automático)](manual-es/sigwaitinfo.md)**.

## rt_sigtimedwait_time64

Espera síncronamente señales seleccionadas con un plazo opcional; variante temporal de 64 bits.

- **Entradas de tabla:** [i386 421](../original/arch/x86/entry/syscalls/syscall_32.tbl#L429) → `sys_rt_sigtimedwait`.
- **Manual original 6.20:** [man/man2/sigwaitinfo.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/sigwaitinfo.2?h=man-pages-6.20) — referencia de familia (no página nominal).
- **Códigos citados en ERRORS (familia):** `EAGAIN`, `EINTR`, `EINVAL`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:680`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L680) — `asmlinkage long sys_rt_sigtimedwait(const sigset_t __user *uthese, siginfo_t __user *uinfo, const struct __kernel_timespec __user *uts, size_t sigsetsize);`.
- **[Manual completo en castellano (borrador automático)](manual-es/sigwaitinfo.md)**.

## rt_tgsigqueueinfo

Encola una señal con información; la segunda variante identifica grupo de hilos y TID.

- **Entradas de tabla:** [64 297](../original/arch/x86/entry/syscalls/syscall_64.tbl#L309) → `sys_rt_tgsigqueueinfo`; [x32 536](../original/arch/x86/entry/syscalls/syscall_64.tbl#L428) → `compat_sys_rt_tgsigqueueinfo`; [i386 335](../original/arch/x86/entry/syscalls/syscall_32.tbl#L350) → `sys_rt_tgsigqueueinfo`.
- **Manual original 6.20:** [man/man2/rt_sigqueueinfo.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/rt_sigqueueinfo.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EAGAIN`, `EINVAL`, `EPERM`, `ESRCH`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:868`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L868) — `asmlinkage long sys_rt_tgsigqueueinfo(pid_t tgid, pid_t pid, int sig, siginfo_t __user *uinfo);`.
- **Declaración fuente (no API C de usuario):** [`include/linux/compat.h:769`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/compat.h#L769) — `asmlinkage long compat_sys_rt_tgsigqueueinfo(compat_pid_t tgid, compat_pid_t pid, int sig, struct compat_siginfo __user *uinfo);`.
- **[Manual completo en castellano (borrador automático)](manual-es/rt_sigqueueinfo.md)**.

## setitimer

Consulta o configura temporizadores de intervalo, respectivamente.

- **Entradas de tabla:** [common 38](../original/arch/x86/entry/syscalls/syscall_64.tbl#L50) → `sys_setitimer`; [i386 104](../original/arch/x86/entry/syscalls/syscall_32.tbl#L119) → `sys_setitimer`.
- **Manual original 6.20:** [man/man2/getitimer.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/getitimer.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EFAULT`, `EINVAL`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:600`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L600) — `asmlinkage long sys_setitimer(int which, struct __kernel_old_itimerval __user *value, struct __kernel_old_itimerval __user *ovalue);`.
- **[Manual completo en castellano (borrador automático)](manual-es/getitimer.md)**.

## settimeofday

Ajusta el reloj de pared; stime es una interfaz histórica de segundos.

- **Entradas de tabla:** [common 164](../original/arch/x86/entry/syscalls/syscall_64.tbl#L176) → `sys_settimeofday`; [i386 79](../original/arch/x86/entry/syscalls/syscall_32.tbl#L94) → `sys_settimeofday`.
- **Manual original 6.20:** [man/man2/gettimeofday.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/gettimeofday.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EFAULT`, `EINVAL`, `EPERM`.
- **Capacidades mencionadas en la página (no requisitos exhaustivos):** `CAP_SYS_TIME`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:724`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L724) — `asmlinkage long sys_settimeofday(struct __kernel_old_timeval __user *tv, struct timezone __user *tz);`.
- **[Manual completo en castellano (borrador automático)](manual-es/gettimeofday.md)**.

## sgetmask

Consulta o establece la máscara histórica de señales; interfaz obsoleta.

- **Entradas de tabla:** [i386 68](../original/arch/x86/entry/syscalls/syscall_32.tbl#L83) → `sys_sgetmask`.
- **Manual original 6.20:** [man/man2/sgetmask.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/sgetmask.2?h=man-pages-6.20) — directa/remisión incluida.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:1139`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L1139) — `asmlinkage long sys_sgetmask(void);`.
- **[Manual completo en castellano (borrador automático)](manual-es/sgetmask.md)**.

## sigaction

Consulta o instala disposición de señal; rt_sigaction admite el conjunto ampliado.

- **Entradas de tabla:** [i386 67](../original/arch/x86/entry/syscalls/syscall_32.tbl#L82) → `sys_sigaction`.
- **Manual original 6.20:** [man/man2/sigaction.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/sigaction.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EFAULT`, `EINVAL`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:1136`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L1136) — `asmlinkage long sys_sigaction(int, const struct old_sigaction __user *, struct old_sigaction __user *);`.
- **[Manual completo en castellano (borrador automático)](manual-es/sigaction.md)**.

## sigaltstack

Consulta o configura la pila alternativa de señales.

- **Entradas de tabla:** [64 131](../original/arch/x86/entry/syscalls/syscall_64.tbl#L143) → `sys_sigaltstack`; [x32 525](../original/arch/x86/entry/syscalls/syscall_64.tbl#L417) → `compat_sys_sigaltstack`; [i386 186](../original/arch/x86/entry/syscalls/syscall_32.tbl#L201) → `sys_sigaltstack`.
- **Manual original 6.20:** [man/man2/sigaltstack.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/sigaltstack.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EFAULT`, `EINVAL`, `ENOMEM`, `EPERM`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:668`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L668) — `asmlinkage long sys_sigaltstack(const struct sigaltstack __user *uss, struct sigaltstack __user *uoss);`.
- **Declaración fuente (no API C de usuario):** [`include/linux/compat.h:704`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/compat.h#L704) — `asmlinkage long compat_sys_sigaltstack(const compat_stack_t __user *uss_ptr, compat_stack_t __user *uoss_ptr);`.
- **[Manual completo en castellano (borrador automático)](manual-es/sigaltstack.md)**.

## signal

Instala una disposición para una señal mediante la interfaz histórica.

- **Entradas de tabla:** [i386 48](../original/arch/x86/entry/syscalls/syscall_32.tbl#L63) → `sys_signal`.
- **Manual original 6.20:** [man/man2/signal.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/signal.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EINVAL`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:1141`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L1141) — `asmlinkage long sys_signal(int sig, __sighandler_t handler);`.
- **[Manual completo en castellano (borrador automático)](manual-es/signal.md)**.

## signalfd

Crea o modifica un descriptor para recibir señales seleccionadas; signalfd4 admite indicadores adicionales.

- **Entradas de tabla:** [common 282](../original/arch/x86/entry/syscalls/syscall_64.tbl#L294) → `sys_signalfd`; [i386 321](../original/arch/x86/entry/syscalls/syscall_32.tbl#L336) → `sys_signalfd`.
- **Manual original 6.20:** [man/man2/signalfd.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/signalfd.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EBADF`, `EINVAL`, `EMFILE`, `ENFILE`, `ENODEV`, `ENOMEM`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:1067`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L1067) — `asmlinkage long sys_signalfd(int ufd, sigset_t __user *user_mask, size_t sizemask);`.
- **[Manual completo en castellano (borrador automático)](manual-es/signalfd.md)**.

## signalfd4

Crea o modifica un descriptor para recibir señales seleccionadas; signalfd4 admite indicadores adicionales.

- **Entradas de tabla:** [common 289](../original/arch/x86/entry/syscalls/syscall_64.tbl#L301) → `sys_signalfd4`; [i386 327](../original/arch/x86/entry/syscalls/syscall_32.tbl#L342) → `sys_signalfd4`.
- **Manual original 6.20:** [man/man2/signalfd.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/signalfd.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EBADF`, `EINVAL`, `EMFILE`, `ENFILE`, `ENODEV`, `ENOMEM`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:517`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L517) — `asmlinkage long sys_signalfd4(int ufd, sigset_t __user *user_mask, size_t sizemask, int flags);`.
- **[Manual completo en castellano (borrador automático)](manual-es/signalfd.md)**.

## sigpending

Consulta señales pendientes; variante rt de conjunto ampliado.

- **Entradas de tabla:** [i386 73](../original/arch/x86/entry/syscalls/syscall_32.tbl#L88) → `sys_sigpending`.
- **Manual original 6.20:** [man/man2/sigpending.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/sigpending.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EFAULT`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:1124`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L1124) — `asmlinkage long sys_sigpending(old_sigset_t __user *uset);`.
- **[Manual completo en castellano (borrador automático)](manual-es/sigpending.md)**.

## sigprocmask

Consulta o modifica máscara de señales bloqueadas; variante rt de conjunto ampliado.

- **Entradas de tabla:** [i386 126](../original/arch/x86/entry/syscalls/syscall_32.tbl#L141) → `sys_sigprocmask`.
- **Manual original 6.20:** [man/man2/sigprocmask.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/sigprocmask.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EFAULT`, `EINVAL`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:1125`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L1125) — `asmlinkage long sys_sigprocmask(int how, old_sigset_t __user *set, old_sigset_t __user *oset);`.
- **[Manual completo en castellano (borrador automático)](manual-es/sigprocmask.md)**.

## sigreturn

Restaura contexto al regresar de un manejador de señales; variante rt ampliada.

- **Entradas de tabla:** [i386 119](../original/arch/x86/entry/syscalls/syscall_32.tbl#L134) → `sys_sigreturn`.
- **Manual original 6.20:** [man/man2/sigreturn.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/sigreturn.2?h=man-pages-6.20) — directa/remisión incluida.
- **Declaración:** sin coincidencia directa en las tres cabeceras cotejadas; consultar destino de tabla y fuente aplicable.
- **[Manual completo en castellano (borrador automático)](manual-es/sigreturn.md)**.

## sigsuspend

Suspende temporalmente con una máscara de señales; variante rt ampliada.

- **Entradas de tabla:** [i386 72](../original/arch/x86/entry/syscalls/syscall_32.tbl#L87) → `sys_sigsuspend`.
- **Manual original 6.20:** [man/man2/sigsuspend.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/sigsuspend.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EFAULT`, `EINTR`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:1128`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L1128) — `asmlinkage long sys_sigsuspend(old_sigset_t mask);`.
- **[Manual completo en castellano (borrador automático)](manual-es/sigsuspend.md)**.

## ssetmask

Consulta o establece la máscara histórica de señales; interfaz obsoleta.

- **Entradas de tabla:** [i386 69](../original/arch/x86/entry/syscalls/syscall_32.tbl#L84) → `sys_ssetmask`.
- **Manual original 6.20:** [man/man2/sgetmask.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/sgetmask.2?h=man-pages-6.20) — directa/remisión incluida.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:1140`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L1140) — `asmlinkage long sys_ssetmask(int newmask);`.
- **[Manual completo en castellano (borrador automático)](manual-es/sgetmask.md)**.

## stime

Ajusta el reloj de pared; stime es una interfaz histórica de segundos.

- **Entradas de tabla:** [i386 25](../original/arch/x86/entry/syscalls/syscall_32.tbl#L40) → `sys_stime32`.
- **Manual original 6.20:** [man/man2/stime.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/stime.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EFAULT`, `EPERM`.
- **Capacidades mencionadas en la página (no requisitos exhaustivos):** `CAP_SYS_TIME`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:1121`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L1121) — `asmlinkage long sys_stime32(old_time32_t __user *tptr);`.
- **[Manual completo en castellano (borrador automático)](manual-es/stime.md)**.

## tgkill

Envía señal al hilo indicado verificando también su grupo de hilos.

- **Entradas de tabla:** [common 234](../original/arch/x86/entry/syscalls/syscall_64.tbl#L246) → `sys_tgkill`; [i386 270](../original/arch/x86/entry/syscalls/syscall_32.tbl#L285) → `sys_tgkill`.
- **Manual original 6.20:** [man/man2/tkill.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/tkill.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EAGAIN`, `EINVAL`, `EPERM`, `ESRCH`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:667`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L667) — `asmlinkage long sys_tgkill(pid_t tgid, pid_t pid, int sig);`.
- **[Manual completo en castellano (borrador automático)](manual-es/tkill.md)**.

## time

Consulta segundos desde la época Unix.

- **Entradas de tabla:** [common 201](../original/arch/x86/entry/syscalls/syscall_64.tbl#L213) → `sys_time`; [i386 13](../original/arch/x86/entry/syscalls/syscall_32.tbl#L28) → `sys_time32`.
- **Manual original 6.20:** [man/man2/time.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/time.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EFAULT`, `EOVERFLOW`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:1082`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L1082) — `asmlinkage long sys_time(__kernel_old_time_t __user *tloc);`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:1083`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L1083) — `asmlinkage long sys_time32(old_time32_t __user *tloc);`.
- **[Manual completo en castellano (borrador automático)](manual-es/time.md)**.

## timer_create

Crea un temporizador POSIX de proceso asociado a un reloj y notificación.

- **Entradas de tabla:** [64 222](../original/arch/x86/entry/syscalls/syscall_64.tbl#L234) → `sys_timer_create`; [x32 526](../original/arch/x86/entry/syscalls/syscall_64.tbl#L418) → `compat_sys_timer_create`; [i386 259](../original/arch/x86/entry/syscalls/syscall_32.tbl#L274) → `sys_timer_create`.
- **Manual original 6.20:** [man/man2/timer_create.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/timer_create.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EAGAIN`, `EINVAL`, `ENOMEM`, `ENOTSUP`, `EPERM`.
- **Capacidades mencionadas en la página (no requisitos exhaustivos):** `CAP_WAKE_ALARM`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:610`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L610) — `asmlinkage long sys_timer_create(clockid_t which_clock, struct sigevent __user *timer_event_spec, timer_t __user * created_timer_id);`.
- **Declaración fuente (no API C de usuario):** [`include/linux/compat.h:693`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/compat.h#L693) — `asmlinkage long compat_sys_timer_create(clockid_t which_clock, struct compat_sigevent __user *timer_event_spec, timer_t __user *created_timer_id);`.
- **[Manual completo en castellano (borrador automático)](manual-es/timer_create.md)**.

## timer_delete

Elimina un temporizador POSIX.

- **Entradas de tabla:** [common 226](../original/arch/x86/entry/syscalls/syscall_64.tbl#L238) → `sys_timer_delete`; [i386 263](../original/arch/x86/entry/syscalls/syscall_32.tbl#L278) → `sys_timer_delete`.
- **Manual original 6.20:** [man/man2/timer_delete.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/timer_delete.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EINVAL`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:619`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L619) — `asmlinkage long sys_timer_delete(timer_t timer_id);`.
- **[Manual completo en castellano (borrador automático)](manual-es/timer_delete.md)**.

## timer_getoverrun

Consulta expiraciones adicionales de un temporizador POSIX.

- **Entradas de tabla:** [common 225](../original/arch/x86/entry/syscalls/syscall_64.tbl#L237) → `sys_timer_getoverrun`; [i386 262](../original/arch/x86/entry/syscalls/syscall_32.tbl#L277) → `sys_timer_getoverrun`.
- **Manual original 6.20:** [man/man2/timer_getoverrun.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/timer_getoverrun.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EINVAL`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:615`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L615) — `asmlinkage long sys_timer_getoverrun(timer_t timer_id);`.
- **[Manual completo en castellano (borrador automático)](manual-es/timer_getoverrun.md)**.

## timer_gettime

Consulta estado y tiempo restante del temporizador POSIX; variante temporal de 64 bits.

- **Entradas de tabla:** [common 224](../original/arch/x86/entry/syscalls/syscall_64.tbl#L236) → `sys_timer_gettime`; [i386 261](../original/arch/x86/entry/syscalls/syscall_32.tbl#L276) → `sys_timer_gettime32`.
- **Manual original 6.20:** [man/man2/timer_settime.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/timer_settime.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EFAULT`, `EINVAL`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:613`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L613) — `asmlinkage long sys_timer_gettime(timer_t timer_id, struct __kernel_itimerspec __user *setting);`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:629`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L629) — `asmlinkage long sys_timer_gettime32(timer_t timer_id, struct old_itimerspec32 __user *setting);`.
- **[Manual completo en castellano (borrador automático)](manual-es/timer_settime.md)**.

## timer_gettime64

Consulta estado y tiempo restante del temporizador POSIX; variante temporal de 64 bits.

- **Entradas de tabla:** [i386 408](../original/arch/x86/entry/syscalls/syscall_32.tbl#L417) → `sys_timer_gettime`.
- **Manual original 6.20:** [man/man2/timer_settime.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/timer_settime.2?h=man-pages-6.20) — referencia de familia (no página nominal).
- **Códigos citados en ERRORS (familia):** `EFAULT`, `EINVAL`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:613`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L613) — `asmlinkage long sys_timer_gettime(timer_t timer_id, struct __kernel_itimerspec __user *setting);`.
- **[Manual completo en castellano (borrador automático)](manual-es/timer_settime.md)**.

## timer_settime

Arma, desarma o reconfigura un temporizador POSIX; variante temporal de 64 bits.

- **Entradas de tabla:** [common 223](../original/arch/x86/entry/syscalls/syscall_64.tbl#L235) → `sys_timer_settime`; [i386 260](../original/arch/x86/entry/syscalls/syscall_32.tbl#L275) → `sys_timer_settime32`.
- **Manual original 6.20:** [man/man2/timer_settime.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/timer_settime.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EFAULT`, `EINVAL`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:616`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L616) — `asmlinkage long sys_timer_settime(timer_t timer_id, int flags, const struct __kernel_itimerspec __user *new_setting, struct __kernel_itimerspec __user *old_setting);`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:631`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L631) — `asmlinkage long sys_timer_settime32(timer_t timer_id, int flags, struct old_itimerspec32 __user *new, struct old_itimerspec32 __user *old);`.
- **[Manual completo en castellano (borrador automático)](manual-es/timer_settime.md)**.

## timer_settime64

Arma, desarma o reconfigura un temporizador POSIX; variante temporal de 64 bits.

- **Entradas de tabla:** [i386 409](../original/arch/x86/entry/syscalls/syscall_32.tbl#L418) → `sys_timer_settime`.
- **Manual original 6.20:** [man/man2/timer_settime.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/timer_settime.2?h=man-pages-6.20) — referencia de familia (no página nominal).
- **Códigos citados en ERRORS (familia):** `EFAULT`, `EINVAL`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:616`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L616) — `asmlinkage long sys_timer_settime(timer_t timer_id, int flags, const struct __kernel_itimerspec __user *new_setting, struct __kernel_itimerspec __user *old_setting);`.
- **[Manual completo en castellano (borrador automático)](manual-es/timer_settime.md)**.

## timerfd_create

Crea un descriptor de temporizador.

- **Entradas de tabla:** [common 283](../original/arch/x86/entry/syscalls/syscall_64.tbl#L295) → `sys_timerfd_create`; [i386 322](../original/arch/x86/entry/syscalls/syscall_32.tbl#L337) → `sys_timerfd_create`.
- **Manual original 6.20:** [man/man2/timerfd_create.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/timerfd_create.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EBADF`, `ECANCELED`, `EFAULT`, `EINVAL`, `EMFILE`, `ENFILE`, `ENODEV`, `ENOMEM`, `EPERM`.
- **Capacidades mencionadas en la página (no requisitos exhaustivos):** `CAP_WAKE_ALARM`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:541`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L541) — `asmlinkage long sys_timerfd_create(int clockid, int flags);`.
- **[Manual completo en castellano (borrador automático)](manual-es/timerfd_create.md)**.

## timerfd_gettime

Consulta especificación vigente del temporizador asociado al descriptor; variante temporal de 64 bits.

- **Entradas de tabla:** [common 287](../original/arch/x86/entry/syscalls/syscall_64.tbl#L299) → `sys_timerfd_gettime`; [i386 326](../original/arch/x86/entry/syscalls/syscall_32.tbl#L341) → `sys_timerfd_gettime32`.
- **Manual original 6.20:** [man/man2/timerfd_create.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/timerfd_create.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EBADF`, `ECANCELED`, `EFAULT`, `EINVAL`, `EMFILE`, `ENFILE`, `ENODEV`, `ENOMEM`, `EPERM`.
- **Capacidades mencionadas en la página (no requisitos exhaustivos):** `CAP_WAKE_ALARM`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:545`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L545) — `asmlinkage long sys_timerfd_gettime(int ufd, struct __kernel_itimerspec __user *otmr);`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:546`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L546) — `asmlinkage long sys_timerfd_gettime32(int ufd, struct old_itimerspec32 __user *otmr);`.
- **[Manual completo en castellano (borrador automático)](manual-es/timerfd_create.md)**.

## timerfd_gettime64

Consulta especificación vigente del temporizador asociado al descriptor; variante temporal de 64 bits.

- **Entradas de tabla:** [i386 410](../original/arch/x86/entry/syscalls/syscall_32.tbl#L419) → `sys_timerfd_gettime`.
- **Manual original 6.20:** [man/man2/timerfd_create.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/timerfd_create.2?h=man-pages-6.20) — referencia de familia (no página nominal).
- **Códigos citados en ERRORS (familia):** `EBADF`, `ECANCELED`, `EFAULT`, `EINVAL`, `EMFILE`, `ENFILE`, `ENODEV`, `ENOMEM`, `EPERM`.
- **Capacidades mencionadas en la página (no requisitos exhaustivos):** `CAP_WAKE_ALARM`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:545`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L545) — `asmlinkage long sys_timerfd_gettime(int ufd, struct __kernel_itimerspec __user *otmr);`.
- **[Manual completo en castellano (borrador automático)](manual-es/timerfd_create.md)**.

## timerfd_settime

Configura o desarma temporizador del descriptor; variante temporal de 64 bits.

- **Entradas de tabla:** [common 286](../original/arch/x86/entry/syscalls/syscall_64.tbl#L298) → `sys_timerfd_settime`; [i386 325](../original/arch/x86/entry/syscalls/syscall_32.tbl#L340) → `sys_timerfd_settime32`.
- **Manual original 6.20:** [man/man2/timerfd_create.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/timerfd_create.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EBADF`, `ECANCELED`, `EFAULT`, `EINVAL`, `EMFILE`, `ENFILE`, `ENODEV`, `ENOMEM`, `EPERM`.
- **Capacidades mencionadas en la página (no requisitos exhaustivos):** `CAP_WAKE_ALARM`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:542`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L542) — `asmlinkage long sys_timerfd_settime(int ufd, int flags, const struct __kernel_itimerspec __user *utmr, struct __kernel_itimerspec __user *otmr);`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:548`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L548) — `asmlinkage long sys_timerfd_settime32(int ufd, int flags, const struct old_itimerspec32 __user *utmr, struct old_itimerspec32 __user *otmr);`.
- **[Manual completo en castellano (borrador automático)](manual-es/timerfd_create.md)**.

## timerfd_settime64

Configura o desarma temporizador del descriptor; variante temporal de 64 bits.

- **Entradas de tabla:** [i386 411](../original/arch/x86/entry/syscalls/syscall_32.tbl#L420) → `sys_timerfd_settime`.
- **Manual original 6.20:** [man/man2/timerfd_create.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/timerfd_create.2?h=man-pages-6.20) — referencia de familia (no página nominal).
- **Códigos citados en ERRORS (familia):** `EBADF`, `ECANCELED`, `EFAULT`, `EINVAL`, `EMFILE`, `ENFILE`, `ENODEV`, `ENOMEM`, `EPERM`.
- **Capacidades mencionadas en la página (no requisitos exhaustivos):** `CAP_WAKE_ALARM`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:542`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L542) — `asmlinkage long sys_timerfd_settime(int ufd, int flags, const struct __kernel_itimerspec __user *utmr, struct __kernel_itimerspec __user *otmr);`.
- **[Manual completo en castellano (borrador automático)](manual-es/timerfd_create.md)**.

## tkill

Envía señal a un hilo identificado por TID; interfaz antigua.

- **Entradas de tabla:** [common 200](../original/arch/x86/entry/syscalls/syscall_64.tbl#L212) → `sys_tkill`; [i386 238](../original/arch/x86/entry/syscalls/syscall_32.tbl#L253) → `sys_tkill`.
- **Manual original 6.20:** [man/man2/tkill.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/tkill.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EAGAIN`, `EINVAL`, `EPERM`, `ESRCH`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:666`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L666) — `asmlinkage long sys_tkill(pid_t pid, int sig);`.
- **[Manual completo en castellano (borrador automático)](manual-es/tkill.md)**.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../README.md)

<!-- magnux:navigation:end -->

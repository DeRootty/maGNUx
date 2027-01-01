# Cruce con Linux man-pages 6.20 → 6.21: lote 012

> [Índice semántico](README.md) · [Diferencial general del manual](../man-pages.md) · [Manifiesto SHA-256](../man-pages.json) · [Manifiesto del lote 012](lote-012.json)

**Fecha:** 23-12-2026. Se criban 26 originales relacionados con tiempo, espera, señalización, futex, sondeo, ejecución diferida y BPF. Se reutiliza el manifiesto ya contrastado con ambos tarballs y se usa un original por ficha temática, no se duplica por aliases: clock_gettime pertenece a clock_getres. Algunas páginas ya se cribaron en lotes anteriores; son cruces de dependencia, no nuevas fichas únicas. 9 idénticos en bytes; 9 modificados con contenido normalizado idéntico bajo el método de cribado previo; 8 requieren cotejo textual. No equiparar cribado con equivalencia semántica entre implementaciones ni con validación de traducción frase a frase.

| Original | Ficha 6.20 | Estado |
|---|---|---|
| `man/man2/bpf.2` | [bpf.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/bpf.md) | Revisión textual pendiente |
| `man/man2/clock_getres.2` | [clock_getres.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/clock_getres.md) | Normalizado idéntico |
| `man/man2/clock_nanosleep.2` | [clock_nanosleep.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/clock_nanosleep.md) | Idéntico por hash |
| `man/man2/clone.2` | [clone.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/clone.md) | Normalizado idéntico |
| `man/man2/close.2` | [close.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/close.md) | Idéntico por hash |
| `man/man2/epoll_create.2` | [epoll_create.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/epoll_create.md) | Idéntico por hash |
| `man/man2/epoll_ctl.2` | [epoll_ctl.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/epoll_ctl.md) | Normalizado idéntico |
| `man/man2/epoll_wait.2` | [epoll_wait.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/epoll_wait.md) | Normalizado idéntico |
| `man/man2/eventfd.2` | [eventfd.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/eventfd.md) | Normalizado idéntico |
| `man/man2/futex.2` | [futex.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/futex.md) | Revisión textual pendiente |
| `man/man2/futex_waitv.2` | [futex_waitv.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/futex_waitv.md) | Revisión textual pendiente |
| `man/man2/mmap.2` | [mmap.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/mmap.md) | Revisión textual pendiente |
| `man/man2/nanosleep.2` | [nanosleep.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/nanosleep.md) | Idéntico por hash |
| `man/man2/poll.2` | [poll.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/poll.md) | Normalizado idéntico |
| `man/man2/prctl.2` | [prctl.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/prctl.md) | Idéntico por hash |
| `man/man2/sched_yield.2` | [sched_yield.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/sched_yield.md) | Idéntico por hash |
| `man/man2/seccomp.2` | [seccomp.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/seccomp.md) | Revisión textual pendiente |
| `man/man2/setns.2` | [setns.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/setns.md) | Normalizado idéntico |
| `man/man2/sigaction.2` | [sigaction.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/sigaction.md) | Normalizado idéntico |
| `man/man2/signalfd.2` | [signalfd.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/signalfd.md) | Idéntico por hash |
| `man/man2/sigprocmask.2` | [sigprocmask.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/sigprocmask.md) | Idéntico por hash |
| `man/man2/socket.2` | [socket.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/socket.md) | Idéntico por hash |
| `man/man2/timerfd_create.2` | [timerfd_create.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/timerfd_create.md) | Revisión textual pendiente |
| `man/man2/unshare.2` | [unshare.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/unshare.md) | Revisión textual pendiente |
| `man/man2/wait.2` | [wait.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/wait.md) | Normalizado idéntico |
| `man/man2/ioctl_eventpoll.2` | [ioctl_eventpoll.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/ioctl_eventpoll.md) | Revisión textual pendiente |

## Dependencias contrastadas

- [Espera y tiempo](io-uring-espera-tiempo.md): clock_getres/clock_gettime, clock_nanosleep, nanosleep, timerfd_create, setns, clone/unshare y señales sirven para relacionar relojes y tiempo absoluto con la espera de io_uring; no documentan por sí mismas IORING_ENTER_ABS_TIMER ni TIMEOUT_*.
- [Task work](io-uring-task-work.md): eventfd, poll/epoll, close y política de planificación no contienen el protocolo de TASKRUN/DEFER_TASKRUN o de retiro de recursos.
- [Poll, NAPI, futex y waitid](io-uring-poll-futex.md): poll, epoll_ctl, epoll_wait, ioctl_eventpoll, futex, futex_waitv, wait y socket son operaciones relacionadas; las variantes SQE conservan sus propios formatos de solicitud y finalización.
- [BPF loop](io-uring-bucle-bpf.md): bpf.2, prctl, seccomp y mmap sirven como referencias de carga, controles y memoria, pero no sustituyen la descripción BTF del tipo io_uring_bpf_ops. Los cambios de esa ficha no se atribuyen al texto 6.21 sin cotejo.

La laguna nominal de io_uring_setup, io_uring_enter e io_uring_register en las 501 fichas se identificó en el lote 004. No se cuenta una traducción nueva de esos contratos únicamente por enlazar las dependencias ni se cambia el corpus histórico. Falta contraste textual de originales actualizados y verificación humana.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->

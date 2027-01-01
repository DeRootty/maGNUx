# Cruce con Linux man-pages 6.20 → 6.21: lote 011

> [Índice semántico](README.md) · [Diferencial general del manual](../man-pages.md) · [Manifiesto SHA-256](../man-pages.json) · [Manifiesto del lote 011](lote-011.json)

**Fecha:** 23-12-2026. Se criban 20 originales seleccionados de las 501 fichas existentes, por dependencia con los recursos, mapeos, colas, operaciones de red y cancelación de io_uring. Se reutiliza el manifiesto ya contrastado con ambos tarballs, sin duplicar la ficha cuando un original abarca varios nombres o aliases. 8 idénticos en bytes; 9 modificados pero con contenido normalizado idéntico bajo el método de cribado previo; 3 necesitan cotejo textual. El estado de cribado no valida por sí mismo la equivalencia de traducción frase a frase ni que los contratos del kernel sean idénticos.

| Original | Ficha 6.20 | Estado |
|---|---|---|
| `man/man2/close.2` | [close.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/close.md) | Idéntico por hash |
| `man/man2/dup.2` | [dup.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/dup.md) | Idéntico por hash |
| `man/man2/epoll_wait.2` | [epoll_wait.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/epoll_wait.md) | Normalizado idéntico |
| `man/man2/fcntl.2` | [fcntl.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/fcntl.md) | Revisión textual pendiente |
| `man/man2/futex.2` | [futex.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/futex.md) | Revisión textual pendiente |
| `man/man2/getpeername.2` | [getpeername.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/getpeername.md) | Idéntico por hash |
| `man/man2/getrlimit.2` | [getrlimit.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/getrlimit.md) | Normalizado idéntico |
| `man/man2/getsockname.2` | [getsockname.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/getsockname.md) | Idéntico por hash |
| `man/man2/ioctl.2` | [ioctl.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/ioctl.md) | Idéntico por hash |
| `man/man2/mlock.2` | [mlock.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/mlock.md) | Normalizado idéntico |
| `man/man2/mmap.2` | [mmap.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/mmap.md) | Revisión textual pendiente |
| `man/man2/mremap.2` | [mremap.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/mremap.md) | Normalizado idéntico |
| `man/man2/poll.2` | [poll.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/poll.md) | Normalizado idéntico |
| `man/man2/read.2` | [read.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/read.md) | Normalizado idéntico |
| `man/man2/readv.2` | [readv.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/readv.md) | Idéntico por hash |
| `man/man2/recv.2` | [recv.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/recv.md) | Normalizado idéntico |
| `man/man2/send.2` | [send.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/send.md) | Normalizado idéntico |
| `man/man2/socket.2` | [socket.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/socket.md) | Idéntico por hash |
| `man/man2/socketpair.2` | [socketpair.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/socketpair.md) | Idéntico por hash |
| `man/man2/write.2` | [write.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/write.md) | Normalizado idéntico |

## Adendas de implementación

- [Recursos y buffers](io-uring-recursos.md): límites, pinning, contabilidad, selección de buffer y error; relacionar con read/readv/write, mlock y getrlimit sin equiparar el registro de io_uring a una llamada mlock.
- [Memoria, resize y fdinfo](io-uring-memoria-colas.md): mmap, descriptors y estado observable; el protocolo particular mmap de io_uring no se deduce únicamente de la ficha mmap.
- [Operaciones de red](io-uring-operaciones-red.md): send/recv, sendmsg/recvmsg y socket son operaciones relacionadas, pero no documentan por sí solas la interpretación de SQE, buffer fijo ni la identidad de notificación ZC.
- [Cancelación y finalización](io-uring-cancelacion.md): poll, epoll_wait, futex, close e ioctl son contratos relacionados, no sustituyen ASYNC_CANCEL, MSG_RING o URING_CMD.

La laguna nominal de io_uring_setup, io_uring_enter e io_uring_register en las fichas seleccionadas ya se registró en el lote 004. No se declaran cubiertas mediante sinónimos de syscalls ordinarias. Tampoco se incorporan traducciones nuevas de liburing ni se afirma que la versión de man-pages coincida con una versión de kernel. Las adendas se vinculan al registro diferencial; falta revisar el texto inglés actualizado y su traducción donde corresponda. Mantener el corpus histórico intacto.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->

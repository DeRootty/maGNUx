# Cruce con Linux man-pages 6.20 → 6.21: lote 016

> [Índice semántico](README.md) · [Diferencial general del manual](../man-pages.md) · [Manifiesto SHA-256](../man-pages.json) · [Evidencia lote 016](lote-016.json)

**Fecha:** 27-12-2026. Se seleccionan 17 originales del manifiesto previo de tarballs y se comprueba la existencia de las fichas históricas. **5 idénticos por hash, 8 normalizados idénticos, 4 requieren revisión textual.** No es cotejo textual nuevo del manual 6.21 ni traducción. Hay solapamientos con otros lotes.

| Original | Ficha 6.20 | Estado |
|---|---|---|
| man/man2/close.2 | [close.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/close.md) | Idéntico por hash |
| man/man2/close_range.2 | [close_range.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/close_range.md) | Normalizado idéntico |
| man/man2/dup.2 | [dup.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/dup.md) | Idéntico por hash |
| man/man2/epoll_create.2 | [epoll_create.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/epoll_create.md) | Idéntico por hash |
| man/man2/epoll_ctl.2 | [epoll_ctl.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/epoll_ctl.md) | Normalizado idéntico |
| man/man2/epoll_wait.2 | [epoll_wait.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/epoll_wait.md) | Normalizado idéntico |
| man/man2/eventfd.2 | [eventfd.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/eventfd.md) | Normalizado idéntico |
| man/man2/fcntl.2 | [fcntl.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/fcntl.md) | Revisión textual pendiente |
| man/man2/ioctl.2 | [ioctl.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/ioctl.md) | Idéntico por hash |
| man/man2/kcmp.2 | [kcmp.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/kcmp.md) | Normalizado idéntico |
| man/man2/pipe.2 | [pipe.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/pipe.md) | Normalizado idéntico |
| man/man2/poll.2 | [poll.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/poll.md) | Normalizado idéntico |
| man/man2/select.2 | [select.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/select.md) | Normalizado idéntico |
| man/man2/signalfd.2 | [signalfd.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/signalfd.md) | Idéntico por hash |
| man/man2/timerfd_create.2 | [timerfd_create.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/timerfd_create.md) | Revisión textual pendiente |
| man/man2/fcntl_locking.2 | [fcntl_locking.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/fcntl_locking.md) | Revisión textual pendiente |
| man/man2/ioctl_eventpoll.2 | [ioctl_eventpoll.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/ioctl_eventpoll.md) | Revisión textual pendiente |

## Cruces relevantes

- ioctl.2 y epoll_create.2 conservan hash: no acreditan equivalencia de todos los comandos ni del proceso de publicación.
- epoll_ctl.2 y select.2 constan como normalizados idénticos, pero el manifiesto previo señala cambio de atribución. Respetar esos avisos en la revisión editorial; la normalización no demuestra equivalencia código/manual (en particular, rechazo del timeval negativo nativo).
- epoll_wait.2 comprende las variantes de espera; normalización idéntica no certifica el slack ni la concurrencia.
- ioctl_eventpoll.2, timerfd_create.2, fcntl.2 y fcntl_locking.2 necesitan revisión textual. Contrastar las condiciones de busy poll y el vencimiento/rearme timerfd al efectuarla.
- Se preservan las traducciones de 6.20 y las atribuciones; no se declara discrepancia literal sin volver a cotejar la prosa.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->

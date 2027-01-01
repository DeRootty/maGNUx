# Cruce con Linux man-pages 6.20 → 6.21: lote 013

> [Índice semántico](README.md) · [Diferencial general del manual](../man-pages.md) · [Manifiesto SHA-256](../man-pages.json) · [Manifiesto del lote 013](lote-013.json)

**Fecha:** 23-12-2026. Se criban 33 originales relacionados con archivos, resolución de ruta, E/S, epoll, pipes y atributos. Se reutiliza el manifiesto de ambos tarballs; no se repiten aliases y algunos originales ya se examinaron en otros lotes. Se ha comprobado la presencia de las 33 fichas en el índice español histórico. **17 idénticos por hash; 12 modificados normalizados idénticos; 4 requieren cotejo textual.** El cribado no es una revisión textual directa del original 6.21 ni una nueva traducción.

| Original | Ficha 6.20 | Estado |
|---|---|---|
| `man/man2/close.2` | [close.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/close.md) | Idéntico por hash |
| `man/man2/close_range.2` | [close_range.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/close_range.md) | Normalizado idéntico |
| `man/man2/epoll_create.2` | [epoll_create.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/epoll_create.md) | Idéntico por hash |
| `man/man2/epoll_ctl.2` | [epoll_ctl.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/epoll_ctl.md) | Normalizado idéntico |
| `man/man2/epoll_wait.2` | [epoll_wait.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/epoll_wait.md) | Normalizado idéntico |
| `man/man2/fallocate.2` | [fallocate.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/fallocate.md) | Idéntico por hash |
| `man/man2/fcntl.2` | [fcntl.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/fcntl.md) | Revisión textual pendiente |
| `man/man2/fsync.2` | [fsync.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/fsync.md) | Idéntico por hash |
| `man/man2/getxattr.2` | [getxattr.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/getxattr.md) | Normalizado idéntico |
| `man/man2/link.2` | [link.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/link.md) | Idéntico por hash |
| `man/man2/listxattr.2` | [listxattr.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/listxattr.md) | Normalizado idéntico |
| `man/man2/madvise.2` | [madvise.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/madvise.md) | Revisión textual pendiente |
| `man/man2/mkdir.2` | [mkdir.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/mkdir.md) | Idéntico por hash |
| `man/man2/open.2` | [open.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/open.md) | Normalizado idéntico |
| `man/man2/openat2.2` | [openat2.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/openat2.md) | Idéntico por hash |
| `man/man2/pipe.2` | [pipe.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/pipe.md) | Normalizado idéntico |
| `man/man2/poll.2` | [poll.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/poll.md) | Normalizado idéntico |
| `man/man2/posix_fadvise.2` | [posix_fadvise.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/posix_fadvise.md) | Idéntico por hash |
| `man/man2/read.2` | [read.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/read.md) | Normalizado idéntico |
| `man/man2/readv.2` | [readv.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/readv.md) | Idéntico por hash |
| `man/man2/removexattr.2` | [removexattr.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/removexattr.md) | Idéntico por hash |
| `man/man2/rename.2` | [rename.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/rename.md) | Revisión textual pendiente |
| `man/man2/setxattr.2` | [setxattr.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/setxattr.md) | Normalizado idéntico |
| `man/man2/splice.2` | [splice.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/splice.md) | Idéntico por hash |
| `man/man2/statx.2` | [statx.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/statx.md) | Idéntico por hash |
| `man/man2/symlink.2` | [symlink.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/symlink.md) | Idéntico por hash |
| `man/man2/sync_file_range.2` | [sync_file_range.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/sync_file_range.md) | Idéntico por hash |
| `man/man2/tee.2` | [tee.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/tee.md) | Normalizado idéntico |
| `man/man2/truncate.2` | [truncate.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/truncate.md) | Idéntico por hash |
| `man/man2/unlink.2` | [unlink.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/unlink.md) | Idéntico por hash |
| `man/man2/write.2` | [write.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/write.md) | Normalizado idéntico |
| `man/man2/ioctl_eventpoll.2` | [ioctl_eventpoll.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/ioctl_eventpoll.md) | Revisión textual pendiente |
| `man/man2type/open_how.2type` | [open_how.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/open_how.md) | Idéntico por hash |

## Dependencias y diferencias kernel/manual

- [Archivos fijos](io-uring-archivos-fijos.md): open, openat2, close, fcntl y pipe son referencias de operación, no de la tabla de archivos directa de io_uring ni de sus selectores.
- [Rutas y auditoría](io-uring-rutas-vfs.md): el texto de openat2 y open_how no cambia por hash, pero el kernel añade flags; open queda normalizado idéntico. Son adendas de código, no afirmaciones de que 6.21 haya incorporado estos flags. El original statx es idéntico aunque cambia la ruta de comprobación de flags. rename requiere cotejo textual independiente. 
- [E/S de archivos](io-uring-es-archivo.md): posix_fadvise y readv son idénticos por hash pese a cambios de validación efectiva bajo las condiciones documentadas; truncate no cambia por hash y el 1→0 interno se explica por la inversión de la convención del argumento. MADVISE requiere cotejo textual y más revisión del kernel.
- [Epoll, pipes y atributos](io-uring-epoll-pipe-xattr.md): getxattr, setxattr, listxattr, pipe y epoll_ctl están normalizados idénticos bajo el método de cribado previo; la ampliación user.* de sockets y el cambio en despertar de pipe se extraen del código. `epoll_ctl.2` conserva identificador de licencia según manifiesto, pero difiere en atribución/comentarios; no se alteran avisos históricos sin cotejo. ioctl_eventpoll queda pendiente de revisión textual y de contrato.
- La laguna de fichas nominales io_uring_setup, io_uring_enter e io_uring_register en las 501 históricas se documentó en el lote 004. No se cuenta una nueva traducción de dichas operaciones por enlazar una syscall relacionada.

Conservar las 501 fichas originales y avisos. El conjunto en revisión textual para este lote es fcntl, madvise, rename e ioctl_eventpoll; falta comparar frase a frase 6.21 y revisión humana; no se deduce equivalencia semántica de la normalización.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->

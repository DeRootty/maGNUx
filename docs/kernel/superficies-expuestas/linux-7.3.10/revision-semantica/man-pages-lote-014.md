# Cruce con Linux man-pages 6.20 → 6.21: lote 014

> [Índice semántico](README.md) · [Diferencial general del manual](../man-pages.md) · [Manifiesto SHA-256](../man-pages.json) · [Manifiesto del lote 014](lote-014.json)

**Fecha:** 23-12-2026. Cribado de 18 originales relacionados con control de dispositivos, mmap de descriptores, memoria compartida, E/S y sockets, verificados en el índice español histórico. **8 idénticos por hash, 7 modificados normalizados idénticos, 3 requieren revisión textual.** Se usa el manifiesto de tarballs previo; algunos cruces ya aparecieron en otros lotes, no son 18 fichas nuevas ni equivalencia frase a frase.

| Original | Ficha 6.20 | Estado |
|---|---|---|
| `man/man2/close.2` | [close.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/close.md) | Idéntico por hash |
| `man/man2/fallocate.2` | [fallocate.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/fallocate.md) | Idéntico por hash |
| `man/man2/fcntl.2` | [fcntl.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/fcntl.md) | Revisión textual pendiente |
| `man/man2/getpeername.2` | [getpeername.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/getpeername.md) | Idéntico por hash |
| `man/man2/getsockname.2` | [getsockname.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/getsockname.md) | Idéntico por hash |
| `man/man2/ioctl.2` | [ioctl.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/ioctl.md) | Idéntico por hash |
| `man/man2/memfd_create.2` | [memfd_create.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/memfd_create.md) | Revisión textual pendiente |
| `man/man2/mlock.2` | [mlock.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/mlock.md) | Normalizado idéntico |
| `man/man2/mmap.2` | [mmap.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/mmap.md) | Revisión textual pendiente |
| `man/man2/mprotect.2` | [mprotect.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/mprotect.md) | Normalizado idéntico |
| `man/man2/open.2` | [open.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/open.md) | Normalizado idéntico |
| `man/man2/poll.2` | [poll.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/poll.md) | Normalizado idéntico |
| `man/man2/pread.2` | [pread.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/pread.md) | Normalizado idéntico |
| `man/man2/read.2` | [read.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/read.md) | Normalizado idéntico |
| `man/man2/readv.2` | [readv.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/readv.md) | Idéntico por hash |
| `man/man2/socket.2` | [socket.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/socket.md) | Idéntico por hash |
| `man/man2/statx.2` | [statx.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/statx.md) | Idéntico por hash |
| `man/man2/write.2` | [write.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/write.md) | Normalizado idéntico |

## Dependencias de las nuevas adendas

- [NVMe/URING_CMD](io-uring-cmd-nvme.md): ioctl.2, open.2, readv.2 y poll.2 contextualizan acceso y E/S, pero no describen por sí mismos los selectores NVME_URING_CMD ni CQE32, IOPOLL o telemetría sysfs.
- [Control ublk](ublk-control.md): ioctl.2, mmap.2, mprotect.2, fcntl.2 y close.2 ayudan a razonar sobre control, mapas y vida de fd. El formato ublksrv_ctrl_cmd y negociación no se obtienen del manual general de syscall. El significado de TRY_STOP_DEV, NO_AUTO_PART_SCAN y el nuevo campo io_desc_size procede de UAPI y driver.
- [Batch ublk](ublk-batch.md): el retorno COMMIT es longitud en bytes de elementos consumidos, y FETCH produce tags de dos bytes por elemento; los manuales de E/S no sustituyen ese protocolo.
- [Datos ublk](ublk-datos.md): memfd_create.2, mmap.2, mlock.2, read.2, write.2 y pread.2 relacionan memoria compartida y copia posicionada, pero no establecen los criterios de PFN, índice/offset ni integridad. El pin del controlador no es mlock solicitado por usuario.
- [Otros consumidores](io-uring-cmd-consumidores.md): getsockname y getpeername permanecen idénticos por hash, pero ahora existe selector de socket asíncrono (ya descrito en lote 004), con su SQE.

No se han localizado fichas nominales NVMe/ublk dentro de las 501 seleccionadas; no confundir esta selección con la documentación Linux completa. La laguna de io_uring_setup/enter/register se registró en lote 004. Queda el cotejo textual de fcntl, memfd_create y mmap, avisos de atribución que correspondan y revisión humana; conservar corpus histórico, sin inventar una traducción de 6.21.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->

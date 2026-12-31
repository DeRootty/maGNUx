# Cruce con Linux man-pages 6.20 → 6.21: lote 046

> [Índice semántico](README.md) · [Diferencial general](../man-pages.md) · [Manifiesto SHA-256](../man-pages.json) · [Evidencia lote 046](lote-046.json)

**Fecha:** 31-12-2026. Selección de diez originales del corpus histórico 501 del manifiesto general, familias de referencia; sin nueva lectura de tarballs o comprobación de firma, no revisión bilingüe.

| Original | Ficha histórica | Cribado previo |
|---|---|---|
| man/man2/close.2 | [close.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/close.md) | idéntico |
| man/man2/fsync.2 | [fsync.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/fsync.md) | idéntico |
| man/man2/ioctl.2 | [ioctl.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/ioctl.md) | idéntico |
| man/man2/mmap.2 | [mmap.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/mmap.md) | residuo; contraste textual pendiente |
| man/man2/mount.2 | [mount.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/mount.md) | residuo; contraste textual pendiente |
| man/man2/open.2 | [open.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/open.md) | normalizado idéntico |
| man/man2/poll.2 | [poll.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/poll.md) | normalizado idéntico |
| man/man2/read.2 | [read.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/read.md) | normalizado idéntico |
| man/man2/umount.2 | [umount.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/umount.md) | idéntico |
| man/man2/write.2 | [write.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/write.md) | normalizado idéntico |

- L046-A–E: mount, umount, open, close, read, write, fsync, poll; distinguir protocolo y servidor de syscall, no duplicar FUSE 006.
- L046-F–H: ioctl, mmap, open/close; distinguir número, layout, tamaño, feature negociada y disponibilidad real de recurso.
- L046-I–N: observación y continuidad del dispositivo; ioctl, poll y memoria, no demostrar hibernación ni efecto display físico.
- L046-T: revisar texto, avisos/licencias, residuos mmap/mount, documentación específica virtio/DRM y firma; conservar todas las incertidumbres previas.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->

# Cruce con Linux man-pages 6.20 → 6.21: lote 044

> [Índice semántico](README.md) · [Diferencial general del manual](../man-pages.md) · [Manifiesto SHA-256](../man-pages.json) · [Evidencia lote 044](lote-044.json) · [Cruce lote 043](man-pages-lote-043.md)

**Fecha:** 29-12-2026. Reutilización de quince originales antes acreditados en 018/019 y reutilizados en 038–043, más mmap.2 acreditado en 022; huellas SHA-256 y estados coinciden con manifiesto general: siete idénticos, siete normalizados idénticos y dos residuos. Dos complementarias netlink.7 y socket.7 fuera de 501 reutilizadas. Sin nueva lectura de tarballs, firma ni revisión textual; no se modifica biblioteca histórica.

| Original | Ficha histórica | Clasificación previa |
|---|---|---|
| man/man2/bind.2 | [bind.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/bind.md) | residuo; revisión textual pendiente |
| man/man2/close.2 | [close.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/close.md) | idéntico |
| man/man2/connect.2 | [connect.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/connect.md) | normalizado idéntico |
| man/man2/getpeername.2 | [getpeername.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/getpeername.md) | idéntico |
| man/man2/getsockname.2 | [getsockname.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/getsockname.md) | idéntico |
| man/man2/getsockopt.2 | [getsockopt.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/getsockopt.md) | normalizado idéntico |
| man/man2/ioctl.2 | [ioctl.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/ioctl.md) | idéntico |
| man/man2/poll.2 | [poll.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/poll.md) | normalizado idéntico |
| man/man2/read.2 | [read.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/read.md) | normalizado idéntico |
| man/man2/recv.2 | [recv.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/recv.md) | normalizado idéntico |
| man/man2/send.2 | [send.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/send.md) | normalizado idéntico |
| man/man2/shutdown.2 | [shutdown.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/shutdown.md) | idéntico |
| man/man2/socket.2 | [socket.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/socket.md) | idéntico |
| man/man2/socketcall.2 | [socketcall.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/socketcall.md) | idéntico |
| man/man2/write.2 | [write.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/write.md) | normalizado idéntico |
| man/man2/mmap.2 | [mmap.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/mmap.md) | residuo; revisión textual pendiente |

## Contraste localizado y familias KSE

- L044-A–H: ioctl, read, write, poll, mmap y cierre de FD; mecanismos de control y proveedor userspace, no nuevas syscalls.
- L044-I–N: gestión de proveedores vía vDPA, actos de firmware y recurso de hardware; no confundir ACK o éxito lógico con efecto físico.
- L044-O–S: transporte, colas, memoria compartida y negociación, observabilidad, revocación y ensayos; API interna distinta de syscall.
- L044-T: revisión textual integral, avisos/licencias/traducción, residuos bind.2 y mmap.2, netlink.7/socket.7, alcance mmap/munmap, documentación específica VDUSE (group/asid, campos planos FD2 frente al ejemplo y comentario), virtio/vDPA; verificar tarballs/firma según disponibilidad, revisión humana y ensayos; preservar todos los anteriores.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->

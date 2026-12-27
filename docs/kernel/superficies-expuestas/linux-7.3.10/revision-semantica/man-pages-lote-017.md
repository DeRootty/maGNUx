# Cruce con Linux man-pages 6.20 → 6.21: lote 017

> [Índice semántico](README.md) · [Diferencial general del manual](../man-pages.md) · [Manifiesto SHA-256](../man-pages.json) · [Evidencia lote 017](lote-017.json)

**Fecha:** 27-12-2026. Se seleccionan 19 originales del manifiesto previo de tarballs y se verifica la existencia de las fichas históricas. **10 idénticos por hash, 6 normalizados idénticos y 3 pendientes de revisión textual.** No es un cotejo textual nuevo del manual 6.21 ni traducción. Hay solapamientos con otros lotes. La selección de 501 no aporta fichas autónomas de todos los comandos particulares ni protocolos de driver.

| Original | Ficha 6.20 | Estado |
|---|---|---|
| man/man2/close.2 | [close.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/close.md) | Idéntico por hash |
| man/man2/fallocate.2 | [fallocate.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/fallocate.md) | Idéntico por hash |
| man/man2/fcntl.2 | [fcntl.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/fcntl.md) | Revisión textual pendiente |
| man/man2/fsync.2 | [fsync.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/fsync.md) | Idéntico por hash |
| man/man2/ioctl.2 | [ioctl.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/ioctl.md) | Idéntico por hash |
| man/man2/mmap.2 | [mmap.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/mmap.md) | Revisión textual pendiente |
| man/man2/open.2 | [open.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/open.md) | Normalizado idéntico |
| man/man2/poll.2 | [poll.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/poll.md) | Normalizado idéntico |
| man/man2/quotactl.2 | [quotactl.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/quotactl.md) | Idéntico por hash |
| man/man2/read.2 | [read.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/read.md) | Normalizado idéntico |
| man/man2/select.2 | [select.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/select.md) | Normalizado idéntico |
| man/man2/stat.2 | [stat.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/stat.md) | Normalizado idéntico |
| man/man2/statx.2 | [statx.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/statx.md) | Idéntico por hash |
| man/man2/truncate.2 | [truncate.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/truncate.md) | Idéntico por hash |
| man/man2/write.2 | [write.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/write.md) | Normalizado idéntico |
| man/man2/fcntl_locking.2 | [fcntl_locking.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/fcntl_locking.md) | Revisión textual pendiente |
| man/man2/ioctl_fsmap.2 | [ioctl_fsmap.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/ioctl_fsmap.md) | Idéntico por hash |
| man/man2/ioctl_kd.2 | [ioctl_kd.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/ioctl_kd.md) | Idéntico por hash |
| man/man2/ioctl_vt.2 | [ioctl_vt.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/ioctl_vt.md) | Idéntico por hash |

## Cruces relevantes

- ioctl.2, ioctl_vt.2 e ioctl_kd.2 conservan hash. No acredita que sus comandos tengan identidad semántica entre revisiones del kernel; revisar VT_SETACTIVATE y semánticas de tty/serie en código.
- quotactl.2 conserva hash y no por ello acredita el canal de notificación en ejecución; la ruta directa a TTY se retira, permanece el envío netlink en la ruta examinada.
- ioctl_fsmap.2 no es un manual exhaustivo de ioctl FS. No imputar los cambios GROUP_ADD, GET_SUBVOL_INFO, fscrypt o fs-verity a su prosa.
- fcntl.2, fcntl_locking.2 y mmap.2 requieren revisión textual, solapada con lotes anteriores; select.2 constaba normalizado idéntico con cambio de atribución. Preservar atribuciones y licencias; no afirmar discrepancia literal sin nueva lectura completa.
- Los contratos focalizados de drivers y archivos requieren fuentes UAPI, código y documentos específicos además de las páginas de syscall. No se declaran altas de fichas de man-pages.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->

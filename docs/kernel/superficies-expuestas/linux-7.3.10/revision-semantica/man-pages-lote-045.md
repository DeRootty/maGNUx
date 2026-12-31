# Cruce con Linux man-pages 6.20 → 6.21: lote 045

> [Índice semántico](README.md) · [Diferencial general](../man-pages.md) · [Manifiesto SHA-256](../man-pages.json) · [Evidencia lote 045](lote-045.json)

**Fecha:** 31-12-2026. Cruce documental localizado con nueve originales del corpus 501, reutilizando exclusivamente el manifiesto general publicado; no nueva lectura de tarballs ni firma. Selección de familias relacionadas, no prueba de correspondencia uno a uno entre protocolo virtio y syscall.

| Original | Ficha histórica | Cribado previo |
|---|---|---|
| man/man2/close.2 | [close.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/close.md) | idéntico |
| man/man2/fsync.2 | [fsync.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/fsync.md) | idéntico |
| man/man2/ioctl.2 | [ioctl.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/ioctl.md) | idéntico |
| man/man2/mmap.2 | [mmap.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/mmap.md) | residuo; contraste textual pendiente |
| man/man2/msync.2 | [msync.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/msync.md) | normalizado idéntico |
| man/man2/open.2 | [open.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/open.md) | normalizado idéntico |
| man/man2/poll.2 | [poll.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/poll.md) | normalizado idéntico |
| man/man2/read.2 | [read.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/read.md) | normalizado idéntico |
| man/man2/write.2 | [write.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/write.md) | normalizado idéntico |

## Relación y límites

- L045-A–F: memoria, configuración y hotplug; una operación del proveedor no equivale por sí misma a syscall.
- L045-G–H: ioctls, read, poll y observación de input/PTP; la cabecera PTP idéntica no certifica el reloj ni compat.
- L045-I–K: fsync, msync, mmap, write y cierre son referencias de superficie; no inferir que el ACK pmem demuestra la persistencia física ni que un retorno backend equivale al errno de una syscall.
- L045-L–O: open, ioctl, read, write, poll y close como familias de relación; control del proveedor no implica autoridad sobre recurso físico.
- L045-T: revisión bilingüe y textual completa, residuo mmap, firmas/licencias, documentación específica virtio, perfiles, pruebas y revisión humana; conservar todos los pendientes anteriores.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->

# Cruce con Linux man-pages 6.20 → 6.21: lote 035

> [Índice semántico](README.md) · [Diferencial general del manual](../man-pages.md) · [Manifiesto SHA-256](../man-pages.json) · [Evidencia lote 035](lote-035.json) · [Cruce lote 034](man-pages-lote-034.md)

**Fecha:** 28-12-2026. Reutilización de 13 miembros acreditados en 018/019 y reutilizados en 034, mediante comparación de hashes y estados contra manifiesto general: 5 idénticos, 7 normalizados idénticos y 1 residuo de contenido. Dos complementarias socket.7 y netlink.7 fuera de 501 reutilizadas. Sin nueva acreditación de bytes de tarballs, firma ni revisión textual; no se modifica biblioteca histórica.

| Original | Ficha histórica | Clasificación previa |
|---|---|---|
| man/man2/bind.2 | [bind.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/bind.md) | residuo; revisión textual pendiente |
| man/man2/close.2 | [close.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/close.md) | idéntico |
| man/man2/connect.2 | [connect.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/connect.md) | normalizado idéntico |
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

## Contraste localizado y familias KSE

- L035-A–D: socket/bind/connect y getsockopt de IUCV: selección de transporte y cambios de copia-out; diferenciar soporte S390/z/VM/HiperSockets (KSE-15, autoridad y disponibilidad) de interfaz genérica de socket.
- L035-E–H: Phonet, creación por CAP_SYS_ADMIN, longitud/copia de PNPIPE y representación proc de inode u64 (KSE-06), netlink/control (KSE-13) y autoridad (KSE-15).
- L035-I–M: L2TP, configuración y UDP; eventos genl por namespace y validación exacta de direcciones IPv6 (KSE-13 y KSE-15), flowlabel y representación debugfs.
- L035-N–S: PPPoL2TP, getsockopt, reserva de cabecera, retiro de ioctl de forwarding PPPoE (KSE-12), compat, offloads y recepción PPTP; PPP genérico /dev/ppp, poll, referencias, errores y proveedores.
- L035-T: recuperar originales del corte exacto y verificar hashes/firmas según disponibilidad; cotejar bind.2, complementarias y presencia de originales específicos sin presuponerla; texto fuente, avisos/licencias/traducción, revisión humana y ensayos. Conservar anteriores.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->

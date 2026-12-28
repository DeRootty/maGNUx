# Cruce con Linux man-pages 6.20 → 6.21: lote 038

> [Índice semántico](README.md) · [Diferencial general del manual](../man-pages.md) · [Manifiesto SHA-256](../man-pages.json) · [Evidencia lote 038](lote-038.json) · [Cruce lote 037](man-pages-lote-037.md)

**Fecha:** 28-12-2026. Reutilización de quince originales antes acreditados en 018/019 y reutilizados en 036, contrastando SHA-256 y estados con manifiesto general: siete idénticos, siete normalizados idénticos y un residuo. Dos complementarias netlink.7 y socket.7 fuera de 501 reutilizadas. Sin nueva lectura de tarballs, firma ni revisión textual; no se modifica biblioteca histórica.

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

## Contraste localizado y familias KSE

- L038-A–E: Generic Netlink, interpretación de mensaje, autoridad, consulta multipart y mutaciones parcialmente efectuadas (KSE-12/15).
- L038-F–I: sockets internos, claves, rutas y recursos de WireGuard; los tests no se ejecutaron.
- L038-J–M: IPIP, GRE y transición de creación OVS a rtnetlink/netdev, MTU, ioctl, estadísticas.
- L038-N–P: IPv6/SIT, PRL/6rd, opciones, PMTU y cabeceras GRE.
- L038-Q–S: FOU/GUE sobre UDP, validación, multicast y pruebas; no equivalencia de runtime.
- L038-T: cotejar bind.2, netlink.7/socket.7 y presencia de originales específicos WireGuard, OVS y túneles; recuperar textos, hashes y firmas según disponibilidad, avisos/licencias/traducción, revisión humana y ensayos; conservar anteriores.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->

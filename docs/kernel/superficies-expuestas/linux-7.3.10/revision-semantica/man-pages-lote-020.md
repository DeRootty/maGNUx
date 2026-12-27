# Cruce con Linux man-pages 6.20 → 6.21: lote 020

> [Índice semántico](README.md) · [Diferencial general del manual](../man-pages.md) · [Manifiesto SHA-256](../man-pages.json) · [Evidencia lote 020](lote-020.json)

**Fecha:** 27-12-2026. SHA-256 de los tarballs conservados revalidado. **12 originales de la selección de 501: 4 idénticos, 8 normalizados idénticos, 0 con residuo de contenido según cribado anterior.** Cada original histórico y ambas revisiones se verificaron por hash; los cruces con lotes anteriores no suman fichas nuevas. No se acredita firma de los tarballs ni equivalencia bilingüe integral.

| Original | Ficha histórica | Estado |
|---|---|---|
| man/man2/close.2 | [close.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/close.md) | Idéntico por SHA-256 |
| man/man2/getsockopt.2 | [getsockopt.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/getsockopt.md) | Normalizado idéntico según cribado previo |
| man/man2/ioctl.2 | [ioctl.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/ioctl.md) | Idéntico por SHA-256 |
| man/man2/poll.2 | [poll.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/poll.md) | Normalizado idéntico según cribado previo |
| man/man2/read.2 | [read.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/read.md) | Normalizado idéntico según cribado previo |
| man/man2/recv.2 | [recv.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/recv.md) | Normalizado idéntico según cribado previo |
| man/man2/recvmmsg.2 | [recvmmsg.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/recvmmsg.md) | Normalizado idéntico según cribado previo |
| man/man2/send.2 | [send.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/send.md) | Normalizado idéntico según cribado previo |
| man/man2/sendmmsg.2 | [sendmmsg.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/sendmmsg.md) | Normalizado idéntico según cribado previo |
| man/man2/socket.2 | [socket.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/socket.md) | Idéntico por SHA-256 |
| man/man2/socketcall.2 | [socketcall.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/socketcall.md) | Idéntico por SHA-256 |
| man/man2/write.2 | [write.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/write.md) | Normalizado idéntico según cribado previo |

## Cotejos localizados de sock_diag.7

- El original 6.20 de la sección 7 describe el layout UNIX_DIAG_VFS con el orden de los campos invertido respecto de la cabecera UAPI. El original 6.21 corrige el orden (udiag_vfs_ino, udiag_vfs_dev); la cabecera y el orden del layout permanecen iguales en ambas revisiones del kernel. Es una corrección textual del original, no un cambio de ABI ni un error demostrado de traducción.
- Ambas páginas describen idiag_timer con valores 0 a 4, sin documentar el nuevo DELACK=5 del destino. Omisión de cobertura de la sección 7, no contradicción de los valores antiguos. [Contratos de diagnóstico](red-sock-diag.md).
- Las páginas genéricas de fd, Netlink y socket no son un inventario de comandos de estas familias, validaciones de sus atributos ni capacidades de drivers. No se modifica la selección histórica, sus originales, sus traducciones ni sus licencias.

## Fuentes complementarias (fuera de selección)

| Fuente | Comparación de bytes |
|---|---|
| man/man7/sock_diag.7 | Modificados; revisión integral pendiente |
| man/man7/netlink.7 | Modificados; revisión integral pendiente |
| man/man7/rtnetlink.7 | Idénticos |
| man/man7/tcp.7 | Modificados; revisión integral pendiente |
| man/man7/packet.7 | Modificados; revisión integral pendiente |
| man/man7/capabilities.7 | Modificados; revisión integral pendiente |
| man/man7/netdevice.7 | Idénticos |
| man/man7/unix.7 | Modificados; revisión integral pendiente |

El manifiesto conserva los SHA-256 individuales y de archivos tar; el cotejo localizado no sustituye el examen editorial completo, ni incorpora nuevas fichas a las 501.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->

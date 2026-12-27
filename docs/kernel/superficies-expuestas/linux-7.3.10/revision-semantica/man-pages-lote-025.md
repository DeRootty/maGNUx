# Cruce con Linux man-pages 6.20 → 6.21: lote 025

> [Índice semántico](README.md) · [Diferencial general del manual](../man-pages.md) · [Manifiesto SHA-256](../man-pages.json) · [Evidencia lote 025](lote-025.json)

**Fecha:** 27-12-2026. **Recuperación tras interrupción.** Se verifica de nuevo el SHA-256 de los 19 originales históricos 6.20 y se cruzan los resultados del manifiesto ya publicado: **7 idénticos, 11 normalizados idénticos y 1 residuo de contenido según aquel cribado.** Los tarballs de 6.20/6.21 no se conservaron accesibles en el entorno recuperado; por tanto no se recalculan hashes de los tarballs ni de miembros destino en este lote. Los hashes publicados previamente se conservan como evidencia histórica, no como una nueva comprobación. No se afirma verificación de firma, ni se añaden estos solapamientos a la selección de 501.

| Original | Ficha histórica | Estado de comparación registrado |
|---|---|---|
| man/man2/accept.2 | [accept.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/accept.md) | Normalizado idéntico según cribado previo |
| man/man2/bind.2 | [bind.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/bind.md) | Residuo de contenido; revisión textual pendiente |
| man/man2/close.2 | [close.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/close.md) | Idéntico según manifiesto previo |
| man/man2/connect.2 | [connect.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/connect.md) | Normalizado idéntico según cribado previo |
| man/man2/getpeername.2 | [getpeername.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/getpeername.md) | Idéntico según manifiesto previo |
| man/man2/getsockname.2 | [getsockname.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/getsockname.md) | Idéntico según manifiesto previo |
| man/man2/getsockopt.2 | [getsockopt.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/getsockopt.md) | Normalizado idéntico según cribado previo |
| man/man2/ioctl.2 | [ioctl.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/ioctl.md) | Idéntico según manifiesto previo |
| man/man2/listen.2 | [listen.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/listen.md) | Idéntico según manifiesto previo |
| man/man2/open.2 | [open.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/open.md) | Normalizado idéntico según cribado previo |
| man/man2/poll.2 | [poll.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/poll.md) | Normalizado idéntico según cribado previo |
| man/man2/read.2 | [read.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/read.md) | Normalizado idéntico según cribado previo |
| man/man2/recv.2 | [recv.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/recv.md) | Normalizado idéntico según cribado previo |
| man/man2/recvmmsg.2 | [recvmmsg.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/recvmmsg.md) | Normalizado idéntico según cribado previo |
| man/man2/send.2 | [send.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/send.md) | Normalizado idéntico según cribado previo |
| man/man2/sendmmsg.2 | [sendmmsg.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/sendmmsg.md) | Normalizado idéntico según cribado previo |
| man/man2/shutdown.2 | [shutdown.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/shutdown.md) | Idéntico según manifiesto previo |
| man/man2/socket.2 | [socket.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/socket.md) | Idéntico según manifiesto previo |
| man/man2/write.2 | [write.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/write.md) | Normalizado idéntico según cribado previo |

## Contraste localizado y límites

- **Documentación propia del kernel** (fuera de los 501): net.rst adquiere la sección VSOCK, describe ns_mode, child_ns_mode y g2h_fallback. El código confirma los controles y la condición adicional de proveedor G2H con has_remote_cid; selección de transporte no implica entrega. Local no significa disponibilidad uniforme de tipos de socket (L025-D). El comportamiento bajo CONFIG_SYSCTL=n requiere validar condiciones de Kconfig y ejecución (L025-E). tipc.rst permanece idéntico por hash; la continuidad textual no acredita equivalencia de proveedores. Ver [AF_VSOCK identidad](sockets-vsock-namespace.md) y [TIPC sockets](sockets-tipc.md).
- **bind.2:** conservar el residuo y revisión de avisos de licencia ya registrados, sin repetirlos como hallazgo nuevo. Las operaciones genéricas de socket no describen por sí solas la política de cada proveedor.
- **vsock.7 y tipc.7:** son candidatos complementarios fuera de la selección de 501; presencia, versión y contenido han de contrastarse con los tarballs exactos cuando vuelvan a estar disponibles. No se presume que existan en ambas ediciones, ni igualdad ni discrepancia textual. Otros candidatos: socket.7, netlink.7, capabilities.7.
- **L025-T:** recuperar tarballs del corte original y comprobarlos contra SHA-256 publicados; contrastar bytes y texto de complementarias efectivamente presentes, los miembros destino de esta selección y cambios de avisos. Recuperar sin repetir el cotejo estático de kernel; mantener revisión humana y bilingüe integral pendiente.

No se modificaron originales, traducciones ni el manifiesto general de 501 páginas.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->

# Cruce con Linux man-pages 6.20 → 6.21: lote 027

> [Índice semántico](README.md) · [Diferencial general del manual](../man-pages.md) · [Manifiesto SHA-256](../man-pages.json) · [Evidencia lote 027](lote-027.json)

**Fecha:** 28-12-2026. Se recalculan SHA-256 de los 19 originales históricos 6.20 y se cruzan los resultados del manifiesto publicado: ocho idénticos, diez normalizados idénticos y un residuo según aquel cribado. Los tarballs exactos 6.20/6.21 no están disponibles en este entorno; no se recalculan hashes de destino ni tarballs en el presente lote. No se afirma verificación de firma, ni se añaden los solapamientos a la selección de 501.

| Original | Ficha histórica | Estado de comparación registrado |
|---|---|---|
| man/man2/accept.2 | [accept.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/accept.md) | Normalizado idéntico según cribado previo |
| man/man2/bind.2 | [bind.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/bind.md) | Residuo de contenido; revisión textual pendiente |
| man/man2/close.2 | [close.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/close.md) | Idéntico según manifiesto previo |
| man/man2/connect.2 | [connect.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/connect.md) | Normalizado idéntico según cribado previo |
| man/man2/getpeername.2 | [getpeername.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/getpeername.md) | Idéntico según manifiesto previo |
| man/man2/getsockname.2 | [getsockname.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/getsockname.md) | Idéntico según manifiesto previo |
| man/man2/getsockopt.2 | [getsockopt.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/getsockopt.md) | Normalizado idéntico según cribado previo |
| man/man2/listen.2 | [listen.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/listen.md) | Idéntico según manifiesto previo |
| man/man2/poll.2 | [poll.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/poll.md) | Normalizado idéntico según cribado previo |
| man/man2/read.2 | [read.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/read.md) | Normalizado idéntico según cribado previo |
| man/man2/recv.2 | [recv.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/recv.md) | Normalizado idéntico según cribado previo |
| man/man2/recvmmsg.2 | [recvmmsg.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/recvmmsg.md) | Normalizado idéntico según cribado previo |
| man/man2/send.2 | [send.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/send.md) | Normalizado idéntico según cribado previo |
| man/man2/sendfile.2 | [sendfile.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/sendfile.md) | Idéntico según manifiesto previo |
| man/man2/sendmmsg.2 | [sendmmsg.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/sendmmsg.md) | Normalizado idéntico según cribado previo |
| man/man2/shutdown.2 | [shutdown.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/shutdown.md) | Idéntico según manifiesto previo |
| man/man2/socket.2 | [socket.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/socket.md) | Idéntico según manifiesto previo |
| man/man2/splice.2 | [splice.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/splice.md) | Idéntico según manifiesto previo |
| man/man2/write.2 | [write.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/write.md) | Normalizado idéntico según cribado previo |

## Contraste localizado y límites

- **SCTP:** sctp.rst y sctp.h mantienen el hash mientras cambian comprobaciones de autenticación, de entrada y asociación. Véanse [autenticación](sockets-sctp-auth.md) y [ciclo de vida](sockets-sctp-ciclo.md). La continuidad textual no demuestra equivalencia de resultados ni errores.
- **MPTCP:** mptcp.rst conserva hash; mptcp-sysctl.rst incorpora el control de ADD_ADDR IPv6 con supresión condicional de timestamps. Cambian el campo de MPTCP_INFO, límites, diagnóstico y splice; véanse [gestión](sockets-mptcp-gestion.md), [datos](sockets-mptcp-datos.md) y [ciclo](sockets-mptcp-ciclo.md). Las páginas genéricas no expresan necesariamente cada contrato de proveedor.
- **bind.2:** residuo preexistente, no se contabiliza un hallazgo nuevo. Conservar revisión textual pendiente.
- **L027-T:** recuperar tarballs del corte original y contrastarlos por SHA-256; localizar páginas complementarias candidatas (sctp.7, mptcp.7, tcp.7, socket.7, capabilities.7, netlink.7) solo si existen en esas ediciones, verificar bytes y texto, y cotejar destinatarios de los 19 miembros. No se presupone presencia, igualdad ni discrepancia de las complementarias. Mantener L026-T y revisión bilingüe/humana integral.

No se modificaron originales, traducciones ni el manifiesto general de 501 páginas.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->

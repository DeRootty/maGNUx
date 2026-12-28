# Cruce con Linux man-pages 6.20 → 6.21: lote 026

> [Índice semántico](README.md) · [Diferencial general del manual](../man-pages.md) · [Manifiesto SHA-256](../man-pages.json) · [Evidencia lote 026](lote-026.json)

**Fecha:** 28-12-2026. Se recalculan SHA-256 de los 17 originales históricos 6.20 y se cruzan los resultados del manifiesto publicado: seis idénticos, diez normalizados idénticos y un residuo según aquel cribado. Los tarballs exactos 6.20/6.21 no están disponibles en este entorno; no se recalculan hashes de destino ni tarballs en el presente lote. No se afirma verificación de firma, ni se añaden los solapamientos a la selección de 501.

| Original | Ficha histórica | Estado de comparación registrado |
|---|---|---|
| man/man2/accept.2 | [accept.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/accept.md) | Normalizado idéntico según cribado previo |
| man/man2/bind.2 | [bind.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/bind.md) | Residuo de contenido; revisión textual pendiente |
| man/man2/close.2 | [close.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/close.md) | Idéntico según manifiesto previo |
| man/man2/connect.2 | [connect.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/connect.md) | Normalizado idéntico según cribado previo |
| man/man2/getsockopt.2 | [getsockopt.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/getsockopt.md) | Normalizado idéntico según cribado previo |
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
| man/man2/vmsplice.2 | [vmsplice.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/vmsplice.md) | Idéntico según manifiesto previo |
| man/man2/write.2 | [write.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/write.md) | Normalizado idéntico según cribado previo |

## Contraste localizado y límites

- **Documentación propia del kernel** (fuera de los 501): userspace-if.rst explicita deprecación y restricción de AF_ALG; el nuevo crypto.rst describe su sysctl. Se confirma la restricción inicial y la devolución ENOENT/EAFNOSUPPORT en los puntos seleccionados; no se deduce revocación retroactiva (L026-D), ni equivalencia de proveedores con la política permisiva (L026-C). Véanse [política AF_ALG](sockets-af-alg-politica.md) y [operaciones](sockets-af-alg-operaciones.md).
- **RDS:** rds.rst conserva hash; el layout UAPI también, pero cambian el mecanismo de consulta RDS_INFO, errores de extracción, coordinación multipath y extensiones internas. La continuidad textual no acredita equivalencia de semántica. Véanse [control](sockets-rds-control.md), [multipath](sockets-rds-multipath.md) y [RDMA](sockets-rds-rdma.md).
- **bind.2:** residuo preexistente y avisos pendientes, no se contabiliza un hallazgo nuevo. Las páginas genéricas no representan por sí solas la política de cada proveedor.
- **L026-T:** recuperar tarballs del corte original y contrastarlos por SHA-256; localizar páginas complementarias candidatas (socket.7, af_alg.7, rds.7, capabilities.7, proc_sys.5) solo si existen en esas ediciones, verificar bytes y texto, y cotejar destinatarios de los 17 miembros. No se presupone presencia, igualdad ni discrepancia de las complementarias. Mantener L025-T y revisión bilingüe/humana integral.

No se modificaron originales, traducciones ni el manifiesto general de 501 páginas.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->

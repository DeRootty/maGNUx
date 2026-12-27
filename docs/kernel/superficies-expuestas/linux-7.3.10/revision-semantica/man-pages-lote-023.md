# Cruce con Linux man-pages 6.20 → 6.21: lote 023

> [Índice semántico](README.md) · [Diferencial general del manual](../man-pages.md) · [Manifiesto SHA-256](../man-pages.json) · [Evidencia lote 023](lote-023.json)

**Fecha:** 27-12-2026. SHA-256 de los tarballs conservados revalidado. **11 originales de la selección de 501: 3 idénticos, 6 normalizados idénticos, 2 con residuo de contenido según cribado anterior.** Cada original histórico y ambas revisiones se verificaron por hash; no se suman los solapamientos con otros lotes como páginas nuevas. No se acredita firma de los tarballs ni equivalencia bilingüe integral.

| Original | Ficha histórica | Estado |
|---|---|---|
| man/man2/bind.2 | [bind.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/bind.md) | Residuo de contenido; revisión textual pendiente |
| man/man2/bpf.2 | [bpf.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/bpf.md) | Residuo de contenido; revisión textual pendiente |
| man/man2/close.2 | [close.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/close.md) | Idéntico por SHA-256 |
| man/man2/getsockopt.2 | [getsockopt.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/getsockopt.md) | Normalizado idéntico según cribado previo |
| man/man2/ioctl.2 | [ioctl.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/ioctl.md) | Idéntico por SHA-256 |
| man/man2/poll.2 | [poll.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/poll.md) | Normalizado idéntico según cribado previo |
| man/man2/recv.2 | [recv.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/recv.md) | Normalizado idéntico según cribado previo |
| man/man2/recvmmsg.2 | [recvmmsg.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/recvmmsg.md) | Normalizado idéntico según cribado previo |
| man/man2/send.2 | [send.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/send.md) | Normalizado idéntico según cribado previo |
| man/man2/sendmmsg.2 | [sendmmsg.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/sendmmsg.md) | Normalizado idéntico según cribado previo |
| man/man2/socket.2 | [socket.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/socket.md) | Idéntico por SHA-256 |

## Cotejos localizados

- **rtnetlink.7 (complementaria):** bytes idénticos en 6.20 y 6.21. Describe RTM_NEWQDISC/DELQDISC/GETQDISC, tcmsg con ifindex/handle y estadísticas TCA_STATS/TCA_XSTATS; no desarrolla el cambio de selección del dump de L023-A. No contiene TCA_DUMP_INVISIBLE, cake_mq, TCA_CAKE_STATS_ACTIVE_QUEUES, tc_netem_xstats, qdisc_max_burst ni qdisc_drop. Es falta de granularidad de documentación, no contradicción acreditada ni prueba de ausencia de proveedor. Las interfaces de administración TC usan mensajes Netlink, sysctl y trazas además de las syscalls de transporte descritas en la selección.
- **netlink.7 (complementaria):** conserva descripción general de AF_NETLINK; delta de fecha y referencia a documentación CONNECTOR. No se reabre ni duplica el cotejo localizado de los lotes anteriores.
- **bind.2 y bpf.2:** se mantienen los residuos de contenido previos; no se atribuye error bilingüe ni se reclasifica ninguna página. Las páginas de las syscalls no sustituyen documentación de atributos, proveedores TC ni de iproute2.

## Fuentes complementarias (fuera de selección)

| Fuente | Comparación de bytes |
|---|---|
| man/man7/rtnetlink.7 | Idénticos |
| man/man7/netlink.7 | Modificados; revisión integral pendiente |
| man/man7/capabilities.7 | Modificados; revisión integral pendiente |
| man/man7/packet.7 | Modificados; revisión integral pendiente |
| man/man7/socket.7 | Modificados; revisión integral pendiente |

Los SHA-256 de cada miembro y de los tarballs constan en el manifiesto. El cotejo localizado no sustituye examen editorial y bilingüe completo.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->

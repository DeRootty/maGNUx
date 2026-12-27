# Cruce con Linux man-pages 6.20 → 6.21: lote 024

> [Índice semántico](README.md) · [Diferencial general del manual](../man-pages.md) · [Manifiesto SHA-256](../man-pages.json) · [Evidencia lote 024](lote-024.json)

**Fecha:** 27-12-2026. SHA-256 de los tarballs conservados revalidado. **13 originales de la selección de 501: 3 idénticos, 9 normalizados idénticos, 1 con residuo de contenido según cribado anterior.** Cada original histórico y ambas revisiones se verificaron por hash; no se suman los solapamientos con otros lotes como páginas nuevas. No se acredita firma de los tarballs ni equivalencia bilingüe integral.

| Original | Ficha histórica | Estado |
|---|---|---|
| man/man2/bind.2 | [bind.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/bind.md) | Residuo de contenido; revisión textual pendiente |
| man/man2/close.2 | [close.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/close.md) | Idéntico por SHA-256 |
| man/man2/getsockopt.2 | [getsockopt.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/getsockopt.md) | Normalizado idéntico según cribado previo |
| man/man2/ioctl.2 | [ioctl.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/ioctl.md) | Idéntico por SHA-256 |
| man/man2/open.2 | [open.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/open.md) | Normalizado idéntico según cribado previo |
| man/man2/poll.2 | [poll.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/poll.md) | Normalizado idéntico según cribado previo |
| man/man2/read.2 | [read.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/read.md) | Normalizado idéntico según cribado previo |
| man/man2/recv.2 | [recv.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/recv.md) | Normalizado idéntico según cribado previo |
| man/man2/recvmmsg.2 | [recvmmsg.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/recvmmsg.md) | Normalizado idéntico según cribado previo |
| man/man2/send.2 | [send.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/send.md) | Normalizado idéntico según cribado previo |
| man/man2/sendmmsg.2 | [sendmmsg.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/sendmmsg.md) | Normalizado idéntico según cribado previo |
| man/man2/socket.2 | [socket.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/socket.md) | Idéntico por SHA-256 |
| man/man2/write.2 | [write.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/write.md) | Normalizado idéntico según cribado previo |

## Cotejos localizados

- **ip.7, netlink.7, proc_net.5 y proc_sys_net.5** (complementarias): ninguna contiene los identificadores conn_lfactor, svc_lfactor, IPVS_INFO_ATTR_CONN_TAB_SIZE o ip_vs_status en ambas ediciones. netlink.7 mantiene la descripción general de NETLINK_NETFILTER. No constituye contradicción ni ausencia de interfaz. UDP-Lite 7 conserva el contraste de disponibilidad del lote 018 y CT del 021; no se duplica como discrepancia nueva.
- **Documentación propia del kernel** (no integrante de los 501 originales): ipvs-sysctl.rst añade descripción de conn_max y ambos factores de carga, pero sus defaults sin calificador -4/-3 solo corresponden al init_net según funciones de inicialización; otros netns -2/-2. [L024-H](netfilter-ipvs-control.md#l024-h--conn_lfactor-y-svc_lfactor-capacidad-dinámica-y-discrepancia-de-alcance-documental). Conservar ambos textos originales; pendiente prueba y eventual corrección documental en upstream, no se modifica traducción histórica.
- **bind.2:** residuo anterior conservado. Las syscalls de transporte, lectura y escritura no documentan por sí solas las políticas de atributos, permisos y formatos específicos de IPVS/ipset/xtables.

## Fuentes complementarias (fuera de selección)

| Fuente | Comparación de bytes |
|---|---|
| man/man7/ip.7 | Modificados; revisión integral pendiente |
| man/man7/netlink.7 | Modificados; revisión integral pendiente |
| man/man7/capabilities.7 | Modificados; revisión integral pendiente |
| man/man7/udplite.7 | Modificados; revisión integral pendiente |
| man/man5/proc_net.5 | Idénticos |
| man/man5/proc_sys_net.5 | Idénticos |

Los SHA-256 de cada miembro y de los tarballs constan en el manifiesto. El cotejo localizado no sustituye examen editorial y bilingüe completo.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->

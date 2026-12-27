# Cruce con Linux man-pages 6.20 → 6.21: lote 019

> [Índice semántico](README.md) · [Diferencial general del manual](../man-pages.md) · [Manifiesto SHA-256](../man-pages.json) · [Evidencia lote 019](lote-019.json)

**Fecha:** 27-12-2026. SHA-256 de los tarballs conservados revalidado. **19 originales de la selección de 501: 6 idénticos, 12 normalizados idénticos, 1 con residuo de contenido según cribado anterior.** Cada original histórico y ambas revisiones se verificaron por hash; los cruces con lotes 009 y 018 no suman fichas nuevas. No se acredita firma de los tarballs ni equivalencia bilingüe integral.

| Original | Ficha histórica | Estado |
|---|---|---|
| man/man2/clone.2 | [clone.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/clone.md) | Normalizado idéntico según cribado previo |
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
| man/man2/setns.2 | [setns.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/setns.md) | Normalizado idéntico según cribado previo |
| man/man2/socket.2 | [socket.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/socket.md) | Idéntico por SHA-256 |
| man/man2/socketcall.2 | [socketcall.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/socketcall.md) | Idéntico por SHA-256 |
| man/man2/unshare.2 | [unshare.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/unshare.md) | Residuo de contenido; revisión textual pendiente; revisión localizada del delta realizada |
| man/man2/write.2 | [write.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/write.md) | Normalizado idéntico según cribado previo |
| man/man2const/NS_GET_NSTYPE.2const | [NS_GET_NSTYPE.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/NS_GET_NSTYPE.md) | Idéntico por SHA-256 |
| man/man2const/NS_GET_OWNER_UID.2const | [NS_GET_OWNER_UID.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/NS_GET_OWNER_UID.md) | Idéntico por SHA-256 |
| man/man2const/NS_GET_USERNS.2const | [NS_GET_USERNS.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/NS_GET_USERNS.md) | Normalizado idéntico según cribado previo |

## Cotejos localizados

- **unshare.2:** el diff de origen cambia fecha, comandos de presentación del ejemplo (separadores de párrafo) y referencia final a documentación del árbol Linux; no añade condición de CLONE_NEWNET ni modifica el cuerpo del programa C. No reclasificar automáticamente ni contar otra página: ya consta en lote 009. El residuo no condiciona los contratos NSID/RTNL de este lote. Queda el examen editorial y bilingüe global.
- **rtnetlink.7:** original complementario idéntico por hash en ambos tarballs. Describe RTM_GETLINK y RTM_DELROUTE; ni RTA_DEL_REASON ni RTEXT_FILTER_NAME_ONLY figuran en sus bytes. Es un vacío de cobertura de la documentación complementaria, no contradicción literal de la página ni error acreditado de traducción. Los contratos nuevos se documentan a partir de las fuentes fijadas en [consultas de enlaces](red-rtnetlink-enlaces.md) y [rutas/direcciones](red-rutas-direcciones.md). No incorpora una de las 501 fichas.
- Las páginas genéricas de fd, namespaces, ioctl, send/recv y poll no acreditan el proveedor de cada atributo o dispositivo. No se altera el original 6.20 ni su traducción ni los avisos de licencia.

## Fuentes complementarias (fuera de selección)

| Fuente | Comparación de bytes |
|---|---|
| man/man7/network_namespaces.7 | Idénticos |
| man/man7/namespaces.7 | Modificados; revisión integral pendiente |
| man/man7/rtnetlink.7 | Idénticos |
| man/man7/netlink.7 | Modificados; revisión integral pendiente |
| man/man7/netdevice.7 | Idénticos |
| man/man7/ip.7 | Modificados; revisión integral pendiente |
| man/man7/ipv6.7 | Idénticos |
| man/man4/veth.4 | Idénticos |

El manifiesto conserva los SHA-256 individuales y de archivos tar; los cruces no constituyen una revisión exhaustiva de familias o documentación de red.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->

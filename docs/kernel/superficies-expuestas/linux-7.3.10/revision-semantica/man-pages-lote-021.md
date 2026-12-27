# Cruce con Linux man-pages 6.20 → 6.21: lote 021

> [Índice semántico](README.md) · [Diferencial general del manual](../man-pages.md) · [Manifiesto SHA-256](../man-pages.json) · [Evidencia lote 021](lote-021.json)

**Fecha:** 27-12-2026. SHA-256 de los tarballs conservados revalidado. **11 originales de la selección de 501: 4 idénticos, 6 normalizados idénticos, 1 con residuo de contenido según cribado anterior.** Cada original histórico y ambas revisiones se verificaron por hash; los cruces con lotes anteriores no suman fichas nuevas. No se acredita firma de los tarballs ni equivalencia bilingüe integral.

| Original | Ficha histórica | Estado |
|---|---|---|
| man/man2/bind.2 | [bind.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/bind.md) | Residuo de contenido; revisión textual pendiente |
| man/man2/close.2 | [close.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/close.md) | Idéntico por SHA-256 |
| man/man2/getsockopt.2 | [getsockopt.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/getsockopt.md) | Normalizado idéntico según cribado previo |
| man/man2/ioctl.2 | [ioctl.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/ioctl.md) | Idéntico por SHA-256 |
| man/man2/poll.2 | [poll.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/poll.md) | Normalizado idéntico según cribado previo |
| man/man2/recv.2 | [recv.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/recv.md) | Normalizado idéntico según cribado previo |
| man/man2/recvmmsg.2 | [recvmmsg.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/recvmmsg.md) | Normalizado idéntico según cribado previo |
| man/man2/send.2 | [send.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/send.md) | Normalizado idéntico según cribado previo |
| man/man2/sendmmsg.2 | [sendmmsg.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/sendmmsg.md) | Normalizado idéntico según cribado previo |
| man/man2/socket.2 | [socket.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/socket.md) | Idéntico por SHA-256 |
| man/man2/socketcall.2 | [socketcall.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/socketcall.md) | Idéntico por SHA-256 |

## Cotejos localizados

- **netlink.7:** el diff directo cambia fecha de cabecera y referencia al árbol del conector Linux. En ambas ediciones NETLINK_NETFILTER solo identifica subsistema y conserva una indicación editorial de falta de detalle; 6.21 no contiene NFTA_TABLE_FLAGS, NFQA_CFG_FLAGS, CTA_EXPECT_MASTER ni nf_conntrack_max. El vacío de cobertura de esa fuente complementaria no contradice una descripción particular de atributos y no demuestra error de traducción. No sustituir especificación de mensajes por la descripción genérica de socket.
- **udplite.7:** se vuelve a verificar por hash la presencia de IPPROTO_UDPLITE; el contraste de disponibilidad de socket ya se registró en [lote 018](man-pages-lote-018.md). Este lote añade retirada del proveedor conntrack y no duplica el hallazgo del manual.
- **bind.2:** residuo textual ya registrado; se mantiene pendiente cotejo integral. No es requisito para contrastar cambios de validación de atributos Netfilter. Las entradas man-pages genéricas no certifican disponibilidad de helpers, semántica de batches, límites sysctl ni ejecución de reglas de paquetes. No modificar originales, traducciones ni avisos.

## Fuentes complementarias (fuera de selección)

| Fuente | Comparación de bytes |
|---|---|---|
| man/man7/netlink.7 | Modificados; revisión integral pendiente |
| man/man7/capabilities.7 | Modificados; revisión integral pendiente |
| man/man7/packet.7 | Modificados; revisión integral pendiente |
| man/man7/ip.7 | Modificados; revisión integral pendiente |
| man/man7/ipv6.7 | Idénticos |
| man/man7/udp.7 | Modificados; revisión integral pendiente |
| man/man7/udplite.7 | Modificados; revisión integral pendiente |
| man/man7/socket.7 | Modificados; revisión integral pendiente |

Los SHA-256 de cada miembro y de los tarballs constan en el manifiesto. El cotejo localizado no sustituye examen editorial y bilingüe completo.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->

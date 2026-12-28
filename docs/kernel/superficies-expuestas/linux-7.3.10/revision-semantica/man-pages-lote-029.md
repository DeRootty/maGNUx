# Cruce con Linux man-pages 6.20 → 6.21: lote 029

> [Índice semántico](README.md) · [Diferencial general del manual](../man-pages.md) · [Manifiesto SHA-256](../man-pages.json) · [Evidencia lote 029](lote-029.json) · [Cruce lote 018](man-pages-lote-018.md)

**Fecha:** 28-12-2026. Se reutilizan las verificaciones de bytes de 6.20/6.21 y repositorio de 14 páginas comunes acreditadas en lote 018 (comprobada coincidencia de SHA-256, estado y cribado con el manifiesto general), sin repetir descarga ni contabilizarlas como originales nuevos. Siete idénticas, seis normalizadas idénticas y un residuo según cribado previo, no nuevos hallazgos textuales. Se recupera además la evidencia histórica de presencia y hashes de socket.7 y netlink.7 (dos modificadas fuera de 501). No se han recuperado/revalidado tarballs exactos durante este lote ni verificado firma. No se altera la selección de 501 ni originales/traducciones.

| Original | Ficha histórica | Clasificación previa |
|---|---|---|
| man/man2/accept.2 | [accept.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/accept.md) | lote 018; normalizado idéntico |
| man/man2/bind.2 | [bind.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/bind.md) | lote 018; residuo; revisión textual pendiente |
| man/man2/connect.2 | [connect.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/connect.md) | lote 018; normalizado idéntico |
| man/man2/getpeername.2 | [getpeername.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/getpeername.md) | lote 018; idéntico |
| man/man2/getsockname.2 | [getsockname.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/getsockname.md) | lote 018; idéntico |
| man/man2/getsockopt.2 | [getsockopt.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/getsockopt.md) | lote 018; normalizado idéntico |
| man/man2/ioctl.2 | [ioctl.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/ioctl.md) | lote 018; idéntico |
| man/man2/listen.2 | [listen.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/listen.md) | lote 018; idéntico |
| man/man2/poll.2 | [poll.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/poll.md) | lote 018; normalizado idéntico |
| man/man2/recv.2 | [recv.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/recv.md) | lote 018; normalizado idéntico |
| man/man2/send.2 | [send.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/send.md) | lote 018; normalizado idéntico |
| man/man2/shutdown.2 | [shutdown.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/shutdown.md) | lote 018; idéntico |
| man/man2/socket.2 | [socket.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/socket.md) | lote 018; idéntico |
| man/man2/socketcall.2 | [socketcall.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/socketcall.md) | lote 018; idéntico |

## Contraste localizado

- **Bluetooth (L029-A–P):** las páginas genéricas no acreditan el proveedor CMTP ni la disponibilidad de BT_PHY, las rutas de rebind ISO, los créditos L2CAP ni las carreras de cierre. La diferencia de entrega de opciones se fundamenta en proveedores y el núcleo común acreditado en 018/028, no en la identidad de la página genérica. El residuo de bind.2 no se atribuye al cambio ISO sin cotejo textual.
- **NFC (L029-Q–R):** la cabecera UAPI tiene cambios de comentarios, pero las rutas de proveedor pueden cambiar la propiedad del buffer. La evidencia de netlink.7 y socket.7 se reutiliza solo por bytes y presencia; no prueba identidad de mensajes específicos, permisos ni callbacks.
- **L029-T:** recuperar tarballs y verificar SHA-256/firma; verificar cobertura de bluetooth.7, hci.7, l2cap.7, rfcomm.7, sco.7, iso.7, nfc.7, capabilities.7 si existen en ediciones fijadas; no presuponer presencia. Distinguir alias setsockopt respecto de getsockopt, sendmsg/recvmsg respecto de sus páginas genéricas. Cotejar residuo de bind.2, complementarias acreditadas y avisos/licencias/traducción junto con todos los pendientes anteriores; no declarar cerrado el contraste textual/bilingüe.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->

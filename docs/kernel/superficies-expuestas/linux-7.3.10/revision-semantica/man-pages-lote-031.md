# Cruce con Linux man-pages 6.20 → 6.21: lote 031

> [Índice semántico](README.md) · [Diferencial general del manual](../man-pages.md) · [Manifiesto SHA-256](../man-pages.json) · [Evidencia lote 031](lote-031.json) · [Cruce lote 030](man-pages-lote-030.md) · [Cruce lote 019](man-pages-lote-019.md)

**Fecha:** 28-12-2026. Reutilización de 13 miembros acreditados en 018/019 (diez también utilizados en 030), comprobando sus hashes y estados contra manifiesto general: 5 idénticos, 7 normalizados idénticos y 1 residuo de contenido. Dos complementarias socket.7 y netlink.7 fuera de 501 reutilizadas. Sin nueva acreditación de bytes de tarballs, firma ni revisión textual; no se modifica biblioteca histórica.

| Original | Ficha histórica | Clasificación previa |
|---|---|---|
| man/man2/bind.2 | [bind.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/bind.md) | residuo; revisión textual pendiente |
| man/man2/close.2 | [close.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/close.md) | idéntico |
| man/man2/connect.2 | [connect.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/connect.md) | normalizado idéntico |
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

## Contraste localizado

- L031-A–G: ioctl/socket genéricos no acreditan el proveedor BNEP/HIDP, el resultado final del registro de sesiones ni los flags específicos. Se preserva distinción entre error de copia posterior y cambio de estado; HIDP cambia la coordinación de referencia sin variar el comando de usuario.
- L031-H–N: el retorno exitoso de callback L2CAP puede significar consumo del buffer incluso cuando no se entrega datagrama. El cambio de validación de fragmentos y la identidad de dispositivo se contrastan con implementación específica, no con coincidencia de nombres send/recv. El control de debugfs requiere perfil y autoridad; no implica ABI estable.
- L031-O–R: allocation y tabla ldisc NFC/NCI se contrastan con código; no se deduce acceso efectivo de usuario del mero registro del proveedor. Priorizar contrastes específicos y corroboración de hardware; no repetir L029-Q/R.
- L031-T: recuperar tarballs del corte original y verificar hashes y firmas según evidencia disponible; cotejar bind.2, complementarias y avisos/licencias. Determinar presencia de páginas específicas BNEP/HIDP, 6LoWPAN y NFC/NCI sin presuponerla. Conservar anteriores.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->

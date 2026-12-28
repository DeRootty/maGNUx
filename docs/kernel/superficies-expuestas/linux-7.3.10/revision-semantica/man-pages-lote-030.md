# Cruce con Linux man-pages 6.20 → 6.21: lote 030

> [Índice semántico](README.md) · [Diferencial general del manual](../man-pages.md) · [Manifiesto SHA-256](../man-pages.json) · [Evidencia lote 030](lote-030.json) · [Cruce lote 029](man-pages-lote-029.md) · [Cruce lote 018](man-pages-lote-018.md)

**Fecha:** 28-12-2026. Se reutilizan 10 miembros previamente acreditados por bytes en lote 018 y reutilizados en 029, verificando SHA-256 y cribado del manifiesto general de 501: 4 idénticos, 5 normalizados idénticos y 1 residuo según cribado previo. Se reutiliza evidencia de dos complementarias socket.7 y netlink.7 fuera de 501, modificadas según hashes previos. No son originales nuevos ni nuevo cotejo textual, no se revalidaron tarballs ni firma y no se cambia corpus histórico.

| Original | Ficha histórica | Clasificación previa |
|---|---|---|
| man/man2/bind.2 | [bind.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/bind.md) | residuo; revisión textual pendiente |
| man/man2/connect.2 | [connect.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/connect.md) | normalizado idéntico |
| man/man2/getsockopt.2 | [getsockopt.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/getsockopt.md) | normalizado idéntico |
| man/man2/ioctl.2 | [ioctl.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/ioctl.md) | idéntico |
| man/man2/poll.2 | [poll.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/poll.md) | normalizado idéntico |
| man/man2/recv.2 | [recv.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/recv.md) | normalizado idéntico |
| man/man2/send.2 | [send.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/send.md) | normalizado idéntico |
| man/man2/shutdown.2 | [shutdown.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/shutdown.md) | idéntico |
| man/man2/socket.2 | [socket.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/socket.md) | idéntico |
| man/man2/socketcall.2 | [socketcall.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/socketcall.md) | idéntico |

## Contraste localizado

- L030-A–J: el contrato Management se materializa por mensajes HCI_CHANNEL_CONTROL y estados propios de MGMT; ninguna página genérica acredita handlers, descubrimiento, autoridad ni resultado del controlador. El nuevo LOAD_CONN_SUBRATE no distingue en la respuesta cuántos parámetros de la lista se almacenaron. La discrepancia en READ_COMMANDS se fundamenta en código, no en el manual genérico.
- L030-K–S: la admisión de socket, el comando HCI y la negociación por el par son momentos diferentes. La migración de proveedor SMP, límites de clave y notificación de nivel no son garantía de seguridad global; se conserva revisión humana y ensayos. La rectificación de anchura x86 de L029-B se basa en tipo de puntero y macro de arquitectura, no supone traducción nueva de getsockopt.2.
- L030-T: recuperar tarballs del corte original y verificar hashes/firma; cotejar bind.2, complementarias y avisos/licencias. Verificar presencia de referencias específicas Bluetooth/HCI/Management/SMP y capabilities.7 en ediciones fijadas, sin presuponer existencia. Mantener todos los pendientes previos y no repetir los bytes ya acreditados.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->
